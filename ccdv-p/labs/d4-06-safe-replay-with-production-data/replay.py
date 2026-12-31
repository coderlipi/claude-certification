import re

# Step 1: a stored chat, shaped like get_session_messages() returns
session = [
    {"type": "user",
     "message": "Refund alex@example.com card 4111 1111 1111 1111"},
    {"type": "assistant", "message": "Which order? Which order?"},
]

# Step 2: redact before anything is stored or shared
def redact(text):
    text = re.sub(r"\S+@\S+", "<email>", text)
    return re.sub(r"\d{4}( \d{4}){3}", "<card>", text)

# Step 3: the fixture keeps only redacted text
fixture = [{"role": m["type"], "text": redact(m["message"])}
           for m in session]
print("fixture:", fixture[0]["text"])

# Step 4: replay the user turns through a stand-in agent: same bug?
def agent(text):
    return "Which order?" if "Refund" in text else "ok"

for n in (1, 2):
    reply = agent(fixture[0]["text"])
    print("replay", n, "->", reply)
print("card leaked:", "4111" in str(fixture))
