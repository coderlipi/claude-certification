"""Lab 2 - a refund agent with a verification hook (manual tool-use loop)."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "common"))
from claude_client import get_client
from tools import TOOL_FUNCTIONS, TOOL_SCHEMAS
from guard import check_tool_call

SCENARIO = sys.argv[1] if len(sys.argv) > 1 else "over_limit"
USE_GUARD = "--no-guard" not in sys.argv
ASK = {"over_limit": "Hi, I am Mia. Order 4521 arrived broken. Please refund me.",
       "unverified": "Hi, I am Sam. Please refund order 4530."}
FIXTURE = str(Path(__file__).parent.parent / "fixtures" / f"{SCENARIO}.json")


def guard(name, tool_input):
    if not USE_GUARD:
        return True, ""
    return check_tool_call(name, tool_input)


def result(block, content, is_error=False):
    return {"type": "tool_result", "tool_use_id": block.id,
            "content": content, "is_error": is_error}


# Step 1: a client (fixture mode replays scripted replies)
client = get_client(FIXTURE)

# Step 2: the conversation is a list we keep and resend
messages = [{"role": "user", "content": ASK[SCENARIO]}]
print("USER:", ASK[SCENARIO])

# Step 3: the loop - ask Claude, run tools, repeat. MAX_TURNS is the safety stop.
MAX_TURNS = 8
for turn in range(1, MAX_TURNS + 1):
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=16000,
        tools=TOOL_SCHEMAS,
        messages=messages,
    )
    messages.append({"role": "assistant", "content": response.content})
    print(f"--- turn {turn}: stop_reason = {response.stop_reason}")

    # Step 4: stop condition one - Claude says it is finished
    if response.stop_reason != "tool_use":
        for block in response.content:
            if block.type == "text":
                print("CLAUDE:", block.text)
        break

    # Step 5: run every tool Claude asked for, but check each call first
    results = []
    for block in response.content:
        if block.type != "tool_use":
            continue
        print(f"CALL: {block.name}({json.dumps(block.input)})")
        allowed, reason = guard(block.name, block.input)
        if allowed:
            output = TOOL_FUNCTIONS[block.name](**block.input)
            results.append(result(block, json.dumps(output)))
            print("  RESULT:", json.dumps(output))
        else:
            results.append(result(block, reason, is_error=True))
            print("  HOOK:", reason)

    # Step 6: send the results back as the next user message
    messages.append({"role": "user", "content": results})
else:
    print("Stopped: reached MAX_TURNS")
