# Domain 4: Model Selection and Optimization

**Exam weight: 12%**
**Facts checked against exam guide v1.1** (effective 7 Dec 2026), last checked 19 Dec 2026.

This is the money and speed domain: pick the model and effort, cache a long prompt, batch big jobs, count tokens, do the cost maths. Prices change and the exam doesn't ask you to memorise them. It asks how the pieces relate: output costs more than input, a cache read is a fraction of normal input, a batch is half. The dollar figures below are worked examples at the rates in our course notes, for practising the sums. Look up current rates when you need them.

## Choosing a model

The Support Desk sends every message to the biggest model. The bill is huge and customers wait, and most messages are simple ("where is my order?"). That is sending a surgeon to put on a plaster.

A support team has a new hire for quick questions, a regular agent for most chats, a senior agent for tricky cases, and a specialist for the rarest problem. Claude has the same four levels: **Haiku, Sonnet, Opus and Fable**. Every choice trades capability, price and speed (how soon the answer starts), and a bigger model is more capable, costs more and is slower. You never get all three.

The line-up, in the words of our course notes:

- **Fable 5.2** for the most demanding reasoning and long agent work.
- **Opus 5.5**, the best place to start for most work.
- **Sonnet 5.5**, the best mix of speed and intelligence.
- **Haiku 5.5**, the fastest, built for high-volume jobs like sorting and routing.

All four have a very large context window, so window size isn't what separates them.

Matching jobs: classifying a message is Haiku, writing a normal reply is Sonnet, untangling a complicated dispute with several tools is Opus, and a rare, very hard investigation over a long history is Fable. The rule that ties it together: **start with the cheapest model that passes your tests, and move up only when the tests fail.**

In code, keep it boring:

```python
MODEL_FOR_JOB = {
    "sort":    "claude-haiku-5-5",
    "reply":   "claude-sonnet-5-5",
    "dispute": "claude-opus-5-5",
}

def pick_model(job):
    return MODEL_FOR_JOB.get(job, "claude-opus-5-5")   # unknown job: a safe default
```

Now only one place names models. The name is an exact string like `claude-opus-5-5`, and you never add a date to the end.

### Effort is the second dial

**Effort** tells Claude how hard to think before answering, and so how many tokens to spend. The levels are `low`, `medium`, `high`, `xhigh` and `max`, set inside `output_config`. Defaults differ by model: in our notes Opus 5.5 and Haiku 5.5 start at medium and Sonnet 5.5 and Fable 5.2 start at high. Don't leave it to chance. Use low for simple routes, high when answers must be careful, and max only when cost doesn't matter.

The two dials interact. A smaller model at higher effort can beat a bigger one at low effort on some jobs, and cost less, so test both. Judge cost per finished task, not per request: a cheap request that needs three retries isn't cheap.

### Fallbacks

Sometimes a model declines and the reply stops with `refusal`. A **server-side fallback** re-runs the same request on a backup model inside the same call. It needs a beta header and a `fallbacks` setting, and we haven't run it ourselves, so check the current docs for exact names. For busy times, your own code can send the request to the next model on a list.

The common mistakes: sending everything to the top model, leaving effort at the default without looking, and putting a date on the model name. A scenario gives you volume, speed and difficulty, and you pick the cheapest fit. "High volume" and "simple" point to Haiku, "long-running agent" points higher. If a mid-size model sounds shallow on a hard case, the cheap first test is to raise effort and measure.

## Prompt caching

The Support Desk system prompt holds the refund policy, the tone rules and fifty examples: three thousand tokens. Every customer message sends all of it again, and you pay for all of it again.

Picture a thick handbook that the agent rereads from page one for each customer. Caching puts in a bookmark, and the bookmarked part costs very little. Four words:

