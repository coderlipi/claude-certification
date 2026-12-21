# Lab 8: a code review bot in headless mode

Files (build them in this order):
1. `CLAUDE.md` - project memory: commands and review rules
2. `.claude/agents/code-reviewer.md` - a read-only review subagent
3. `.claude/hooks/block_env.py` - PreToolUse hook: blocks reading `.env` files (exit code 2)
4. `.claude/settings.json` - permissions (allow/deny) and the hook registration
5. `review.sh` / `review.ps1` - runs `claude -p` on a diff, CI style

Run the parts that need no API key:
    python test_hook.py          (feeds fake tool calls to the hook)

Run the review (needs Claude Code installed and signed in, or ANTHROPIC_API_KEY set):
    USE_SAMPLE=1 ./review.sh     (bash)   or   .\review.ps1   (PowerShell)

Notes
- `python3` in settings.json: on Windows without python3, change it to `python`.
- Do not add `--bare`: bare mode skips CLAUDE.md, subagents and hooks.
- In GitHub Actions, put the key in a repository secret, never in the file.
- The `.env` file here holds a fake demo value only.
