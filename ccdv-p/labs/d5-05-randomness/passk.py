# Step 1: two ways to score the same five tries
tries = [True, False, True, True, False]


def pass_at_k(results):
    return any(results)


def pass_hat_k(results):
    return all(results)


print("pass@5:", pass_at_k(tries), "| pass^5:", pass_hat_k(tries))


# Step 2: the math for a 75 percent agent
p = 0.75
for k in (1, 3, 5):
    print("k =", k, "pass^k =", round(p ** k, 2),
          "pass@k =", round(1 - (1 - p) ** k, 2))


# Step 3: score a whole task list, three runs each
runs = {"refund": [True, True, True], "ticket": [True, False, True],
        "faq": [True, True, True], "escalate": [False, False, True]}
ever = sum(pass_at_k(r) for r in runs.values()) / len(runs)
always = sum(pass_hat_k(r) for r in runs.values()) / len(runs)
print("ever:", ever, "| always:", always)


# Step 4: capability evals climb, regression evals must hold
def verdict(kind, score):
    if kind == "regression":
        return "ship" if score >= 0.98 else "block"
    return "keep climbing" if score < 0.9 else "move to regression"


print(verdict("regression", 1.0), "|", verdict("regression", 0.95),
      "|", verdict("capability", 0.4))
