# Demo 1.6 - catch the most specific error first.
import sys
sys.path.insert(0, ".")
import anthropic
from claude_client import get_client

client = get_client("fixtures/errors.json").with_options(max_retries=0)
hi = [{"role": "user", "content": "Hi"}]

for i in range(5):
    try:
        client.messages.create(model="claude-opus-5-5", max_tokens=1024, messages=hi)
    except anthropic.BadRequestError as e:
        print(e.status_code, "BadRequestError -> fix the request")
    except anthropic.AuthenticationError as e:
        print(e.status_code, "AuthenticationError -> fix the key")
    except anthropic.RateLimitError as e:
        wait = e.response.headers["retry-after"]
        print(e.status_code, "RateLimitError -> wait", wait, "s, retry")
    except anthropic.OverloadedError as e:
        print(e.status_code, "OverloadedError -> back off, retry")
    except anthropic.InternalServerError as e:
        print(e.status_code, f"InternalServerError ({e.type}) -> retry")
