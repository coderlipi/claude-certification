# Domain 4: Workflow design and integration

**Exam weight: 18%.** Facts checked 19 Dec 2026 against exam guide v1.1.

Earlier domains asked whether you can write a good prompt. This one asks whether you can run real work with Claude, and whether someone else can run it after you. The guide names four parts: end-to-end deliverable workflows, delegation and workflow redesign, repeatable workflow design, and capability communication. We take them in that order.

Maple Street Cafe again. Alex owns the place, Mia runs catering, Sam does the books.

## Running a deliverable from start to finish

Friday afternoon. A local company asks Mia to plan a weekly lunch for 120 people. She types one line into Claude: "Make me a plan for this lunch program." A neat plan comes back in seconds. It quotes a price per head Mia never mentioned, a menu no kitchen could cook in bulk, and says nothing about budget.

Fast, yes. Ready, no. The prompt being short was only part of it. The real mistake was treating a big deliverable (the finished piece of work someone is waiting for) as one step. Run it in four.

**Requirements first.** Before Claude writes anything, tell it the goal and say "interview me before you start". It comes back with questions: how many people, which days, what budget, who approves it, any allergies. Mia answers and the job suddenly has edges. This stage feels slow and saves the most time. Skip it and Claude plans for the wrong headcount in the wrong week, and every later stage works hard on the wrong problem.

**Then research, with sources.** Mia asks how other cafes price office lunches and tells Claude to name every source. The report comes back with links. A citation is a pointer to where you can check a claim. It is not proof of the claim. Open the sources that carry the weight of the report and see whether they say what the report says.

**Then analysis, done by code.** Mia has twelve weeks of catering orders in a spreadsheet and wants the average order size, the busiest day and the cost per head. If Claude does sums "in its head" in a chat, you get a number that looks right and is slightly off. With code-executed analysis, Claude runs code on the file, shows what it ran, and the figures are calculated rather than guessed. When a number has to be exact, code does the arithmetic.

**Finally, the plan.** Claude pulls together the needs, the research and the exact figures. A plan is not a summary. A summary says what we learned. A plan says who does what, by when, and what is still open.

The stages lean on each other, so check at every hand-over. The answers from stage one steer the research, and the numbers from stage three feed the plan. If a wrong number slips through at stage three, stage four will present it beautifully. Does the research answer the needs we wrote down? Do the figures match the file? Is every step in the plan backed by something above it? Keeping decisions in a Project, or in a short written summary, means every stage works from the same facts.

The exam gives you a research-and-planning job and several ways to start. The answer that follows the lifecycle wins. The losers skip a stage, push everything through one giant prompt, or let Claude guess arithmetic.

Quick test: Mia's boss asks how many lunches were served on Fridays last quarter. Which stage, and which tool? Stage three, with the order file and code. Not an estimate from memory.

## Deciding who does each step

Alex wants to speed up catering complaints. Today an email arrives, someone sorts it, someone writes a reply, someone decides on a refund, someone phones the upset customer, someone logs the case. "Let Claude do all of it," says Alex. Mia hesitates. Last month a late delivery ruined a birthday party, and that customer was properly angry.

Both have a point. The way out is to stop treating the workflow as one lump and give each step one of three labels:

- **AI-executed**: Claude does it and the result is used as it is.
- **Human-retained**: a person does it and Claude does not.
- **Human-reviewed**: Claude does it, then a person checks it before it counts.

To choose, ask four things about the step. Can it be undone? A draft can be deleted, but a sent email or a paid refund cannot be pulled back. What is lost if it goes wrong? Does it need a person's judgment or empathy? And who has to answer for the result?

Run the complaint workflow through them. Sorting the inbox is reversible and low stakes, so it is Claude's. Drafting the reply: Claude writes it and a person reads it before it goes, so human-reviewed. The refund involves money and someone accountable, so a person keeps it. Phoning the upset customer needs empathy and has Mia's name on it, so it is human-retained. Logging the case is routine and goes to Claude.

When one question gives a loud "no" (it cannot be undone, say), that step should not be left to Claude alone.

People misuse the middle label, so a word on it. Human-reviewed does not mean someone glances at the screen. It means a person who knows the subject really checks the work and is free to change or stop it. The more a mistake would cost, the closer the look.

### Two ways to get it wrong

Over-delegation is giving Claude a step a person should keep or at least check. You can spot it: a refund goes out with nobody approving it, a hurt customer gets a cheerful template, or something goes wrong and nobody can say who was responsible. Claude can write an apology. A person has to mean it.

The mirror mistake is under-delegation, holding back safe work out of nervousness. If Mia sorts forty complaint emails by hand every morning, nobody is protected by that, and her time is gone from the steps that need her. The goal is the right worker for each step, not fewer machines.

Redesigning the workflow means keeping the steps, changing the labels and writing down an owner for each.

On the exam you get a workflow and decide which steps Claude executes, which a person keeps and which need review. "Hand it all over because it is faster" loses, and so does "hand over nothing because it is risky". Go step by step.

Try one before reading on. Sam has three tasks: turning a photo of a supplier invoice into a spreadsheet row, telling a long-time supplier the cafe is ending their contract, and writing the weekly order summary. The invoice row goes to Claude with a quick check. Ending the contract is human-retained. The summary is Claude's, reviewed before it is shared.

