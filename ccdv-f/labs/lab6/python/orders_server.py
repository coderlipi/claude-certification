"""Lab 6 - a tiny MCP server for the Support Desk. Two tools over fake order data."""
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

# Step 1: some fake orders (a real server would call your shop database)
ORDERS = {
    "A-1001": {"customer": "Alex", "item": "Blue kettle", "status": "shipped"},
    "A-1002": {"customer": "Mia", "item": "Desk lamp", "status": "packing"},
    "A-1003": {"customer": "Sam", "item": "Backpack", "status": "delivered"},
}

# Step 2: make the server and give it a name
mcp = MCPServer("orders")


# Step 3: a tool. The docstring becomes the description Claude reads.
@mcp.tool()
def lookup_order(order_id: str) -> str:
    """Look up ONE order by its id, for example A-1001.

    Use this when the customer gives an order id. Returns the customer,
    the item and the status. Does not change anything.

    Args:
        order_id: The order id, like A-1001. Use list_orders if you do not know it.
    """
    order = ORDERS.get(order_id.upper())
    if order is None:
        raise ToolError(f"No order {order_id}. Call list_orders to see valid ids.")
    return f"{order_id.upper()}: {order['customer']} ordered {order['item']} - {order['status']}"


# Step 4: a second tool, with an optional input
@mcp.tool()
def list_orders(status: str = "") -> str:
    """List order ids. Pass a status (shipped, packing, delivered) to filter.

    Args:
        status: Optional. Only orders with this status. Empty means all.
    """
    ids = [i for i, o in ORDERS.items() if not status or o["status"] == status]
    return ", ".join(ids) if ids else f"No orders with status {status}."


# Step 5: run it over stdio. Never print() here: stdout belongs to MCP.
if __name__ == "__main__":
    mcp.run(transport="stdio")
