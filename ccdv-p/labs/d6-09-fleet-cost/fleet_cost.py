# Step 1: what does one request cost? (USD per million tokens)
PRICE = {"haiku": (0.10, 0.50), "sonnet": (2.00, 10.00), "opus": (4.00, 20.00)}


def cost(model, tin, tout, cached=0, batch=False):
    pin, pout = PRICE[model]
    read = 0.1 if model == "haiku" else 0.05
    total = tin * pin + tout * pout + cached * pin * read
    return total / 1_000_000 * (0.5 if batch else 1)


print("per request:", [round(cost(m, 3000, 500), 5) for m in PRICE])


# Step 2: a cascade only pays when failures are easy to detect
solve = 0.60
cascade = cost("haiku", 3000, 500) + (1 - solve) * cost("sonnet", 3000, 500)
print("cascade", round(cascade, 5), "vs sonnet alone",
      round(cost("sonnet", 3000, 500), 5))


# Step 3: cache reads and batch make the same call cheaper
warm = cost("sonnet", 500, 500, cached=2500)
print("cached", round(warm, 5), "| batch",
      round(cost("sonnet", 3000, 500, batch=True), 5))


# Step 4: stop a tenant before the month's budget is gone
BUDGET = {"acme": 0.02}
spent = {"acme": 0.0}


def allow(tenant, est):
    return spent[tenant] + est <= BUDGET[tenant]


for i in range(3):
    ok = allow("acme", 0.011)
    if ok:
        spent["acme"] += 0.011
    print("request", i + 1, "allowed" if ok else "blocked")
