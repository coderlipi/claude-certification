# Lab 1 - Support chat API with retries and streaming

The Support Desk chat grows up: it keeps the conversation, streams the reply, waits and retries on 429 and 529, and ends with a structured ticket summary.

## Files (Python in `python/`, TypeScript in `typescript/`)
- `claude_client.py` / `claudeClient.ts` - fixture or real client (fixtures replay saved replies in order)
- `fixtures/lab1.json` - 429 then a streamed reply, 529 then a streamed reply, then a structured summary
- `fixtures/lab1_down.json` - every call fails with 529 (to see the "give up" path)
- `retry_helper.py` / `retryHelper.ts` - wait for retry-after, else exponential backoff with jitter
- `support_chat.py` / `supportChat.ts` - the lab
- `python/demos/` - three small demos for chapters 1.3, 1.4, 1.6

## Run in fixture mode (free, no key)
```powershell
cd python
$env:LAB_MODE = "fixture"
python support_chat.py
$env:LAB_FIXTURE = "fixtures/lab1_down.json"; python support_chat.py   # the give-up path
```
TypeScript (Node 22.6 or newer):
```powershell
cd typescript
npm install
$env:LAB_MODE = "fixture"
node supportChat.ts
```
Go live: remove `LAB_MODE`, sign in with `ant auth login` (or set `ANTHROPIC_API_KEY`), run again.

## Exercises
1. Turn the SDK's own retries on (`max_retries=4`) and delete `with_retries`. What do you lose?
2. Add `stop_sequences=["END"]` and print `reply.stop_sequence`.
3. Make `summarize` retry once with a larger `max_tokens` when `stop_reason` is `max_tokens`.
