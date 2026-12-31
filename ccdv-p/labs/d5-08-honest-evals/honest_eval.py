# Step 1: does the judge agree with humans? (kappa fixes luck)
def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(k) / n) * (b.count(k) / n)
             for k in set(a) | set(b))
    return (po - pe) / (1 - pe)


human = ["pass", "fail", "pass", "pass", "fail", "pass"]
judge = ["pass", "pass", "pass", "pass", "fail", "pass"]
k = kappa(human, judge)
print("kappa", round(k, 2), "| judge may gate:", k >= 0.8)


# Step 2: does the judge like whichever answer comes first?
winners = ["A", "A", "A", "B", "A", "A", "A", "A"]
print("first-position wins:", winners.count("A") / len(winners))


# Step 3: did a test question leak into the prompt?
tests = ["refund my order", "where is my invoice"]
prompt = "You are Help Desk. Example: Refund my order -> ask for id."
leaked = [t for t in tests if t in prompt.lower()]
print("leaked:", leaked)


# Step 4: is the suite saturated, and what does it never test?
rates = [0.98, 1.0, 0.99, 1.0, 0.98]
languages = ["en"] * 148 + ["fr"] * 2
print("saturated:", min(rates[-5:]) >= 0.97,
      "| missing:", sorted({"en", "es", "fr"} - set(languages)))
