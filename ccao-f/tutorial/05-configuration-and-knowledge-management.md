# Domain 5: Configuration and knowledge management

**Exam weight: 15%.** Facts checked 19 Dec 2026 against exam guide v1.1.

This domain is about setting Claude up once so that every chat starts well, and then keeping that setup healthy. There is very little "how do I click this" in it. The exam cares about where a thing belongs and what to do when a setup goes off. The official objectives are project configuration, connector and knowledge management, persistent-instruction design, and the configuration lifecycle.

## Which pocket does it go in?

Alex builds a Project for catering quotes and drops everything into it in one go: the tone rules, the full menu, the weekly order layout, and last year's wedding file from a different client. Mia asks for a quote and gets the wrong tone, an old price and a name from another event. It was all in the binder. Nothing was in the right pocket.

Picture a binder with three pockets.

The first is a **rules card** stuck on the wall: how we behave here. In Claude's terms that is the Project's *instructions*. Tone, format, what to always do, what never to do.

The second is a **reference shelf**: things you look up. That is a *knowledge source*, a file or document like the menu.

The third is a **recipe card**: the steps for one job we repeat. That is a *Skill*, a packaged way of doing something the same way every time. It can be ready-made or approved by your organisation.

A fourth idea sits beside them. *Scoped memory* means what Claude remembers stays limited to one work stream rather than leaking across everything you do.

To sort any requirement, ask three questions. Is it about how to behave? Instruction. Is it a fact Claude must look up? Knowledge source. Is it a procedure whose steps must come out the same every time? Skill.

| Cafe requirement | Pocket |
|---|---|
| Write in a warm, short style | Instruction |
| The current menu with allergens | Knowledge source |
| The weekly order sheet, built the same way every Friday | Skill |
| Another client's wedding file | Nowhere in this Project |

That last row matters. Unrelated work gets its own Project. Catering quotes live in one, Sam's bookkeeping in another, each with its own instructions, files and memory. Mix them and habits leak: a bookkeeping style turns up in a guest email, an old client's detail appears in a new quote.

Alex made two classic mistakes. He pasted the whole menu into the instructions. Menus change, and a fact written as a rule is hard to find and easy to forget to update. And he put tone rules into a file. A file is something Claude looks things up in, so it may not follow it as a standing rule. Short version: facts on the shelf, rules on the card.

Why a Skill and not just more instructions? Instructions describe behaviour ("be warm, list allergens"). A Skill builds the order sheet in steps, gives the same layout to everyone on the team, and can be updated in one place when the job changes.

On the exam, expect a team listing several requirements for a recurring job and asking where each goes. Read each one slowly, ask the three questions, and the wrong options fall away.

## Upload or connect?

Sam uploads the cafe price list into the Project in March. In May the prices change in Google Drive, and Claude keeps quoting March, because the uploaded copy never changed. Worse, Sam has been generous with uploads, so the Project now holds sixty files: duplicates, photos of receipts, old drafts. Two problems, two skills.

**Upload versus connector** is the photocopy and the window. An upload is a photocopy pinned to the board. It shows exactly what the page said that day and it never changes by itself. A connector is a window onto the filing cabinet: Claude reads the real thing, so it sees today's version. The connectors we meet in this exam are the Google Drive and Gmail kind.

Neither is better; each has a cost. Uploads suit material that rarely changes and that you want frozen, like a signed catering agreement. You choose exactly what is in, and the price is that it ages. Connectors suit material that changes: the live price list, the shared event calendar, Mia's inbox of catering requests. Their price is that you must point them at the right place and keep the scope tight, so Claude reads what the job needs and nothing else.

Three quick questions settle most cases. Does it change? Lean towards a connector. Do I need exactly this version forever? Upload. Does the job need all of it? If not, bring in only the part that matters.

The exam almost never tests which button to press. It tests the trade-off: an upload is fixed and under your control but ages, a connector stays current but needs a careful scope. If you can say that about a scenario, the answer is usually obvious.

### Keeping it clean

The second skill is curation, and it surprises people because "more files" feels safer. It is not. Anything in the knowledge that does not help the job is noise: duplicates, old drafts, receipts, files that belong to another stream. Claude may pick from the noise and the answer gets muddy. Fewer, cleaner files beat a bigger pile.

The routine is short. Keep only what the job needs, one current version of each document, with clear names like "Menu current". Remove duplicates and anything unrelated, and move other work into its own Project. Sam takes his sixty files down to eight and the answers sharpen.

Connected knowledge needs the same care. A live window onto a messy cabinet is still a messy view. Point the connector at one folder (Catering prices), not the whole Drive, keep old versions out of that folder, and look at it now and then.

Exam shape: a workflow depends on a document that changes weekly and someone uploaded it once. Why are outputs wrong? The copy went stale. The better design connects the live source and curates what the Project holds. "Upload more copies" and "add every file just in case" are the usual wrong answers.

## Writing instructions that last

Every request, Mia types the same four lines: friendly tone, sign off as Maple Street Cafe, list allergens, never promise a delivery time. It costs two minutes, and some days she forgets one. Sam phrases the same request his own way, and the replies look different. The cafe does not sound like one cafe.

