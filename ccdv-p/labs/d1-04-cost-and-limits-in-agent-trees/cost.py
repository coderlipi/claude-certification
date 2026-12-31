# Step 1: a ledger of messages; m3 appears twice (parallel tool calls)
MSGS = [("m1", "lead", "opus", 1200), ("m2", "billing", "haiku", 2300),
        ("m3", "orders", "haiku", 2300), ("m3", "orders", "haiku", 2300),
        ("m4", "refunds", "haiku", 2300), ("m5", "lead", "opus", 1900)]
PRICE = {"opus": 0.02, "haiku": 0.002}

# Step 2: keep each id once, then top-level versus whole tree
unique = {}
for mid, agent, model, tokens in MSGS:
    unique[mid] = (agent, model, tokens)
tree = sum(t for a, m, t in unique.values())
top = sum(t for a, m, t in unique.values() if a == "lead")
print("top-level", top, "whole tree", tree)

# Step 3: cost per model, the model_usage view
by_model = {}
for agent, model, tokens in unique.values():
    by_model[model] = by_model.get(model, 0) + tokens * PRICE[model] / 1000
print({m: round(c, 4) for m, c in by_model.items()})
print("total", round(sum(by_model.values()), 4))

# Step 4: env, and the spend cap
inherited = {"PATH": "/bin"}
extra = {"DEPTH": "1", "CONCURRENT": "5"}
print("python keeps PATH:", "PATH" in {**inherited, **extra})
print("typescript keeps PATH:", "PATH" in extra)
spent, cap = 5.3, 5.0
print("error_max_budget_usd" if spent >= cap else "success")
