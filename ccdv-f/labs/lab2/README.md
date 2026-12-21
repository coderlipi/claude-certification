# Lab 2 - Refund agent with a verification hook

Support Desk agent with two tools, `lookup_order` and `process_refund`, and a guard that runs before every tool call.
The guard blocks a refund over 100 dollars and any refund for an unverified customer.

## Run (fixture mode: free, no key; Claude's replies are scripted)
Python (PowerShell):
```powershell
$env:LAB_MODE = "fixture"
cd python
python support_agent.py over_limit
python support_agent.py unverified
python support_agent.py over_limit --no-guard   # break it on purpose
```
TypeScript (Node 22.18 or newer):
```powershell
$env:LAB_MODE = "fixture"
cd typescript
node supportAgent.ts over_limit
node supportAgent.ts unverified
node supportAgent.ts over_limit --no-guard
```
Live mode: remove LAB_MODE, `npm install` in `typescript/`, sign in or set your key, and run again.

## Files
- `tools.py` / `tools.ts` - the two tools and their schemas
- `guard.py` / `guard.ts` - the check that runs before each call
- `support_agent.py` / `supportAgent.ts` - the manual tool-use loop
- `fixtures/` - scripted replies (tool_use, then end_turn)
- `python/sdk_hook_example.py` - the same guard as an Agent SDK PreToolUse hook (reference)
