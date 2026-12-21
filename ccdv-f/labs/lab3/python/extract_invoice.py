# Lab 3 - extraction prompt that stops guessing.
import json, sys
from pathlib import Path
from claude_client import get_client
from prompt import build_prompt
from check_guess import find_guesses

HERE = Path(__file__).parent.parent / "fixtures"
which = sys.argv[1] if len(sys.argv) > 1 else "good"

# Step 1: read the invoice and get a client
invoice = (HERE / "invoice.txt").read_text()
client = get_client(str(HERE / f"{which}.json"))

# Step 2: send the prompt
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=[{"role": "user", "content": build_prompt(invoice)}],
)

# Step 3: find the text block and read the JSON
text = next(b.text for b in response.content if b.type == "text")
data = json.loads(text)
for name, value in data.items():
    print(f"{name:15} {value!r}")

# Step 4: run the checker
guessed = find_guesses(data, invoice)
print("GUESSED FIELDS:", guessed if guessed else "none")
