"""Feed fake tool calls to the hook and print what it does. No API key needed."""
import json, subprocess, sys

CASES = [
    ("Read src/refunds.py", {"tool_name": "Read", "tool_input": {"file_path": "src/refunds.py"}}),
    ("Read .env", {"tool_name": "Read", "tool_input": {"file_path": ".env"}}),
    ("Read .env.example", {"tool_name": "Read", "tool_input": {"file_path": ".env.example"}}),
    ("Bash: cat .env", {"tool_name": "Bash", "tool_input": {"command": "cat .env"}}),
    ("Bash: git status", {"tool_name": "Bash", "tool_input": {"command": "git status"}}),
]
for label, event in CASES:
    r = subprocess.run([sys.executable, ".claude/hooks/block_env.py"], input=json.dumps(event),
                       capture_output=True, text=True)
    print(f"{label:22} exit={r.returncode} {r.stderr.strip()}")
r = subprocess.run([sys.executable, ".claude/hooks/block_env.py"], input="not json", capture_output=True, text=True)
print(f"{'Bad input':22} exit={r.returncode} {r.stderr.strip()}")
