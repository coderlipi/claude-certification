# Step 1: measured results for one model at four effort levels (solved %, dollars per task)
sweep = {"low": (87.4, 0.11), "medium": (92.8, 0.21), "high": (95.3, 0.29), "xhigh": (96.7, 0.74)}
names = list(sweep)

# Step 2: what each step up adds, in points and in dollars
for i in range(1, len(names)):
    lo = sweep[names[i - 1]]
    hi = sweep[names[i]]
    gain = round(hi[0] - lo[0], 1)
    extra = round(hi[1] - lo[1], 2)
    print(names[i], "adds", gain, "points for", extra, "dollars")

# Step 3: pick the cheapest level that reaches a target score
def pick(target):
    for name in names:
        if sweep[name][0] >= target:
            return name
    return "none"
print("target 90:", pick(90))
print("target 95:", pick(95))

# Step 4: one route table, and a re-run of failures at a higher level
ROUTES = {"classify": ("haiku", "low"), "answer": ("sonnet", "medium"), "escalate": ("opus", "high")}
model, effort = ROUTES["classify"]
print(model, "at", effort)
failed = (100 - sweep["low"][0]) / 100
cost = sweep["low"][1] + failed * sweep["high"][1]
print("low, then high on failures:", round(cost, 2), "dollars")
