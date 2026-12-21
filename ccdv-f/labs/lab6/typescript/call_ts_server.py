import asyncio
from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client
async def main():
    async with Client(stdio_client(StdioServerParameters(command="node", args=["build/index.js"]))) as c:
        print([t.name for t in (await c.list_tools()).tools])
        r = await c.call_tool("lookup_order", {"order_id": "A-1002"}); print(r.content[0].text, r.is_error)
        r = await c.call_tool("lookup_order", {"order_id": "Z-9"}); print(r.content[0].text, r.is_error)
asyncio.run(main())
