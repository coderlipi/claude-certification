# Step 1: four shapes, cheapest first; pick the cheapest one that works
SHAPES = ["single call", "workflow", "agent", "multi-agent"]


def pick(task):
    if task["one_step"]:
        return SHAPES[0]
    if task["code_decides_steps"]:
        return SHAPES[1]
    if task["too_big_for_one"]:
        return SHAPES[3]
    return SHAPES[2]


# Step 2: four jobs, four answers
TASKS = {
    "extract invoice fields": dict(one_step=True, code_decides_steps=True, too_big_for_one=False),
    "triage, then template reply": dict(one_step=False, code_decides_steps=True, too_big_for_one=False),
    "fix a failing test": dict(one_step=False, code_decides_steps=False, too_big_for_one=False),
    "research 40 companies": dict(one_step=False, code_decides_steps=False, too_big_for_one=True),
}
for name, task in TASKS.items():
    print(name, "->", pick(task))

# Step 3: what the docs say about tokens, compared with chat
COST = {"chat": 1, "agent": 4, "multi-agent": 15}
for shape in ("agent", "multi-agent"):
    print(shape, "uses about", COST[shape], "x the tokens of chat")

# Step 4: the trap: a swarm for the invoice job
print("invoice swarm vs one call:", COST["multi-agent"] // COST["chat"], "x the tokens")
