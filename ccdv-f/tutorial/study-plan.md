# Study plan

Facts checked against exam guide v1.1

No plan can promise a pass. What a plan can do is make sure you touch every domain, spend the most time where the most points are, and type the code at least once. Pick the shape that fits your week, and be honest about which one that is.

## What you are aiming at

Seventy questions (60 scored), 120 minutes, a pass mark of 720 out of 1000, eight domains. Start with [chapter 00](00-exam-basics-and-foundations.md) for the basics.

| Domain | Weight | Chapter | Labs |
|---|---|---|---|
| 1. Applications and Integration | 20% | [01](01-applications-and-integration.md) | 0, 1 |
| 2. Agents and Workflows | 17% | [02](02-agents-and-workflows.md) | 2 |
| 3. Prompt and Context Engineering | 15% | [03](03-prompt-and-context-engineering.md) | 3 |
| 4. Model Selection and Optimization | 12% | [04](04-model-selection-and-optimization.md) | 4 |
| 5. Evaluation, Testing and Debugging | 10% | [05](05-evals-testing-and-debugging.md) | 5 |
| 6. Tools and MCP | 10% | [06](06-tools-and-mcp.md) | 6 |
| 7. Security and Safety | 8% | [07](07-security-and-safety.md) | 7 |
| 8. Claude Code | 8% | [08](08-claude-code.md) | 8 |

Weights are roughly each domain's share of the questions, so the first three domains alone are over half the paper. That does not mean skipping the last two; eight percent is still five or six questions, and they are among the most predictable ones.

## Who this is for

The plans below assume you already write code most days and have called an HTTP API before. If you do not, add a week before you start for plain Python or TypeScript, and do Lab 0 slowly. The exam asks about code behaviour (what happens on `stop_reason: max_tokens`, what a tool result must look like), and reading is easier once you have typed it.

## Option A: four focused days

For someone with a few clear days and prior API experience. It is dense. Expect to be tired by day three.

- **Day 1.** Foundations, then Domain 1 (the biggest), with Labs 0 and 1.
- **Day 2.** Domain 2 and Domain 3, with Labs 2 and 3.
- **Day 3.** Domains 4, 5 and 6 (models and cost, evaluation, tools and MCP), with Labs 4, 5 and 6.
- **Day 4.** Domains 7 and 8, Labs 7 and 8, then a full practice test and a review of every miss.

## Option B: two weekends

Gentler, and probably better for retention because you sleep in between.

- **Weekend 1, Saturday:** Foundations, Domain 1, Labs 0 and 1. **Sunday:** Domains 2 and 3, Labs 2 and 3.
- **Weekend 2, Saturday:** Domains 4, 5 and 6, Labs 4 to 6. **Sunday:** Domains 7 and 8, Labs 7 and 8, and the practice test.

## Option C: a slower three weeks

If you have evenings, not days. About an hour and a half most nights.

- **Week 1:** Domain 1 and Domain 2, with Labs 0 to 2. Skim the chapter first, do the lab, then re-read the chapter and answer its "Check yourself" prompts from memory.
- **Week 2:** Domains 3, 4, 5 and 6, Labs 3 to 6.
- **Week 3:** Domains 7 and 8, Labs 7 and 8, chapter 09 (how to read scenario questions), then a practice test mid-week, a review of misses, and a second practice test at the weekend.

## For every plan

- **Do the labs.** Fixture mode costs nothing and needs no key. Typing the code once teaches more than watching or reading it twice. If you get stuck, compare with the output in the lab README.
- **Answer before you look.** Each chapter has "Check yourself" prompts. Write your answer, then open the details.
- **Practice tests are for finding gaps.** Take one, count the score, then group the misses by domain. The domain with the most misses gets your next study hour. Re-read each miss using the five steps in [chapter 09](09-how-to-answer-exam-questions.md) and say why every wrong option is wrong.
- **Build the Support Desk once, start to finish.** A small project ties the domains together: a chat call, a tool with a guard, a prompt that does not guess, a test set, a hardened ticket reader. That is what the labs add up to.
- **Check facts against the current official exam guide.** The things that change fastest are model names and which API settings current models accept. Our notes are dated 19 December 2026 and based on exam guide v1.1. If a detail looks different when you read it, trust the official source and tell us.

## The final week

- Redo every question you missed.
- Run each lab once more in fixture mode, typing instead of copying.
- Read the [cheat sheet](../cheat-sheet/cheat-sheet.md) a couple of times in the last days.
- The night before, read the cheat sheet once, then stop. A rested head reads the last sentence of a question first and finds the constraint quickly. Sleep counts as studying.

## Exam day

- That is a little under two minutes per question. Most take less with the routine from chapter 09.
- If one question eats more than two minutes, flag it, pick your best answer and move on.
- Check the clock at the quarter marks.
- Make sure every question has an answer before time runs out.

## If it does not go well

You can retry, but not immediately: 14 days before the second attempt, 30 days before the third and 90 before the fourth, with at most four attempts in a rolling year. Use the wait. Look at which domains were weak, redo those labs, and repeat a practice test. A first attempt that goes badly still tells you where to look.

If you pass, you get a digital badge to show on your profile. Either way, keep the labs: they are a small, honest portfolio of things you actually built.

---

Previous: [09 How to answer exam questions](09-how-to-answer-exam-questions.md) · Back to the [cheat sheet](../cheat-sheet/cheat-sheet.md)
