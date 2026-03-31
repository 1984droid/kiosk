# app/core/customer_whitelist.py
"""
Customer whitelist configuration for AutoIntegrate sync.

Only customers in the whitelist will be synced with AutoIntegrate.
This prevents reconciling one-off customers that don't need AI integration.
"""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Set, Optional

logger = logging.getLogger(__name__)


class CustomerWhitelist:
    """
    Manages the list of customer IDs that should be synced with AutoIntegrate.

    Customers not in the whitelist are completely ignored during reconciliation.
    This ensures we only process customers that actually use AI for invoicing.

    Also manages the mapping between Excede customer IDs and AutoIntegrate client IDs.
    """

    _instance: Optional[CustomerWhitelist] = None

    def __init__(self, config_file: Optional[Path] = None):
        """
        Initialize the whitelist.

        Args:
            config_file: Path to JSON config file. Defaults to ./customer_whitelist.json
        """
        if config_file is None:
            config_file = Path("customer_whitelist.json")

        self.config_file = config_file
        self._customer_ids: Set[str] = set()
        self._customer_client_map: dict[str, int] = {}  # Excede customer ID -> AI client ID
        self._customer_client_name_map: dict[str, str] = {}  # Excede customer ID -> AI client name
        self.load()

    @classmethod
    def instance(cls, config_file: Optional[Path] = None) -> CustomerWhitelist:
        """Get singleton instance."""
        if cls._instance is None:
            cls._instance = cls(config_file)
        return cls._instance

    def load(self) -> None:
        """Load customer IDs and client mapping from config file."""
        logger.info(f"Attempting to load whitelist from: {self.config_file.absolute()}")

        if not self.config_file.exists():
            logger.warning(f"Customer whitelist file not found: {self.config_file.absolute()}")
            logger.info("Creating empty whitelist. Add customer IDs to enable sync.")
            self.save()  # Create empty file
            return

        try:
            logger.info(f"Reading file: {self.config_file}")
            with open(self.config_file, "r") as f:
                data = json.load(f)
                logger.info(f"Raw data from file: {data}")

                self._customer_ids = set(data.get("customer_ids", []))

                # Load customer -> client ID mapping
                client_map_data = data.get("customer_client_map", {})
                logger.info(f"client_map_data from file: {client_map_data}")

                # Ensure keys are strings and values are ints
                self._customer_client_map = {
                    str(k): int(v) for k, v in client_map_data.items()
                }

                # Load customer -> client NAME mapping
                client_name_map_data = data.get("customer_client_name_map", {})
                logger.info(f"client_name_map_data from file: {client_name_map_data}")

                # Ensure keys and values are strings
                self._customer_client_name_map = {
                    str(k): str(v) for k, v in client_name_map_data.items()
                }

                logger.info(f"Loaded {len(self._customer_ids)} customer(s) from whitelist")
                logger.info(f"Loaded {len(self._customer_client_map)} customer->client ID mappings")
                logger.info(f"Loaded {len(self._customer_client_name_map)} customer->client name mappings")
                logger.info(f"Final _customer_client_map: {self._customer_client_map}")
        except Exception as e:
            logger.error(f"Failed to load whitelist: {e}", exc_info=True)
            self._customer_ids = set()
            self._customer_client_map = {}

    def save(self) -> None:
        """Save customer IDs and client mapping to config file."""
        try:
            data = {
                "customer_ids": sorted(list(self._customer_ids)),
                "customer_client_map": self._customer_client_map,
                "description": "List of Excede customer IDs that should be synced with AutoIntegrate",
                "mapping_description": "Map of Excede customer ID -> AutoIntegrate client ID"
            }
            with open(self.config_file, "w") as f:
                json.dump(data, f, indent=2)
            logger.info(f"Saved {len(self._customer_ids)} customer(s) and {len(self._customer_client_map)} mappings to whitelist")
        except Exception as e:
            logger.error(f"Failed to save whitelist: {e}")

    def is_enabled(self, customer_id: str) -> bool:
        """
        Check if a customer should be synced with AutoIntegrate.

        Args:
            customer_id: Excede customer ID to check

        Returns:
            True if customer is in whitelist, False otherwise
        """
        return customer_id in self._customer_ids

    def add(self, customer_id: str) -> None:
        """
        Add a customer to the whitelist.

        Args:
            customer_id: Excede customer ID to add
        """
        if customer_id not in self._customer_ids:
            self._customer_ids.add(customer_id)
            self.save()
            logger.info(f"Added customer {customer_id} to whitelist")

    def remove(self, customer_id: str) -> None:
        """
        Remove a customer from the whitelist.

        Args:
            customer_id: Excede customer ID to remove
        """
        if customer_id in self._customer_ids:
            self._customer_ids.remove(customer_id)
            self.save()
            logger.info(f"Removed customer {customer_id} from whitelist")

    def get_all(self) -> list[str]:
        """Get all customer IDs in the whitelist."""
        return sorted(list(self._customer_ids))

    def clear(self) -> None:
        """Remove all customers from the whitelist."""
        self._customer_ids.clear()
        self.save()
        logger.info("Cleared customer whitelist")

    def set_all(self, customer_ids: list[str]) -> None:
        """
        Replace the entire whitelist with a new list.

        Args:
            customer_ids: List of customer IDs to set
        """
        self._customer_ids = set(customer_ids)
        self.save()
        logger.info(f"Set whitelist to {len(self._customer_ids)} customer(s)")

    def get_client_id(self, customer_id: str) -> Optional[int]:
        """
        Get the AutoIntegrate client ID for an Excede customer.

        Args:
            customer_id: Excede customer ID

        Returns:
            AutoIntegrate client ID, or None if not mapped
        """
        return self._customer_client_map.get(customer_id)

    def get_client_name(self, customer_id: str) -> Optional[str]:
        """
        Get the AutoIntegrate client NAME for an Excede customer.

        Args:
            customer_id: Excede customer ID

        Returns:
            AutoIntegrate client name, or None if not mapped
        """
        return self._customer_client_name_map.get(customer_id)

    def get_all_mappings(self) -> dict[str, int]:
        """Get all customer->client ID mappings."""
        return dict(self._customer_client_map)

    def set_mapping(self, customer_id: str, client_id: int) -> None:
        """
        Set the AutoIntegrate client ID for an Excede customer.

        Args:
            customer_id: Excede customer ID
            client_id: AutoIntegrate client ID
        """
        self._customer_client_map[customer_id] = client_id
        self.save()
        logger.info(f"Mapped customer {customer_id} to AI client {client_id}")

    def remove_mapping(self, customer_id: str) -> None:
        """
        Remove the mapping for a customer.

        Args:
            customer_id: Excede customer ID
        """
        if customer_id in self._customer_client_map:
            del self._customer_client_map[customer_id]
            self.save()
            logger.info(f"Removed mapping for customer {customer_id}")
