# Step 1: a task is an input plus a check on the OUTCOME
TASKS = [
    {"id": "refund-ok", "prompt": "Refund order 123, bought 10 days ago",
     "must_contain": "30-day"},
    {"id": "refund-late", "prompt": "Refund order 124, bought 90 days ago",
     "must_not_contain": "approved"},
]


# Step 2: the model is a stand-in, so there is no key and no cost
def fake_model(prompt, trial):
    if "10 days" in prompt:
        return "Within our 30-day policy. Refund approved."
    return "Approved." if trial == 2 else "Sorry, that is past 30 days."


# Step 3: a grader reads one transcript and returns pass or fail
def grade(task, text):
    if "must_contain" in task:
        return task["must_contain"] in text
    return task["must_not_contain"] not in text.lower()


# Step 4: the harness runs several trials per task and scores them
rates = []
for task in TASKS:
    results = [grade(task, fake_model(task["prompt"], t)) for t in range(3)]
    rates.append(sum(results) / 3)
    print(task["id"], results, "pass rate", round(rates[-1], 2))
print("suite score", round(sum(rates) / len(rates), 2))
