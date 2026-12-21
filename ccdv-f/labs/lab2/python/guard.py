"""The safety check that runs BEFORE every tool call."""
from tools import ORDERS

REFUND_LIMIT = 100.00


def check_tool_call(name, tool_input):
    """Return (allowed, reason). Plain code, no model, cannot be talked out of it."""
    if name != "process_refund":
        return True, ""
    order = ORDERS.get(tool_input["order_id"])
    if order is None:
        return False, "Blocked: that order does not exist."
    if not order["verified"]:
        return False, "Blocked: the customer is not verified. Hand this to a human."
    if tool_input["amount"] > REFUND_LIMIT:
        return False, f"Blocked: refunds over {REFUND_LIMIT:.0f} dollars need a manager."
    return True, ""
