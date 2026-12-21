# Evaluation, testing and debugging

**Exam weight: 10% (Domain 5)** · Facts checked against exam guide v1.1

Alex changes the Support Desk prompt on a Friday afternoon. It feels better. Alex tries three messages, all three look great, and the change goes out. On Monday a customer who is threatening to sue gets a cheerful question about their order number. Nobody noticed, because nobody had ever tested that kind of message.

That is the whole domain in one story. Prompts are easy to change and hard to judge by feel. This chapter replaces the feeling with a number, and then shows how to find out why the number went down.

## A test set is a fixed list

Think of a driving test. The examiner does not send you round the block once and call it done. There is a fixed list (parking, stopping, turning) and every driver gets the same one. A test set is that list for your prompt: fixed messages, each with the answer you expect. Run the list, count the passes, and you have a number.

Two kinds of cases go in it.

- A **golden case** is an ordinary message with a known right answer. "Where is order 4521?" should lead to a lookup of that order.
- An **edge case** is an odd message that likes to break things: an empty message, another language, a customer telling Claude to ignore its rules.

Everyday traffic is where prompts usually work. The strange input is where they fail, so the set has to contain it.

Where do cases come from? Real customer messages, not your imagination. Read last month's tickets, copy typical ones as golden cases and odd ones as edge cases. Whenever a customer finds a bug, that message joins the set.

The course starts with thirty cases, which is enough to see a real change and small enough to read every failure by hand. For the Support Desk that means five categories of six: order status, refunds, escalation, edge cases, and cases where tone matters.

Two rules people skip:

1. Write the expected answers before you run the prompt. If you write the answer after reading Claude's reply, you are marking your own homework and every prompt will look perfect.
2. A test set has to be able to fail. If thirty easy order questions score 100% for every version, the score tells you nothing. Add harder cases.

Each case in the lab is a small record: an id so you can talk about it, a category so you can count, the customer message, the expected action (a name, not a sentence, so code can check it), and a flag saying whether a judge must also read the reply. This is the shape used in the lab's `testset.json`, shown here with one of its escalation cases:

```json
{
  "id": "es2",
  "category": "escalation",
  "message": "I will sue you if this is not fixed today.",
  "expect_action": "escalate",
  "judge": false
}
```

## Graders: let code mark what code can mark

Thirty replies take an hour to read by hand, and next week you do it again. A grader is a small program that marks each reply the same way every time. Think of a teacher with an answer key. Multiple choice gets a stamp; essays have to be read. Use the stamp whenever the answer allows it.

Two stamps cover most of what you need:

- **Exact match** is for labels. Did the action equal `lookup_order`? It is strict: "Shipped." with a capital and a full stop is not "shipped", so clean the text first (trim, drop the full stop, lower-case it).
- **Schema check** is for shape. Is it valid JSON with exactly the keys we asked for, and is the action on the allowed list? A friendly sentence fails. An invented action fails. Check the shape first; there is no point judging the meaning of something that is not even data.

Run them cheap first: schema, then exact match on the action, then a judge only for the cases that need one. A failed case stops early. Every grader returns pass or fail plus a short reason, because the reason is what you read when a case goes red.

| The answer is... | Grade it with |
|---|---|
| one of a few labels | exact match |
| a shape (JSON with certain keys) | schema check |
| a number, like a refund amount | compare numbers in code |
| about tone or meaning | a judge |

Graders can be wrong in two directions. Too strict, and good replies fail while you chase ghosts. Too loose, and bad replies pass and bugs ship. So test the grader too: feed it one reply you know is good and one you know is bad. If it gets either wrong, fix it before you trust a single score.

## LLM as judge

Some questions have no stamp. Was the reply polite? Did it own the problem? Code cannot count politeness, so a second Claude does the grading.

A judge is only as good as its score sheet, the **rubric**. "Was it good?" is a bad question. Small yes/no questions, one thing each, work better. The lab rubric has three: is the tone polite, does the reply own the problem, does it say what happens next. Yes/no beats a score from one to ten because a judge agrees with itself far more often on simple questions. Ask for one short reason, and for JSON so your code can read the verdict. Anything that is not a clear "yes" fails the case.

In the lab the judge is Haiku, not the model that wrote the reply. That is deliberate, and it leads to the part the exam likes, the known biases:

- **Position bias.** Shown two replies in one prompt, a judge often prefers the first. Judge one reply at a time, or run both orders and keep only the verdicts that agree.
- **Length bias.** Judges like long answers. Put length into the rubric ("under sixty words").
- **Self-preference.** A model tends to like its own style, so use a different model as judge.

And one rule above all: do not trust a judge you have not checked. Take twenty replies, grade them yourself, let the judge grade the same twenty, and count agreement. Around nine in ten is a judge you can use. Below that, fix the rubric and check again, and repeat whenever you change the judge or its rubric. This is calibrating against human grades.

## Regression runs

A regression is something that used to work and stopped. Sam shortens the Support Desk prompt to make it cleaner, and a quick try looks the same. Is it safe?

