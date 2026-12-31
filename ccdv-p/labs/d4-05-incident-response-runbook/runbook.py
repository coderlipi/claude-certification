# Step 1: switches we can flip in seconds, with no new deploy
flags = {"send_email": True, "batch": True, "prompt": "v2"}

# Step 2: the tool handler checks its kill switch first
def send_email(to):
    if not flags["send_email"]:
        return {"is_error": True, "text": "send_email is off"}
    return {"is_error": False, "text": "sent to " + to}

# Step 3: the runbook: symptom -> (severity, first lever to pull)
runbook = {
    "data leak": (1, "send_email"),
    "spend cap 429": (2, "batch"),
    "bad answers": (3, "prompt"),
}

# Step 4: contain first: pull the lever, then fix, then write it down
def contain(symptom):
    sev, lever = runbook[symptom]
    flags[lever] = "v1" if lever == "prompt" else False
    print("sev", sev, "| lever:", lever, "->", flags[lever])

print("before:", send_email("alex@example.com")["text"])
contain("data leak")
print("after:", send_email("alex@example.com")["text"])
contain("spend cap 429")
contain("bad answers")
