# Step 1: count why every live response stopped
from collections import Counter

responses = ["end_turn"] * 90 + ["max_tokens"] * 7 + ["refusal"] * 3
counts = Counter(responses)
print(dict(counts))


# Step 2: turn counts into rates, and rates into alerts
LIMITS = {"max_tokens": 0.05, "refusal": 0.02}


def alerts(counts):
    total = sum(counts.values())
    return [k for k, lim in LIMITS.items() if counts.get(k, 0) / total > lim]


quiet = Counter(["end_turn"] * 98 + ["refusal"] * 2)
print("alerts:", alerts(counts), "| quiet day:", alerts(quiet))


# Step 3: sample a small slice of traffic for people to read
import random

random.seed(7)
picked = [n for n in range(1000) if random.random() < 0.02]
print("sampled", len(picked), "of 1000 conversations")


# Step 4: a real failure becomes a new test case
suite = [{"id": "c1", "prompt": "Refund order 17", "source": "incident"}]


def add_failure(suite, transcript):
    suite.append({"id": "c" + str(len(suite) + 1), "prompt": transcript,
                  "source": "online"})


add_failure(suite, "Refund order 99 twice")
print(len(suite), "cases | newest from", suite[-1]["source"])
