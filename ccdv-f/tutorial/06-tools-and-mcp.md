# Tools and MCP

**Exam weight: 10% (Domain 6)** · Facts checked against exam guide v1.1

Your Support Desk agent has a tool called `lookup`. A customer asks about order A-1001, and Claude calls the tool with a field that does not exist. Nothing works. It is tempting to blame the model. The tool was the problem.

This chapter has four parts: writing a tool so Claude uses it well, sending results and errors back, handling several tool calls in one turn, and MCP, the way to share tools between apps.

## Claude only sees the card

Think of a job card pinned up in a kitchen. A good card says what the job is, when to do it, and what to bring. Claude cannot see your code. All it ever sees is the card, so the card is your interface. The docs call descriptions by far the most important factor in tool performance.

A tool has four parts:

- a **name**: letters, numbers, underscores and dashes
- a **description**: plain text
- an **input schema**: a JSON Schema object saying which fields exist
- an optional **strict** switch (more below)

Here is the kind of tool that causes trouble:

```json
{
  "name": "lookup",
  "description": "Gets an order",
  "input_schema": {
    "type": "object",
    "properties": { "id": { "type": "string" } }
  }
}
```

Claude has to guess everything: which kind of id, when to call it, what comes back. A better version:

```json
{
  "name": "lookup_order",
  "description": "Look up one order by its order id and return its status, items and shipping date. Use this whenever the customer asks about an existing order. It only reads data and changes nothing.",
  "strict": true,
  "input_schema": {
    "type": "object",
    "properties": {
      "order_id": { "type": "string", "description": "The order id, like A-1001" }
    },
    "required": ["order_id"],
    "additionalProperties": false
  }
}
```

Three or four sentences per description is a fair target: what the tool does, what it returns, when to use it, and what it will not do. Every property gets its own short description. `required` lists what Claude must always send, and an `enum` limits a field to a few allowed values.

Some naming habits from the docs. Use a verb and a noun (`lookup_order`). With many tools, add a prefix for the service or area (`shop_lookup_order`). And prefer a few richer tools over many near-identical ones: one tool with an `action` field instead of separate create, review and merge tools. Look-alike tools make Claude hesitate.

For formats Claude keeps getting wrong, `input_examples` holds a short list of sample inputs, each of which must be valid against your schema. Descriptions come first; examples are the second tool, and two or three are plenty.

### strict

Without `strict`, Claude usually sends the right shape. Usually is not always: it might send the number 2 as the text "2", or leave out a required field. Set `strict: true` together with `additionalProperties: false`, and the tool input is guaranteed to match your schema. You no longer need a validate-and-retry loop for tool inputs.

### tool_choice

Tool choice has four settings: `auto` (Claude decides, the default), `any` (must call some tool), `tool` (must call one named tool), and `none`. Here is a trap that older study material falls into. It says to force a tool with `any` or `tool`. On Opus 5.5, Sonnet 5.5 and Fable 5.2 that returns a 400 error. So the exam answer is almost always `auto`, plus strict inputs, plus good descriptions.

You can see the effect of a card yourself. Delete a description and rename the tool to `lookup`, and Claude starts calling it for questions it should answer alone, and sometimes skips it for order status. Put the description back and the calls become correct. Fix tool problems in the tool, not with a louder prompt.

## Tool results and errors

Claude asks for order Z9. It does not exist. Your code crashes, the customer sees an error page, and Claude never gets a chance to try another way.

Think of a waiter. The kitchen is out of salmon. A bad waiter says nothing and vanishes. A good one comes back and says "sorry, no salmon, would you like the chicken or the cod?" A tool error should read like the second waiter.

The flow:

1. Claude replies with a `tool_use` block that has an id.
2. Your code runs the tool.
3. You send a user message containing a `tool_result` block with the same id.

Every `tool_use` block needs exactly one `tool_result`, even when the tool failed. Answer with an ordinary user message instead and the next request fails.

Two ordering rules show up in exam questions. The tool result goes in the very next message after the tool use, with nothing in between. And inside that message the `tool_result` blocks come first; any text goes after all of them. Text before a result is a 400 error.

For failures, set `is_error: true` on the result and put a message in `content`. Claude reads it and can retry with better input or explain things to the customer. Write that message for Claude. "Failed" gives it nothing. "Order Z9 was not found. Call list_orders to see valid ids" gives it a next move.

Two more habits. Return identifiers: when a tool finds things, include stable ids such as `A-1001`, not just a sentence, so Claude can use the id in the next call. And return only what Claude needs, because a bloated result wastes context.

All of this sits inside the loop from Domain 2. Ask Claude; if `stop_reason` is `tool_use`, run every call, send the results, ask again; any other stop reason means you are done. Cap the loop (ten turns in the lab) so a confused agent cannot spin forever.

One safety note that Domain 7 expands: a tool result can carry text from outside, such as a web page or an email, and that text may hide instructions. Treat it as data.

## Several tools in one turn

A customer writes: "check orders A-1001 and Z9". A slow agent checks one, waits, then checks the other. Claude can ask for both in the same turn: one assistant message with two `tool_use` blocks, and it expects one reply with every result inside. It is like handing someone a shopping list instead of sending them to the shop three times.

In code, loop over every `tool_use` block, not just the first. Run each one and build a `tool_result` for it using that block's id. You can run them one after another, or together with `asyncio.gather` if they are slow. The API does not care how you ran them, only that each result carries the right id.

