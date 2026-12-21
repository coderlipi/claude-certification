# Lab 1 - a small helper: try again when the API says "wait".
import random
import time

import anthropic

# Step 1: which failures are worth a second try?
RETRY_STATUS = {429, 500, 529}


# Step 2: how long should we wait before the next try?
def wait_time(error, attempt):
    server_says = error.response.headers.get("retry-after")
    if server_says:
        return float(server_says)  # believe the server
    # no hint: back off 0.5s, 1s, 2s, 4s ... plus a little jitter
    return min(8, 0.5 * 2**attempt) + random.uniform(0, 0.25)


# Step 3: call, and on a retryable failure wait, then call again
def with_retries(make_call, max_attempts=4):
    for attempt in range(max_attempts):
        try:
            return make_call()
        except anthropic.APIStatusError as error:
            last_try = attempt == max_attempts - 1
            if error.status_code not in RETRY_STATUS or last_try:
                raise  # not worth retrying, or out of tries
            pause = wait_time(error, attempt)
            print(f"  [try {attempt + 1}] {error.status_code}"
                  f" {error.type}. Waiting {pause:.1f}s ...")
            time.sleep(pause)
