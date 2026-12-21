# Domain 3: Capability, model and context selection

*Weight on the exam: 15%.*
*Facts checked 19 Dec 2026 against exam guide v1.1.*

Mia has one afternoon to build a catering proposal for a wedding of 120 guests. She opens a single chat and does everything in it. She pastes the menu, asks for exact totals, asks about wedding trends, and asks for a pretty document. The chat grows, the totals look shaky, and the document is buried somewhere in the scroll.

Claude did not fail her. She used one tool for five jobs.

This domain is about choosing: which capability, which model and how much effort, and how to keep a long piece of work from falling apart. The guide calls the three skills Capability Selection, Model and Effort Selection, and Context and Memory Management.

## Choosing the capability

A builder does not hammer in every screw. They look at the job, then reach for the right tool. Claude's wall of tools is the same map from chapter 00:

- **Chat** is the open table: talk, upload files, get a quick answer. Right for a one-off, like rewording one email.
- **A Project** is a binder that every chat inside it starts with. Right for work that repeats, like all of the cafe's catering.
- **An Artifact** is a side panel for something you keep editing, like the wedding proposal itself.
- **Research** is for questions that need many sources, and gives a report naming them. Mia uses it for wedding menu trends, and still opens the key sources.
- **Code-executed analysis** is for numbers that must be exact. You can get a smooth-sounding guess at the total for 120 plates, or have Claude run the sum on the file. For money, choose the run.
- **Skills** are a packaged way to do a repeatable job the same way every time, like Alex's weekly order sheet.
- **Connectors** let Claude read from your own places, such as the menu in Google Drive, so nobody pastes it by hand.
- **Memory** carries small lasting details between chats, like the closing day.

What the exam really tests is combining them. Watch Mia redo her afternoon. The menu stays in Drive and a connector reads it. The cafe's rules sit in a Project. Code-executed analysis works out the exact totals. The proposal lives in an Artifact she can polish. Four tools, four jobs, no scroll of chaos.

A second story. Alex wants a monthly report of catering orders by neighbourhood, built from three spreadsheets, in the same layout next month. A plain chat means pasting the files again and hoping the layout matches. Better: a connector for the files, code-executed analysis for the counts, and a Skill so the layout is identical every month.

To choose quickly, ask four things. What is the job? How exact must the answer be? Where does the material live? Will it happen again? A one-off points to chat, a repeat to a Project or Skill, exactness to analysis, and your own files to a connector.

People lose points here when a wrong answer handles one need in the story and ignores another, like a plain chat for a weekly job. So read the story, list the needs, then match tools to needs.

Quick check. Sam must turn a pile of receipts into exact monthly totals. Alex wants a menu page he can keep tweaking. Mia wants every new chat to know the cafe's tone. That is analysis, an Artifact, and a Project.

## Choosing the model and the effort

Alex sets the most capable model at full effort to sort the daily inbox into orders, invoices and questions. It works, but every batch takes ages: a head chef washing spoons. The next week he swings the other way and gives the fastest model the wedding contract wording, and it misses a clause. Both choices were wrong, in opposite directions.

Think of three kitchen helpers: a quick one for simple jobs, a solid all-rounder, and a head chef for hard, high-stakes dishes. Models come in tiers in much that way, from faster and lighter to more capable. We have not verified the current model names, and they change, so read your model selector and think in tiers. The guide says it does not test prices or sizes.

Effort is the second dial: how hard Claude thinks before answering. More effort usually means a slower, costlier reply but better work on tricky tasks. Less is quicker and plenty for easy ones. A student can glance at a sum or work it out on paper, and both are right for different questions.

Three questions set the dials: how hard is the task, how much would a mistake cost, and how fast is the answer needed? The inbox is easy, cheap to get wrong, and better fast, so use the faster tier. The wedding contract is hard to read and expensive to get wrong, so use the most capable tier with more effort, and a person still reviews it.

Here is the part that surprises people. Faster and cheaper is sometimes simply the right answer, not a compromise. If the quick model does a simple job as well, the bigger one adds only waiting and cost.

