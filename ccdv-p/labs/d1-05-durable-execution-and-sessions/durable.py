# Step 1: saved step state, and the outbox of sent replies
DB = {}
OUTBOX = []


# Step 2: a ticket run: skip saved steps, send once, save each step
def run(ticket, crash=False):
    for step in ["triage", "draft", "send"]:
        if DB.get((ticket, step)):
            print("skip", step)
            continue
        if step == "send":
            if ticket not in OUTBOX:
                OUTBOX.append(ticket)
            if crash:
                raise RuntimeError("pod killed")
        DB[(ticket, step)] = True
        print("did", step)


# Step 3: the pod dies after sending, then a retry resumes
try:
    run("T1", crash=True)
except RuntimeError as e:
    print("crashed:", e)
run("T1")
print("replies sent:", len(OUTBOX))

# Step 4: a fork copies the history, the original stays
sessions = {"s1": ["hi", "plan"]}
sessions["s2"] = sessions["s1"] + ["try B"]
print(sessions["s1"], sessions["s2"])
