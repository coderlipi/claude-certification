# Step 1: group spans by conversation and sort by start time to read one transcript
SPANS = [("c1", 3, "tool_result"), ("c1", 1, "user_message"), ("c2", 2, "user_message"), ("c1", 2, "model_request")]
print("conversations:", len({conv for conv, start, name in SPANS}))
print([name for conv, start, name in sorted(SPANS, key=lambda s: s[1]) if conv == "c1"])


# Step 2: keeping 1 trace in 100 at random loses the rare bug
TRACES = [{"id": i, "error": i in (137, 842)} for i in range(1000)]
head = [t for t in TRACES if t["id"] % 100 == 0]
print("head sample:", len(head), "errors kept:", sum(t["error"] for t in head))


# Step 3: keep every error, and still sample the rest
keep = [t for t in TRACES if t["error"] or t["id"] % 100 == 0]
print("error-biased:", len(keep), "errors kept:", sum(t["error"] for t in keep))


# Step 4: content is capped, and a flag tells you it was cut
SPAN = {"content": "a" * 10}
CAP = 4
print("kept:", len(SPAN["content"][:CAP]), "truncated:", len(SPAN["content"]) > CAP)
