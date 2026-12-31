# Step 1: a request that worked on the old model
old = {
    "model": "new-model",
    "temperature": 0.2,
    "thinking": {"type": "enabled", "budget_tokens": 2000},
    "tool_choice": {"type": "any"},
    "messages": [{"role": "user", "content": "Where is my order?"},
                 {"role": "assistant", "content": "Your order"}],
}


# Step 2: a checker that lists what a new model rejects with a 400
def check(body):
    problems = []
    if "temperature" in body:
        problems.append("temperature")
    kind = body.get("thinking", {}).get("type")
    if kind in ("enabled", "disabled"):
        problems.append("thinking." + kind)
    if body.get("tool_choice", {}).get("type") in ("any", "tool"):
        problems.append("tool_choice")
    if body["messages"][-1]["role"] == "assistant":
        problems.append("prefill")
    return problems


print("old request problems:", len(check(old)))
print(check(old))


# Step 3: migrate: drop, replace, and keep everything else
def migrate(body):
    new = dict(body)
    new.pop("temperature")
    new["thinking"] = {"type": "adaptive"}
    new["output_config"] = {"effort": "medium"}
    new["tool_choice"] = {"type": "auto"}
    new["messages"] = body["messages"][:-1]
    return new


new = migrate(old)
print("new request problems:", len(check(new)))
print("new thinking:", new["thinking"], "| effort:", "medium")


# Step 4: a 400 never heals: only these statuses are worth a retry
def retry(status):
    return status in (408, 409, 429) or status >= 500


print("retry a 400?", retry(400), "| retry a 429?", retry(429))
