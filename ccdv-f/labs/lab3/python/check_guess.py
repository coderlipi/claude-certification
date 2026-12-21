# Lab 3 - flag fields that were guessed.

# Step 1: a value is "supported" if it really appears in the invoice text
def supported(value, text):
    if isinstance(value, (int, float)):
        return f"{value:.2f}" in text
    return str(value) in text

# Step 2: check every field that is not null
def find_guesses(data, text):
    return [name for name, value in data.items()
            if value is not None and not supported(value, text)]
