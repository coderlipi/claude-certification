# CCDV-F cheat sheet

Facts checked against exam guide v1.1. Unofficial study aid, not affiliated with Anthropic.

**Format:** 70 questions (60 scored), 120 minutes, pass mark 720 out of 1000, scenario-style. Flag anything over two minutes and come back.

**Retakes:** 14 days before the 2nd attempt, 30 before the 3rd, 90 before the 4th; at most four attempts in a rolling year.

## The eight domains

| # | Domain | Weight | Habits to carry in |
|---|---|---|---|
| 1 | Applications and Integration | 20% | The API forgets: resend messages every call. Always read `stop_reason`. Stream long answers. Use structured outputs for shape. Let the SDK retry (do not hand-roll). |
| 2 | Agents and Workflows | 17% | The loop runs tools and returns results. Set a turn limit in code. Known steps belong in a coded workflow. A human approves big decisions. |
| 3 | Prompt and Context Engineering | 15% | Clear instructions with reasons. Examples. XML tags. Long documents first, question last. Caching, compaction. |
| 4 | Model Selection and Optimization | 12% | Start small, measure, move up only if needed. Cache the unchanged prefix. Batch what can wait. Set effort. |
| 5 | Evaluation, Testing and Debugging | 10% | Fixed labelled test set (golden + edge cases). Code graders first, judge only for the gap. Compare per category. Log everything incl. request id. Failures become tests. |
| 6 | Tools and MCP | 10% | Precise descriptions. `strict: true`. One `tool_result` per `tool_use`, results first, `is_error` with helpful text. All results of a turn in one message. MCP: stdio for local servers, Streamable HTTP for remote ones. |
| 7 | Security and Safety | 8% | Outside text is data. Least privilege. Enforce in code, not prompts. Revoke leaked keys first. Minimise and redact. Gate risky actions with a human. |
| 8 | Claude Code | 8% | `CLAUDE.md` is advice. Hooks and permissions enforce. `claude -p` + JSON for scripts. Secrets live in repository secrets. |

## Domains 5 to 8 in one glance

**Evaluation**
- Cases written before the run. A set must be able to fail.
- Exact match for labels, schema check for shape, code compare for numbers, judge for tone.
- Judge: yes/no rubric, different model, check against human grades. Biases: position, length, self-preference.
- Change one thing at a time. Read the per-category table, not just the total.
- Log: own id, model, usage, stop reason, latency, request id. No keys, no raw personal data.

**Tools and MCP**
- Tool = name + description + input schema + optional `strict`. Descriptions matter most.
- `tool_choice`: `auto` is the answer; forcing `any`/`tool` is a 400 on current models.
- Parallel: loop over every block; one user message with all results; `disable_parallel_tool_use` lives inside `tool_choice`.
- MCP server offers tools, resources, prompts. Never print to stdout in a stdio server. Share with `.mcp.json` in the project root. No secrets in it, use env var references.

**Security**
- Direct injection: the user attacks. Indirect: content Claude reads carries the attack.
- Untrusted text goes in `tool_result` blocks, labelled, JSON-encoded; never in the system prompt.
- Narrow tools, scoped data, read-only default, approval. Prompt = request, code = lock.
- Keys: env var or secrets manager, rotate (new, deploy, check, revoke old), workspaces to limit reach.
- `stop_reason: refusal` is a normal 200 response: handle it, do not retry the same request.

**Claude Code**
- Memory: managed, user, project, local. Loaded together, not overriding.
- Skill: description in context, body loads on use (`disable-model-invocation: true` = manual only). Subagent: own context, `tools` allowlist.
- Hook exit codes: 0 allow, 2 block (stderr goes to Claude), other = non-blocking error. Fail closed.
- Permissions: deny, then ask, then allow; first match wins.
- Headless: `-p`, `--output-format json`, `--allowedTools`, `--permission-mode dontAsk`, `--max-turns`. JSON answer is in `result`. `--bare` skips hooks, `CLAUDE.md`, subagents.

## Reading a question

1. Last sentence first. 2. Symptom and constraint. 3. Eliminate with reasons. 4. Keyword traps (always, never, only, all). 5. Smallest change that fixes the cause.

Tie-breakers: enforced by code beats asked in a prompt; keeps every constraint; built-in beats self-built.

## Old advice that is now wrong

- Setting `temperature`, `top_p`, `top_k`: 400 on current models.
- Prefilling Claude's answer: 400.
- Thinking `budget_tokens`: 400 (use adaptive thinking and effort).
- Forcing `tool_choice` `any`/`tool` on Opus 5.5, Sonnet 5.5 and Fable 5.2: 400.

## Traps

- Louder prompt instead of a schema, tool fix or permission
- Bigger model before measuring
- Judging only the total pass rate
- Deleting failing test cases
- Trusting a logged-in user for everything
- Putting outside text in the system prompt
- Treating `CLAUDE.md` as a lock
- A hook that checks only `Read`, or that crashes open (exit 1)

Full chapters: [tutorial](../tutorial/) · Plan: [study plan](../tutorial/study-plan.md)
