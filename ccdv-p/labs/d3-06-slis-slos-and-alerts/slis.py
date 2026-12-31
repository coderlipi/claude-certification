from collections import Counter

# Step 1: record every call as a stop reason, or as an HTTP error
CALLS = [(200, "end_turn")] * 6 + [(200, "max_tokens"), (200, "refusal"), (429, None), (529, None)]
counts = Counter(reason if status == 200 else "http_" + str(status) for status, reason in CALLS)
print(dict(counts))


# Step 2: two indicators: availability, and how many answers finished normally
ok = [c for c in CALLS if c[0] == 200]
availability = len(ok) / len(CALLS)
finished = sum(1 for c in ok if c[1] == "end_turn") / len(ok)
print("availability:", availability)
print("finished share:", finished)


# Step 3: the objective gives an error budget, and the burn rate says how fast it is used
BUDGET = 0.01
burn = (1 - availability) / BUDGET
print("burn rate:", round(burn, 1))


# Step 4: two alert tiers, so toast does not page you at 3 a.m.
def alert(rate):
    return "page" if rate >= 10 else "ticket" if rate >= 2 else "ok"


print([alert(rate) for rate in (20, 3, 0.5)])
