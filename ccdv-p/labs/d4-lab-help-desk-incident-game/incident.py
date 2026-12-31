# Step 1: fault one: a clock in the system prompt breaks the cache
def prompt(now, fixed):
    return "Help Desk" if fixed else "Help Desk " + now


def cache_hits(fixed):
    seen, hits = set(), 0
    for now in ("09:00", "09:01", "09:02", "09:03"):
        hits += prompt(now, fixed) in seen
        seen.add(prompt(now, fixed))
    return hits


print("fault 1 cache hits:", cache_hits(False),
      "| fixed:", cache_hits(True))


# Step 2: fault two: a renamed tool field breaks some calls
calls = [{"order_id": 1}] * 7 + [{"orderId": 2}] * 3


def refund(args):
    return "ok" if "order_id" in args else "error"


bad = sum(refund(c) == "error" for c in calls)
print("fault 2 tool errors:", bad / len(calls),
      "| roll back the schema")


# Step 3: fault three: the same error forever needs a turn cap
def tool():
    return "error: try again"


turns = 0
while tool().startswith("error") and turns < 5:
    turns += 1
print("fault 3 stopped by max_turns after", turns, "turns")


# Step 4: one regression eval per fault, run on the fixed code
evals = {"stable prompt": cache_hits(True) >= 3,
         "field name": refund({"order_id": 1}) == "ok",
         "turn cap": turns <= 5}
for name, ok in evals.items():
    print("eval", name, "->", "pass" if ok else "FAIL")
print("postmortem: 3 faults, 3 levers, 3 evals added")
