# Step 1: build the judge prompt: rubric, anchored examples, tagged answer
RUBRIC = "Pass only if the refund window is stated correctly (30 days)."
ANCHORS = [("Refunds within 30 days.", "pass"), ("Refunds within 90 days.", "fail")]


def build_prompt(question, answer):
    shots = "\n".join(f"<response>{a}</response> -> {v}" for a, v in ANCHORS)
    return (f"Rubric: {RUBRIC}\nExamples:\n{shots}\n"
            f"Question: {question}\n<response>{answer}</response>\n"
            "Grade ONLY correctness. Reply as JSON.")


prompt = build_prompt("What is the refund window?", "You have 30 days.")
print("tagged:", "<response>You have 30 days.</response>" in prompt,
      "| anchors:", prompt.count("->"))


# Step 2: never trust the verdict text, check it
import json

ALLOWED = {"pass", "fail", "unknown"}


def parse_verdict(text):
    try:
        v = json.loads(text)["verdict"]
    except (ValueError, KeyError, TypeError):
        return "unknown"
    return v if v in ALLOWED else "unknown"


replies = ['{"verdict": "pass"}', "pass!", '{"verdict": "great"}']
print([parse_verdict(t) for t in replies])


# Step 3: a refusal is not a grade
def grade_response(stop_reason, text):
    if stop_reason == "refusal":
        return "unknown"
    return parse_verdict(text)


print(grade_response("refusal", ""), "|",
      grade_response("end_turn", '{"verdict": "fail"}'))


# Step 4: calibrate against human labels
human = ["pass", "pass", "fail", "pass", "fail", "pass"]
judge = ["pass", "pass", "fail", "pass", "pass", "unknown"]
decided = [(h, j) for h, j in zip(human, judge) if j != "unknown"]
agree = sum(h == j for h, j in decided) / len(decided)
print("agreement", round(agree, 2), "on", len(decided), "of", len(judge),
      "| unknown", judge.count("unknown"))
