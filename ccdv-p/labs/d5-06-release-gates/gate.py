# Step 1: one request per task, each tagged with a custom_id
TASKS = [("t1", "Refund order 17"), ("t2", "Close ticket 4"),
         ("t3", "Reset password"), ("t4", "Cancel plan")]


def build_requests(tasks):
    return [{"custom_id": i,
             "params": {"max_tokens": 500,
                        "messages": [{"role": "user", "content": p}]}}
            for i, p in tasks]


requests = build_requests(TASKS)
print(len(requests), "requests, first id", requests[0]["custom_id"])


# Step 2: match results by custom_id, never by position
results = [
    {"custom_id": "t3", "type": "succeeded", "ok": True},
    {"custom_id": "t1", "type": "succeeded", "ok": True},
    {"custom_id": "t4", "type": "expired", "ok": False},
    {"custom_id": "t2", "type": "succeeded", "ok": False},
]
by_id = {r["custom_id"]: r for r in results}
print("order:", [r["custom_id"] for r in results],
      "| t1 is", by_id["t1"]["type"])


# Step 3: only succeeded requests can be graded
graded = [r for r in results if r["type"] == "succeeded"]
passed = sum(r["ok"] for r in graded)
print("graded", len(graded), "of", len(results), "| passed", passed,
      "| not run", len(results) - len(graded))


# Step 4: the release gate
def gate(regression, capability, baseline):
    if regression < 0.98:
        return "block"
    return "merge" if capability >= baseline else "block"


print(gate(1.0, 0.6, 0.5), "|", gate(0.95, 0.9, 0.5), "|",
      gate(1.0, 0.4, 0.5))
