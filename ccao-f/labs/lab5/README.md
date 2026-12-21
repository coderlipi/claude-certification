# Lab 5: Build and repair the cafe Project (Domain 5)

**Goal:** put each need in the right place (instructions, files, connector, Skill, memory), then repair a Project by finding the stale layer.
**You need:** Projects enabled on your account. `sample-data/menu_current.txt`, `sample-data/menu_old.txt`, `sample-data/catering_price_list.txt`. If you cannot use connectors or Skills, do those steps on paper: write which pocket each need would go in and why.

## Part A: Build
1. Create a Project called **Catering Quotes**.
2. Instructions (rules come first):
```text
Warm tone. Sign off as Maple Street Cafe.
List allergens as bullets. No nuts anywhere in the kitchen.
Ask Mia if information is missing. Never guess a price.
```
3. Knowledge: upload `menu_current.txt` (a fixed file). If you have a connector, point it at one current folder for live prices. If a Skill is available, attach the weekly order sheet layout.
4. Sort each need into a pocket:

| Need | Pocket |
|---|---|
| Always warm tone, always show allergens | Instructions |
| The current menu | Knowledge file |
| Prices that change often | Connector to one current folder |
| One fixed weekly layout | Skill |
| A fact learned in conversation | Memory (review it regularly) |

## Part B: Break it, then repair it
1. Remove `menu_current.txt` and upload `menu_old.txt` instead. Ask for a quote that includes the soup and roll and a pasta pot.
2. The quote shows a dish that left the menu. Ask: **which layer went stale?** Check in order: instructions (fine), Skill (unchanged), memory (clean), knowledge (two months old).
3. Swap in `menu_current.txt`. Test the same request. The old dish should be gone.

## What good looks like
- You can name the stale layer in one sentence and say why the other layers were not the cause.
- Nothing from another client's files sits in this Project.

## Exercises
- A whole Drive is connected and answers mix old menus with bookkeeping. What is the fix? (Hint: one current folder.)
- Review memory: find one entry that was true once and is now wrong, edit or delete it.

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Mia's Catering Quotes Project must always use a warm tone, always show allergens, and build the weekly order sheet in one fixed layout. Which setup is best?
- A. Tone and allergens as instructions, the layout as a Skill
- B. All three as separate uploaded files
- C. All three typed into every request
- D. Allergens as a Skill, the tone as a knowledge source

**Question 2.** Sam connected a whole Drive to the Catering Quotes Project. Answers now mix old menus and unrelated bookkeeping files. What is the best fix?
- A. Upload every file again as a fresh copy
- B. Switch to a different model
- C. Point the connector at one current folder and move old files out
- D. Add instructions saying ignore old files

<details><summary>Answers and reasons</summary>

**Question 1: A.**
- A (correct): Right: rules go in instructions, a fixed procedure suits a Skill
- B (wrong): Files hold facts, not behaviour rules
- C (wrong): Retyping invites missed lines and uneven results
- D (wrong): Mixes the pockets: tone is a rule, not a fact

**Question 2: C.**
- A (wrong): More copies add more noise and go stale
- B (wrong): The cause is noisy knowledge, not the model
- C (correct): Right: current, relevant and free of noise
- D (wrong): A rule cannot reliably sort a messy folder

</details>
