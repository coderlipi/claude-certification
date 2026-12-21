# Lab 0 - your first call to Claude.

# Step 1: get a ready-made client (fixture mode needs no key)
from claude_client import get_client

client = get_client()

# Step 2: send one message and wait for the answer
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=[{"role": "user", "content": "Say hello to a new developer in one sentence."}],
)

# Step 3: the answer is a list of blocks - find the text block
for block in response.content:
    if block.type == "text":
        print("Claude says:", block.text)

# Step 4: look at the bookkeeping
print("stop_reason:", response.stop_reason)
print("tokens in / out:", response.usage.input_tokens, "/", response.usage.output_tokens)
