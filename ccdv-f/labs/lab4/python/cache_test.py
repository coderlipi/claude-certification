# Lab 4 - cost calculator and cache test.
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "common"))   # shared client helper
from claude_client import get_client
from cost_calc import cost_of, cost_without_cache

MODEL = "claude-opus-5-5"

# Step 1: a client. In fixture mode it replays saved replies, so no key and no cost.
FIXTURE = sys.argv[1] if len(sys.argv) > 1 else "cache_test.json"
client = get_client(str(HERE.parent / "fixtures" / FIXTURE))

# Step 2: a long, steady system prompt (the part we want cached).
# In the real lab, make this at least 512 tokens: shorter prompts are never cached on this model.
SYSTEM = [{
    "type": "text",
    "text": "You are the Support Desk agent for an online shop. " + "Refund policy and tone rules. " * 150,
    "cache_control": {"type": "ephemeral"},      # Step 3: the cache breakpoint
}]

# Step 4: count the tokens BEFORE sending
count = client.messages.count_tokens(
    model=MODEL, system=SYSTEM,
    messages=[{"role": "user", "content": "Where is order 4521?"}])
print("count_tokens says:", count.input_tokens, "input tokens")

# Step 5: send two requests with the same system prompt
questions = ["Where is order 4521?", "Where is order 4522?"]
for i, q in enumerate(questions, 1):
    r = client.messages.create(
        model=MODEL, max_tokens=300, system=SYSTEM,
        messages=[{"role": "user", "content": q}])
    u = r.usage
    print()
    print(f"Request {i}: {q}")
    print(f"  input_tokens                : {u.input_tokens}")
    print(f"  cache_creation_input_tokens : {u.cache_creation_input_tokens}")
    print(f"  cache_read_input_tokens     : {u.cache_read_input_tokens}")
    print(f"  output_tokens               : {u.output_tokens}")
    paid = cost_of(u, MODEL)
    plain = cost_without_cache(u, MODEL)
    print(f"  cost with cache   : ${paid:.6f}")
    print(f"  cost without cache: ${plain:.6f}")
    print(f"  saving            : ${plain - paid:.6f} ({(plain - paid) / plain:.0%})")

# Step 6: the cache test. Request 2 must READ from the cache.
assert r.usage.cache_read_input_tokens > 0, "cache miss: something in the prefix changed"
print()
print("PASS: request 2 read", r.usage.cache_read_input_tokens, "tokens from the cache")
