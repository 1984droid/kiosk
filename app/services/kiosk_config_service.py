# app/services/kiosk_config_service.py
"""
Service for managing kiosk dashboard configuration (targets, streaks, safety metrics)

Stores configuration in JSON files for simplicity.
Could be migrated to database later if needed.
"""
from __future__ import annotations

import json
import logging
from pathlib import Path
from datetime import date, datetime
from typing import Optional

from app.schemas.kiosk import (
    BranchTargets,
    ShopTargets,
    SafetyMetrics,
)

logger = logging.getLogger(__name__)


class KioskConfigService:
    """Manages kiosk configuration and persistent metrics"""

    def __init__(self, config_dir: str | Path = "data/kiosk_config"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(parents=True, exist_ok=True)

        self.targets_file = self.config_dir / "targets.json"
        self.safety_file = self.config_dir / "safety_metrics.json"
        self.streaks_file = self.config_dir / "tech_streaks.json"

    # ================================================================
    # TARGETS
    # ================================================================

    def get_shop_targets(self) -> ShopTargets:
        """Get shop-wide targets configuration"""
        if not self.targets_file.exists():
            # Return defaults
            return ShopTargets(
                default_targets=BranchTargets(branch_id="DEFAULT")
            )

        try:
            with open(self.targets_file, 'r') as f:
                data = json.load(f)
                return ShopTargets(**data)
        except Exception as e:
            logger.error(f"Error loading targets: {e}")
            return ShopTargets(
                default_targets=BranchTargets(branch_id="DEFAULT")
            )

    def save_shop_targets(self, targets: ShopTargets) -> None:
        """Save shop-wide targets configuration"""
        try:
            with open(self.targets_file, 'w') as f:
                json.dump(targets.model_dump(mode='json'), f, indent=2)
            logger.info("Saved shop targets configuration")
        except Exception as e:
            logger.error(f"Error saving targets: {e}")
            raise

    def get_branch_targets(self, branch_id: str) -> BranchTargets:
        """Get targets for a specific branch (or default)"""
        shop_targets = self.get_shop_targets()

        # Check for branch-specific override
        if branch_id in shop_targets.branch_overrides:
            return shop_targets.branch_overrides[branch_id]

        # Return defaults
        return shop_targets.default_targets

    def update_branch_targets(self, branch_id: str, targets: BranchTargets) -> None:
        """Update targets for a specific branch"""
        shop_targets = self.get_shop_targets()

        if branch_id == "DEFAULT":
            shop_targets.default_targets = targets
        else:
            shop_targets.branch_overrides[branch_id] = targets

        self.save_shop_targets(shop_targets)

    # ================================================================
    # SAFETY METRICS
    # ================================================================

    def get_safety_metrics(self, branch_id: Optional[str] = None) -> SafetyMetrics:
        """Get safety metrics (streaks, incidents)"""
        if not self.safety_file.exists():
            return SafetyMetrics()

        try:
            with open(self.safety_file, 'r') as f:
                data = json.load(f)

                # Branch-specific or default
                key = branch_id or "DEFAULT"
                branch_data = data.get(key, {})

                return SafetyMetrics(**branch_data)
        except Exception as e:
            logger.error(f"Error loading safety metrics: {e}")
            return SafetyMetrics()

    def save_safety_metrics(self, metrics: SafetyMetrics, branch_id: Optional[str] = None) -> None:
        """Save safety metrics"""
        # Load existing data
        all_data = {}
        if self.safety_file.exists():
            try:
                with open(self.safety_file, 'r') as f:
                    all_data = json.load(f)
            except Exception as e:
                logger.error(f"Error loading existing safety metrics: {e}")

        # Update specific branch
        key = branch_id or "DEFAULT"
        all_data[key] = metrics.model_dump(mode='json')

        # Save
        try:
            with open(self.safety_file, 'w') as f:
                json.dump(all_data, f, indent=2)
            logger.info(f"Saved safety metrics for {key}")
        except Exception as e:
            logger.error(f"Error saving safety metrics: {e}")
            raise

    def record_safety_incident(self, branch_id: Optional[str] = None, incident_date: Optional[date] = None) -> SafetyMetrics:
        """Record a safety incident and reset streak"""
        metrics = self.get_safety_metrics(branch_id)

        metrics.last_incident_date = incident_date or date.today()
        metrics.days_since_last_incident = 0
        metrics.safety_milestone_30 = False
        metrics.safety_milestone_60 = False
        metrics.safety_milestone_90 = False

        self.save_safety_metrics(metrics, branch_id)
        return metrics

    def record_comeback(self, branch_id: Optional[str] = None, comeback_date: Optional[date] = None) -> SafetyMetrics:
        """Record a comeback and reset streak"""
        metrics = self.get_safety_metrics(branch_id)

        metrics.last_comeback_date = comeback_date or date.today()
        metrics.comeback_free_days = 0

        self.save_safety_metrics(metrics, branch_id)
        return metrics

    def update_safety_streaks(self, branch_id: Optional[str] = None) -> SafetyMetrics:
        """Update safety streaks based on current date"""
        metrics = self.get_safety_metrics(branch_id)
        today = date.today()

        # Update days since last incident
        if metrics.last_incident_date:
            metrics.days_since_last_incident = (today - metrics.last_incident_date).days
        else:
            # No incidents recorded, default to a high number
            metrics.days_since_last_incident = 365

        # Update milestones
        metrics.safety_milestone_30 = metrics.days_since_last_incident >= 30
        metrics.safety_milestone_60 = metrics.days_since_last_incident >= 60
        metrics.safety_milestone_90 = metrics.days_since_last_incident >= 90

        # Update comeback-free days
        if metrics.last_comeback_date:
            metrics.comeback_free_days = (today - metrics.last_comeback_date).days
        else:
            metrics.comeback_free_days = 365

        self.save_safety_metrics(metrics, branch_id)
        return metrics

    # ================================================================
    # TECH EFFICIENCY STREAKS
    # ================================================================

    def get_tech_streak(self, emp_id: str) -> int:
        """Get efficiency streak for a tech (days in a row at/above 100%)"""
        if not self.streaks_file.exists():
            return 0

        try:
            with open(self.streaks_file, 'r') as f:
                data = json.load(f)
                return data.get(emp_id, {}).get("efficiency_streak_days", 0)
        except Exception as e:
            logger.error(f"Error loading tech streaks: {e}")
            return 0

    def update_tech_streak(self, emp_id: str, met_target: bool, check_date: Optional[date] = None) -> int:
        """
        Update tech efficiency streak.

        Args:
            emp_id: Employee ID
            met_target: Did they meet 100% efficiency today?
            check_date: Date to update (default: today)

        Returns:
            Updated streak count
        """
        check_date = check_date or date.today()

        # Load existing streaks
        all_streaks = {}
        if self.streaks_file.exists():
            try:
                with open(self.streaks_file, 'r') as f:
                    all_streaks = json.load(f)
            except Exception as e:
                logger.error(f"Error loading tech streaks: {e}")

        # Get current streak info
        tech_data = all_streaks.get(emp_id, {
            "efficiency_streak_days": 0,
            "last_check_date": None
        })

        last_check = None
        if tech_data.get("last_check_date"):
            last_check = datetime.fromisoformat(tech_data["last_check_date"]).date()

        current_streak = tech_data.get("efficiency_streak_days", 0)

        # Update streak
        if met_target:
            # Check if this is consecutive
            if last_check and (check_date - last_check).days == 1:
                # Consecutive day
                current_streak += 1
            elif last_check is None or (check_date - last_check).days > 1:
                # First day or gap - start new streak
                current_streak = 1
            # else: same day, no change
        else:
            # Failed to meet target - reset streak
            current_streak = 0

        # Save updated streak
        all_streaks[emp_id] = {
            "efficiency_streak_days": current_streak,
            "last_check_date": check_date.isoformat()
        }

        try:
            with open(self.streaks_file, 'w') as f:
                json.dump(all_streaks, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving tech streaks: {e}")

        return current_streak
