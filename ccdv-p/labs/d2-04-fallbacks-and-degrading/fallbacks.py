# Step 1: a refusal comes back as a normal answer, so check the stop reason yourself
def read(resp):
    if resp["stop_reason"] == "refusal":
        return "refused: " + str(resp["stop_details"]["category"])
    return "ok: " + resp["text"]


print(read({"stop_reason": "end_turn", "text": "hello"}))
print(read({"stop_reason": "refusal", "stop_details": {"category": "cyber"}}))


# Step 2: on a refusal, try the next model in the list
def fake(model):
    if model == "model-a":
        return {"stop_reason": "refusal", "stop_details": {"category": "cyber"}}
    return {"stop_reason": "end_turn", "text": "answer from " + model}


def on_refusal(models):
    for m in models:
        resp = fake(m)
        if resp["stop_reason"] != "refusal":
            break
    return read(resp)


print(on_refusal(["model-a", "model-b"]))
print(on_refusal(["model-a"]))


# Step 3: an overload is an error, not a refusal: you switch models yourself
DOWN = {"model-a"}


def call(model):
    if model in DOWN:
        raise RuntimeError("529 overloaded_error")
    return "answer from " + model


def switch(models):
    for m in models:
        try:
            return call(m)
        except RuntimeError:
            pass
    return None


print(switch(["model-a", "model-b"]))


# Step 4: when every model is down, degrade gracefully instead of crashing
QUEUE = []


def ask(models, prompt):
    answer = switch(models)
    if answer is None:
        QUEUE.append(prompt)
        return "queued, we will reply soon"
    return answer


print(ask(["model-a", "model-b"], "t1"))
DOWN.add("model-b")
print(ask(["model-a", "model-b"], "t2"))
print("waiting:", len(QUEUE))
