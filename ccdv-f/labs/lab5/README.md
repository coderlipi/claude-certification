# Lab 5: a 30-case eval harness (Support Desk)

Runs 30 Support Desk test cases against two prompt versions and prints a pass rate per category plus the regressions.

- `fixtures/testset.json` 30 cases in 5 categories (order_status, refund, escalation, edge, tone)
- `fixtures/replies_v1.json`, `replies_v2.json` saved support replies (fixture mode)
- `fixtures/judge_v1.json`, `judge_v2.json` saved judge replies (fixture mode)
- Graders: schema check, exact match on the action (code), and one LLM judge with a yes/no rubric (tone cases)

Run (fixture mode, no key, no cost):

    # Python (from labs/lab5)
    $env:LAB_MODE = "fixture"; python python/eval_harness.py
    # TypeScript (Node 22.18+ runs .ts directly)
    cd typescript; $env:LAB_MODE = "fixture"; node eval_harness.ts

Live mode: remove LAB_MODE, sign in (`ant auth login`) or set ANTHROPIC_API_KEY, `npm i @anthropic-ai/sdk` for TypeScript.
The exit code is 1 when a regression is found, so a build can stop on it.
