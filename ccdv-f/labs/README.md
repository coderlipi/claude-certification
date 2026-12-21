# CCDV-F course labs

Hands-on labs for the "Claude Certified Developer: Foundations (CCDV-F)" course. Each lab has a Python and a TypeScript version where noted.

## Setup
1. Python 3.11+ and `pip install anthropic` (Lab 6 also needs `pip install "mcp>=2"`).
2. Sign in with `ant auth login`, or set `ANTHROPIC_API_KEY` yourself in your own terminal. Never paste a key into a file or chat.
3. Labs run in two modes: `LAB_MODE=fixture` replays saved responses (no key, no cost); leave it unset to call the live API.

Labs: lab0 first call, lab1 messages/streaming/retries, lab2 agent with a verification hook, lab3 prompts, lab4 cost and caching, lab5 evals, lab6 MCP server, lab7 security, lab8 Claude Code (CLAUDE.md, subagent, hook, headless).

Note: Lab 8's hook example uses `python3`; on Windows change it to `python`.

Independent project, not affiliated with or endorsed by Anthropic.
