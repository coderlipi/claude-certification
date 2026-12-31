# Step 1: a trace is one request; each span is a step with a start and an end, in milliseconds
TRACE = [
    ("handle_ticket", 0, 5200),
    ("model_request", 100, 1300),
    ("tool_call", 1400, 4900),
    ("model_request", 4900, 5100),
]
slowest = max(TRACE[1:], key=lambda s: s[2] - s[1])
print("slowest step:", slowest[0], slowest[2] - slowest[1])


# Step 2: metrics are numbers added up over many requests
def p95(values):
    values = sorted(values)
    return values[int(len(values) * 0.95) - 1]


DAY1 = [(900, 500)] * 20
DAY2 = [(900, 500)] * 17 + [(4000, 500)] * 3
print("tokens:", sum(t for ms, t in DAY1), sum(t for ms, t in DAY2))
print("p95 ms:", p95([ms for ms, t in DAY1]), p95([ms for ms, t in DAY2]))


# Step 3: log events are one record for each thing that happened
EVENTS = [
    {"name": "api_request", "ms": 1200},
    {"name": "tool_result", "tool": "search_kb", "ms": 3500},
    {"name": "api_error", "status": 529},
]
errors = [e for e in EVENTS if e["name"] == "api_error"]
print("errors:", len(errors))
print(EVENTS[1]["tool"], EVENTS[1]["ms"])


# Step 4: pick the signal that fits the question
SIGNALS = {
    "how much did we spend": "metrics",
    "why was one request slow": "traces",
    "what happened to ticket T-9": "log events",
}
for question in SIGNALS:
    print(SIGNALS[question] + ": " + question)
