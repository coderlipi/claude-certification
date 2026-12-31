# Step 1: one row per finished run: pattern, solved, cost, hit limit
runs = [
    ("workflow", True, 0.004, False),
    ("workflow", True, 0.004, False),
    ("workflow", False, 0.004, False),
    ("agent", True, 0.19, False),
    ("agent", True, 0.21, False),
    ("agent", False, 0.35, True),
]


# Step 2: numbers for one pattern; failed runs still cost money
def stats(pattern):
    rows = [r for r in runs if r[0] == pattern]
    solved = sum(r[1] for r in rows)
    cost = sum(r[2] for r in rows)
    return {"solved": solved / len(rows),
            "per_solved": cost / solved,
            "limit": sum(r[3] for r in rows) / len(rows)}


# Step 3: print both patterns side by side
for p in ("workflow", "agent"):
    s = stats(p)
    print(p, "solved", round(s["solved"], 2),
          "| $ per solved", round(s["per_solved"], 3),
          "| limit hits", round(s["limit"], 2))


# Step 4: decide with data, not taste
w, a = stats("workflow"), stats("agent")
if a["solved"] <= w["solved"] and a["per_solved"] > w["per_solved"]:
    print("decision: keep the workflow, no quality gain")
elif a["limit"] > 0.05:
    print("decision: cap the agent first")
else:
    print("decision: promote this step to an agent")
