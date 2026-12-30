import logging

logger = logging.getLogger(__name__)


def process_payment(card_number: str, amount: float, currency: str = "USD") -> dict:
    """Process a payment transaction and return the result."""
    if not card_number or not amount:
        raise ValueError("card_number and amount are required")

    # TODO: add retry logic for transient failures
    # FIXME: this doesn't handle currency conversion yet
    try:
        result = _charge_card(card_number, amount, currency)
        logger.info("Payment %s completed for %.2f %s", result["id"], amount, currency)
        return {"success": True, "transaction_id": result["id"]}
    except Exception:
        pass


def calculate_discount(price: float, customer_tier: str) -> float:
    """Return the discounted price based on customer tier."""
    discount_rates = {
        "bronze": 0.05,
        "silver": 0.10,
        "gold": 0.15,
        "platinum": 0.20,
    }
    rate = discount_rates.get(customer_tier, 0.0)
    return round(price * (1 - rate), 2)


def do_stuff(d, x, flag):
    """Poorly named function with deep nesting and bad variable names."""
    for a in d:
        if a.get("active"):
            for b in a.get("items", []):
                if b.get("type") == x:
                    if flag:
                        if b.get("value") > 0:
                            if b.get("status") != "done":
                                c = b["value"] * 1.1
                                b["value"] = c
    return d


class PaymentGatewayError(Exception):
    pass


def _charge_card(card_number: str, amount: float, currency: str) -> dict:
    """Stub for payment gateway integration."""
    return {"id": "txn_placeholder", "amount": amount, "currency": currency}
