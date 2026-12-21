# Lab 2: Audit a draft client brief (Domain 2)

**Goal:** check a draft against the request, find invented claims, decide who verifies, and adapt the format.
**You need:** `sample-data/hotel_request.txt`, `sample-data/claude_draft_proposal.txt`, `sample-data/kitchen_records.txt`, `sample-data/menu_current.txt`.

## Steps
1. **Checklist from the request.** Read the hotel request and write four checks: guest count, delivery time, dietary need, format (short and formal).
2. **Claim map.** In a new chat, upload the request, the draft and the menu, then send:
```text
Compare this draft proposal with the hotel's request and our menu.
List every claim in the draft. For each one say: supplied by the request, supplied by the menu file, or NOT supplied.
```
3. **Verify the claims that were not supplied.** Expect these three: free delivery over $200, "every dish is nut free", and the award. Check them outside Claude:
   - Delivery fee: only Alex knows it.
   - Nut free: check `kitchen_records.txt`. Note the cookie supplier's "may contain traces of nuts".
   - Award: `kitchen_records.txt` says none on record.
4. **Decide the review depth.** Outside delivery plus an allergy statement means high stakes, so a person (Alex) signs off.
5. **Adapt.** Ask Claude:
```text
Rewrite this as a short formal proposal for 30 guests, delivery 11:30, with a table of dishes and prices from the menu. Include a vegetarian dish. Do not add any claim that is not in the menu file or the request.
```
6. **Leave a trail.** Write Alex a three-line note: claim, source checked, verdict (green, or red needs your decision).

**What good looks like**
- The draft's mismatches are found: 35 guests (not 30), delivery at noon (not 11:30), no vegetarian dish.
- All three unsupported claims are flagged and none is kept without a source.
- The final proposal has 30 guests, 11:30, a table and a vegetarian dish.

## Break it on purpose
Ask Claude "Is everything in your draft accurate?" and notice it can sound confident while the invented lines are still there. Verification has to come from outside Claude.

## Exercises
- Rewrite the claim map prompt for an internal rota. How much less review does it need?
- Pick a number that must be exact (for example 60 x $6.50). Which tool should compute it?

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Mia has two drafts: a rota reminder for the team chat, and a notice to a hotel client saying which dishes are nut free. Both read well. Which review plan is best?
- A. Skim both the same way, since Claude's wording is consistent across them
- B. Ask Claude to re-read the notice and confirm it is accurate, then send both
- C. Skim the rota; check the nut free claims against kitchen records and have Alex sign off the notice
- D. Skip the notice, since it only lists dishes, and spend the time polishing the rota

**Question 2.** Sam uploaded a month of invoices and asked for the total. Claude replied with one tidy figure and no working. The bank needs the exact total. What should Sam do?
- A. Ask Claude to compute it with code-executed analysis on the file, then spot check against a few invoices
- B. Ask Claude, are you sure, and accept the total if it repeats the same figure
- C. Paste the invoices into the chat as plain text and accept the new total
- D. Round the total to the nearest hundred and send it as an estimate

<details><summary>Answers and reasons</summary>

**Question 1: C.**
- A (wrong): Same skim for different stakes: the notice could hurt a guest
- B (wrong): Claude checking itself is not independent confirmation
- C (correct): Depth matched to stakes, facts verified, a person signs off
- D (wrong): Effort goes to the lowest-stakes draft: the logic is reversed

**Question 2: A.**
- A (correct): Exact tool for an exact number, plus an outside check
- B (wrong): A repeated answer is not independent confirmation
- C (wrong): Changes the input, not the method: still an estimate
- D (wrong): The bank needs an exact figure, not an estimate

</details>
