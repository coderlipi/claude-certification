# Step 1: six errors, as the API sends them (the message text is the same on purpose)
ERRORS = [
    {"status": 429, "type": "rate_limit_error", "code": None, "id": "req_1", "message": "Too many requests"},
    {"status": 429, "type": "rate_limit_error", "code": "enforced_spend_limit_reached", "id": "req_2", "message": "Too many requests"},
    {"status": 529, "type": "overloaded_error", "code": None, "id": "req_3", "message": "Please wait"},
    {"status": 400, "type": "invalid_request_error", "code": None, "id": "req_4", "message": "Bad input"},
    {"status": 401, "type": "authentication_error", "code": None, "id": "req_5", "message": "Bad key"},
    {"status": 402, "type": "billing_error", "code": None, "id": "req_6", "message": "Payment issue"},
]


# Step 2: decide from the code, then the status, never from the message
def decide(e):
    if e["code"] == "enforced_spend_limit_reached":
        return "escalate"
    if e["status"] in (429, 529) or e["status"] >= 500:
        return "retry"
    if e["status"] == 402:
        return "escalate"
    return "fix"


# Step 3: one line per error, with the request id for support
for e in ERRORS:
    print(e["status"], e["code"] or e["type"], "->", decide(e), e["id"])

# Step 4: the checks: same message, different decisions
print("same message:", ERRORS[0]["message"] == ERRORS[1]["message"])
print("will retry:", sum(decide(e) == "retry" for e in ERRORS), "of", len(ERRORS))
