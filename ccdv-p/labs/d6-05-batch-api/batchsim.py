# Step 1: build one request per ticket, each with its own custom_id
topics = ["refund", "login", "invoice", "refund", "shipping"]
requests = []
for i, topic in enumerate(topics):
    requests.append({"custom_id": "ticket-" + str(i), "topic": topic})
print("requests:", len(requests))

# Step 2: results arrive in any order, so match them by custom_id
done = {}
done["ticket-3"] = "succeeded"
done["ticket-0"] = "succeeded"
done["ticket-4"] = "expired"
done["ticket-1"] = "succeeded"
done["ticket-2"] = "errored"
for req in requests:
    print(req["custom_id"], done[req["custom_id"]])

# Step 3: only the expired and errored requests need a retry
retry = [cid for cid, kind in done.items() if kind != "succeeded"]
print("retry:", sorted(retry))

# Step 4: price 80000 tickets, 1000 tokens in and 100 out each, per million tokens
tickets = 80000
cost = tickets * 1000 / 1000000 * 2 + tickets * 100 / 1000000 * 10
print("sync", cost, "batch", cost * 0.5)
