# Step 1: add up every span, and the dashboard shows too many tokens
SPANS = [
    {"id": ("t1", "s1"), "name": "anthropic.messages.create", "req": "r1", "in": 1000, "out": 200},
    {"id": ("t1", "s2"), "name": "anthropic.model_request", "req": "r1", "in": 1000, "out": 200, "cache_read": 800},
    {"id": ("t1", "s2"), "name": "anthropic.model_request", "req": "r1", "in": 1000, "out": 200, "cache_read": 800},
    {"id": ("t2", "s3"), "name": "anthropic.messages.create", "req": "r2", "in": 500, "out": 100},
]
print("naive in:", sum(s["in"] for s in SPANS))


# Step 2: count each span once, and count only the spans that carry the tokens
unique = list({s["id"]: s for s in SPANS}.values())
print("unique spans:", len(unique))
API = ("anthropic.model_request", "anthropic.compaction", "anthropic.session.outcome_evaluation")
with_api = {s["req"] for s in unique if s["name"] in API}


def countable(s):
    client = s["name"] == "anthropic.messages.create"
    return s["name"] in API or (client and s["req"] not in with_api)


counted = [s for s in unique if countable(s)]
tin = sum(s["in"] for s in counted)
tout = sum(s["out"] for s in counted)
print("counted:", tin, tout)


# Step 3: input tokens already include the cache reads, so never add them again
cache = sum(s.get("cache_read", 0) for s in counted)
print("input stays", tin, "not", tin + cache)


# Step 4: price it, and compare with the invoice
cost = tin * 2 / 1_000_000 + tout * 10 / 1_000_000
print("cost:", round(cost, 4))
print("matches billed:", (tin, tout) == (1500, 300))
