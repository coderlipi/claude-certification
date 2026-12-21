# CCAO-F Mini Exam (30 questions, Sets A and B)

The 30 questions from the course video. Maple Street Cafe scenarios.

Answer each question first, then open the answer. All questions are original.

## Question 1  (Task Definition and Prompting)

Sam gives Claude rough notes about a late bread delivery and asks for a notice. The notice is accurate but runs to eight paragraphs, and the cafe wants a three-line message for the shop window. What should Sam change first?

- A. Paste the same notes again and hope for a shorter reply
- B. State the length and format wanted, then ask for a revised notice
- C. Tell Claude the notice is wrong and to try again
- D. Move the request to the most capable model

<details><summary>Answer</summary>

**B**

- A: wrong. Same request, same gap, so the same long result.
- B: correct. The facts were fine, so the missing length and format need to be stated.
- C: wrong. The content is accurate, and this gives no direction.
- D: wrong. A stronger model still cannot guess the window size.

</details>

## Question 2  (Output Evaluation and Quality Control)

Sam pastes a supplier's price list and asks Claude for a short summary table to use when ordering. The table looks neat. Which check is best before he orders from it?

- A. Ask Claude whether it is sure about the table
- B. Read only the first row and trust the rest
- C. Trust it, since Sam pasted the list himself
- D. Compare several table rows against the original price list

<details><summary>Answer</summary>

**D**

- A: wrong. Claude would restate its answer, not check the list.
- B: wrong. One row cannot reveal errors in the others.
- C: wrong. A correct source does not guarantee a correct summary.
- D: correct. Checking against the source is real verification, and orders cost money.

</details>

## Question 3  (Capability, Model, and Context Selection)

Alex uploads a spreadsheet of two hundred catering orders and needs the exact total and average. Which capability fits best?

- A. Code-executed analysis on the uploaded file
- B. A plain chat message asking Claude to add the numbers by eye
- C. An Artifact with a nicely designed table
- D. Memory, so Claude recalls the orders next time

<details><summary>Answer</summary>

**A**

- A: correct. Running code on the file gives exact sums.
- B: wrong. Language guessing can slip on long sums.
- C: wrong. An Artifact shows results well, but does not make sums exact.
- D: wrong. Memory stores small details and does not calculate.

</details>

## Question 4  (Workflow Design and Integration)

Mia wants Claude to help with unhappy customer emails. Which step should a person keep for themselves?

- A. Drafting a friendly first reply
- B. Summarising the long email thread
- C. Deciding whether to offer a $400 refund
- D. Listing three possible fixes to consider

<details><summary>Answer</summary>

**C**

- A: wrong. Drafting is low stakes, and a person can review it.
- B: wrong. Summaries are easy to check against the thread.
- C: correct. Money, judgment and accountability stay with a person.
- D: wrong. Options are only suggestions, and the person still chooses.

</details>

## Question 5  (Configuration and Knowledge Management)

Claude keeps opening every catering reply by mentioning last summer's two-for-one offer, which ended months ago. The Project instructions, files and Skill do not mention it. Where should Alex look first?

- A. Claude's memory, for a saved note about the old offer
- B. The model tier, by switching to the most capable one
- C. The knowledge files, by deleting all of them
- D. The instructions, by writing every rule in capital letters

<details><summary>Answer</summary>

**A**

- A: correct. Nothing else mentions the offer, so a saved memory is the likely source.
- B: wrong. A stronger model does not remove a saved note.
- C: wrong. The files do not mention the offer, so deleting them wastes work.
- D: wrong. Louder rules do not remove the stale note.

</details>

## Question 6  (Responsible Use, Data Protection, and Governance)

Alex wants Claude to pick which job applicant gets hired and send the rejection emails automatically. How should this use be handled?

- A. Let Claude decide, and add a line saying AI chose
- B. Never use Claude anywhere in hiring
- C. Let Claude decide, if the rejection emails are polite
- D. Claude may compare applications with the job criteria, but a person decides

<details><summary>Answer</summary>

**D**

