"""Lab helper: gives every lab a ready-to-use client.

Two modes, chosen by the LAB_MODE environment variable:
  LAB_MODE=fixture  -> no key, no cost. A saved response (fixtures/hello.json) is returned by a fake server.
  (anything else)   -> the real API. Your key comes from ANTHROPIC_API_KEY (or `ant auth login`).
"""
import json
import os
from pathlib import Path

import anthropic


def get_client() -> anthropic.Anthropic:
    if os.environ.get("LAB_MODE") == "fixture":
        import httpx2

        saved = json.loads((Path(__file__).parent / "fixtures" / "hello.json").read_text(encoding="utf-8"))

        def fake_server(request: httpx2.Request) -> httpx2.Response:
            return httpx2.Response(200, json=saved)

        return anthropic.Anthropic(
            api_key="fixture-mode-not-a-real-key",
            http_client=anthropic.DefaultHttpxClient(transport=httpx2.MockTransport(fake_server)),
        )
    return anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from your environment
