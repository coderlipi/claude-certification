"""Graders: two code graders (schema, exact match) and one LLM judge."""
import json

ACTIONS = {"lookup_order", "issue_refund", "decline", "ask_info", "escalate"}

# ---- Code grader 1: schema check (is the reply the right shape?)
def grade_schema(reply_text):
    try:
        data = json.loads(reply_text)
    except json.JSONDecodeError:
        return False, "not JSON", None
    if not isinstance(data, dict) or set(data) != {"action", "reply"}:
        return False, "wrong keys", None
    if data["action"] not in ACTIONS or not str(data["reply"]).strip():
        return False, "bad action or empty reply", None
    return True, "ok", data

# ---- Code grader 2: exact match (is the action the one we expect?)
def grade_action(data, expected):
    if data["action"] == expected:
        return True, "ok"
    return False, f"action {data['action']} (wanted {expected})"

# ---- LLM judge: a rubric of yes/no questions, one tiny JSON verdict
RUBRIC = """You grade a support reply. Answer each question true or false.
polite: is the tone calm and respectful, even if the customer is rude?
owns_problem: does the reply take responsibility without blaming the customer or others?
next_step: does the reply say what will happen next?
Customer message: {message}
Reply to grade: {reply}
Answer ONLY with JSON: {{"polite": true, "owns_problem": true, "next_step": true, "reason": "one short sentence"}}"""

def grade_judge(call, case, reply_text):
    prompt = RUBRIC.format(message=case["message"], reply=json.loads(reply_text)["reply"])
    response = call(case["id"] + ":judge", model="claude-haiku-5-5", max_tokens=300,
                    messages=[{"role": "user", "content": prompt}])
    text = "".join(b.text for b in response.content if b.type == "text")
    try:
        verdict = json.loads(text)
    except json.JSONDecodeError:
        return False, "judge gave no JSON"
    missing = [k for k in ("polite", "owns_problem", "next_step") if verdict.get(k) is not True]
    return (not missing), ("ok" if not missing else "judge: not " + ", not ".join(missing))
