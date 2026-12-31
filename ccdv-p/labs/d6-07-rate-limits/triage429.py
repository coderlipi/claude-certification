# Step 1: decide what to do with an error, from its status and error code
def decide(status, code, retry_after):
    if status == 429 and code == "enforced_spend_limit_reached":
        return "stop and alert a human"
    if status == 429 and code == "ramp_limit_exceeded":
        return "wait " + str(retry_after) + "s, then ramp slower"
    if status == 429:
        return "wait " + str(retry_after) + "s, retry"
    if status == 400:
        return "fix the request"
    return "retry with backoff"

# Step 2: try four real situations
print("month end:", decide(429, "enforced_spend_limit_reached", None))
print("sudden jump:", decide(429, "ramp_limit_exceeded", 12))
print("plain limit:", decide(429, None, 5))
print("own cap:", decide(400, None, None))

# Step 3: only uncached input counts toward ITPM, so caching stretches the limit
limit = 2000000
hit_rate = 0.8
print("effective input per minute:", round(limit / (1 - hit_rate)))

# Step 4: raise traffic one step per minute, from a low start
rate = 100
target = 400
step = 100
minutes = 0
while rate < target:
    rate = rate + step
    minutes = minutes + 1
print("minutes to reach", target, ":", minutes)
