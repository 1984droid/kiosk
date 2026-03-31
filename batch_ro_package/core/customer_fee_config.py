"""
Customer Fee Configuration

Loads customer-specific payment fee rates from customer_fee_config.json
"""
import json
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class CustomerFeeConfig:
    """Manages customer-specific payment fee rates."""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize config loader.

        Args:
            config_path: Path to config file (default: customer_fee_config.json in project root)
        """
        if config_path:
            self.config_path = Path(config_path)
        else:
            # Default to customer_fee_config.json in project root
            self.config_path = Path(__file__).parent.parent.parent / "customer_fee_config.json"

        self._customer_fees: dict[str, dict] = {}
        self._default_fees: dict = {}
        self.load()

    def load(self) -> None:
        """Load configuration from file."""
        try:
            logger.info(f"Loading customer fee config from: {self.config_path}")

            if not self.config_path.exists():
                logger.warning(f"Config file not found: {self.config_path}, using defaults")
                self._default_fees = {"payment_fee_rate": 0.0435, "ai_transaction_fee": 0.95}
                return

            with open(self.config_path, "r") as f:
                data = json.load(f)

            self._customer_fees = data.get("customer_fees", {})
            self._default_fees = data.get("default", {"payment_fee_rate": 0.0435, "ai_transaction_fee": 0.95})

            logger.info(f"Loaded fee config for {len(self._customer_fees)} customer(s): {list(self._customer_fees.keys())}")

        except Exception as e:
            logger.error(f"Failed to load customer fee config: {e}", exc_info=True)
            self._customer_fees = {}
            self._default_fees = {"payment_fee_rate": 0.0435, "ai_transaction_fee": 0.95}

    def reload(self) -> None:
        """Reload configuration from file."""
        logger.info("Reloading customer fee configuration...")
        self.load()

    def get_payment_fee_rate(self, customer_id: str) -> float:
        """Get payment fee rate for a customer."""
        if customer_id in self._customer_fees:
            rate = float(self._customer_fees[customer_id].get("payment_fee_rate", self._default_fees["payment_fee_rate"]))
            logger.info(f"Found custom payment fee rate for customer {customer_id}: {rate}")
            return rate
        logger.info(f"Using default payment fee rate for customer {customer_id}: {self._default_fees['payment_fee_rate']}")
        return float(self._default_fees["payment_fee_rate"])

    def get_ai_transaction_fee(self, customer_id: str) -> float:
        """Get AI transaction fee for a customer."""
        if customer_id in self._customer_fees:
            fee = float(self._customer_fees[customer_id].get("ai_transaction_fee", self._default_fees["ai_transaction_fee"]))
            logger.info(f"Found custom AI transaction fee for customer {customer_id}: {fee}")
            return fee
        logger.info(f"Using default AI transaction fee for customer {customer_id}: {self._default_fees['ai_transaction_fee']}")
        return float(self._default_fees["ai_transaction_fee"])

    def get_customer_fees(self, customer_id: str) -> dict:
        """Get all fee settings for a customer."""
        if customer_id in self._customer_fees:
            return self._customer_fees[customer_id]
        return self._default_fees


# Global instance
_fee_config: Optional[CustomerFeeConfig] = None


def get_customer_fee_config() -> CustomerFeeConfig:
    """Get the global customer fee config instance."""
    global _fee_config
    if _fee_config is None:
        _fee_config = CustomerFeeConfig()
    return _fee_config
