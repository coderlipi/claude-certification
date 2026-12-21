"""Lab 6 - call the orders server like a real MCP client (stdio)."""
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp_types import TextContent

SERVER = str(Path(__file__).parent / "orders_server.py")


def text_of(result):
    return " ".join(b.text for b in result.content if isinstance(b, TextContent))


async def main():
    # Step 1: start the server as a child process and connect
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with Client(stdio_client(params)) as client:
        # Step 2: ask what tools exist
        listing = await client.list_tools()
        print("tools:", [t.name for t in listing.tools])
        print("schema:", listing.tools[0].input_schema)

        # Step 3: call a tool that works
        ok = await client.call_tool("lookup_order", {"order_id": "A-1001"})
        print("lookup A-1001 ->", text_of(ok), "| is_error:", ok.is_error)

        # Step 4: call it with an id that does not exist
        bad = await client.call_tool("lookup_order", {"order_id": "Z-9"})
        print("lookup Z-9    ->", text_of(bad), "| is_error:", bad.is_error)

        # Step 5: the second tool
        many = await client.call_tool("list_orders", {"status": "shipped"})
        print("list shipped  ->", text_of(many))


asyncio.run(main())
