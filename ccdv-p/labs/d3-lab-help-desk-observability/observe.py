# Step 1: one trace for each ticket, with the ticket id as the conversation id
SPANS = [
    {"id": "s1", "name": "handle_ticket", "parent": None, "conv": "ticket-4821", "in": 0, "out": 0},
    {"id": "s2", "name": "anthropic.messages.create", "parent": "s1", "conv": "ticket-4821", "in": 1000, "out": 200},
    {"id": "s3", "name": "anthropic.model_request", "parent": "s2", "conv": "ticket-4821", "in": 1000, "out": 200},
    {"id": "s4", "name": "tool_call", "parent": "s1", "conv": "ticket-4821", "in": 0, "out": 0},
]
print("spans:", len(SPANS), "root:", [s["name"] for s in SPANS if s["parent"] is None][0])


# Step 2: count tokens once, then price the ticket
API = ("anthropic.model_request", "anthropic.compaction")
has_api = any(s["name"] in API for s in SPANS)
counted = [s for s in SPANS if s["name"] in API or (s["name"] == "anthropic.messages.create" and not has_api)]
tin = sum(s["in"] for s in counted)
tout = sum(s["out"] for s in counted)
print("counted:", tin, tout)
print("cost per ticket:", round(tin * 2 / 1_000_000 + tout * 10 / 1_000_000, 4))


# Step 3: turn the day's results into a burn rate and an alert tier
TICKETS = [True] * 17 + [False] * 3
resolved = sum(TICKETS) / len(TICKETS)
burn = round((1 - resolved) / 0.05, 1)
print("resolved:", resolved, "burn:", burn)
print("alert:", "page" if burn >= 10 else "ticket" if burn >= 2 else "ok")


# Step 4: check for drift, and keep every failed ticket for review
BASELINE = 0.9
print("drift:", resolved < BASELINE - 0.03)
kept = [i for i, ok in enumerate(TICKETS) if not ok or i % 10 == 0]
print("kept for review:", len(kept))