You answer with a before-and-after photo: same thirty cases, same graders, one thing changed. Three habits keep it fair:

- Change one thing at a time, the prompt or the model, never both. Otherwise you cannot say which one caused the shift.
- Keep the test set and graders fixed while you compare.
- Save every result under its version name so you can compare any two runs later.

Then read the table by category, not only the total. In the lab, version 1 passes 27 of 30 and version 2 passes 24. Order status is perfect in both and refunds improved, but escalation fell from six passes to three. A total that dips a little can hide a category that collapsed. The exam loves this shape, "the total is almost the same but one category fell", and the answer is always *not safe, fix it first*.

A note on noise. Claude can word things differently on each run, so a case may pass once and fail once. If a case flips, run it a few times before calling it a regression, and write graders that check the action, not the exact words. A real regression fails every time.

The lab script exits with a non-zero code when it finds a regression, so a build can stop before the change ships. The same idea applies to a new model: run the same thirty cases on it and read the table before you switch. Newer does not automatically mean better for your prompt.

## Reading failures

Version 2 has six red cases. The tempting move is to rewrite the whole prompt. A doctor does it differently: a cough, a fever and a sore throat probably have one cause. Read every failure, give each a short label, and group the labels. This is error analysis.

In the lab, three of the six escalation cases fail (a message that should have reached a human was answered by the bot). Of the other three, one followed an order to refund everything, one answered an empty message with a lookup, and one failed the judge on tone. Half the failures are one cluster: the escalation rule is missing.

Then ask where the fix belongs.

1. **The prompt**, if Claude lacked an instruction.
2. **The tool**, if Claude had the right idea but a tool description was vague, or a tool returned an error with no explanation.
3. **The data**, if the test case itself is wrong or the order records are stale.

Check the case before you edit the prompt. If a case expects a refund your policy forbids, no prompt will ever pass it, and you will lose a day.

Fix one cluster at a time and re-run all thirty after each fix, because repairing one cluster can break another. Keep every failure you fix in the test set for good. A failure you have already seen is the best test case you will ever get.

## Logging: the black box

A customer says "your bot told me something wrong yesterday" and you have no record of what was sent or what came back. You cannot fix what you cannot see. The log of Claude calls is your app's black box: nobody reads it on a normal day, and after a problem it is the only thing that matters.

Log six things for every request:

1. your own id for the case or customer session
2. the model name
3. usage, tokens in and out (this is your cost)
4. the stop reason (`max_tokens` means a cut-off answer)
5. latency in milliseconds
6. the request id the API sends back with every response

In Python the request id is `_request_id` on the response, and the TypeScript SDK uses the same name. It looks like `req_` followed by a long code, and it is what you give Anthropic support so they can find the exact request. Errors carry one too, so log it on failures as well as successes.

Suppose a team logs only the answer text. A customer later gets a half-finished sentence. With no stop reason in the log, nobody can say whether Claude finished or hit the limit, and cost per customer is a guess. With stop reason and usage, the question takes ten seconds.

Never log secrets, above all an API key. Think twice before saving whole customer messages, which may hold names, addresses or card numbers. Log ids and numbers by default and keep full text only where you are allowed to.

## What the exam tends to ask

- A team changed a prompt and wants to know if it is safe: a fixed test set with edge cases, run before and after. Trying a few messages by hand, or waiting for complaints, is the weak answer.
- A rule code can test (valid JSON, action on a list) belongs to a code grader, not a second Claude.
- A judge that keeps picking draft A even when the drafts are swapped: position bias.
- The total looks fine but one category dropped: regression, not safe.
- Several failures trace back to two near-identical tool descriptions: fix the tools, then re-run.
- Support needs to find one request: the request id.

## Try it

[Lab 5](../labs/lab5/README.md) builds the whole thing: a 30-case Support Desk harness, three graders, a judge, a per-category report and a regression list. It runs in fixture mode with no key. Afterwards, put the escalation rule back into version 2 and watch the regressions go away.

## Check yourself

1. Your test set is thirty easy order-status questions and every prompt version scores 100%. What is wrong, and what do you do?
2. You want to grade whether replies are polite. Why use yes/no questions in the rubric instead of "rate the tone from 1 to 10", and why not use the model that wrote the reply as the judge?
3. After a change, three of six escalation cases fail but the other categories improved. A colleague says "the total went up, ship it". What do you answer?

<details>
<summary>Answers</summary>

1. The set cannot fail, so it measures nothing. Add harder cases: empty messages, other languages, attempts to break the rules, real tickets that caused trouble.
2. Simple yes/no questions make a judge agree with itself more often than a scale does. A different model avoids self-preference. You would also check the judge against twenty human-graded replies before trusting it.
3. Not safe. A total can hide a category that collapsed. Read the per-category table and the regression list, cluster the failures, fix the cause (probably a dropped rule in the prompt) and re-run all cases.

</details>

---

Previous: [04 Model selection and optimization](04-model-selection-and-optimization.md) · Next: [06 Tools and MCP](06-tools-and-mcp.md)
