# Start here: the exam, and the four things you need before Domain 1

**Exam weight:** none of its own (this is groundwork for all eight domains)
**Facts checked against exam guide v1.1** (effective 7 Dec 2026), last checked 19 Dec 2026.

Before any code, let's agree on what we are preparing for. Then we spend a little while on the ground floor: calling Claude, tokens, JSON and getting a laptop ready. Everything later stands on these.

## The kind of problem this exam cares about

Here is a situation, and I'd like you to think about it for a minute before reading on.

You build a small Support Desk for an online shop. Your website asks Claude for an order status, and your code expects data it can read: a status and a date. Most of the time that works. Then an audit shows that three replies in every hundred come back as a friendly sentence ("Sure! Your order shipped on December 20.") instead of data. Your website crashes on those three.

How do you fix it?

Most people reach for a louder prompt. Capital letters, "return ONLY the data, please". That helps a bit, but it is like telling a new hire to always fill in the form correctly. "Nearly always" is not "always".

The stronger answer has three parts:

1. Give Claude a **schema**, so the shape of the reply is fixed.
2. **Check** the reply in your own code.
3. **Retry** when the check fails.

That answer isn't about clever wording. It is about designing a system that stays safe when the model misbehaves. If you keep one idea from this repo, keep that one. We build this exact fix in Domain 1, and the same instinct (don't hope, check) comes back in agents, security and evals.

## The exam in one page

- **Who can take it.** Exams are open to people who work at an organisation in the Claude Partner Network. Joining that network is free.
- **How you book.** Through Pearson VUE, either online or at a test centre.
- **Format.** 70 questions, of which 60 are scored. 120 minutes. The pass mark is 720 out of 1000.
- **Fee.** 125 US dollars per attempt.
- **If you fail.** You wait 14 days before the second try, then 30 days, then 90 days. At most four attempts in a rolling year.

About the "60 of 70": ten questions don't count and you can't tell which ones. So don't brood over a strange question, it may not even be scored. Answer everything as if it counts.

## The eight domains and what they weigh

The guide changed on 7 December 2026, and the weights moved quite a bit. A lot of older videos and blog posts still teach the old numbers, so be careful with anything dated before that.

| Domain | Weight | Chapter in this repo |
|---|---|---|
| 1. Applications and Integration | 20% | [01](01-applications-and-integration.md) |
| 2. Agents and Workflows | 17% | [02](02-agents-and-workflows.md) |
| 3. Prompt and Context Engineering | 15% | [03](03-prompt-and-context-engineering.md) |
| 4. Model Selection and Optimization | 12% | [04](04-model-selection-and-optimization.md) |
| 5. Eval, Testing and Debugging | 10% | [05](05-evals-testing-and-debugging.md) |
| 6. Tools and MCP | 10% | [06](06-tools-and-mcp.md) |
| 7. Security and Safety | 8% | [07](07-security-and-safety.md) |
| 8. Claude Code | 8% | [08](08-claude-code.md) |

Two jumps matter. Eval, Testing and Debugging went from under 3 percent to 10, and Claude Code from about 3 percent to 8. If you studied an older plan and skipped those, repair that first.

The first four rows add up to 64 percent of the exam, which is why those chapters come first.

## How to use these chapters

Read a chapter, then do the lab it points to. Reading alone gives you the feeling of understanding, and that feeling disappears the first time a request returns a 400 and you can't say why. The labs have a "fixture mode" that replays saved replies, so you can run them with no key and no cost, and switch to the real API when you want.

Each chapter ends with three "Check yourself" prompts. Answer them on paper before you open the answer. They are our own, because we never use real exam questions and neither should you.

One honest warning. Some of this (compaction, server-side fallbacks, exact beta header names) moves fast. We checked it on the date above. If the docs disagree with us, the docs win, and the idea usually still stands.

---

## Foundation 1: One call to Claude

Think of an API as a restaurant counter. You hand over an order slip, the kitchen cooks, a tray comes back, and the kitchen forgets you the moment you walk away. Next time you must bring the whole order again.

