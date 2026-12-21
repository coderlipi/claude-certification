# Lab 3: Same job, two model sizes (Domain 3)

**Goal:** see how model choice changes speed, completeness and fit for the stakes.
**You need:** `sample-data/menu_current.txt`, `sample-data/kitchen_records.txt`.

## Steps
1. Open a new chat. In the model selector choose the **fastest** option available to you.
2. Send this task and paste the two sample files below it:
```text
A customer asks: "Can you cater a gluten free lunch for 20 people next Thursday?"
Write the reply from Maple Street Cafe. Use only the facts below.

[paste menu_current.txt and kitchen_records.txt here]
```
3. Note the speed and what the reply covers or leaves out.
4. Open another new chat. Choose the **most capable** option and send the same text.
5. Fill in a scorecard:

| | Fast reply | Capable reply |
|---|---|---|
| Speed (seconds, roughly) | | |
| Mentions separate board / not certified | | |
| Mentions cross contact or asks about severity | | |
| Clear next step for the customer | | |
| Safe to send without a person reading? | | |

**What good looks like:** for a health-related promise, the reply must not claim more than the kitchen records support (the kitchen is not certified gluten free). A person reads it before it is sent, whichever model wrote it.

## Break it on purpose
Run a simple sort task on the capable model: "tag each of these emails as invoice, order or question". Is the extra time worth it? Decide using the three questions: how hard, how costly is a mistake, how quickly do you need it.

## Context check
Start a very long chat, then ask Claude to repeat a rule you gave at the start. Then try the fix from the course: summarise decisions, open items and rules, save them in a Project, and continue in a fresh chat.

## Exercises
- Name one task for the fastest tier and one for the most capable tier at the cafe, with a reason.
- When would you use an incognito chat, and when a Project?

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Sam must tag about 300 supplier emails a day as invoice, order or question. It is a simple repeated sort, mistakes are cheap to spot, and speed matters. Best setup?
- A. The most capable model at the highest effort, to be safe
- B. Switch tiers by hand for each email, by mood
- C. The fastest model with a clear tag list and a quick spot check
- D. The fastest model, no tag list, and no checks at all

**Question 2.** Mia's three-week wedding chat is long and Claude ignores the day-one allergy rule. She will keep working for another month. Best move?
- A. Repeat the rule louder in the same long chat
- B. Use an incognito chat so old details are cleared
- C. Delete all her memory and carry on in the same chat
- D. Summarise, save the rule and menu in a Project, continue in a fresh chat

<details><summary>Answers and reasons</summary>

**Question 1: C.**
- A (wrong): Adds waiting and cost to a simple sort
- B (wrong): Inconsistent and wastes time
- C (correct): Fits the task, the stakes and the speed
- D (wrong): Simple jobs still need the categories and a few checks

**Question 2: D.**
- A (wrong): The chat stays crowded; louder does not fix it
- B (wrong): Incognito keeps nothing for the month ahead
- C (wrong): Memory was not the cause; the long chat was
- D (correct): Keeps what matters and drops the clutter

</details>
