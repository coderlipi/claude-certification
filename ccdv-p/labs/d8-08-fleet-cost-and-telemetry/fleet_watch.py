# Step 1: telemetry is opt-in
env = {"CLAUDE_CODE_ENABLE_TELEMETRY": "1", "OTEL_METRICS_EXPORTER": "otlp"}
print("telemetry on:", env.get("CLAUDE_CODE_ENABLE_TELEMETRY") == "1")


# Step 2: add up cost per team from api_request events
events = [{"team": "platform", "cost_usd": 1.25}, {"team": "web", "cost_usd": 0.25}, {"team": "platform", "cost_usd": 0.25}]
totals = {}
for e in events:
    totals[e["team"]] = totals.get(e["team"], 0) + e["cost_usd"]
print(totals)


# Step 3: prompt text is only logged when you switch it on
def logged(event, env):
    keep = dict(event)
    if env.get("OTEL_LOG_USER_PROMPTS") != "1":
        keep.pop("prompt", None)
    return keep
print(logged({"prompt_length": 42, "prompt": "secret text"}, {}))


# Step 4: flag a day that costs far more than the usual day
daily = [10, 11, 9, 42, 10]
usual = sorted(daily)[len(daily) // 2]
print("spike on day", [i + 1 for i, c in enumerate(daily) if c > 2 * usual])