## Making it repeatable

Every Monday Sam builds the weekly catering quote sheet, and every Monday he types a slightly different prompt into a fresh chat. The layout shifts, the totals sometimes disagree, and last week a dish went missing. When Sam is on holiday, Mia has a go and gets yet another layout. The task repeats. The method does not.

Think of a recipe card taped inside a cupboard. Anyone can follow it and the soup tastes the same. A repeatable workflow is that card for work with Claude, and you already know the ingredients:

- A **Project** holds the instructions and files, so every chat starts informed.
- A **Skill** packages the method, so the job is done the same way each time.
- A **connector** reads the live menu from Drive, so nobody pastes an old copy.
- A **code step** does the sums, so totals are exact.

Now the new Monday. Sam and Mia both open a chat inside the same Maple Street Cafe Project. The instructions describe how the quote sheet must look, the menu comes from the connected file, and each types one short request. Same layout, exact totals, every dish.

Write the Project instructions like a note to a new cook: who the sheet is for, which layout, which dishes are on the menu, and what to do when something is missing (ask, do not invent). Add the checks a person will make.

Then test it properly. Ask someone who did not build it to run it with a fresh request. If they get stuck, the note is missing a step, so fix the note, not the person. And keep a person in the loop: this sheet goes to a client with money on it, so it is human-reviewed before it leaves.

Repeatable also means someone else can own it. Say Sam moves roles and Jordan takes over the quote sheet. A hand-off is not forwarding a chat. It is a short note kept with the Project: what the workflow is for, what goes in, the steps, the checks a person must make, who approves the result, and how to update the menu file. Lab 4 has you write one.

The exam version: a weekly task gives different results for different people, so what is the best redesign? A Project with instructions and files, a Skill for the method, live sources through connectors, code for exact numbers and a hand-off note. Weak answers are "everyone writes a better prompt each week" and "share one person's saved chat". Someone's chat history is not a method.

Match these without scrolling up. Sam wants quotes to always use today's menu (connector). Mia wants every quote to look the same (Project with instructions). Alex wants totals never off by a cent (code step).

## Explaining it honestly

Monday meeting. Alex presents the new workflow and says, "It's magic, it does everything." Sam looks worried and asks whether it will replace the bookkeeping. Mia asks if she can trust what it writes. Rattled, Alex swings the other way: "Well, it's only a toy." Both sentences are wrong, and they cost different things.

Overselling makes people stop checking, and trust breaks at the first mistake. Underselling hides real help, so nobody tries it and the time saving never arrives. The team deserves an honest job description, like you would give a new, very fast helper. The guide calls this capability communication, and an honest message has four parts:

1. What Claude can do reliably for this job.
2. What it cannot do reliably.
3. The human oversight that stays in place.
4. A realistic expected outcome.

Alex's better version: "Claude will draft our quote sheets in minutes. Sam still checks the totals, and nobody loses their job over this. Expect a faster first version, not a finished one."

Change the words for the listener, not the truth. Sam wants to hear that Claude drafts and totals while he signs off the numbers. Mia wants faster first drafts with the decisions still hers. A new supplier needs to know that replies may be drafted with AI help and checked by a person. Plain words for people new to AI, no jargon.

On the exam, a stakeholder new to AI asks what Claude will do for the team. The good answer names reliable tasks, limits, the oversight that stays and a realistic result. The bad ones promise perfect accuracy or call Claude a toy.

## What to remember

- Big deliverables run in stages: requirements, research you can check, analysis by code, plan. Check at every hand-over.
- Label every step AI-executed, human-retained or human-reviewed, using reversibility, stakes, empathy and accountability.
- Repeatable work is a Project, a Skill, a connector and a code step, handed off with a written note and a named owner.
- Describe Claude to others with its limits and the oversight in the same breath.

**Try it:** [Lab 4](../labs/lab4/README.md) has you turn one catering request into a labelled, repeatable workflow.

## Check yourself

1. A company asks Jordan for a six-week staff-training plan. Jordan pastes the request into Claude and asks for "the full plan, with costs". What should have happened first, and why?
2. Sam's team sorts supplier emails. Someone proposes that Claude read each one, draft a reply, decide whether to hold back a payment and send the reply on its own. Which parts would you change, and what label does each step get?
3. Mia built the weekly quote Project. A new colleague tries it and gets a different layout from Mia's. Is the best fix to ask the colleague to write a better prompt? Say why or why not.

<details>
<summary>Answers</summary>

1. Requirements. Claude should ask about headcount, budget, who approves it, deadlines and anything the plan must avoid before it drafts anything. Without that, a polished plan is built on guesses.
2. Reading and drafting are reversible and low stakes, so Claude can do them, with drafts human-reviewed. Holding back payment is a money decision with a person accountable, so it is human-retained. Sending cannot be undone, so a person approves each reply first.
3. No. The variation points to a missing method, not a bad prompt. Check the Project instructions and shared files, fix the instructions or the Skill that set the layout, then test again with someone new. Fix the note, not the person.

</details>

---

Previous: [Domain 3, capability model and context selection](03-capability-model-and-context-selection.md) | Next: [Domain 5, configuration and knowledge management](05-configuration-and-knowledge-management.md)
