# app/services/file_promotion_service.py
"""
File promotion service - Python implementation of promote_pending.ps1

Handles atomic file replacement: .pending → .new → final
Waits for file locks (e.g., Excel) before promoting.
"""
from __future__ import annotations

import logging
import time
from pathlib import Path
from typing import Optional
import tempfile
import shutil

logger = logging.getLogger(__name__)


class FilePromotionService:
    """
    Service for promoting .pending/.new files to their final names.

    Mimics the PowerShell promote_pending.ps1 script behavior:
    1. Normalize .new → .pending
    2. Wait for file locks to clear (with timeout)
    3. Atomic replacement using backup file
    4. Cleanup backup files
    """

    def __init__(self, timeout_sec: int = 60, max_attempts: int = 3):
        """
        Args:
            timeout_sec: Max seconds to wait for file lock to clear
            max_attempts: Max promotion attempts before giving up
        """
        self.timeout_sec = timeout_sec
        self.max_attempts = max_attempts

    def is_file_locked(self, path: Path) -> bool:
        """
        Check if a file is locked (e.g., by Excel).

        Returns:
            True if file is locked, False if accessible
        """
        if not path.exists():
            return False

        try:
            # Try to open for reading and writing
            with path.open('r+b') as f:
                pass
            return False
        except (IOError, PermissionError):
            return True

    def wait_for_unlock(self, path: Path, timeout_sec: Optional[int] = None) -> bool:
        """
        Wait for a file to become unlocked.

        Args:
            path: File path to check
            timeout_sec: Timeout in seconds (uses instance default if None)

        Returns:
            True if file is unlocked within timeout, False otherwise
        """
        if timeout_sec is None:
            timeout_sec = self.timeout_sec

        deadline = time.time() + timeout_sec

        while time.time() < deadline:
            if not self.is_file_locked(path):
                return True
            time.sleep(0.3)

        return False

    def normalize_to_pending(self, source_path: Path) -> Path:
        """
        Normalize .new files to .pending

        If a .new file exists:
        - Rename it to .pending (replacing older .pending if newer)

        Args:
            source_path: Path to .new or .pending file

        Returns:
            Path to .pending file
        """
        if source_path.suffix == '.new':
            pending_path = source_path.with_suffix('.pending')

            if pending_path.exists():
                # Keep the newer file
                if source_path.stat().st_mtime > pending_path.stat().st_mtime:
                    logger.info(f"Replacing older .pending with newer .new: {pending_path}")
                    pending_path.unlink()
                    source_path.rename(pending_path)
                else:
                    logger.info(f"Removing older .new file: {source_path}")
                    source_path.unlink()
            else:
                logger.info(f"Renaming .new to .pending: {source_path} → {pending_path}")
                source_path.rename(pending_path)

            return pending_path

        return source_path

    def promote_file(self, pending_path: Path) -> Path:
        """
        Promote a .pending file to its final name.

        Process:
        1. Normalize .new → .pending if needed
        2. Wait for target file to be unlocked
        3. Atomic replacement:
           - If target exists: use backup (.bak) for safety
           - If target doesn't exist: simple rename
        4. Cleanup backup files

        Args:
            pending_path: Path to .pending (or .new) file

        Returns:
            Path to final promoted file

        Raises:
            FileNotFoundError: If pending file doesn't exist
            RuntimeError: If promotion fails after max attempts
        """
        pending_path = Path(pending_path)

        if not pending_path.exists():
            raise FileNotFoundError(f"Pending file not found: {pending_path}")

        # Step 1: Normalize to .pending
        pending_path = self.normalize_to_pending(pending_path)

        # Determine final path (remove .pending extension)
        if pending_path.suffix == '.pending':
            final_path = pending_path.with_suffix('')
        else:
            # Handle edge case: file.csv.pending → file.csv
            stem = pending_path.stem
            if '.' in stem:
                final_path = pending_path.parent / stem
            else:
                final_path = pending_path.with_suffix('')

        logger.info(f"Promoting: {pending_path} → {final_path}")

        # Step 2: Wait for unlock
        if final_path.exists():
            if not self.wait_for_unlock(final_path, self.timeout_sec):
                logger.warning(f"Target file is locked after timeout: {final_path}")
                # Continue anyway, let the OS handle it

        # Step 3: Atomic replacement with retries
        for attempt in range(1, self.max_attempts + 1):
            try:
                if final_path.exists():
                    # Use backup file for atomic replacement
                    backup_path = final_path.with_suffix(final_path.suffix + '.bak')

                    # Create backup
                    shutil.copy2(final_path, backup_path)

                    # Replace final with pending
                    shutil.move(str(pending_path), str(final_path))

                    # Remove backup
                    try:
                        backup_path.unlink()
                    except Exception as e:
                        logger.warning(f"Failed to remove backup file {backup_path}: {e}")
                else:
                    # Simple rename (no backup needed)
                    pending_path.rename(final_path)

                logger.info(f"Successfully promoted: {final_path}")
                return final_path

            except Exception as e:
                logger.warning(f"Promotion attempt {attempt}/{self.max_attempts} failed: {e}")

                if attempt < self.max_attempts:
                    time.sleep(0.4)
                    continue
                else:
                    raise RuntimeError(f"Failed to promote {pending_path} after {self.max_attempts} attempts: {e}")

        raise RuntimeError(f"Promotion failed unexpectedly for {pending_path}")

    def promote_folder(self, folder: Path, pattern: str = "*.pending") -> list[Path]:
        """
        Promote all .pending files in a folder.

        Args:
            folder: Folder to scan
            pattern: Glob pattern for files to promote

        Returns:
            List of successfully promoted file paths
        """
        folder = Path(folder)
        promoted = []
        skipped = []

        for pending_file in folder.rglob(pattern):
            try:
                final_path = self.promote_file(pending_file)
                promoted.append(final_path)
            except Exception as e:
                logger.error(f"Failed to promote {pending_file}: {e}")
                skipped.append(pending_file)

        logger.info(f"Promotion summary: {len(promoted)} promoted, {len(skipped)} skipped")
        return promoted

    def cleanup_backups(self, folder: Path) -> int:
        """
        Remove all .bak backup files from a folder.

        Args:
            folder: Folder to clean

        Returns:
            Number of backup files removed
        """
        folder = Path(folder)
        removed = 0

        for bak_file in folder.rglob("*.bak"):
            try:
                bak_file.unlink()
                removed += 1
                logger.debug(f"Removed backup: {bak_file}")
            except Exception as e:
                logger.warning(f"Failed to remove backup {bak_file}: {e}")

        if removed > 0:
            logger.info(f"Cleaned {removed} backup files from {folder}")

        return removed
