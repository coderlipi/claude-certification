# Step 1: the flags a script would pass to claude -p (no key needed here)
import json
cmd = ["claude", "-p", "Review this diff", "--bare", "--output-format", "json", "--max-budget-usd", "2"]
print("flags:", [c for c in cmd if c.startswith("--")])


# Step 2: use a result only after checking is_error
ok = '{"is_error": false, "subtype": "success", "structured_output": {"findings": ["sql in query"]}}'
bad = '{"is_error": true, "subtype": "success", "result": "Rate limit reached"}'
def use(raw):
    data = json.loads(raw)
    if data["is_error"]:
        return "FAIL: " + data["result"]
    return "OK: " + str(data["structured_output"]["findings"])
print(use(ok))
print(use(bad))


# Step 3: subtype alone does not tell you the run failed
print("subtype of the failed run:", json.loads(bad)["subtype"])


# Step 4: a declined request has no structured_output
declined = '{"is_error": false, "subtype": "success", "result": "I cannot help"}'
print("has structured_output:", "structured_output" in json.loads(declined))
