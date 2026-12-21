# Lab 4 - Cost calculator and cache test

Build a small cost calculator from usage objects and a price table, then run a cache test that shows
cache_creation vs cache_read tokens and the dollars saved.

## Files
- python/prices.py, cost_calc.py, cost_table.py, cache_test.py
- typescript/prices.ts, costCalc.ts, cacheTest.ts (Node 22.6+ runs .ts files directly)
- fixtures/cache_test.json (healthy: request 2 reads the cache), fixtures/cache_broken.json (request 2 misses)

## Run in fixture mode (free, no key)
```powershell
$env:LAB_MODE = "fixture"
python python/cost_table.py
python python/cache_test.py
python python/cache_test.py cache_broken.json   # fails on purpose
node typescript/cacheTest.ts
```

## Go live
Remove LAB_MODE and sign in (ant auth login, or set ANTHROPIC_API_KEY). For a real cache hit the system prompt
must be at least 512 tokens on claude-opus-5-5, and the two requests must start less than 5 minutes apart.
For TypeScript run `npm install @anthropic-ai/sdk` first.
