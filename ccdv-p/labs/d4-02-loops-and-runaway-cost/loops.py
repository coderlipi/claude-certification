# Step 1: a stuck agent: it asks the same question again and again
def agent(last_result):
    if last_result.startswith("deny"):
        return ("answer", "")
    return ("search_kb", "refund policy")


# Step 2: a guard, like a PreToolUse hook: deny the 4th identical call
seen = {}


def guard(tool, arg):
    key = (tool, arg)
    seen[key] = seen.get(key, 0) + 1
    if seen[key] > 3:
        return "deny: same call 4 times. Try another query."
    return "allow"


# Step 3: run the loop with a turn cap and a budget, in cents
def run(use_guard):
    seen.clear()
    last, cents = "", 0
    for turn in range(1, 41):
        cents += 5
        action, arg = agent(last)
        if action == "answer":
            return turn, cents, "success"
        last = guard(action, arg) if use_guard else "allow"
        if cents >= 100:
            return turn, cents, "error_max_budget_usd"
    return 40, cents, "error_max_turns"


for name, flag in [("no guard:", False), ("with guard:", True)]:
    turn, cents, result = run(flag)
    print(name, turn, "turns, $" + str(cents / 100), result)


# Step 4: an error the model can act on: say what to try next
def tool_error(problem, hint):
    return {"is_error": True, "content": problem + " " + hint}


print(tool_error("No results.", "Try a shorter query."))
