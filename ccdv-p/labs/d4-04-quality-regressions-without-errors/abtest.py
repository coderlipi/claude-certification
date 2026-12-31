# Step 1: a frozen eval set: 40 cases, 10 of them are refund questions
cases = []
for i in range(40):
    kind = "refund" if i % 4 == 0 else "other"
    cases.append({"id": i, "slice": kind})


# Step 2: a stand-in agent: the short-answer prompt hurts refunds
def passes(case, cfg):
    short = cfg["prompt"] == "v2"
    refund = case["slice"] == "refund"
    return not (short and refund and case["id"] % 8 == 0)


# Step 3: score a setup, overall or for one slice, and compare
def score(cfg, part=None):
    use = [c for c in cases if part is None or c["slice"] == part]
    return sum(passes(c, cfg) for c in use) / len(use)


base = {"prompt": "v1", "effort": "medium", "tools": "t1"}
new = {"prompt": "v2", "effort": "high", "tools": "t2"}
print("overall", score(base), "->", score(new))
print("refund", score(base, "refund"), "->", score(new, "refund"),
      "| other", score(base, "other"), "->", score(new, "other"))


# Step 4: ablation: apply ONE change at a time and watch the score
drops = {}
for field in base:
    test = dict(base, **{field: new[field]})
    drops[field] = round(score(test) - score(base), 3)
    print("ablate", field + ":", drops[field])
print("culprit:", min(drops, key=drops.get))
