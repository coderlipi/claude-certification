import json


# Step 1: the command the pipeline runs for the support agent
cmd = ["claude", "-p", "Triage this ticket", "--bare", "--output-format", "json", "--max-budget-usd", "2", "--permission-mode", "dontAsk"]
print("flags:", [c for c in cmd if c.startswith("--")])


# Step 2: decide whether the workflow may run at all
def should_run(event):
    if event["fork"] or not event["write_access"]:
        return False
    return True
print(should_run({"fork": False, "write_access": True}), should_run({"fork": True, "write_access": True}))


# Step 3: read the result: is_error first, then structured_output
def handle(raw):
    data = json.loads(raw)
    if data["is_error"]:
        return "job failed: " + data["result"]
    return "posted: " + str(len(data["structured_output"]["tickets"])) + " tickets"
print(handle('{"is_error": false, "structured_output": {"tickets": [1, 2]}}'))
print(handle('{"is_error": true, "result": "Rate limit reached"}'))


# Step 4: cost per team, and a stop when a team passes its cap
spend = {"support": 3.5, "web": 1.0}
caps = {"support": 3.0, "web": 3.0}
print("over cap:", [t for t in spend if spend[t] > caps[t]])
