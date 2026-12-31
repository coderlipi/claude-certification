# Step 1: the SDK's retry rule, as the docs state it
RETRY_STATUSES = (408, 409, 429)


def should_retry(status):
    return status in RETRY_STATUSES or status >= 500


# Step 2: a call with at most two retries and a doubling wait
def call_with_retries(server, max_retries=2):
    waits = []
    for attempt in range(max_retries + 1):
        status = server(attempt + 1)
        if status == 200 or not should_retry(status):
            return status, waits
        if attempt < max_retries:
            waits.append(min(0.5 * 2 ** attempt, 8))
    return status, waits


# Step 3: recovers, gives up, and does not retry a bad request
print(call_with_retries(lambda n: 529 if n < 3 else 200))
print(call_with_retries(lambda n: 529))
print(call_with_retries(lambda n: 400))

# Step 4: a stream that dies after the 200: nothing retries it, we keep the text
CHUNKS = ["The answer ", "has three ", "parts: one, ", None]


def stream():
    text = ""
    for c in CHUNKS:
        if c is None:
            return "error", text
        text += c
    return "done", text


state, text = stream()
print(state, repr(text))
print("resume after:", repr(text[-12:]))
