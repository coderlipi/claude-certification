# Domain 2: Agents and Workflows

**Exam weight: 17%**
**Facts checked against exam guide v1.1** (effective 7 Dec 2026), last checked 19 Dec 2026.

A support bot is told to fix a refund. It calls the order tool, then calls it again, and again. Nobody told it when to stop, so it runs all night. In the morning the bill is huge and the customer has the same problem.

Freedom without a stop rule is expensive. This domain is about giving Claude as much freedom as the job needs and not an inch more.

## Workflow or agent?

The exam uses these two words precisely.

A **workflow** is a system where your code decides the steps and Claude fills in the work at each one. An **agent** is a system where Claude decides the steps, by choosing which tool to call next, until the job is done.

A vending machine and an intern. The machine follows a fixed path and never solves a new problem. The intern decides what to do next, handles odd requests, and needs watching. Looking up an order and writing one friendly sentence is a vending machine. Untangling a messy complaint with three problems at once is an intern.

If you know the steps ahead of time, build a workflow. If you can't, consider an agent. The rule the exam loves: **start with the simplest thing that works**. One call first, then a workflow, and an agent only when the job needs it, because agents cost more, run slower, and their mistakes pile up.

### The loop at the heart of every agent

Your code sends Claude the conversation and a list of tools. If Claude wants a tool, the stop reason is `tool_use` and the reply holds a `tool_use` block with a name and inputs. Your code runs the tool and sends the output back as a `tool_result`. Claude replies again. Round and round until it answers with `end_turn`.

```python
messages = [{"role": "user", "content": "Refund order 4521, it arrived broken."}]

for turn in range(8):                                   # a hard limit
    response = client.messages.create(
        model="claude-opus-5-5", max_tokens=2000,
        tools=TOOLS, messages=messages)
    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason != "tool_use":              # the stop condition
        break

    results = []
    for block in response.content:
        if block.type == "tool_use":
            output = run_tool(block.name, block.input)
            results.append({"type": "tool_result",
                            "tool_use_id": block.id, "content": output})
    messages.append({"role": "user", "content": results})
```

That is a whole agent. The `for turn in range(8)` is the line that would have saved us from the night-shift disaster.

A good agent stops in one of four ways: Claude finishes (`end_turn`), your turn limit is reached, your budget or time runs out, or your own code stops it because a safety check failed or a human must step in. Watch `max_tokens` (cut off) and `refusal` (declined) too.

Loop "while it says tool_use" with no limit and a tool that keeps failing makes Claude try forever. Set a maximum number of turns and a clear message when it is hit, so a human can look. On the exam, the answer is nearly always the simplest design that does the job, with a limit.

## Routing

The Support Desk gets three kinds of messages: "where is my order", "I want my money back", and everything else. One giant prompt for all three gets long and confusing.

Think of a hospital front desk. The person there treats nobody, just asks a quick question and points you to the right department. **Routing** is a workflow where one step classifies the input and your code sends it to a specialised step based on the label. Sorting is easy work, so the router can be a small, cheap model (Haiku, say) while the specialists use something stronger.

```python
LABELS = ["order", "refund", "other"]

def route(message):
    r = client.messages.create(
        model="claude-haiku-5-5", max_tokens=20,
        system="Reply with exactly one word from: order, refund, other.",
        messages=[{"role": "user", "content": message}])
    label = next(b.text for b in r.content if b.type == "text").strip().lower()
    return label if label in LABELS else "other"     # the fallback matters

handlers = {"order": handle_order, "refund": handle_refund, "other": handle_other}
reply = handlers[route(message)](message)
```

Notice the fallback to `other`. If the router answers "I think this is probably about an order" instead of one word, a bare lookup finds nothing and the code crashes. Keep the fallback, and send anything the router is unsure about to a human. Wrong routing is worse than slow routing.

