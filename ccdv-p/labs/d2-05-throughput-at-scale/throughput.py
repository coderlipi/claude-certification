# Step 1: cache cost in token units: fresh 1x, cache write 1.25x, cache read 0.1x
def cost(fresh, write, read):
    return fresh + 1.25 * write + 0.1 * read


print("first:", cost(0, 10000, 0))
print("later:", cost(0, 0, 10000))


# Step 2: a batch is half price, and results come back in any order
print("batch price:", 0.5 * cost(10000, 0, 0))
requests = ["t1", "t2", "t3"]
results = [
    {"custom_id": "t3", "type": "succeeded"},
    {"custom_id": "t1", "type": "succeeded"},
    {"custom_id": "t2", "type": "errored"},
]
by_id = {r["custom_id"]: r["type"] for r in results}
for r in requests:
    print(r, by_id[r])


# Step 3: poll until the batch has ended
status = ["in_progress", "in_progress", "ended"]
polls = 0
while True:
    s = status[polls]
    polls += 1
    if s == "ended":
        break
print("polls:", polls)


# Step 4: count tokens before sending, and split a big job into batches
def count(text):
    return len(text.split())


print("fits:", count("one two three") <= 5)
print("batches needed:", -(-250000 // 100000))
