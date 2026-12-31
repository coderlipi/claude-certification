import sqlite3


# Step 1: a fake API that fails on purpose, and a call that retries only what is worth retrying
def fake(plan):
    def server(model):
        codes = plan.get(model, [])
        return codes.pop(0) if codes else 200
    return server


def call(server, model, retries=2):
    for attempt in range(retries + 1):
        status = server(model)
        if status == 200:
            return "answer from " + model
        if status not in (429, 529):
            return "fix: " + str(status)
    return None


print(call(fake({"model-a": [429, 200]}), "model-a"))
print(call(fake({"model-a": [400]}), "model-a"))


# Step 2: try a second model, and when every model is down, queue the ticket
QUEUE = []


def ask(server, ticket):
    for model in ("model-a", "model-b"):
        reply = call(server, model)
        if reply:
            return reply
    QUEUE.append(ticket)
    return "queued"


print(ask(fake({"model-a": [529, 529, 529]}), "T-1"))
print(ask(fake({"model-a": [529] * 3, "model-b": [529] * 3}), "T-2"))
print("waiting:", len(QUEUE))


# Step 3: answer only from the current policy, and refund only once
POLICY = [("v6", "30 days", True), ("v7", "45 days", False)]
current = [p for p in POLICY if not p[2]][0]
db = sqlite3.connect(":memory:")
db.execute("create table refunds (key text primary key)")


def refund(ticket):
    cur = db.execute("insert or ignore into refunds values (?)", (ticket + ":refund",))
    return "paid" if cur.rowcount else "already done"


print("policy:", current[0], current[1])
print(refund("T-1"), refund("T-1"))


# Step 4: the chaos run: four failures, and the help desk still replies
SCENARIOS = [
    {"model-a": [429, 200]},
    {"model-a": [529] * 3},
    {"model-a": [529] * 3, "model-b": [529] * 3},
    {"model-a": [400]},
]
done = [ask(fake(s), "T-9") for s in SCENARIOS]
print("answered:", sum(1 for d in done if d.startswith("answer")), "of 4")
print("queued:", done.count("queued"))
