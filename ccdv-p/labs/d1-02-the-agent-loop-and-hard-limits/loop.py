# Step 1: the loop, with two hard limits
def run(replies, max_turns, max_budget):
    turns, cost = 0, 0.0
    for reply in replies:
        turns += 1
        cost += reply["cost"]
        if reply["stop_reason"] != "tool_use":
            return "success", turns, round(cost, 2)
        if turns >= max_turns:
            return "error_max_turns", turns, round(cost, 2)
        if cost >= max_budget:
            return "error_max_budget_usd", turns, round(cost, 2)
    return "error_during_execution", turns, round(cost, 2)


# Step 2: three runs: a good one, a stuck one, an expensive one
def tool(cost):
    return {"stop_reason": "tool_use", "cost": cost}


done = {"stop_reason": "end_turn", "cost": 0.1}
print(run([tool(0.1), tool(0.1), done], 5, 1.0))
print(run([tool(0.1)] * 10, 4, 1.0))
print(run([tool(0.4)] * 10, 10, 1.0))


# Step 3: a failed tool says so, and says what to try
def tool_result(ok, text):
    return {"type": "tool_result", "is_error": not ok, "content": text}


print(tool_result(False, "file missing, run ls"))

# Step 4: what the client does for each stop reason
ACTIONS = {"tool_use": "run the tool, return the result",
           "max_tokens": "raise max_tokens or continue",
           "refusal": "read stop_details, use a fallback"}
for reason, action in ACTIONS.items():
    print(reason, "->", action)
