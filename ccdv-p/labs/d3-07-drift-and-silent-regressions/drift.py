import hashlib


# Step 1: log what changed with every request: model, effort and a hash of the prompt
def record(model, effort, prompt, stop):
    sha = hashlib.sha256(prompt.encode()).hexdigest()[:8]
    return {"model": model, "effort": effort, "prompt_sha": sha, "stop_reason": stop}


print(record("model-a", "high", "Be helpful.", "end_turn"))


# Step 2: find the day the resolution rate slid, and what shipped that day
DAYS = [(1, 0.82, "v1"), (2, 0.83, "v1"), (3, 0.81, "v1"), (4, 0.76, "v2"), (5, 0.75, "v2")]
baseline = sum(rate for day, rate, version in DAYS[:3]) / 3
bad = [day for day, rate, version in DAYS if rate < baseline - 0.03]
print("baseline:", round(baseline, 2))
print("first bad day:", bad[0], "deploy:", DAYS[bad[0] - 1][2])


# Step 3: a small drop overall can hide a big drop in one slice of traffic
BEFORE = {"billing": (0.8, 0.90), "refunds": (0.2, 0.70)}
AFTER = {"billing": (0.8, 0.90), "refunds": (0.2, 0.50)}


def total(slices):
    return sum(share * rate for share, rate in slices.values())


print("aggregate:", round(total(BEFORE), 2), "to", round(total(AFTER), 2))
print("worst slice:", min(AFTER, key=lambda k: AFTER[k][1] - BEFORE[k][1]))


# Step 4: test each prompt change alone, and blame the one that hurts most
ALONE = {"shorter limits": 0.74, "new tone": 0.82}
print("culprit:", min(ALONE, key=ALONE.get))
