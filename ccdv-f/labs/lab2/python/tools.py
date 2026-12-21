"""The two tools of the Support Desk agent, plus the schemas Claude sees."""

# Step 1: a tiny pretend shop database
ORDERS = {
    "4521": {"customer": "Mia", "total": 250.00, "status": "delivered", "verified": True},
    "4530": {"customer": "Sam", "total": 60.00, "status": "delivered", "verified": False},
}

# Step 2: tool one reads data, tool two changes money
def lookup_order(order_id):
    order = ORDERS.get(order_id)
    return order if order else {"error": "order not found"}


def process_refund(order_id, amount):
    return {"refunded": True, "order_id": order_id, "amount": amount}


TOOL_FUNCTIONS = {"lookup_order": lookup_order, "process_refund": process_refund}

# Step 3: the descriptions Claude reads to decide when to call each tool
TOOL_SCHEMAS = [
    {"name": "lookup_order", "description": "Find an order by its id. Returns customer, total, status, verified.",
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}},
    {"name": "process_refund", "description": "Refund money to the customer of an order.",
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}, "amount": {"type": "number"}},
                      "required": ["order_id", "amount"]}},
]
