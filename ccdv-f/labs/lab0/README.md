# Lab 0 - Your first call to Claude (pilot)

Unofficial exam-prep lab for the free CCDV-F course. Not affiliated with or endorsed by Anthropic.

## What you need
- Python 3.10 or newer, a terminal.
- Optional: Node.js for the TypeScript versions (coming in the full course).

## Set up (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install anthropic
```

## Run in fixture mode (free, no key)
```powershell
$env:LAB_MODE = "fixture"
python hello_claude.py
```
Expected output:
```
Claude says: Welcome, new developer - your first API call just worked!
stop_reason: end_turn
tokens in / out: 18 / 15
```

## Go live (your own key, costs a little)
1. Sign in with `ant auth login` (Claude Console account, separate from the claude.ai chat app) **or** set `ANTHROPIC_API_KEY` yourself.
2. Remove `LAB_MODE` (`Remove-Item Env:LAB_MODE`) and run `python hello_claude.py` again.
3. Your sentence and token counts will differ.

**Never put a key in code, a video, or Git. Add `.env` to `.gitignore`.**

## Exercises
1. Change `max_tokens` to `5` in live mode. What is `stop_reason` now? Why?
2. Print `response.model`. Compare it with the model you asked for.
3. Run `python json_demo.py`. Fix it so a non-JSON reply returns `None` instead of crashing.

## Files
- `claude_client.py` - gives every lab a client (fixture or real)
- `fixtures/hello.json` - a saved reply with the same shape as the real API
- `hello_claude.py` - the lab
- `json_demo.py` - why parsing can fail