A neighbour is **prompt chaining**: fixed steps where each call works on the output of the one before (draft the reply, check the tone, translate it), with an optional plain code check between steps. It trades a little speed for accuracy, because each step has one small job.

Different inputs with clear categories: routing. If the categories can't be known ahead, think orchestrator and workers.

## Parallelization

A customer sends a long complaint. You want a summary, the mood, and whether it mentions a legal threat. One after another, each takes three seconds and the customer waits nine. None of the three needs the others, so why queue?

**Parallelization** is a workflow where several calls run at the same time and your code collects the results. Two flavours:

- **Sectioning:** split one job into different independent parts.
- **Voting:** run the same job several times and compare the answers.

```python
import asyncio
aclient = anthropic.AsyncAnthropic()

async def ask(question, text):
    r = await aclient.messages.create(
        model="claude-sonnet-5-5", max_tokens=300,
        messages=[{"role": "user", "content": f"{question}\n\n{text}"}])
    return next(b.text for b in r.content if b.type == "text")

summary, mood, legal = await asyncio.gather(
    ask("Summarise in two lines.", complaint),
    ask("What is the customer's mood?", complaint),
    ask("Does this mention a legal threat? yes or no.", complaint),
)
```

Wall time is about the slowest call, not the sum (TypeScript uses `Promise.all`).

Voting suits cases where a wrong answer is costly. Ask three separate reviewers whether a refund request is genuine. Two or three say yes: go ahead. They split: send it to a human. You pay three times as much and buy confidence.

Break it: run a job in parallel when step two needs the answer from step one, like a reply that must quote the mood. The pieces aren't independent, so you wait anyway. And ten calls at once is ten times the rate-limit pressure.

## Orchestrator-workers

A customer writes: "my order 4521 arrived broken, I was charged twice, and I want to change my address." Three jobs, and you only find out by reading the message. The next customer might have one problem, or five.

Think of a head chef who reads the order, decides which dishes are needed, hands each to a cook, and checks the plate. In **orchestrator-workers**, one Claude call (the orchestrator) plans the sub-jobs at run time, workers do each one, and the orchestrator combines the results.

How is that different from parallelization? There, *you* chose the pieces when you wrote the code. Here the *model* chooses them from the input, so the list differs every time. That is the exam answer in a sentence.

In code: the orchestrator returns a list of jobs as JSON, you loop over it and hand each job to a worker (a plain function, a small agent, or a subagent), and one more call gathers the results. The number of workers comes from the plan, not from your code. Each worker sees only what it needs.

A vague instruction can make the orchestrator invent twenty tiny jobs or the same job twice. Cap the number of jobs and check the plan before any worker starts. If the pieces are always the same, skip this design, because it is the most expensive workflow. Phrases like "sub-tasks can't be predicted" or "research across several sources" point here.

## Evaluator-optimizer

Drafts for angry customers are often too stiff, forget to say sorry, or promise something that can't be given. A human editor would say "warmer, shorter, remove that promise" and the writer would try again. Two Claude calls can play that pair.

In **evaluator-optimizer**, one call generates, another (the evaluator) checks the draft against clear rules and gives feedback, and the generator improves. It works only with clear criteria the evaluator can check ("says sorry in the first sentence, under fifty words, no promises"; "make it good" fails) and feedback the writer can act on.

```python
draft = write(ticket)
for round_number in range(3):                 # hard limit
    verdict = evaluate(draft)                 # {"pass": bool, "notes": "..."}
    if verdict["pass"]:
        break
    draft = write(ticket, notes=verdict["notes"])
send(draft)                                   # the best we have
```

The limit matters: with an impossible rule and no limit, the evaluator never passes and every round costs money. A second guard is to stop when the last two drafts barely changed. A *different* model as judge can also be less biased toward its own writing. "Iterative refinement" and "quality bar" point here, and the test is whether clear criteria exist.

## The Agent SDK

