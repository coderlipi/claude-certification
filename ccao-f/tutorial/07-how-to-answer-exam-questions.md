# How to answer exam questions

Facts checked 19 Dec 2026 against exam guide v1.1.

You can know all six domains and still lose marks on how the questions are built. This short chapter is about the reading, not the content. A question you read well is already half answered.

## What an item looks like

The exam has 70 items, each a small workplace story. The guide calls them scenario-based multiple choice, and every item tells you how many responses to select. A typical one gives you a person with a job (Mia in catering, say), a situation with a handful of details, and a goal or a problem. Then comes a last sentence that says what to choose: the first step, the best fix, the most likely cause.

Read that last sentence first. Then read the story with the target already in mind. It sounds trivial, and it changes how much you notice.

### Clues and decoration

Not every detail is there to help. A story may mention a busy Friday, the cafe's name and a new apron. That is decoration. The details that matter tend to fall into four groups: the stakes (money, health, a client, a draft for the team), who will read the result, what Claude was given to work from, and what changed recently. Say them to yourself as you read: stakes, reader, input, change. The rest can wash past.

### Select-N

If the item says "select two", select exactly two. Not one safe answer and not three. Treat each chosen answer as its own small question: is this one right on its own? If either fails, it is not your pair. Do not choose two answers because they sound like they belong together.

### Time

70 items in 120 minutes is a little over a minute and a half each. Ten of the 70 are unscored, and the guide says they are not identified, so give every item the same care. If one item will not give way, choose your best answer and move on. A calm pace beats a perfect answer on a single question. The exam also does not ask you to recall published figures such as pricing, context-window sizes or rate limits, so you can stop trying to memorise those.

## Why the wrong answers are tempting

On this exam the wrong options are rarely silly. They sound responsible. You get four options that all read like good practice, and exactly one fits the job in front of you. The skill is spotting the one that only *sounds* responsible.

A lot of these traps are confusion pairs: two ideas that look alike and do different jobs. Learn these until you can say each half in a breath.

| Pair | The difference |
|---|---|
| Memory vs Project | Memory carries small details broadly. A Project holds the rules and files of one work stream. |
| Instructions vs files | Instructions say how to behave. Files hold what is true. |
| Iterate vs restart | Iterate when the prompt is close. Restart when the chat is cluttered. |
| Research vs analysis | Research finds sources. Analysis (code) does exact sums. |
| Incognito vs de-identifying | Incognito controls what is kept afterwards. It does not change what you shared. |
| Claude checking itself vs a real source | Only the source is independent. |

When two options both seem right, ask which one does the job the question names. That is almost always the tie-breaker.

## Crossing things out

Eliminate with a reason. A few words is enough, and if you cannot say why an option is wrong, do not cross it out yet. The reasons come up again and again. Some options are too extreme ("never use Claude for this", "trust it blindly"). Some skip the check and send it without review. Some pair a right idea with the wrong tool, and some fix a layer that did not change.

Often two options are left. That is normal for this exam, so choose between them on purpose.

## The safe-but-useful answer

When two remain, lean towards the one where Claude does the work it is good at and a person keeps the judgment. Not "never use Claude", and not "send it unchecked". The check grows with the stakes: a note for the team needs a light look, a contract going to a client needs a deep one. Both are the right answer, each for its own stakes.

It is the same lesson as the rest of the course. Claude drafts, sorts and summarises; a person checks, decides and answers for the result. Keep that in your head and you will rarely end up far off.

## A worked example

Here is a made-up item, so you can practise the routine.

> Sam asks Claude to turn the cafe's last quarter of catering orders into a revenue summary for Alex. Claude produces a clear table with percentage changes. Alex plans to use the figures in a meeting with the bank tomorrow. What should Sam do before sending it?

Last sentence first: *what should Sam do before sending*. A step, and it is about the check. Clues: stakes (a bank meeting), reader (Alex, then the bank), input (an order file, but did Claude calculate or recall?). Four options might offer: send it, as the table looks clear; ask Claude whether it is sure; verify the figures against the order file with a code-based calculation or by spot-checking; rewrite the summary in a different format. Sending as-is skips the check. Asking Claude whether it is sure is Claude checking itself, which is not independent. Reformatting does not address the stakes. Verifying against the source fits the stakes, and that is the answer.

Write your own little items like this once you have covered a domain. It is surprisingly good practice.

## What to remember

- Last sentence first, then stakes, reader, input, change.
- Select exactly the number the item states.
- Know the confusion pairs, and cross out with a reason.
- Two left? Take the safe-but-useful one, with a check sized to the stakes.

**Try it:** put the routine to work on the timed [mini exam](../mock-tests/mini-exam-30.md) and review every miss.

## Check yourself

1. An item ends with "Which TWO actions are best?" You are sure of one answer and have narrowed the other to a pair. What do you do?
2. Why is "ask Claude to double-check its own answer" usually the weaker choice when a number must be exact?
3. A story mentions that the cafe's head chef is on holiday and that the date is a Friday. Is that likely to matter? What would you look for instead?

<details>
<summary>Answers</summary>

1. Test each remaining option on its own, as though it were a separate question, and select exactly two. Never select a third because it sounds related.
2. Claude checking itself is not an independent check, and exact numbers are better handled by code or by a real source.
3. Probably not, it reads like decoration unless the chef's absence changes who does a step. Look for stakes, who reads the result, what Claude was given and what changed.

</details>

---

Previous: [Domain 6, responsible use, data protection and governance](06-responsible-use-data-protection-governance.md) | Next: [Study plan](study-plan.md)
