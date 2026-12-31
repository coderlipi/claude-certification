# Step 1: price one ticket from its token counts (USD per million tokens, Opus 5.5)
IN, OUT = 4.00, 20.00
READ, WRITE = IN * 0.05, IN * 1.25


def ticket(policy, fresh, out, cached=False):
    start = policy * (READ if cached else IN)
    return (start + fresh * IN + out * OUT) / 1000000


base = ticket(6000, 300, 400)
print("baseline per ticket: $", round(base, 4))

# Step 2: cache the policy, then ask for shorter answers
cached = ticket(6000, 300, 400, True)
print("with cache: $", round(cached, 4))
short = ticket(6000, 300, 200, True)
print("shorter answers: $", round(short, 4))

# Step 3: 100 tickets, 30 of them nightly work on the Batch API at half price
total = 70 * short + 30 * short * 0.5 + 6000 * WRITE / 1000000
print("100 tickets: $", round(total, 3), "instead of $", round(100 * base, 3))

# Step 4: judge cost per solved ticket, and gate on quality
solved_before, solved_after = 95, 94
before = 100 * base / solved_before
after = total / solved_after
print("per solved: $", round(before, 4), "->", round(after, 4), "|", round(before / after, 1), "x cheaper")
print("quality gate:", "pass" if solved_after >= 93 else "FAIL")