- A: wrong. A label does not replace human accountability for hiring.
- B: wrong. Too extreme: comparing against criteria is a safe use.
- C: wrong. Polite wording does not make an automatic decision fair.
- D: correct. People are affected, so a person must make the decision.

</details>

## Question 7  (Task Definition and Prompting)

Alex needs a full catering proposal: market research, a menu, pricing and a cover letter. One giant prompt gives a messy result. What is the best approach?

- A. Run the giant prompt five times and pick the best
- B. Add even more detail to the same giant prompt
- C. Split it into stages, and check each result before the next
- D. Ask for only the cover letter and skip the rest

<details><summary>Answer</summary>

**C**

- A: wrong. Five messy tries do not fix a request too big for one step.
- B: wrong. A longer giant prompt is still too big to check.
- C: correct. Stages let you check each part before building on it.
- D: wrong. That drops parts of the job instead of sequencing them.

</details>

## Question 8  (Output Evaluation and Quality Control)

Claude's summary of the cafe's online reviews includes a quote from a named food critic. Mia never mentioned any critic. What is the best next step?

- A. Keep it, because a named critic makes the page more credible
- B. Look for the quote in the original reviews, and remove it if missing
- C. Ask Claude to confirm the quote is real
- D. Change the name to a local critic and keep the quote

<details><summary>Answer</summary>

**B**

- A: wrong. Credibility nobody supplied is exactly the invented kind.
- B: correct. A quote nobody supplied must be traced to a real source.
- C: wrong. Claude confirming itself is not independent proof.
- D: wrong. Renaming leaves the invented quote in place.

</details>

## Question 9  (Capability, Model, and Context Selection)

Every Monday Mia sorts five hundred short customer comments into praise, complaint or question. The job is simple and repetitive. Which model choice is best?

- A. The fastest, lower-cost model, since the job is simple
- B. The most capable model, because bigger is always better
- C. The most capable model with top effort, to be safe
- D. Whichever model the last chat used

<details><summary>Answer</summary>

**A**

- A: correct. Simple, high-volume sorting suits the fast option, and quality holds.
- B: wrong. That adds cost and waiting for a job needing neither.
- C: wrong. Top effort adds cost without improving simple sorting.
- D: wrong. Pick the model for the task, not by habit.

</details>

## Question 10  (Workflow Design and Integration)

Sam repeats the same month-end report steps in every new chat, and sometimes skips one. What is the best way to redesign this?

- A. Keep one very long chat open for all months
- B. Let each person word the steps their own way
- C. Mention the steps once and hope memory keeps them
- D. Save the steps in a Project or Skill, so every run starts the same

<details><summary>Answer</summary>

**D**

- A: wrong. Old months pile up on the desk and blur the new one.
- B: wrong. Different wording gives different results each month.
- C: wrong. Memory is loose and cannot guarantee every step happens.
- D: correct. A saved set of steps gives the same start every time.

</details>

## Question 11  (Configuration and Knowledge Management)

Mia connects Google Drive to the cafe Project. The Drive holds three hundred files, mostly old drafts and personal photos. What is the best step?

- A. Connect everything so nothing is missed
- B. Choose only the current menus and price lists for the Project
- C. Upload copies of everything as well
- D. Skip files and rely on memory for prices

<details><summary>Answer</summary>

**B**

- A: wrong. Old drafts and photos add noise that muddies answers.
- B: correct. A small, current set keeps answers focused.
- C: wrong. Copies double the noise and go stale quickly.
- D: wrong. Memory is no place for prices that change.

</details>

## Question 12  (Responsible Use, Data Protection, and Governance)

Sam wants Claude to draft payment reminders from a customer list. Choose two fields he should leave out before pasting.

- A. Customer first name
- B. Amount owed
- C. Card number
- D. Home address

<details><summary>Answer</summary>

**C, D**

- A: wrong. The reminder needs a name to be friendly and clear.
- B: wrong. The amount owed is the point of the reminder.
- C: correct. Card numbers are not needed for a reminder and are risky to share.
- D: correct. A home address adds risk, and the reminder does not need it.

</details>

## Question 13  (Output Evaluation and Quality Control)

