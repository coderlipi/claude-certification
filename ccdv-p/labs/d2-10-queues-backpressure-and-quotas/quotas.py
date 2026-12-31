# Step 1: which limit bites first? (example numbers, check the docs)
LIMITS = {"rpm": 10000, "itpm": 5000000, "otpm": 1000000}

def binding(rpm, uncached_in, out):
    need = {"rpm": rpm, "itpm": rpm * uncached_in, "otpm": rpm * out}
    use = {k: need[k] / LIMITS[k] for k in LIMITS}
    return max(use, key=use.get), use


# Step 2: one bucket of tokens for each customer
class Bucket:
    def __init__(self, per_min):
        self.level = per_min

    def take(self, n):
        if self.level >= n:
            self.level -= n
            return True
        return False


# Step 3: a customer over its share gets a 429, not a long wait
tenants = {"acme": Bucket(300000), "globex": Bucket(100000)}

def handle(name, tokens):
    if tenants[name].take(tokens):
        return "send"
    return "429, retry later"


# Step 4: first the math, then a noisy customer
worst, use = binding(6000, 600, 250)
print("bites first:", worst, round(use[worst] * 100), "percent")
worst, use = binding(6000, 0, 250)
print("after caching it all:", worst)
for n in range(5):
    print("acme call", n + 1, "->", handle("acme", 100000))
print("globex call 1 ->", handle("globex", 50000))
