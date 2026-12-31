import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table refunds (key text primary key, amount int)")


# Step 1: a naive refund pays every time it is called
PAID = []


def refund_naive(ticket, amount):
    PAID.append((ticket, amount))


refund_naive("T-1", 50)
refund_naive("T-1", 50)
print("naive paid:", len(PAID))


# Step 2: a key on the business action makes the second call do nothing
def refund(ticket, amount):
    key = ticket + ":refund"
    cur = db.execute("insert or ignore into refunds values (?, ?)", (key, amount))
    return "paid" if cur.rowcount == 1 else "already done"


print(refund("T-1", 50))
print(refund("T-1", 50))
print("rows:", db.execute("select count(*) from refunds").fetchone()[0])


# Step 3: save each result by tool_use_id, so a replay returns the same answer
SAVED = {}


def run_tool(tool_use_id, ticket, amount):
    if tool_use_id not in SAVED:
        SAVED[tool_use_id] = refund(ticket, amount)
    return SAVED[tool_use_id]


print(run_tool("toolu_1", "T-2", 20))
print(run_tool("toolu_1", "T-2", 20))
print(run_tool("toolu_2", "T-2", 20))


# Step 4: when a tool fails, report the error and limit the retries
calls = []


def tool():
    calls.append(1)
    if len(calls) < 3:
        raise RuntimeError("busy")
    return "ok"


for attempt in range(2):
    try:
        print(tool())
        break
    except RuntimeError:
        print("is_error: busy")
