"""PreToolUse hook: block any tool call that would read a .env file.

Claude Code sends one JSON object on stdin. We answer with an exit code:
  exit 0 = no objection, the call goes on
  exit 2 = block the call; whatever we print to stderr is shown to Claude
"""
import json
import re
import sys
from pathlib import PurePath

# Step 1: read the JSON that Claude Code sends us. If we cannot, block (fail closed).
try:
    event = json.load(sys.stdin)
except Exception:
    print("block_env: could not read hook input", file=sys.stderr)
    sys.exit(2)

tool = event.get("tool_name", "")
args = event.get("tool_input", {}) or {}


# Step 2: is this file name a secret .env file? (.env.example is fine)
def is_secret_env(name):
    base = PurePath(name.replace("\\", "/")).name
    return base.startswith(".env") and base != ".env.example"


# Step 3: look at the tools that can reach a file
blocked = False
if tool in ("Read", "Edit", "Write"):
    blocked = is_secret_env(args.get("file_path", ""))
elif tool == "Bash":
    for word in re.split(r"\s+", args.get("command", "")):
        if is_secret_env(word.strip("\"'")):
            blocked = True

# Step 4: block with exit code 2 and a reason Claude can read
if blocked:
    print("Blocked: .env files hold secrets. Read .env.example instead.", file=sys.stderr)
    sys.exit(2)

sys.exit(0)
