import json

# Step 1: a resolved incident, written as plain facts
incident = {"id": "INC-7", "symptom": "refund asked twice",
            "cause": "prompt v2 lost the order rule"}

# Step 2: the loop turns the incident into a regression eval case
def to_eval_case(inc):
    return {"name": "regress-" + inc["id"],
            "input": "Refund my order",
            "must_include": "order number"}

# Step 3: append the case to the eval file, one JSON line per case
case = to_eval_case(incident)
with open("evals.jsonl", "a") as f:
    f.write(json.dumps(case) + "\n")
print("eval added:", case["name"])

# Step 4: the other parts of the loop: guard, runbook line, review
guard = "alert if refund-twice rate > 2 percent"
runbook = "INC-7: roll prompt back to v1, then run the evals"
print("guard:", guard)
print("runbook:", runbook)
print("review: in 30 days")
