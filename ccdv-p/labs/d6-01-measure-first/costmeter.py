# Step 1: price one request from its usage object (USD per million tokens)
PRICE = {"in": 2.00, "write": 2.50, "read": 0.10, "out": 10.00}


def cost(u):
    return (u["input_tokens"] * PRICE["in"]
            + u["cache_creation_input_tokens"] * PRICE["write"]
            + u["cache_read_input_tokens"] * PRICE["read"]
            + u["output_tokens"] * PRICE["out"]) / 1_000_000


usage = {"input_tokens": 300, "cache_creation_input_tokens": 0,
         "cache_read_input_tokens": 4000, "output_tokens": 400}
total_in = (usage["input_tokens"] + usage["cache_creation_input_tokens"]
            + usage["cache_read_input_tokens"])
print("total input:", total_in, "| cost: $", round(cost(usage), 4))


# Step 2: which line of the receipt is the biggest?
out_only = usage["output_tokens"] * PRICE["out"] / 1_000_000
print("output share:", round(out_only / cost(usage), 2))


# Step 3: cost per solved task, not per request
cheap = {"per_request": 0.003, "tasks": 10, "solved": 5}
strong = {"per_request": 0.005, "tasks": 10, "solved": 9}


def per_solved(s):
    return s["per_request"] * s["tasks"] / s["solved"]


print("per request:", cheap["per_request"], "vs", strong["per_request"],
      "| per solved:", round(per_solved(cheap), 5), "vs",
      round(per_solved(strong), 5))


# Step 4: add up cost by model, like a usage report
records = [("sonnet", 0.005), ("haiku", 0.0004), ("sonnet", 0.006)]
by_model = {}
for model, dollars in records:
    by_model[model] = round(by_model.get(model, 0) + dollars, 4)
print(by_model)
