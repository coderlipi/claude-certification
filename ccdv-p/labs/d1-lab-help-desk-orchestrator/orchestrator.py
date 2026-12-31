import sqlite3

# Step 1: the ticket_state table, the worker tools, the step costs
DB = sqlite3.connect(":memory:")
DB.execute("create table state (ticket, step, session, key, primary key (ticket, step))")
WORKERS = {"billing": ["Read", "Grep"], "tech": ["Read", "Grep"], "refund-policy": ["Read"]}
COST = {"triage": 0.05, "worker": 0.20, "refund": 0.10, "reply": 0.05}
STEPS = ["triage", "worker", "refund", "reply"]
OUTBOX = []


# Step 2: triage picks a worker
def triage(text):
    if "invoice" in text:
        return "billing"
    if "refund" in text:
        return "refund-policy"
    return "tech"


print(triage("my invoice is wrong"), triage("refund order 7"), triage("app crashes"))


# Step 3: one ticket run: skip saved steps, cap the spend, gate refunds
def run(ticket, amount, crash_at=None, budget=0.50):
    spent, did = 0.0, []
    for step in STEPS:
        if DB.execute("select 1 from state where ticket=? and step=?", (ticket, step)).fetchone():
            continue
        spent += COST[step]
        if spent > budget:
            return "error_max_budget_usd", did
        if step == "refund" and amount > 100:
            return "held: needs a human", did
        if step == "reply" and ticket not in OUTBOX:
            OUTBOX.append(ticket)
        if step == crash_at:
            return "crashed", did
        DB.execute("insert into state values (?, ?, ?, ?)", (ticket, step, "s-" + ticket, ticket + ":" + step))
        did.append(step)
    return "success", did


# Step 4: crash and resume, a held refund, a blown budget
print(run("T1", 40, crash_at="reply"))
print(run("T1", 40))
print("replies sent:", len(OUTBOX))
print(run("T2", 250))
print(run("T3", 40, budget=0.30))
print("saved rows:", DB.execute("select count(*) from state").fetchone()[0])
