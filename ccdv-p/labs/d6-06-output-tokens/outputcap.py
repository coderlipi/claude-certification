# Step 1: one agent task set run with three output caps (cut off %, solved %, dollars per solved task)
caps = {16384: (85, 20.3, 27.96), 64000: (2, 77.4, 24.42), 128000: (0, 78.2, 24.52)}

# Step 2: print each cap with its three numbers
for cap in caps:
    cut, solved, cost = caps[cap]
    print(cap, "cut off", cut, "% solved", solved, "% cost", cost)

# Step 3: count how many responses stopped because of the cap
stops = ["end_turn"] * 17 + ["max_tokens"] * 3
share = stops.count("max_tokens") / len(stops)
print("truncated share:", share)
print("alert" if share > 0.01 else "ok")

# Step 4: the price of words, one million answers at the output price per million tokens
long_cost = 1000000 * 400 / 1000000 * 10
short_cost = 1000000 * 150 / 1000000 * 10
print("long", long_cost, "short", short_cost)
