# Step 1: 100 stored requests from production; 5 of them failed
requests = []
for i in range(100):
    turns = 31 if i % 20 == 7 else 4 + i % 10
    requests.append({"id": i, "model": "m1", "system": "v7",
                     "tools": 3, "turns": turns, "ok": turns < 30})


# Step 2: diff a good request against a bad one, field by field
def diff(a, b):
    skip = ("id", "ok")
    return [k for k in a if k not in skip and a[k] != b[k]]


good, bad = requests[6], requests[7]
print("differs:", diff(good, bad))


# Step 3: find the slice: do the failures share one field?
failed = [r for r in requests if not r["ok"]]
print("fail rate:", len(failed) / len(requests))
for name, test in [("turns>=30", lambda r: r["turns"] >= 30),
                   ("turns<30", lambda r: r["turns"] < 30)]:
    group = [r for r in requests if test(r)]
    miss = sum(1 for r in group if not r["ok"])
    print(name + ":", miss, "fail of", len(group))


# Step 4: replay the bad request, then replay a fixed copy
def replay(r):
    return "ok" if r["turns"] < 30 else "fails again"


fixed = dict(bad, turns=12)
print("replay bad:", replay(bad), "| fixed:", replay(fixed))