The staff handbook and today's order ticket make the distinction clear. The handbook says what is true every day: greeting, dress code, the allergy rule. The ticket says what is different right now: table four, no onions. A *persistent instruction* is the handbook. A *per-request prompt* is the ticket.

So the split is:

- In the persistent instructions: tone, sign-off, the format of every quote, the allergy rule, what to do when information is missing.
- In the request: this client, this date, this headcount, today's special wishes.

Do not retype the handbook each time, and do not bake today's ticket into it. One test covers the lot: if it is true every time, make it persistent. If it is true only for this job, put it in the request. The idea is wider than Project instructions, by the way. Any instruction that stays in place across chats, instead of being typed each time, is persistent.

How to write good ones. Before you save, list the situations this Project will meet: a quote, a complaint, an allergy question, a cancellation, something outside the cafe's work entirely. Then write a rule for each. "Always list allergens as a bullet list" is a strong line. "Be nice and helpful" is a weak one, because there is nothing to check it against and it drifts.

Handbooks go wrong in three ways. They get too long, and with forty rules the important ones get lost, for Claude as much as for people. They contradict themselves: one line says be brief, another says explain everything. Or they get too specific, with today's client name baked into a rule that has to work tomorrow. Short, consistent and general holds up.

The exam version: outputs vary between team members who use the same Project. Best fix? Put the shared tone, format and limits into the Project instructions and keep job details in each request. Not "everyone retypes their own rules", and not one client's details stuffed into the handbook.

## When the setup drifts

The cafe Project worked nicely for months. This week the quotes feel off: a dish that left the menu, a changed layout, a strange sign-off. Alex's first thought is that Claude got worse. But nothing in Claude changed. Something in the setup did.

Think of a four-layer cake. When it tastes wrong you do not bin it. You taste each layer until you find the one that went off. The layers: **instructions, knowledge, the Skill, and memory.** Any of them can age, and the symptom tells you which.

| What you see | Likely layer |
|---|---|
| A dish that left the menu is still quoted | Knowledge is stale |
| Tone drifted after a colleague edited the rules | Instructions changed |
| Layout changed the day the Skill was updated | Skill version |
| A one-off request ("no nuts this week") keeps coming back | Accumulated memory |

Two of these deserve a second look. Instructions change when someone edits them: a colleague adds one friendly line that quietly fights an older one, and the tone wobbles. And Skills have versions, so an update may add or drop a column. If quality changed right after an edit or an update, that is your first suspect.

Memory is the sneaky one. The cafe's memory might hold "no nuts this week", saved from a request three months ago. It was true once. Now it steers every quote. You review memory, edit it, and delete what no longer applies.

The method is four steps. What changed (a file, an edit, an update, a new memory)? Which layer does that point to? Repair that layer, and only that one. Then test with the same request as before. Changing everything at once hides which fix worked.

To stop drift before it starts, give the Project an owner and review it on a calendar, say monthly. Ask: are the instructions still right, is the knowledge current, is the Skill the version we expect, is anything in memory out of date? Write down each change with its date, so the next problem is easy to trace.

On the exam, quality has shifted and the story drops clues about what changed. Name the layer and choose the smallest repair that fits. "Switch models" and "rebuild the whole Project" are the tempting wrong answers. Real Projects can go wrong in more ways than these, but the guide keeps to these four layers.

## What to remember

- Instructions are rules, knowledge sources are facts, Skills are repeatable procedures. One Project per work stream.
- Upload for fixed material, connect for changing material, and keep what is connected current, relevant and free of noise.
- Persistent instructions hold what stays the same; requests hold what changes. Short, consistent, general.
- When quality drifts, ask which layer changed, repair that layer, test again.

**Try it:** build the Catering Quotes Project and then repair it on purpose in [Lab 5](../labs/lab5/README.md).

## Check yourself

1. Jordan runs the cafe's social posts from a Project. The brief says "always write in short sentences, never use exclamation marks", and there is a monthly photo shot list that gets rebuilt the same way each time. Where does each go?
2. Sam connected his whole Google Drive to the quoting Project. Answers now mix old menus with bookkeeping notes. What would you change, and what would you not bother trying?
3. A quote this week lists a "no shellfish" note nobody asked for. Instructions were not touched, the Skill is unchanged, the menu file is current. Which layer do you open first?

<details>
<summary>Answers</summary>

1. The sentence style rule is an instruction. The shot list rebuilt the same way each month is a repeatable procedure, so a Skill.
2. Point the connector at one current folder and move old files out, so the knowledge is relevant and free of noise. Changing models or adding an instruction like "ignore old files" does not reliably fix a messy source.
3. Memory. A one-off note saved earlier is most likely still steering quotes. Review it, delete it, and test the same request again.

</details>

---

Previous: [Domain 4, workflow design and integration](04-workflow-design-and-integration.md) | Next: [Domain 6, responsible use, data protection and governance](06-responsible-use-data-protection-governance.md)
