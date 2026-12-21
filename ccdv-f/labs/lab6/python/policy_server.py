"""Lab 6 extra - a resource and a prompt, the other two MCP capabilities."""
from mcp.server import MCPServer

mcp = MCPServer("shop")


# A resource: file-like data a client can read
@mcp.resource("policy://returns")
def returns_policy() -> str:
    """The shop returns policy."""
    return "Returns accepted within 30 days."


# A prompt: a ready-made template for the user
@mcp.prompt()
def refund_reply(customer: str) -> str:
    """A polite refund reply."""
    return f"Write a short, kind refund reply to {customer}."


if __name__ == "__main__":
    mcp.run(transport="stdio")
