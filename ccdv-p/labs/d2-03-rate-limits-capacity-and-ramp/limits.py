# Step 1: a token bucket: it holds up to a capacity and refills steadily
class Bucket:
    def __init__(self, capacity, per_minute):
        self.capacity = capacity
        self.rate = per_minute / 60
        self.level = capacity

    def take(self, tokens, seconds):
        self.level = min(self.capacity, self.level + self.rate * seconds)
        if tokens > self.level:
            return False
        self.level -= tokens
        return True


# Step 2: what counts toward input tokens per minute: cache reads do not
def itpm_cost(usage):
    return usage["input_tokens"] + usage["cache_creation_input_tokens"]


print("counts:", itpm_cost({"input_tokens": 500, "cache_creation_input_tokens": 1000, "cache_read_input_tokens": 9000}))


# Step 3: eight 50-token requests: under 600 a minute, but a burst still fails
def run(gap):
    b, ok = Bucket(200, 600), 0
    for i in range(8):
        ok += b.take(50, gap if i else 0)
    return ok


print("burst:", run(0), "of 8 ok")
print("spread:", run(5), "of 8 ok")


# Step 4: ramp: traffic may grow only one step a minute above what succeeded
def rejected(plan, step=100):
    limit, lost = plan[0], 0
    for want in plan:
        served = min(want, limit)
        lost += want - served
        limit = served + step
    return lost


print("jump rejected:", rejected([100, 1000, 1000, 1000]))
print("gradual rejected:", rejected([100, 200, 300, 400]))
