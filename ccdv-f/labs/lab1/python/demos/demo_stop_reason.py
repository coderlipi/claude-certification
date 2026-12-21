# Demo 1.3 - read stop_reason before you trust the reply.
import sys
sys.path.insert(0, ".")
from claude_client import get_client

client = get_client("fixtures/stop_reasons.json")


def handle(reply):
    text = "".join(b.text for b in reply.content if b.type == "text")
    if reply.stop_reason == "end_turn":
        return f"OK: {text}"
    if reply.stop_reason == "max_tokens":
        return f"CUT OFF: raise max_tokens or continue. Got: {text}"
    if reply.stop_reason == "refusal":
        return f"REFUSED: {reply.stop_details.explanation}"
    if reply.stop_reason == "stop_sequence":
        return f"HIT STOP TEXT: {reply.stop_sequence}"
    return f"UNKNOWN: {reply.stop_reason}"


for i in range(4):
    reply = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        messages=[{"role": "user", "content": f"Question {i + 1}"}],
    )
    print(handle(reply))
