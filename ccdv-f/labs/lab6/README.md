# Lab 6 - A tiny MCP server (orders)

Python (MCP Python SDK 2.x, `MCPServer`) in `python/`, TypeScript (`@modelcontextprotocol/server`) in `typescript/`.

## Python
    pip install "mcp>=2"
    python python/client_check.py        # starts orders_server.py over stdio and calls it
    python python/orders_server.py       # (normally started by a client, it waits on stdin)
    LAB_MODE=fixture python python/agent_parallel.py   # two tool calls in one turn, no key needed

## TypeScript
    cd typescript && npm install && npm run build
    node build/index.js                  # stdio server

## Claude Code
`.mcp.json` in the project root registers the server (Claude Code asks you to approve it the first time).
Or: `claude mcp add --transport stdio orders -- python labs/lab6/python/orders_server.py`