Our hand-written loop works, but a real agent also needs file tools, a shell, search, permission checks and more. The **Claude Agent SDK** gives you the engine behind Claude Code as a library (`pip install claude-agent-sdk` or `npm install @anthropic-ai/claude-agent-sdk`). The main function is `query`: prompt plus options, and it streams back messages as the agent works. Built-in tools like Read, Grep, Glob, Edit, Write and Bash come ready to use.

```python
from claude_agent_sdk import query, ClaudeAgentOptions

options = ClaudeAgentOptions(allowed_tools=["Read", "Grep"], max_turns=10)

async for message in query(prompt="Find where refunds are validated.", options=options):
    ...   # assistant messages hold Claude's text and tool calls; the last is a result message
```

No loop to write. But here is a trap the exam likes. **`allowed_tools` does not limit Claude to those tools.** It only lists which tools are approved without asking. Other tools still exist, and a call to one falls through to the permission mode. To remove a tool completely, put it in `disallowed_tools`. To lock an agent down, pair an allowed list with the "don't ask" permission mode.

How did it end? The last message is a result message, and its subtype says: `success`, `error_max_turns`, `error_max_budget_usd`, `error_during_execution`, and a few more. Check it before you trust the answer, as you check `stop_reason` on a plain call.

### Subagents

A **subagent** is a separate agent your main agent starts for one focused job. It gets a fresh context, so the files it reads never clutter the main conversation, and only its final message comes back. You define each with a description (Claude reads it to decide when to use it), a prompt and a list of tools. The main agent needs the `Agent` tool in its allowed list to start one (older docs call it `Task`). Python uses `AgentDefinition`.

The reasons to use them are context isolation, parallel work, and tool limits (a policy checker that can only read can never change anything). The cost is real too: Claude decides how many to start, so cap them with a turn limit and a spend limit.

Break it: define a subagent but forget to allow the `Agent` tool. The main agent never delegates, just does the work itself, and you wonder why your subagent never runs.

## Hooks

You told the agent in its prompt: never refund more than 100 dollars. Most of the time it obeys, but a prompt is a request, not a lock. A clever customer or a confused model can still get a 250 dollar refund through.

Think of the scanner at an airport gate, which checks every bag however politely you ask. A **hook** is your own function that the SDK runs at a set moment, such as before a tool runs or after it finishes. It can allow the call, block it, or change it.

Two hook names carry the exam. **PreToolUse** runs before a tool and is the one that can *deny* the call, your gate. **PostToolUse** runs after, with the result, and suits logging and auditing. There are more (PostToolUseFailure, Stop, SubagentStart and SubagentStop, UserPromptSubmit, PermissionRequest), and Python supports fewer than TypeScript, so check the docs for the event you need.

```python
from claude_agent_sdk import ClaudeAgentOptions, HookMatcher

async def refund_gate(input_data, tool_use_id, context):
    if input_data["tool_input"]["amount"] > 100:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Refunds over 100 dollars need a manager."}}
    return {}                                   # empty object: carry on

options = ClaudeAgentOptions(hooks={
    "PreToolUse": [HookMatcher(matcher="process_refund", hooks=[refund_gate])]})
```

The `matcher` matches the tool *name*. Register it against the wrong name (`refund` instead of `process_refund`) and your hook never fires, and the big refund goes straight through. If the tool comes from an MCP server, its name carries a prefix such as `mcp__desk__process_refund`, so match that. Test every hook with a call you expect it to block.

Why is a hook stronger than a permission setting? Order. The SDK checks hooks first, before deny rules, permission modes and allow rules. A hook that returns deny blocks the call even in bypass-permissions mode, and it also runs for calls that were already auto-approved, which the `can_use_tool` callback never sees.

Claude is told why it was denied, so give a reason it can act on. "Refunds over 100 dollars need a manager" lets it refund less or ask for a human. A bare "no" leaves it guessing.

## Human in the loop

