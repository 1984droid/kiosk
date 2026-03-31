"""
Batch RO Configuration Loader

Loads default configuration for batch RO processing from batch_ro_config.json
"""
import json
import logging
from pathlib import Path
from typing import Optional

from app.schemas.batch_ro import BatchROConfig

logger = logging.getLogger(__name__)


class BatchROConfigLoader:
    """Loads default batch RO configuration from file."""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize config loader.

        Args:
            config_path: Path to config file (default: batch_ro_config.json in project root)
        """
        if config_path:
            self.config_path = Path(config_path)
        else:
            # Default to batch_ro_config.json in project root
            self.config_path = Path(__file__).parent.parent.parent / "batch_ro_config.json"

        self._config: Optional[BatchROConfig] = None
        self.load()

    def load(self) -> None:
        """Load configuration from file."""
        try:
            logger.info(f"Loading batch RO config from: {self.config_path}")

            if not self.config_path.exists():
                logger.warning(f"Config file not found: {self.config_path}, using defaults")
                self._config = BatchROConfig()
                return

            with open(self.config_path, "r") as f:
                data = json.load(f)

            # Remove description field if present
            data.pop("description", None)

            # Create config from JSON data
            self._config = BatchROConfig(**data)
            logger.info(f"Loaded batch RO config: fleet_id={self._config.fleet_id}, contact={self._config.contact_name}")

        except Exception as e:
            logger.error(f"Failed to load batch RO config: {e}", exc_info=True)
            logger.warning("Using default configuration")
            self._config = BatchROConfig()

    def reload(self) -> None:
        """Reload configuration from file."""
        logger.info("Reloading batch RO configuration...")
        self.load()

    def get_config(self) -> BatchROConfig:
        """Get the loaded configuration."""
        if self._config is None:
            self.load()
        return self._config

    def merge_with_request(self, request_config: BatchROConfig) -> BatchROConfig:
        """
        Merge request config with defaults.
        Request config values override defaults.

        Args:
            request_config: Config from API request

        Returns:
            Merged configuration
        """
        # Get default config
        defaults = self.get_config()

        # Get dict of request config, excluding unset values
        request_dict = request_config.dict(exclude_unset=True)

        # Get dict of defaults
        defaults_dict = defaults.dict()

        # Merge: request values override defaults
        merged_dict = {**defaults_dict, **request_dict}

        return BatchROConfig(**merged_dict)


# Global instance
_config_loader: Optional[BatchROConfigLoader] = None


def get_config_loader() -> BatchROConfigLoader:
    """Get the global config loader instance."""
    global _config_loader
    if _config_loader is None:
        _config_loader = BatchROConfigLoader()
    return _config_loader


def get_default_config() -> BatchROConfig:
    """Get the default configuration."""
    return get_config_loader().get_config()
