# Lab 1: Rewrite a prompt, split a job (Domain 1)

**Goal:** turn a weak prompt into a strong one, then split a big job into small checked steps.
**You need:** a new claude.ai chat, `sample-data/menu_current.txt`, `sample-data/school_fair_notes.txt`.

## Part A: Rewrite one prompt
1. Send the weak prompt exactly as written:
```text
Write a promo for our new lunch box.
```
2. Look at the reply. Did Claude invent anything (a free drink, a discount, an ingredient)? Write it down.
3. Diagnose the five parts. Which are missing? Role, context, task, format, real facts.
4. Send the rewrite. Paste the contents of `menu_current.txt` where shown:
```text
You are a friendly marketing helper for Maple Street Cafe.
Audience: office workers within a ten minute walk. Goal: first orders next week.
Task: write one short promo for the wrap box.
Format: under 60 words, one headline and one line of offer.
Use only the facts below. If something is not listed, do not mention it.

[paste menu_current.txt here]
```

**What good looks like**
- Under 60 words, one headline, one offer line.
- Wrap box and the $9 price are correct.
- No invented offer. No nuts mentioned as an ingredient.

## Part B: Split a big job
Do not ask for the whole event plan at once. Open a new chat and run three steps, checking after each one.
1. `Step 1 of 3: Using only the notes below, write the stock list for the school fair stall. List item and quantity.` Paste `school_fair_notes.txt` and `menu_current.txt`.
2. Check the list against the menu. Is every item on the menu? Fix only the wrong line, for example: `Line 4 is not on our menu. Replace it with a wrap box and update the total.`
3. `Step 2 of 3: Now plan staffing for that stock list.`
4. `Step 3 of 3: Now write one social post for the stall.`

**What good looks like:** you caught any invented item at the checkpoint after step 1, and fixed one line instead of restarting.

## Break it on purpose
Ask for stock list, staffing, social post and a printed sign in one message. Compare the quality and notice how an early mistake spreads.

## Reusable checklist
1. Diagnose: which of the five parts is missing?
2. Rewrite with every part and the real facts.
3. Big job? Split it in order.
4. Check after each step.
5. Off? Name the gap and fix only that.

## Exercises
- Write a full prompt for a thank-you note to a school after a big lunch order.
- Split "analyse the quarter's sales spreadsheet, find the three weakest products, write recommendations and draft a slide deck" into four checked steps.

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Mia asks Claude to write a thank-you note to a school for a big lunch order. The note is warm but names the wrong event, and it sounds casual for a head teacher. Mia gave only: write a thank-you note to the school. What is the best next step?
- A. Open a new chat and send the same short request again
- B. Reply to Claude: make it better, and try harder this time
- C. Reply with the event, the order details and the formal tone wanted, then ask for a revised note
- D. Switch to the most capable model and send the same request

**Question 2.** Alex asks Claude, in one message, to analyse the quarter's sales spreadsheet, find the three weakest products, write recommendations, and draft a slide deck. The totals look off and the slides repeat them. What is the best way to fix this?
- A. Split it: first get checked totals, then the weak products, then recommendations, then slides
- B. Rewrite the same request as a longer paragraph with more detail
- C. Keep one message but ask Claude to double check everything at the end
- D. Ask Claude to estimate the totals so the slides can proceed

<details><summary>Answers and reasons</summary>

**Question 1: C.**
- A (wrong): Same words, same gaps. A new chat will guess again.
- B (wrong): Vague. Claude still lacks the event, order and tone.
- C (correct): Right: it names the missing context and the tone constraint.
- D (wrong): A stronger model still cannot know facts you never gave it.

**Question 2: A.**
- A (correct): Right: ordered steps with a check before each builds on the last.
- B (wrong): Still one huge request, with no checkpoint, and errors still spread.
- C (wrong): Late checking lets the wrong totals shape every later step.
- D (wrong): Totals must be exact. Estimating bakes in an avoidable error.

</details>