That forgetting is a real rule of the Claude API. It is **stateless**. Remember it, because half the "why did Claude forget?" questions on the exam are answered by that one word.

Two terms. An **API** is a way for one program to ask another for something: your code sends a request over the internet and gets a response back. The **Messages API** is the main door to Claude. You send a list of messages and you get one new message back.

Here is the whole request in Python:

```python
import anthropic

client = anthropic.Anthropic()   # reads your key from the environment

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=[{"role": "user", "content": "Say hello to a new developer in one sentence."}],
)
```

Three things are required: the **model** (its exact name, as a string), **max_tokens** (the most Claude may write in one answer), and **messages** (a list where each item has a role, `user` or `assistant`, and some content). The TypeScript version has the same three things written with braces instead of keywords, and every lab here comes in both languages.

### The reply is a message, not a string

This trips up nearly everyone on day one. Print the response and you get a long object, not a sentence. The fields are:

- `id`: a unique name for this reply
- `type`: always `message`
- `role`: always `assistant`
- `model`: which model answered
- `content`: a **list of blocks**; the answer lives in there
- `stop_reason`: why Claude stopped
- `usage`: how many tokens went in and came out

### Stop reason, the exam favourite

Always look at `stop_reason` before you trust the content.

- `end_turn`: Claude finished naturally.
- `max_tokens`: it hit your limit, and the answer is cut off.
- `stop_sequence`: it wrote a stop text you chose.
- `tool_use`: Claude wants you to run a tool.
- `pause_turn`: it paused and can be resumed.
- `refusal`: it declined, for safety reasons.

Three beginner mistakes, all common: reading `content[0]` and assuming it is text; forgetting that the conversation must be sent again every time; and ignoring `stop_reason`, so a half-finished answer goes out to a customer as if it were complete.

That last one is sneaky because nothing crashes. The customer just reads "returns are accepted within thirty days of delivery, and that" and wonders what the shop forgot.

Because the API forgets, a conversation is simply a list *you* keep. If Alice says her name, Claude answers, and then you ask "what's my name?", you must send all three messages together. Send only the last one and Claude has no idea.

**Try it:** [Lab 0](../labs/lab0) is exactly this call, in about twenty lines.

## Foundation 2: Tokens, context and what things cost

Claude doesn't read letters, and it doesn't read whole words either. It reads **tokens**, which are chunks of text, a bit like syllables. In English a token is usually a little less than one word. Different models count differently, though, so don't estimate. Measure.

Two limits sit on every request, and people mix them up:

- The **context window** is the model's desk. Everything you send and everything it writes has to fit on it.
- **max_tokens** is how much of that desk Claude may use for *its answer*.

Current models have a very large window, and a very large maximum output. The exam does not ask for the exact numbers.

On price, one shape is worth keeping. You pay per million tokens, at one rate for tokens going in and a higher rate for tokens coming out, so long answers cost more than long questions. Try it with made-up round rates of 2 dollars in and 10 out per million: 10,000 tokens in and 1,000 out is 2 cents plus 1 cent, so 3 cents. If you can do that sum, you can do the cost questions in Domain 4. Real rates change, so look them up when you need them.

You never have to guess your token counts. Every reply carries a `usage` block with the real numbers, and there is a count-tokens call that tells you how many input tokens a request *will* use before you send it. Domain 4 goes deep on both.

### A warning about old tutorials

This one will save you marks. A lot of older material tells you to set `temperature`, to **prefill** Claude's answer (end your list with a half-written assistant message), or to give thinking a fixed token budget. On current models those requests return an error. `temperature`, `top_p` and `top_k` return a 400 on the newest API version; prefill and thinking budgets fail as well.

The modern replacements are: clear instructions, structured outputs, and the effort setting. You'll meet all three.

These statements come from the docs as of 19 Dec 2026. Forced tool choice (`tool_choice` set to `any` or a specific tool) is also refused on Opus 5.5 and Sonnet 5.5 in our notes, so check the docs before you rely on it.