You should be able to defend the choice against the alternatives. A colleague says "use the most capable model for the inbox, just to be safe." The reply: the sort is simple, a mistake is cheap, we spot-check a few results, and the faster model gives the same quality sooner. "Safe" alone is not a reason.

The exam gives a task, its stakes and a time limit, then four model-and-effort options. Two traps: always picking the strongest, and always picking the cheapest. Both ignore the story.

Sam wants forty files renamed into a neat pattern today: fastest tier, low effort. Alex wants a legal-style review of a supplier deal: most capable, higher effort, and a human reads the result.

## Long work, memory and context

Mia has planned the wedding in one chat for three weeks. Now Claude suggests a dish with nuts, though early on Mia said one guest is allergic. The chat is huge and the early rule is buried. On top of that, memory still says the cafe closes on Sundays, which stopped being true last month. Two quiet problems: a crowded chat and a stale memory.

You have four moves.

- **Restart**: open a new chat when the job changes or the chat is clogged.
- **Summarise**: ask Claude to write down the decisions, the open items and the rules, then carry that note into the fresh chat.
- **Persist**: put lasting rules and files into a Project so every chat starts with them.
- **Rely on memory**: for small lasting details, never for important rules that must not be missed.

Mia asks Claude for a short summary of the guest numbers, menu choices and allergy rule. She saves the allergy rule and the menu in a Project and starts a fresh chat inside it, so every chat there begins with the rule already on the desk.

How do you choose between a Project and memory? Ask what happens if it is forgotten. If forgetting causes a real mistake, as with the allergy rule, it goes in a Project, where you control the text. If it is a small annoyance, like a preferred greeting, memory is fine.

Memory is not set-and-forget. Old or slightly wrong entries steer answers quietly. Open the memory settings now and then, read each entry, edit what is off and delete what is wrong. Mia fixes one and deletes another.

An **incognito chat** leaves out your history and your memory. It suits a chat that should leave no trace, like a private question about a staff member's pay, and it is a clean start with no stored details. It is a poor place for lasting work, since nothing is kept.

The exam shows you a symptom, and you match the move:

| Symptom | Move |
|---|---|
| Early rules lost in a long chat | Summarise and restart, or move the rules into a Project |
| Claude keeps using an old fact | Review, edit or delete the memory entry |
| Something that must leave no trace | Incognito chat |

Practise. Claude keeps calling the cafe by an old name: fix the memory entry. Sam has a private question that should not be remembered: go incognito. Mia's chat is two hundred messages long: summarise and restart in a Project.

## Try it

Lab 3 runs one real task on two tiers: a reply to a customer asking about a gluten-free order for twenty people, once on the fastest model and once on the most capable. You compare speed, completeness and fit for the stakes on a small scorecard. A gluten-free promise can matter for someone's health, so check what each reply claims against the kitchen records, and have a person read it before it goes out. Open [../labs/lab3](../labs/lab3).

## Check yourself

1. A team wants a monthly orders-by-area report from three spreadsheets in Google Drive, laid out identically every month. Which capabilities would you combine, and what does each one do?
2. Someone argues that the most capable model at maximum effort should always be used "to be safe". Give a short defence of using the fastest model for a simple, low-stakes sorting job.
3. A wedding-planning chat has gone on for weeks and Claude has started forgetting an early allergy rule. What two moves would you make, and why not rely on memory for that rule?

<details>
<summary>Answers</summary>

1. A connector to read the spreadsheets from Drive, code-executed analysis for the exact counts, and a Skill so the layout is the same every month. A Project could also hold the cafe's rules.
2. The task is simple, a mistake is cheap, a few results can be spot-checked, and the faster model gives the same quality sooner. "Safe" is not a reason unless the stakes call for it.
3. Ask Claude to summarise the decisions and rules, then save the allergy rule in a Project and continue in a fresh chat there. A forgotten allergy rule causes a real mistake, so it belongs in a Project where you control the text, not in memory.

</details>

---

Previous: [02 Output evaluation and quality control](02-output-evaluation-and-quality-control.md) | Next: [04 Workflow design and integration](04-workflow-design-and-integration.md)
