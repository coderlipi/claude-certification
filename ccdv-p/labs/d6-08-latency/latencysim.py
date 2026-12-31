# Step 1: a response is a wait for the first token, then a stream of tokens
ttft = 0.8
def total(tokens, rate):
    return ttft + tokens / rate

# Step 2: the same 500-token answer at standard speed and at fast mode (up to 2.5x)
print("standard:", round(total(500, 50), 1), "s")
print("fast mode:", round(total(500, 125), 1), "s")
print("first token, both:", ttft, "s")

# Step 3: a shorter answer helps too, and streaming shows words as they arrive
print("short answer:", round(total(150, 50), 1), "s")
for word in ["Your", "refund", "is", "on", "its", "way"]:
    print(word, end=" ")
print()

# Step 4: fast mode costs more, for 2000 tokens in and 500 out (dollars per million tokens)
standard = 2000 * 4 / 1000000 + 500 * 20 / 1000000
fast = 2000 * 8 / 1000000 + 500 * 40 / 1000000
print("cost standard", round(standard, 3), "fast", round(fast, 3))
