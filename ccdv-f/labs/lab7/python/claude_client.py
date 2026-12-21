"""Shared lab helper. get_client(fixtures="path/to/fixtures.json")

LAB_MODE=fixture -> no key, no cost: a fake server replays the saved replies in order (the last one repeats).
  fixtures.json is a list. Each item is either
    a normal Messages API response object, or
    {"_status": 429, "_headers": {"retry-after": "1"}, "_body": {...error body...}}  (to test errors), or
    {"_sse": "event: message_start\\ndata: {...}\\n\\n..."}                       (a streamed reply as server-sent events)
Any other mode -> the real API (key from ANTHROPIC_API_KEY, or `ant auth login`).
Every request the code sends is saved in client.sent (list of dicts) so labs can show/verify what was sent.
"""
import json
import os
from pathlib import Path

import anthropic


def get_client(fixtures: str | None = None) -> anthropic.Anthropic:
    if os.environ.get("LAB_MODE") != "fixture":
        return anthropic.Anthropic()
    import httpx2

    replies = json.loads(Path(fixtures).read_text(encoding="utf-8"))
    sent: list = []
    state = {"i": 0}

    def fake_server(request: httpx2.Request) -> httpx2.Response:
        try:
            sent.append(json.loads(request.content or b"{}"))
        except Exception:
            sent.append({})
        item = replies[min(state["i"], len(replies) - 1)]
        state["i"] += 1
        if "_sse" in item:
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, content=item["_sse"].encode())
        if "_status" in item:
            return httpx2.Response(item["_status"], headers=item.get("_headers", {}), json=item.get("_body", {}))
        return httpx2.Response(200, json=item)

    client = anthropic.Anthropic(
        api_key="fixture-mode-not-a-real-key",
        http_client=anthropic.DefaultHttpxClient(transport=httpx2.MockTransport(fake_server)),
    )
    client.sent = sent  # type: ignore[attr-defined]
    return client