- A **prefix** is the start of your request that stays identical every time.
- A **cache breakpoint** is the marker at the end of it, written `cache_control`.
- A **cache write** is the first time, when Claude stores the prefix.
- A **cache read** is every later time, when it reuses the stored prefix. This is the cheap part.

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    system=[{
        "type": "text",
        "text": LONG_STEADY_POLICY_TEXT,
        "cache_control": {"type": "ephemeral"},     # the breakpoint
    }],
    messages=[{"role": "user", "content": customer_question}],   # changes every time
)
```

Everything up to the breakpoint is cached. The customer's question changes each time, so it goes after the breakpoint, in `messages`.

You can cache tools, system blocks, message text, images, documents, and tool use and tool result blocks, in the order tools, system, messages. Up to four breakpoints per request, and breakpoints cost nothing.

**Size.** A prefix must reach a minimum length, and on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 that minimum is 512 tokens. A shorter prompt is processed normally with no error, and the cache fields just show zero. Older models need more.

**Lifetime and price.** The cache lives five minutes by default, and every read refreshes the timer for free. Or choose one hour with `"ttl": "1h"`. A five-minute write costs 1.25 times the normal input price and an hour write costs 2 times. A read costs a small fraction: 0.05 of normal input on Opus 5.5 and Sonnet 5.5, 0.1 on Haiku 5.5.

Do the sum for a 3,000-token prefix on Opus 5.5 at the notes' rate of 4 dollars per million input tokens. Uncached it is 1.2 cents. The first request writes, at 1.5 cents. Each later read costs about 0.06 cents. Over a thousand requests, uncached comes to 12 dollars and cached to about 61 cents.

Which lifetime depends on the gap between requests that share the prefix. If customers write every few minutes, the five-minute cache stays warm by itself. If gaps run from five to sixty minutes, the one-hour option pays even though its write costs more. A second breakpoint at the end of the chat so far caches a growing conversation too, and longer lifetimes must come before shorter ones.

### The rule that trips everyone

Caching is an **exact prefix match**. Change one character before the breakpoint and everything after it misses.

- A change in tool definitions breaks tools, system and messages.
- Changing tool choice, or adding or removing an image, breaks only the messages. Tools and system stay cached.
- Editing the system text breaks the messages after it.

So nothing that changes may sit before the breakpoint: no timestamp, no user name, no random id. Break it on purpose by putting the current time at the top of the system prompt. Every request now writes a new entry and none is ever read, so you pay the write premium every time for nothing. Keep the prefix identical and move the time after the breakpoint.

To check, read the `usage` block: `cache_creation_input_tokens` is what you wrote and `cache_read_input_tokens` is what you reused. Reads stuck at zero mean something in the prefix is changing, or the prefix is too short.

## The Batch API

Every night the shop wants a short summary of all twenty thousand tickets from the day. Nobody is waiting for them, yet the code sends them one at a time at full price.

Dropping a big bag at the laundry is slower than washing one shirt at home, but it costs half. The **Message Batches API** takes a list of ordinary Messages requests, each with a `custom_id` you choose. You create the batch and get an id back, check the status until it says `ended`, then read the results. All usage is billed at **50 percent** of the normal price, input and output alike.

Limits: up to 100,000 requests or 256 MB per batch, whichever comes first. Most batches finish within an hour, and one that hasn't finished after 24 hours expires. Results stay available for 29 days. A request inside a batch can't stream.

```python
requests = [
    {"custom_id": f"ticket-{t.id}",
     "params": {"model": "claude-sonnet-5-5", "max_tokens": 300,
                "messages": [{"role": "user", "content": f"Summarise:\n{t.text}"}]}}
    for t in tickets
]
batch = client.messages.batches.create(requests=requests)

# later: poll once a minute is plenty, then
for item in client.messages.batches.results(batch.id):
    print(item.custom_id, item.result.type)
