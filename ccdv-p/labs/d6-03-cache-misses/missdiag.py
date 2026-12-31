# Step 1: compare two requests and report the first part that changed
def diagnose(prev, now):
    if prev["model"] != now["model"]:
        return "model_changed"
    if prev["tools"] != now["tools"]:
        return "tools_changed"
    if prev["system"] != now["system"]:
        return "system_changed"
    old = prev["messages"]
    if now["messages"][:len(old)] != old:
        return "messages_changed"
    return None


# Step 2: three common causes of a miss, and one harmless change
base = {"model": "sonnet", "tools": ["search", "refund"],
        "system": "You are support.", "messages": ["hi"]}
timestamp = dict(base, system="You are support. Now: 10:01")
reordered = dict(base, tools=["refund", "search"])
edited = dict(base, messages=["hello"])
grown = dict(base, messages=["hi", "reply", "thanks"])
print("timestamp:", diagnose(base, timestamp))
print("reordered:", diagnose(base, reordered))
print("edited history:", diagnose(base, edited))
print("grown history:", diagnose(base, grown))


# Step 3: freeze the tool order
base["tools"] = sorted(base["tools"])
reordered["tools"] = sorted(reordered["tools"])
print("sorted tools:", diagnose(base, reordered))


# Step 4: pick a lifetime from the gaps between calls (minutes)
gaps = [1, 2, 1, 8, 1, 3, 25, 2, 1, 4, 1, 2, 12, 1, 2, 1, 3, 1, 2, 1]
middle = [g for g in gaps if 5 < g <= 60]
share = len(middle) / len(gaps)
print("gaps in 5-60 min:", share, "->", "1h" if share >= 1 / 20 else "5m")
