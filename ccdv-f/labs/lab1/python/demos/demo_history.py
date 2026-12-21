# Demo 1.4 - the API forgets. We send the history again.
import sys
sys.path.insert(0, ".")
from claude_client import get_client

client = get_client("fixtures/history.json")
history = []


def say(text):
    history.append({"role": "user", "content": text})
    reply = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024, messages=history
    )
    answer = reply.content[0].text
    history.append({"role": "assistant", "content": answer})
    sent = len(client.sent[-1]["messages"])
    print(f"sent {sent} message(s) ->", answer)


say("My name is Mia.")
say("What is my name?")
print("History we keep:", [m["role"] for m in history])
