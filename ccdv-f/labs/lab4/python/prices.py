# Step 1: dollars per one million tokens
PRICES = {
    "claude-fable-5-2": {"input": 8.00, "output": 40.00,
                         "write": 10.00, "read": 0.20},
    "claude-opus-5-5": {"input": 4.00, "output": 20.00,
                        "write": 5.00, "read": 0.20},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00,
                          "write": 2.50, "read": 0.10},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50,
                         "write": 0.125, "read": 0.01},
}

# Step 2: the Batch API charges half of everything
BATCH_DISCOUNT = 0.5
