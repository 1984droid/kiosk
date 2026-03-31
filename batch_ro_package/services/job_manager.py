# app/services/job_manager.py
"""
Background job manager for long-running async tasks.
Simple in-memory implementation for MVP.
"""
from __future__ import annotations

import logging
import threading
import uuid
from datetime import datetime
from typing import Any, Callable, Optional

from app.schemas.batch_ro import (
    JobInfo,
    JobStatus,
    JobType,
    JobProgress,
    JobLogEntry,
    JobResult,
)

logger = logging.getLogger(__name__)


class JobManager:
    """
    Manages background jobs with in-memory storage.

    For MVP, this stores jobs in memory. In production, you'd use:
    - Redis for job queue + results
    - Celery for distributed task execution
    - Database for persistent job history
    """

    _instance: Optional[JobManager] = None
    _lock = threading.Lock()

    def __init__(self):
        self._jobs: dict[str, JobInfo] = {}
        self._results: dict[str, Any] = {}
        self._logs: dict[str, list[JobLogEntry]] = {}
        self._jobs_lock = threading.Lock()

    @classmethod
    def instance(cls) -> JobManager:
        """Singleton instance."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls()
        return cls._instance

    def create_job(self, job_type: JobType, request_data: Optional[dict] = None) -> str:
        """Create a new job and return its ID."""
        job_id = uuid.uuid4().hex[:16]

        job = JobInfo(
            job_id=job_id,
            job_type=job_type,
            status=JobStatus.PENDING,
            created_at=datetime.utcnow(),
            request_data=request_data,
        )

        with self._jobs_lock:
            self._jobs[job_id] = job
            self._logs[job_id] = []

        logger.info(f"Created job {job_id} ({job_type.value})")
        return job_id

    def get_job(self, job_id: str) -> Optional[JobInfo]:
        """Get job information."""
        with self._jobs_lock:
            return self._jobs.get(job_id)

    def get_job_logs(self, job_id: str, limit: int = 100) -> list[JobLogEntry]:
        """Get job logs (most recent first)."""
        with self._jobs_lock:
            logs = self._logs.get(job_id, [])
            return list(reversed(logs[-limit:]))

    def get_job_results(self, job_id: str) -> Optional[JobResult]:
        """Get job final results."""
        job = self.get_job(job_id)
        if not job:
            return None

        results = self._results.get(job_id)

        # Calculate duration
        duration = None
        if job.started_at and job.completed_at:
            duration = (job.completed_at - job.started_at).total_seconds()

        return JobResult(
            job_id=job_id,
            status=job.status,
            progress=job.progress,
            results=results,
            error=job.error,
            duration_seconds=duration,
        )

    def update_progress(self, job_id: str, **progress_fields) -> None:
        """Update job progress."""
        with self._jobs_lock:
            job = self._jobs.get(job_id)
            if not job:
                return

            # Update progress fields
            for key, value in progress_fields.items():
                if hasattr(job.progress, key):
                    setattr(job.progress, key, value)

    def log(self, job_id: str, level: str, message: str) -> None:
        """Add log entry to job."""
        entry = JobLogEntry(
            timestamp=datetime.utcnow(),
            level=level,
            message=message,
        )

        with self._jobs_lock:
            if job_id in self._logs:
                self._logs[job_id].append(entry)

        # Also log to Python logger
        log_method = getattr(logger, level.lower(), logger.info)
        log_method(f"[Job {job_id}] {message}")

    def mark_running(self, job_id: str) -> None:
        """Mark job as running."""
        with self._jobs_lock:
            job = self._jobs.get(job_id)
            if job:
                job.status = JobStatus.RUNNING
                job.started_at = datetime.utcnow()

        self.log(job_id, "INFO", "Job started")

    def mark_completed(self, job_id: str, results: Any) -> None:
        """Mark job as completed."""
        with self._jobs_lock:
            job = self._jobs.get(job_id)
            if job:
                job.status = JobStatus.COMPLETED
                job.completed_at = datetime.utcnow()
                self._results[job_id] = results

        # Check if results indicate any failures
        success_count = 0
        fail_count = 0
        if isinstance(results, list):
            for r in results:
                if isinstance(r, dict):
                    if r.get("success"):
                        success_count += 1
                    else:
                        fail_count += 1

        if fail_count > 0:
            self.log(job_id, "WARNING", f"Job completed with {fail_count} failure(s) and {success_count} success(es)")
        else:
            self.log(job_id, "INFO", "Job completed successfully")

    def mark_failed(self, job_id: str, error: str) -> None:
        """Mark job as failed."""
        with self._jobs_lock:
            job = self._jobs.get(job_id)
            if job:
                job.status = JobStatus.FAILED
                job.completed_at = datetime.utcnow()
                job.error = error

        self.log(job_id, "ERROR", f"Job failed: {error}")

    def execute_job(self, job_id: str, task_fn: Callable[[str], Any]) -> None:
        """Execute job in background thread."""
        def _run():
            try:
                self.mark_running(job_id)
                result = task_fn(job_id)
                self.mark_completed(job_id, result)
            except Exception as e:
                logger.exception(f"Job {job_id} failed with exception")
                self.mark_failed(job_id, str(e))

        thread = threading.Thread(target=_run, daemon=True)
        thread.start()
