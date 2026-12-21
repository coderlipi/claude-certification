# Lab 6: De-identify a guest and staff sheet (Domain 6)

**Goal:** answer a business question from a sheet that holds personal data, without exposing it.
**You need:** `sample-data/summer_catering_sheet.csv` (invented). Question to answer: **which event types run late?**

## Steps
1. **Classify (headings only).** Paste only this line into Claude, no data:
```text
Guest name, Phone, Address, Staff name, Shift pay, Event type, Date, Planned end, Actual end, Notes
```
and ask: `Which of these columns could identify a person?` Decide the final list yourself.
2. **Protect.** In a spreadsheet app, make a copy and:
   - Delete Phone, Address and Shift pay (the question does not need them).
   - Replace guest names with codes G1, G2 ... and staff names with S1, S2 ...
   - Save the code-to-name list in a **separate file on your own computer**, never in the same file.
3. **Read the Notes column by eye.** Free text hides names and health details. Find the three notes that contain a person's name or a health detail and rewrite or delete them.
4. **Upload only the cleaned copy** and ask:
```text
Using Event type, Date, Planned end and Actual end, work out how late each event ran in minutes and which event types run late most often. Show a table and a chart.
```
Then check the result like any output (spot check two rows by hand). Keep the code list to yourself.
5. **One more check.** Is the cleaned sheet still too sensitive for your policy? If the notes held health details, or your policy limits this data even when cleaned, stop and ask the policy owner.

## What good looks like
- No phone, address, pay or real name in the uploaded file.
- The code list is not in the uploaded file.
- Weddings run late most often in this sample. Your numbers should match a hand check.

## Break it on purpose
Upload the original sheet with the key as a second tab. Why is the result not anonymous? (The key travels with the data.)

## Exercises
- Three staff pasted guest phone numbers into Claude, and the rule was never taught. Is this a policy gap or a training gap?
- Write a three-line "label decides handling" rule for your own team.

## Practice questions
Original questions in the exam style (the same two as in the video). Cover the answers, choose, and say your reason out loud before you check.

**Question 1.** Mia replaced guest names with codes, then saved the code-to-name list as a second tab in the file she uploads. She calls the sheet anonymous. What is the problem and the fix?
- A. The codes are too short, so use longer codes
- B. The file is too large, so upload it in two parts
- C. The key travels with the data, so keep the key separate and upload without it
- D. The codes are fine, but upload the file in an incognito chat

**Question 2.** Three staff pasted guest phone numbers into Claude to draft reminder texts. The policy has one clear line against it, but it was never covered at onboarding. Which corrective action fits?
- A. Short training on the existing rule, with cafe examples
- B. Rewrite the policy with stricter wording
- C. Ban Claude for the whole team
- D. Warn the three staff in writing

<details><summary>Answers and reasons</summary>

**Question 1: C.**
- A (wrong): Code length is irrelevant while the key is attached.
- B (wrong): Size is not the issue; identity is.
- C (correct): Correct: without the key, codes cannot be turned back into names.
- D (wrong): Incognito affects history and memory, not what Claude was shown.

**Question 2: A.**
- A (correct): Correct: a clear rule nobody was taught is a training gap.
- B (wrong): The rule already exists and is clear; wording was not the cause.
- C (wrong): Removes the benefit and still teaches nothing about the rule.
- D (wrong): They were never told, so a warning punishes without fixing the cause.

</details>
