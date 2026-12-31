# Step 1: three big files, and the one-line memo a worker returns
FILES = {"billing.py": 9000, "orders.py": 7000, "refunds.py": 8000}
MEMO = 60


def worker(name):
    return {"context": FILES[name], "memo": MEMO}


# Step 2: one agent reads everything, or a lead sends workers
solo = sum(FILES.values())
workers = [worker(name) for name in FILES]
lead = sum(w["memo"] for w in workers)
print("solo agent context:", solo)
print("lead context:", lead, "workers each:", workers[0]["context"])

# Step 3: a read-only reviewer cannot edit
REVIEWER = ["Read", "Grep", "Glob"]
for tool in ["Grep", "Edit"]:
    print(tool, "allowed" if tool in REVIEWER else "blocked")


# Step 4: caps on depth and on running workers
def spawn(depth, running, max_depth=3, max_running=5):
    if depth > max_depth:
        return "no spawn: depth"
    if running >= max_running:
        return "Concurrent subagent limit reached"
    return "spawned"


print(spawn(2, 1), "|", spawn(2, 5))