The mistake that breaks parallel tool use is sending each result in its own user message. The docs say that reduces parallel tool use, and Claude learns to call tools one at a time. Put all results of a turn in a single user message.

Sometimes you want one call at a time, for example when each step changes data. Set `disable_parallel_tool_use` to `true` inside `tool_choice`. It is not a top-level setting. With `auto`, Claude then makes at most one call per response. To encourage the opposite, say so in the prompt, something like "invoke all relevant tools simultaneously".

How do you know parallel use is happening? Take your assistant messages, keep those with `tool_use` blocks, and divide the number of calls by the number of those messages. Above one means parallel calls. Stuck at exactly one, check your result formatting first.

## MCP: one plug for tools

Your shop has an order system and three apps want to use it. Three sets of glue code is slow. MCP, the Model Context Protocol, gives them one plug. It is an open standard, like a universal charging port: a **server** offers abilities, and a **client**, living inside a host app such as Claude Code, plugs in and uses them.

A server can offer three kinds of things:

- **tools**: functions Claude can call, like `lookup_order`
- **resources**: file-like data a client can read, like a returns-policy page at `policy://returns`
- **prompts**: ready-made templates that help users start a task

The server talks to clients over a **transport**. A local server uses stdio: the client starts it as a program and talks over standard input and output. A remote server uses HTTP (Streamable HTTP). Tools over stdio are the common case, and the one we build.

The lab server is written with the Python MCP SDK (`pip install mcp`; the lab README says which version it was tested with) and fits in one file, `orders_server.py`:

- create the server with a name, the way clients know it
- decorate a normal Python function with `@mcp.tool`: the function name becomes the tool name, the type hints become the input schema, and the docstring becomes the description, so write it like a job card
- if an order is missing, raise the SDK's tool error with a helpful message, and the server sends back `is_error: true` for you
- add a second tool, `list_orders`, with an optional filter
- run the server over stdio

The warning the docs give twice: a stdio server must never print to standard output. That channel carries the MCP messages, and a stray `print` makes the client fail to parse them. To log, write to standard error. A very common exam story is exactly this: every call fails to parse, and the code has a `print("server ready")` at the top.

### Connecting it

To use the server in Claude Code, put a `.mcp.json` file in your project root. It lists servers by name, each with a command and its arguments (a stdio server needs no `type` field). Commit it, and everyone who opens the project gets the same tools. The first time, Claude Code asks you to approve project servers, because a shared file could start any program. Type `/mcp` inside Claude Code to check that the server is connected.

You can also add one from the terminal: `claude mcp add --transport stdio orders -- python orders_server.py`, where the two dashes separate Claude's options from the server command. The **scope** decides who gets it: local (the default) is just you in this project, project writes `.mcp.json` for the team, user is you in every project.

For your own agent, the API and MCP speak different formats, so you write a small bridge. List the tools from the server and pass them to Claude as tool definitions. When Claude replies with a `tool_use`, call the same tool on the MCP client and turn the answer into a `tool_result`, copying the `is_error` flag.

### MCP or a plain tool?

If one app needs one tool, define it in the `tools` list and run it yourself. If many apps or teammates need the same abilities, wrap them in an MCP server once. It is a separate program, so it can be tested, shared and updated on its own.

### Safety habits

Servers run programs on your machine, so approve only servers you wrote or trust. Never hard-code a secret in `.mcp.json`, which you commit. Reference an environment variable as `${NAME}` so each person supplies their own value. And give each tool the least power it needs: lookup, not delete.

## What the exam tends to ask

- Claude calls a tool with wrong inputs and the description is "Gets an order": improve the tool definition (what, when, id format). A louder prompt, a bigger model and forced tool choice are the wrong answers.
- A tool input must be a whole number every time: `strict: true` with `additionalProperties: false`.
- Order not found: a tool result with `is_error: true` and a message that says what to try next.
- Valid content order for a tool result message: results first, then text.
- Two `tool_use` blocks in one turn: one user message with a result for each.
- Every call fails to parse on a stdio server: a `print` to stdout.
- A team should share an MCP server through the repository: a committed `.mcp.json` at the project root.
- A database password for the server: an environment variable reference, never the value in the file.

## Try it

[Lab 6](../labs/lab6/README.md) builds the orders server in Python (and shows the TypeScript version), tests it with a small client that lists tools and makes a good call, a bad call and a list, and then connects it through `.mcp.json`. Afterwards, break it on purpose: add a `print` and watch the client complain, then rename a tool and see why descriptions matter.

## Check yourself

1. A booking tool needs `passengers` as an integer, but sometimes it arrives as the text "2". Which tool setting fixes this, and which two common settings do nothing for it?
2. Claude's turn contains two `tool_use` blocks, and the second tool throws an exception. What should your next request contain?
3. A teammate says "I'll put the password in `.mcp.json` since it's only our private repo". What do you suggest instead, and why?

<details>
<summary>Answers</summary>

1. `strict: true` with `additionalProperties: false` guarantees the input matches the schema. `max_tokens` limits length, not types, and temperature is rejected on current models.
2. One user message holding two `tool_result` blocks, matched by id, the failed one marked `is_error: true` with a message Claude can act on. Separate messages would reduce parallel tool use, and skipping a result is an error.
3. Reference an environment variable in `.mcp.json`. The file is committed, so the password would sit in Git history for anyone with repository access; with a variable each person supplies their own value.

</details>

---

Previous: [05 Evaluation, testing and debugging](05-evals-testing-and-debugging.md) · Next: [07 Security and safety](07-security-and-safety.md)
