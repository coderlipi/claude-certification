# Step 1: a tiny cache that remembers prompt prefixes (USD per million tokens, Sonnet 5.5)
PRICE = {"in": 2.00, "write": 2.50, "read": 0.10}
store = {}


def call(prefix, tokens, minute):
    if tokens < 512:
        return "no cache", tokens * PRICE["in"]
    hit = prefix in store and minute - store[prefix] <= 5
    store[prefix] = minute
    if hit:
        return "read", tokens * PRICE["read"]
    return "write", tokens * PRICE["write"]


policy = "refund policy " * 400
for minute in (0, 1, 2):
    kind, cost = call(policy, 6000, minute)
    print("stable prefix:", kind, round(cost / 1e6, 4))


# Step 2: a timestamp inside the prefix changes every call
store.clear()
for minute in (0, 1, 2):
    kind, cost = call(policy + "now: " + str(minute), 6000, minute)
    print("timestamp in prefix:", kind, round(cost / 1e6, 4))


# Step 3: below the minimum length, nothing is cached
print("short prompt:", call("tiny", 300, 0)[0])


# Step 4: the 5 minute life is refreshed on every use
store.clear()
call(policy, 6000, 0)
soon = call(policy, 6000, 4)[0]
late = call(policy, 6000, 10)[0]
print("gap 4 min:", soon, "| gap 6 min:", late)
