import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = str(Path(__file__).with_name("policy_server.py"))


async def main():
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with Client(stdio_client(params)) as c:
        print("resource:", (await c.list_resources()).resources[0].uri)
        print("read    :", (await c.read_resource("policy://returns")).contents[0].text)
        print("prompts :", [p.name for p in (await c.list_prompts()).prompts])
        got = await c.get_prompt("refund_reply", {"customer": "Alex"})
        print("prompt  :", got.messages[0].content.text)


asyncio.run(main())
