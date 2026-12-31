# Step 1: a long history; the rule was said in the first message
HISTORY = [
    {"role": "user", "text": "Rule: refunds over 100 need approval", "tokens": 100},
    {"role": "tool", "text": "result A", "tokens": 3000},
    {"role": "tool", "text": "result B", "tokens": 3000},
    {"role": "tool", "text": "result C", "tokens": 2500},
    {"role": "assistant", "text": "checked", "tokens": 200},
    {"role": "user", "text": "refund order 7", "tokens": 300},
]
CLAUDE_MD = "Rule: refunds over 100 need approval"
print("before:", len(HISTORY), "messages", sum(m["tokens"] for m in HISTORY), "tokens")


# Step 2: compaction keeps a summary plus the recent turns
def compact(history, keep=2):
    old, recent = history[:-keep], history[-keep:]
    summary = {"role": "summary", "text": f"summary of {len(old)} turns", "tokens": 300}
    return [summary] + recent


small = compact(HISTORY)
print("after:", len(small), "messages", sum(m["tokens"] for m in small), "tokens")
print("rule in history:", any("Rule" in m["text"] for m in small))
request = [CLAUDE_MD] + [m["text"] for m in small]
print("rule in request:", any("Rule" in t for t in request))


# Step 3: context editing clears old tool results, keeps the newest
def clear_tools(history, keep=1):
    spots = [i for i, m in enumerate(history) if m["role"] == "tool"]
    out = [dict(m) for m in history]
    for i in spots[:-keep]:
        out[i]["text"] = "[cleared]"
    return out


print([m["text"] for m in clear_tools(HISTORY) if m["role"] == "tool"])

# Step 4: a memory file your own code stores and reads
MEMORY = {}
MEMORY["/memories/rules.txt"] = CLAUDE_MD
print("memory:", MEMORY["/memories/rules.txt"])