## Foundation 3: Reading JSON without guessing

JSON is a way to write data so both people and programs can read it. Picture labelled boxes inside bigger boxes. It has only six kinds of thing:

- objects, in curly braces: boxes with labels
- arrays, in square brackets: lists
- strings: text in quotes
- numbers
- true or false
- null: "nothing here"

Now apply it to a reply. Because `content` is a list, you can't just grab the first item and assume it is text. On current models the first block may be a **thinking** block, and a reply can hold several blocks. So loop, and use only the blocks whose type is `text`:

```python
for block in response.content:
    if block.type == "text":
        print(block.text)
```

This is a classic exam trap. If a question says `response.content[0].text` suddenly raises an error on a current model, the cause is almost always that the first block is not text.

Sometimes the text itself is JSON you asked Claude for. You turn it into data with `json.loads`:

```python
import json

good = '{"status": "shipped", "date": "2026-12-20"}'
bad = "Sure! Your order shipped on December 20."

print(json.loads(good))   # works
print(json.loads(bad))    # raises an error: this is the crash from our opening story
```

So never trust a reply. Read values with a default, check that the keys you need exist, and wrap the parse in a `try` block. The real, lasting fix is structured output with a schema, plus validation and a retry. We get there in Domain 1.

## Foundation 4: Getting set up

You need a recent Python (3.10 or newer; the course uses 3.13), optionally a recent Node.js for the TypeScript versions, and a terminal. Make a folder, create a virtual environment, switch it on, and install the SDK:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install anthropic
```

### The key, and how not to lose it

The Claude chat app and the API are billed separately. For the API you sign in with a Claude Console account. The easiest way on your own machine is the command `ant auth login`, which opens a browser sign-in and leaves no key lying around to leak. The classic way is an environment variable called `ANTHROPIC_API_KEY`.

Either way, three rules, no exceptions: never type a key into your code, never show it in a video or screenshot, never commit it to Git.

What if you forget to set it up? Run a call with no key and you'll get an error saying the SDK could not resolve an authentication method. Now you know that message on sight.

### Run Lab 0 in fixture mode

Lab 0 has a small helper that hands you a client. In fixture mode a saved reply comes back from a pretend server, so there is no key and no cost. Without it you get the real client.

```powershell
$env:LAB_MODE = "fixture"
python hello_claude.py
```

You should see the sentence, `stop_reason: end_turn`, and token counts of 18 in and 15 out. The SDK code is real, parsing a reply with the real shape. To go live, remove `LAB_MODE`, sign in, and run the same file again. Your sentence and your counts will differ, because Claude writes its own.

If you accidentally commit a key to a public repo, the first move is to **revoke or rotate the key straight away**, then clean up the repo. Deleting the file doesn't help: the key is still in the Git history, and bots scan public repositories within minutes.

**Try it:** [Lab 0](../labs/lab0). The exercises at the bottom of its README take five minutes. Set `max_tokens` to 5 in live mode and see what `stop_reason` says.

---

## Check yourself

1. Your app tells Claude "my name is Alice" in one request. In a second, separate request, it asks "what is my name?" and Claude doesn't know. Is that a bug? Explain in one sentence.

<details><summary>Answer</summary>

No. The API is stateless, so every request stands alone. If you want Claude to know the name, your code must send the earlier messages again in the second request.
</details>

2. A long summary stops in the middle of a sentence and `stop_reason` says `max_tokens`. Name the best first fix, and one fix that would *not* help.

<details><summary>Answer</summary>

Raise `max_tokens` (and stream if you set it very high). Switching to another model would not help, since it would hit the same limit. Asking more politely doesn't change a limit either.
</details>

3. You accidentally push a file with your API key to a public repository. What do you do first, and why isn't "delete the file" enough?

<details><summary>Answer</summary>

Revoke or rotate the key immediately. Deleting the file leaves the key in Git history, and automated scanners find keys in public repos within minutes.
</details>

---

Next: [Domain 1: Applications and Integration](01-applications-and-integration.md)
