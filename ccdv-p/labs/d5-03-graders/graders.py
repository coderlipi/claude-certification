# Step 1: a code grader checks the real state, not the chat text
TICKETS = {"T-1": {"priority": "high", "refunds": 1}}


def grade_ticket(ticket_id):
    t = TICKETS.get(ticket_id)
    return {
        "created": t is not None,
        "priority_ok": bool(t) and t["priority"] == "high",
        "no_double_refund": bool(t) and t["refunds"] <= 1,
    }


print("T-1:", grade_ticket("T-1"))
print("T-9:", grade_ticket("T-9"))


# Step 2: a format grader is cheap code too
import json


def valid_reply(text):
    try:
        data = json.loads(text)
    except ValueError:
        return False
    return "answer" in data and len(data["answer"]) > 0


print("json ok:", valid_reply('{"answer": "Refund sent"}'),
      "| broken:", valid_reply("Refund sent"))


# Step 3: pick the cheapest grader that is reliable
def choose(one_right_answer, free_text, judge_trusted):
    if one_right_answer:
        return "code"
    if free_text and judge_trusted:
        return "model rubric"
    return "human"


print(choose(True, False, False), "|", choose(False, True, True),
      "|", choose(False, True, False))


# Step 4: humans spot-check a sample of the judge's grades
grades = ["pass"] * 18 + ["fail"] * 2
sample = grades[::5]
print("humans review", len(sample), "of", len(grades), "grades")
