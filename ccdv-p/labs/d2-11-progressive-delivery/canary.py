# Step 1: two versions, and a dial for the canary slice
import hashlib
VERSIONS = {"stable": "old model + prompt v7",
            "canary": "new model + prompt v8"}
dial = {"percent": 5}

def pick(tenant):
    h = hashlib.sha256(tenant.encode()).hexdigest()
    if int(h, 16) % 100 < dial["percent"]:
        return "canary"
    return "stable"


# Step 2: compare the SHAPE of two answers, not just the words
def shape(resp):
    return (resp["stop"], "text" in resp["blocks"])

def regressions(golden, old, new):
    return [c for c in golden if shape(old(c)) != shape(new(c))]


# Step 3: stand-ins for two real model calls
def old(case):
    return {"stop": "end_turn", "blocks": ["text"]}

def new(case):
    if case == "summary":
        return {"stop": "end_turn", "blocks": ["thinking"]}
    return {"stop": "end_turn", "blocks": ["thinking", "text"]}


# Step 4: gate the rollout, then ship a slice, then roll back
bad = regressions(["greeting", "refund", "summary"], old, new)
print("regressions:", bad)
print("gate:", "BLOCK" if bad else "ok")
tenants = ["t" + str(i) for i in range(100)]
print("canary slice:", sum(pick(t) == "canary" for t in tenants))
dial["percent"] = 0
print("after rollback:", sum(pick(t) == "canary" for t in tenants))