Mia has two Claude drafts: a short note to staff about a moved break, and a contract for a wedding client. Which draft needs the deepest review before it goes out?

- A. The note to staff, because many people read it
- B. Both the same, since Claude wrote both
- C. The wedding contract, because it is external with real consequences
- D. Neither, since both are only drafts

<details><summary>Answer</summary>

**C**

- A: wrong. Many readers, but a moved break is low stakes.
- B: wrong. Review depth follows the stakes, not who wrote it.
- C: correct. Review depth follows the stakes and the audience.
- D: wrong. Drafts that leave the building still need a person's check.

</details>

## Question 14  (Capability, Model, and Context Selection)

Mia pastes a long supplier contract and asks about the cancellation clause. Claude's answer ignores the clause, and the contract is her only source. What is the best next step?

- A. Paste the whole contract again without any changes
- B. Ask Claude to quote the clause first, then answer from the quote
- C. Ask the same question in capital letters
- D. Switch to the fastest model for a quicker answer

<details><summary>Answer</summary>

**B**

- A: wrong. Same input, same chance of missing the clause.
- B: correct. Quoting the exact text first points Claude at the part that matters.
- C: wrong. Louder wording does not point Claude at the clause.
- D: wrong. A faster model does not read the clause any better.

</details>

## Question 15  (Responsible Use, Data Protection, and Governance)

The cafe drafts replies to customer reviews with Claude, and a person edits each one. A customer asks whether a human wrote their reply. Cafe policy says to be open about AI help when it matters to the reader. What is the best response?

- A. Say a person wrote every word, since a person edited it
- B. Ignore the question, since the reply was good
- C. Say Claude helped draft it, and a person reviewed and sent it
- D. Stop using Claude for any customer replies

<details><summary>Answer</summary>

**C**

- A: wrong. Claiming sole authorship is false when Claude drafted it.
- B: wrong. Avoiding a direct question damages trust.
- C: correct. It is honest, and it shows who is accountable for the reply.
- D: wrong. Too extreme: honest disclosure fixes the problem.

</details>

## Question 16  (Task Definition and Prompting)

Mia attached the price list and wrote: Write a quote for thirty guests, and make it look nice. The prices are right, but the quote is one long paragraph and she wanted a table. What caused the gap?

- A. Missing context: she should attach the price list again
- B. Wrong strategy: she should split the quote into stages
- C. A weak model: she should switch to the most capable one
- D. An ambiguous instruction: look nice does not say table, so name the format

<details><summary>Answer</summary>

**D**

- A: wrong. The prices are right, so the context was not missing.
- B: wrong. A one-step quote needs no stages, and the format is the issue.
- C: wrong. The numbers are correct, so capability is not the problem.
- D: correct. Nice is vague, and naming the table fixes the real gap.

</details>

## Question 17  (Output Evaluation and Quality Control)

Mia asks Claude to answer a guest's question about nuts in the banana bread. The draft says it is nut-free. The kitchen's own allergen record says may contain nuts. How should the draft be classified?

- A. Needs light revision: soften the tone and send
- B. Needs human correction: fix the claim from the kitchen record before sending
- C. Ready to use, since Claude sounded sure
- D. Ask Claude to try again and send the new version

<details><summary>Answer</summary>

**B**

- A: wrong. The problem is a false claim, not the tone.
- B: correct. A wrong safety claim must be corrected by a person using the real record.
- C: wrong. Sounding sure says nothing about whether it is true.
- D: wrong. A new draft can invent another unsupported claim.

</details>

## Question 18  (Capability, Model, and Context Selection)

Alex wants every catering chat to know the price tiers and the friendly tone, but not the staff hiring chats. Which setup is best?

- A. Memory, saying the catering details once
- B. Paste the details at the start of each catering chat
- C. A catering Project with the details as instructions and files
- D. Incognito chats for everything catering

<details><summary>Answer</summary>

**C**

- A: wrong. Memory carries details broadly, including into hiring chats.
- B: wrong. Pasting repeats work and drifts between people.
- C: correct. A Project keeps the details inside catering work only.
- D: wrong. Incognito leaves out memory and history, it teaches no price tiers.

