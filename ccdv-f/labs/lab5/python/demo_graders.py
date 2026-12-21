"""Chapter 5.2 demo: why exact match is fragile, and what a schema check catches."""
from graders import grade_schema

# Step 1: exact match, the strict way and the normalised way
expected = "shipped"
reply = "Shipped."
print("strict  :", reply == expected)
print("cleaned :", reply.strip().strip(".").lower() == expected)

# Step 2: schema check on three replies
good = '{"action": "lookup_order", "reply": "Checking now."}'
wrong_action = '{"action": "refund_it", "reply": "Done."}'
sentence = "Sure! Here is the data you asked for."
for text in (good, wrong_action, sentence):
    ok, why, _ = grade_schema(text)
    print(ok, "-", why)
