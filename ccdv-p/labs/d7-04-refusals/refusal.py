# Step 1: fake responses; a refusal is a normal answer with HTTP 200
RESPONSES = [
    {"stop_reason": "end_turn", "content": "Your refund is on its way", "stop_details": None},
    {"stop_reason": "refusal", "content": "", "stop_details": {"category": "cyber", "explanation": "Declined"}},
    {"stop_reason": "refusal", "content": "", "stop_details": {"category": "reasoning_extraction", "explanation": None}},
    {"stop_reason": "refusal", "content": "", "stop_details": None},
]


# Step 2: check stop_reason BEFORE reading the content
def handle(r):
    if r["stop_reason"] != "refusal":
        return "show: " + r["content"]
    d = r["stop_details"] or {}
    if d.get("category") == "reasoning_extraction":
        return "change the prompt"
    return "try a fallback, else show: " + (d.get("explanation") or "This request was declined.")


for r in RESPONSES:
    print(handle(r))

# Step 3: count refusals on their own line, error rates never include them
errors = 0
refusals = sum(r["stop_reason"] == "refusal" for r in RESPONSES)
print("errors", errors, "| refusals", refusals)

# Step 4: alert on the gap between refusals and fallback answers
served_by_fallback = 1
gap = refusals - served_by_fallback
print("gap:", gap, "->", "ALERT" if gap > 0 else "ok")