</details>

## Question 19  (Workflow Design and Integration)

Alex redesigns how customer complaints are handled. Which assignment of steps is best?

- A. Claude reads, sorts and drafts; Alex approves, sends and decides compensation
- B. Claude reads, sorts, drafts and sends; Alex checks a sample weekly
- C. Alex reads, sorts and drafts everything; Claude only spell-checks
- D. Claude decides compensation; Alex sends the emails

<details><summary>Answer</summary>

**A**

- A: correct. Claude handles drafting, and a person keeps approval and money decisions.
- B: wrong. Replies reach customers before anyone has checked them.
- C: wrong. That under-uses Claude on sorting and drafting.
- D: wrong. Compensation needs human judgment and accountability.

</details>

## Question 20  (Configuration and Knowledge Management)

The Weekly Orders Project has produced a good sheet for months. After an update last week to the Skill that builds it, the allergen column disappears. Instructions, files and memory are unchanged. Which layer should be checked first?

- A. The instructions, since drift is the usual cause
- B. The knowledge files, by refreshing every one
- C. The Skill, since it changed last week and builds the sheet
- D. The model tier, by trying the most capable

<details><summary>Answer</summary>

**C**

- A: wrong. They are unchanged, so they cannot explain a new symptom.
- B: wrong. They are unchanged, and the symptom is a missing column.
- C: correct. The only thing that changed is the Skill, so start there.
- D: wrong. A stronger model does not repair a changed Skill.

</details>

## Question 21  (Responsible Use, Data Protection, and Governance)

Cafe policy says no customer personal data in AI chats. Staff keep asking whether catering order forms, which hold names and phone numbers, count. The policy never mentions order forms. What is the gap, and the fix?

- A. A training gap: rerun the existing policy training
- B. A policy gap: update the policy to say how order forms are handled
- C. A tool gap: block Claude for the whole cafe
- D. No gap: staff should decide for themselves

<details><summary>Answer</summary>

**B**

- A: wrong. Staff know the policy, but it does not cover order forms.
- B: correct. The rule is silent on order forms, so the policy needs fixing.
- C: wrong. Blocking everything ignores that the policy is unclear.
- D: wrong. Unclear rules leave staff guessing and risk customer data.

</details>

## Question 22  (Output Evaluation and Quality Control)

Mia has Claude's nine hundred word analysis of the weekend rush. She must tell busy cooks in a quick staff message. What is the best adaptation?

- A. Paste all nine hundred words, since it is accurate
- B. Send a link to the full analysis and say read it
- C. A few short bullets, with the action for them first
- D. A formal report with headings and a summary

<details><summary>Answer</summary>

**C**

- A: wrong. Accurate does not mean right for busy cooks.
- B: wrong. Cooks will not open it, so the point is lost.
- C: correct. Fit the length and form to the reader and the channel.
- D: wrong. A report suits a manager, not a quick message.

</details>

## Question 23  (Workflow Design and Integration)

Mia explains Claude to new part-time staff who have never used AI. Which statement is best?

- A. Claude is reliable on cafe facts, so check only big jobs
- B. Claude is too risky for real documents, so brainstorming only
- C. Claude remembers every chat, so nobody re-explains anything
- D. Claude drafts and sorts fast; a person checks facts and decides

<details><summary>Answer</summary>

**D**

- A: wrong. That overstates it: invented facts can appear in any job.
- B: wrong. That understates it: drafting and sorting are strengths.
- C: wrong. New chats start blank, so that promise is false.
- D: correct. It states strengths and the human oversight, without overselling.

</details>

## Question 24  (Configuration and Knowledge Management)

Mia sets up Project instructions for customer replies. Choose two items that belong in the persistent instructions, not in each request.

- A. Always use a warm tone and sign off as Maple Street Cafe
- B. Today's customer name and order details
- C. Always put the allergen note on the last line
- D. Reply to the Brown family about their Friday cake

<details><summary>Answer</summary>

**A, C**

- A: correct. A steady tone is a rule for every reply.
- B: wrong. That changes every time, so it goes in the request.
- C: correct. A fixed allergen line must be the same every time.
- D: wrong. That is one job, so it goes in the request.

