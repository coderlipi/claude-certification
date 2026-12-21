"""Chapter 7.4 demo: keep personal data out of your logs."""
import re

# Step 1: a support message with personal data in it
message = "Hi, I am Alex, email alex@example.com, phone 555-123-4567. Order 4521 is late."

# Step 2: swap emails and phone numbers for labels before logging
def redact(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text)
    return re.sub(r"\b\d{3}-\d{3}-\d{4}\b", "[PHONE]", text)

# Step 3: log the safe version, send only what Claude needs
print("raw   :", message)
print("logged:", redact(message))
