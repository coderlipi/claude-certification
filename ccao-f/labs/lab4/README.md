# Lab 4: From a catering request to a repeatable workflow (Domain 4)

**Goal:** design a workflow anyone on the team can repeat, with labelled steps and a human review before anything goes out.
**You need:** `sample-data/menu_current.txt`, `sample-data/catering_price_list.txt`. A Project is ideal; if you have no Projects, use one chat and paste the files each time.

## The request
> A company wants breakfast for 60 people on Thursday, vegetarian, with a budget in mind.

## Steps (label each step)
1. **Requirements (Claude asks):**
```text
A company wants breakfast for 60 people on Thursday, vegetarian, with a budget in mind.
Before quoting, ask me every question you need answered. Ask them as a numbered list. Do not guess.
```
Answer the questions yourself (delivery or pickup, allergies, budget per head, time).
2. **Menu from the Project (or paste it):** `Use only menu_current.txt and catering_price_list.txt for dishes and prices.`
3. **Code step for the total:**
```text
Use code-executed analysis (the analysis tool) to calculate the total for 60 breakfast wraps at the listed price. Show the calculation.
```
Expected: 60 x $6.50 = $390.00.
4. **Draft the quote:** `Draft the quote email using only the items and total above. Mark it: For Mia to review before sending.`
5. **Human review:** a person checks the guest count, the total and the allergy line before it goes out.

## Hand-off note
Write a note any colleague can follow. Six parts: Purpose, Inputs, Steps (in order), Checks, Who reviews, What to do if a check fails.

## What good looks like
- Every step has a label (Claude, Project, code, person).
- The total comes from a calculation, not from memory.
- The human review sits right before the quote leaves the cafe.

## Break it on purpose
Skip step 3 and let Claude write the total in prose. Then recompute by hand. Exact numbers need code or a person, not an estimate.

## Exercises
- Sort these into "safe to delegate" and "keep a person": draft a reply, send a refund, end a supplier contract, weekly order summary.
- Write a two-sentence message that tells stakeholders what Claude can and cannot do in this workflow.

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Claude reads each supplier email, drafts a reply, decides whether to withhold payment, and sends the reply automatically. Which redesign fits best?
- A. Keep it as proposed: reading, drafting and sending are all language tasks
- B. Remove Claude: any step that touches money is done by hand
- C. Claude sorts and drafts; Sam decides on payment and approves each reply before it is sent
- D. Claude decides on payment; Sam reads a weekly summary afterwards

**Question 2.** Mia moves roles, and Jordan will own the weekly quote Project: instructions, menu file, Skill. Which hand-off best keeps results consistent?
- A. Share Mia's best saved chat so Jordan can find the prompts that worked
- B. Tell Jordan to write a fresh prompt each week to avoid old mistakes
- C. Keep the Project in Mia's name and have her run each quote
- D. Give Jordan the Project and a short note: purpose, inputs, steps, checks, approver, how to update

<details><summary>Answers and reasons</summary>

**Question 1: C.**
- A (wrong): Payment is high stakes, a sent reply is irreversible, and no one is accountable
- B (wrong): Over-corrects: sorting and drafting are safe, reversible help
- C (correct): Reversible steps go to Claude; money and approval stay with a person
- D (wrong): The review comes after the irreversible step, too late

**Question 2: D.**
- A (wrong): One person's chat history is not a method
- B (wrong): Fresh prompts bring back the variation the Project removed
- C (wrong): Ownership never moved, so nothing was handed off
- D (correct): The Project carries the method and the note makes it ownable

</details>