</details>

## Question 25  (Capability, Model, and Context Selection)

Mia must check a three-year catering contract for clashing clauses before a costly renewal. Which choice is best defended?

- A. The fastest model, to keep costs low
- B. The most capable model with higher effort, then a person reviews the result
- C. The balanced model with low effort, as for any email
- D. The most capable model, and skip the review

<details><summary>Answer</summary>

**B**

- A: wrong. Saving cost on a complex, costly job risks missed clauses.
- B: correct. Complex and costly work earns the stronger option plus review.
- C: wrong. Everyday settings fit everyday work, not this job.
- D: wrong. A stronger model still needs a person's review.

</details>

## Question 26  (Task Definition and Prompting)

Twelve messages into a chat, Claude keeps mixing two versions of the lunch menu. Mia has corrected it three times. What is the best move?

- A. Restart with a clean prompt that states the final menu
- B. Make a fourth correction in the same chat
- C. Ask Claude to forget the older version
- D. Switch to the most capable model in this chat

<details><summary>Answer</summary>

**A**

- A: correct. A clean start removes the mixed versions.
- B: wrong. Corrections pile up, and the clutter keeps confusing it.
- C: wrong. Both versions are still on the desk.
- D: wrong. A stronger model still reads the same cluttered chat.

</details>

## Question 27  (Workflow Design and Integration)

Alex wants a plan for a second cafe location, using research and the cafe's sales spreadsheet. Which step should come first?

- A. Start research on every nearby town
- B. Have Claude ask Alex questions to pin down goals, budget and deadline
- C. Upload the spreadsheet and ask for projections
- D. Draft the final plan, then fill in the gaps

<details><summary>Answer</summary>

**B**

- A: wrong. Without goals, research wanders and wastes effort.
- B: correct. Clear requirements come first and guide every later step.
- C: wrong. Numbers without a goal give projections for nothing.
- D: wrong. Writing the plan first buries unsupported guesses inside it.

</details>

## Question 28  (Configuration and Knowledge Management)

A Project has a Drive connection plus twenty uploaded old menus. Claude sometimes quotes outdated prices. What is the best fix?

- A. Upload more copies of the new menu to outvote the old
- B. Add an instruction to use the newest menu
- C. Tell Claude in chat to forget the old prices
- D. Remove the old menus, so only the current menu remains

<details><summary>Answer</summary>

**D**

- A: wrong. More copies add noise, and the old menus remain.
- B: wrong. Claude must still guess which menu is newest.
- C: wrong. The files stay in the Project, so the prices stay too.
- D: correct. Removing stale files is the surest way to stop stale prices.

</details>

## Question 29  (Output Evaluation and Quality Control)

Claude's research note for Alex cites a report, and the link opens a real page. The page says something different from Claude's claim. What should Alex do?

- A. Treat the claim as unsupported, and correct it to match the page
- B. Keep the claim, because the link works
- C. Keep the claim, since Claude cited a real source
- D. Ask Claude why the page differs, and keep the claim

<details><summary>Answer</summary>

**A**

- A: correct. The source must support the claim, and here it does not.
- B: wrong. A working link does not mean the page supports the claim.
- C: wrong. A real source does not support a claim it contradicts.
- D: wrong. Claude's explanation does not change what the page says.

</details>

## Question 30  (Responsible Use, Data Protection, and Governance)

A guest emails an angry complaint saying she got sick after lunch. Mia wants Claude to draft the reply. How should this use be classified?

- A. Appropriate with safeguards: Claude drafts, Alex reviews, nothing is sent automatically
- B. Appropriate as is: Claude can reply on its own
- C. Inappropriate: Claude must never touch complaints
- D. Appropriate if Claude admits fault so the guest calms down

<details><summary>Answer</summary>

**A**

- A: correct. A draft helps, while a person owns the sensitive reply.
- B: wrong. A health claim needs a person's care before any reply.
- C: wrong. Too strict: a reviewed draft is a safe, useful use.
- D: wrong. Admitting fault is a decision for a person to make.

</details>