```

Each result has one of four types. **succeeded**: read the message. **errored**: a bad request needs fixing, while a server error is safe to retry. **canceled**. **expired**: it didn't finish in time, so submit it again. Results can come back in any order, so match on `custom_id`, never on position.

You can cancel a running batch (status `canceling`), list batches, and delete a finished one. Save results to your own storage in good time.

Use a batch when nobody is waiting: nightly summaries, evaluations, bulk sorting. Never for live chat. The savings stack with caching; choose the one-hour cache setting, since a batch can run longer than five minutes, and know that cache hits inside a batch are best effort. For the nightly job at 2,000 tokens in and 500 out per ticket, Opus 5.5 costs 360 dollars live and 180 in a batch.

## Token counting

A customer pastes a forty-page return policy into the chat. Will it fit? What will it cost? Guessing is how bills surprise you.

At the post office you weigh the parcel before you pay. The **count tokens** call is that scale, and the `usage` block on every reply is the receipt. The endpoint takes the same inputs as a normal request (even images and PDFs) and returns `input_tokens`. It doesn't run the model, it is free, and it has its own rate limit. Pass the model you plan to use, since counts are model-specific, and treat the number as an estimate.

```python
count = client.messages.count_tokens(
    model="claude-opus-5-5",
    system=LONG_STEADY_POLICY_TEXT,
    messages=[{"role": "user", "content": customer_question}],
)
print(count.input_tokens)
```

It refuses a few inputs: server tools like web search, the MCP connector, and images or documents given by a link or file reference (send those as base64 to count them). Newer models use a tokenizer that makes about 30 percent more tokens for the same text, so recount when you change models. And never use a tokenizer built for another company's model.

After the call, the `usage` block has the real numbers:

- `input_tokens`: only the part after your last breakpoint
- `cache_creation_input_tokens`: what was written to the cache
- `cache_read_input_tokens`: what was reused
- `output_tokens`: what Claude wrote

Total input is the first three added together. With 45 fresh, 0 written and 3,000 read, the request really held 3,045 input tokens.

That gives us a classic bug. A dashboard reads only `input_tokens`. With caching on it shows 45, and the team decides requests are tiny. The real input was 3,045. Add the cache fields.

Watch output tokens too. They cost more than input and include the thinking Claude does before it answers, so when a bill jumps, check output tokens first, then effort. Count before sending to guard the context limit. Read usage after, to bill and log.

## Cost and latency maths

The shop's boss asks what the Support Desk will cost each month. One formula covers it:

> cost = (fresh input x input rate + cache writes x write rate + cache reads x read rate + output x output rate) / 1,000,000, then halve it for a batch.

A hundred thousand chats a month on Sonnet 5.5, each with a 3,000-token cached prefix, 200 fresh tokens in and 300 out. At the notes' rates that is about 0.37 cents a chat, roughly 370 dollars a month. Without caching, about 940.

Now add routing from Domain 2. Say seven in ten chats are simple and go to Haiku. A Haiku chat costs about 0.02 cents, so 70,000 chats come to 14 dollars. The other 30,000 stay on Sonnet at 111 dollars. Total about 125 dollars. From 940 to 370 to 125, and the hard chats still get the strong model.

### Making it feel fast

Users feel the time to the first word and the time to the last. Streaming doesn't finish the answer sooner, but the first words appear at once, like bread arriving while the main dish cooks. Other speed-ups: a smaller model, lower effort, shorter output, and a cached prefix. Opus 5.5 also has a fast mode, faster output at a higher price, mentioned only so you recognise it.

Caching pays off when the prefix is long enough, reused within its lifetime, and identical. On Opus, one write plus one read costs 1.3 times the normal price against 2 times uncached, so the second request already wins.

One more trick: a cache entry dies after its lifetime, so the first customer of the morning pays for a full-price write. You can **pre-warm** it by sending one request before opening time with `max_tokens` set to zero. Claude stores your prefix, writes no answer and bills no output. Use it only when that first request matters, since the warm-up pays a write itself.

## Putting it together: Lab 4

The lab builds a cost calculator and a cache test. The calculator reads the four token counts from a usage object (zero when a cache field is missing), multiplies each by its rate, divides by a million, and halves the answer for a batch:

```python
def cost_of(usage, model, batch=False):
    p = PRICES[model]
    plain = usage.input_tokens
    written = getattr(usage, "cache_creation_input_tokens", 0) or 0
    read = getattr(usage, "cache_read_input_tokens", 0) or 0
    out = usage.output_tokens
    dollars = (plain * p["input"] + written * p["write"]
               + read * p["read"] + out * p["output"]) / 1_000_000
    return dollars * BATCH_DISCOUNT if batch else dollars
```

The cache test counts tokens first, then sends two requests with the same system prompt and prints the usage fields and both costs. Request one writes about 3,000 tokens and reads 0, so the "saving" is negative: you pay the write premium once. Request two reads about 3,000 at a fraction of the cost, and the test passes only if it really read from the cache.

The broken fixture behaves like a prompt with a timestamp in it. Request two writes again, reads nothing, and the test fails with a clear message. That is how you catch a cache that silently stopped working.

**Try it:** [Lab 4](../labs/lab4). Run `python python/cost_table.py` for the cost table, then `cache_test.py` and `cache_test.py cache_broken.json`. If you go live, make the system prompt at least 512 tokens and send the two requests less than five minutes apart.

---

## Check yourself

1. Usage shows `cache_creation_input_tokens` on every request and `cache_read_input_tokens` always zero. The system prompt starts with the current time. What's happening and what do you change?

<details><summary>Answer</summary>

The time makes every prefix different, so nothing can be reused and each request writes a new entry. Move the time after the breakpoint (into the user message) and keep the prefix identical.
</details>

2. A reply's usage says: input 45, cache creation 0, cache read 3,000, output 110. How many input tokens did the request really contain, and why isn't it 45?

<details><summary>Answer</summary>

3,045. Total input is `input_tokens` plus cache creation plus cache read. The plain `input_tokens` field counts only what came after the last breakpoint. Output tokens are separate.
</details>

3. Which of these belongs in a batch: (a) a live chat reply, (b) a nightly summary of yesterday's tickets, (c) a refund decision a customer is waiting on? Give one reason and one rule for reading the results.

<details><summary>Answer</summary>

(b). Nobody is waiting, so the half price is free money, while a batch can take an hour or more. Results can arrive in any order, so match each one to its request by `custom_id`, not by position.
</details>

---

Previous: [Domain 3](03-prompt-and-context-engineering.md) | Next: [Domain 5](05-evals-testing-and-debugging.md)