Some mistakes can't be undone: a sent email, a deleted record, money that has left the account. When a mistake is costly, the answer is not a smarter agent but a human pressing approve first. Think of a cashier and a manager key: normal sales go through, but a big refund stops the till. That pause is an **approval gate**.

The SDK's **permission modes** set the baseline:

- `default`: asks when a call needs approval
- `acceptEdits`: auto-approves file edits
- `dontAsk`: turns any prompt into a denial, good for headless agents
- `plan`: Claude explores and plans before changing anything
- `auto`: a classifier model reviews actions
- `bypassPermissions`: turns most prompts off, for use inside a sealed sandbox only

When a call needs a human, the `can_use_tool` callback is where you ask. It receives the tool name and input and returns allow or deny. Allow can carry changed input, and deny carries a message Claude sees.

Now the favourite trap. The callback only runs when nothing earlier has decided. If a tool is in the allowed list, or the mode approves it, the callback is never called and your check is silently skipped. So don't list a gated tool as allowed. And for a rule that must cover every call, use a PreToolUse hook, which always runs.

If the person takes hours to answer, a PreToolUse hook can return a **defer** decision. The turn ends with stop reason `tool_deferred`, your app saves the session, and you resume the call when the human answers.

When should an agent stop and hand over? When the request is outside what it may do, when a safety check blocked a step and there is no safe alternative, when it is unsure and a wrong guess is costly, or when the same step has failed twice. A good handover says what was asked, what was tried, and what is needed next. Tell the agent that a block is information, not an obstacle: one that never escalates will try workarounds, like many small refunds that each pass the limit.

## Putting it together: Lab 2

The lab builds the Support Desk refund agent: two tools (`lookup_order`, `process_refund`), a manual tool-use loop with a turn limit of eight, and a guard (`guard.py`) that runs before every tool call. The guard is plain code with no model in it, so nobody can talk it out of its job. It checks that the order exists, that the customer is verified, and that the amount is at most 100 dollars.

When the guard blocks, the loop doesn't run the tool. It sends back a `tool_result` marked as an error, with the reason, so Claude can read it and change its plan. In the first scenario Claude asks for a 250 dollar refund, is blocked, then asks for 80, which goes through. In the second, Sam isn't verified, and even a small 60 dollar refund is blocked, for a different reason.

Then run it with `--no-guard`. The 250 dollar refund goes straight through, then Claude refunds 80 more, and the customer has received 330 dollars on a 250 dollar order. That is the whole case for hooks in one terminal.

**Try it:** [Lab 2](../labs/lab2). In fixture mode Claude's replies are scripted, so it is free, while the loop and guard are real. `python/sdk_hook_example.py` shows the same guard as an Agent SDK PreToolUse hook. It is reference code and needs a live session to run.

---

## Check yourself

1. A refund tool is listed in `allowed_tools`, and you wrote a `can_use_tool` callback that asks a manager for large refunds. The managers say they are never asked. Why, and what are two ways to fix it?

<details><summary>Answer</summary>

Tools in the allowed list are approved before the callback runs, so the callback is skipped. Remove the tool from the allowed list, or enforce the rule in a PreToolUse hook, which runs first and always.
</details>

2. Your orders can contain between one and six separate problems, and you only learn which by reading the message. Parallelization or orchestrator-workers? Say what the deciding word is.

<details><summary>Answer</summary>

Orchestrator-workers. The pieces are decided at run time from the input. In parallelization you decide the pieces when you write the code.
</details>

3. Your evaluator-optimizer loop sometimes runs long and costs a lot because the evaluator keeps failing a draft. Name two protections.

<details><summary>Answer</summary>

A hard limit on rounds (three, say), and a stop-on-no-progress rule that ends the loop when two drafts barely change. Also check that the evaluator's criteria are achievable at all.
</details>

---

Previous: [Domain 1](01-applications-and-integration.md) | Next: [Domain 3: Prompt and Context Engineering](03-prompt-and-context-engineering.md)
