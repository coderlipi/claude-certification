# Domain 1: Task definition and prompting

*Weight on the exam: 15%.*
*Facts checked 19 Dec 2026 against exam guide v1.1.*

Alex types four words into Claude: "write a catering email". Back comes a polite, generic email from a cafe nobody has heard of, with a blank where the price should be. Alex sighs.

Claude did exactly what it was asked. The ask was just too small.

The domain follows the life of a request. You build the prompt, split a big job into steps, and work out what went wrong when the answer disappoints. The guide calls these Prompt Construction, Task Decomposition and Sequencing, and Prompt Diagnosis and Iteration.

## Building a prompt

If you walk into the cafe and say "sandwich", someone has to guess. If you hand over a full order slip, with bread, filling and who it is for, you get the right one first time. A prompt is the order slip.

A good slip has five parts.

- **Role**: who Claude should act as. "A friendly catering assistant for a small cafe" sets the voice.
- **Context**: the background. The reader is a school secretary, the lunch is for forty teachers next Friday, the budget is tight.
- **Task**: one clear job, such as "write a reply offering two menu options".
- **Output format**: what the answer looks like. Under 150 words, a friendly subject line, the two options as a short list.
- **What Claude does not have**: the part the exam leans on hardest.

Take that last one slowly. By default Claude has no idea what your price list says, what your catering rules are, what you wrote to this school last year, or what "our usual style" means. It cannot guess them, and as chapter 00 showed, when it tries it invents. So supply them: paste the real prices, attach the menu, state the limits like no nuts. The more real source material you give, the less Claude has to make up.

Audience and constraints belong on the slip too. The same news reads very differently to a school secretary, a hungry customer and Alex's bank. And "keep it under 200 words" is an instruction Claude will follow.

Not sure what to include? Ask. "Before you write, tell me what else you need to know" makes Claude list the gaps (date, headcount, dietary needs), and you fill them in. It is a waiter checking the order before it reaches the kitchen.

On the exam you get a weak first response and the prompt behind it, and you say what was missing. Go down the five parts and find the empty one. Note the goal the guide names: a first response that is fit for purpose, not a perfect one.

## Splitting a big job

Mia needs a full proposal for a school: a menu, a price table, a delivery timeline and a cover email. She pastes everything in and asks for all four at once. What comes back is a mess. The menu has no prices, the timeline ignores the menu, and the email promises things the price table never says.

Nobody cooks starter, main and dessert in one pot. You do them one at a time and taste as you go. Splitting a job like that is **decomposition**; putting the pieces in an order where each feeds the next is **sequencing**. For Mia that means the menu first, then prices for that menu, then the timeline, and the cover email last because it needs everything above it.

You can run the steps as staged prompts (one message each), as follow-ups in the same chat ("now use that menu to make the price table"), or inside a Project where the cafe's rules and files already sit on the desk for every step.

Here is the tempting mistake. Why not write one very long, very careful prompt? Because length is not structure. A long prompt asking for four jobs still hands Claude four jobs to juggle, and nobody gets a moment to check anything in between. A short prompt for one job, followed by a check, usually beats it.

When you move on, hand the result forward: "here is the approved menu, now write the price table for exactly these dishes." Skip that and Claude may drift back to its own idea of the menu.

Between steps, add a **checkpoint**. Mia reads the menu: are these real dishes? Sam compares the price table to the real price list. A mistake caught at step one costs a minute. Caught at step four, it has already spread.

The method also depends on the kind of task. Brainstorming ten menu ideas can be loose. Summarising a contract works better if you say what to keep. Exact totals need step-by-step working or code-executed analysis.

The exam version: a job too big for one request goes wrong in the middle. The best answer splits it into steps, adds a checkpoint and fixes the first wrong step. "Write a longer prompt" and "wait until the end to check" are the traps.

## When the answer disappoints

Sam asks Claude for a short reminder to catering clients about next week's order. The reply has four paragraphs, sounds like a legal letter, and asks clients to pay in a way the cafe does not accept. Sam wants to bin the lot.

Hold on. Work out what went wrong first, because the fix depends on it. A mechanic does not replace the engine because the car will not start; they check fuel, battery and spark. In prompting, the guide traces a weak result to a gap in the specification, and the gap comes in four kinds.

1. **Missing context.** Claude did not know the cafe takes only cash and card.
2. **Ambiguous instruction.** "Short" meant two sentences to Sam and a few paragraphs to Claude.
3. **Absent constraint.** Nobody said "do not mention payment unless these methods".
4. **Wrong strategy.** The whole approach does not suit the task. If Mia asks Claude to total 100 orders in its head and the numbers must be exact, no rewording fixes that. Change the method (code-executed analysis, or smaller steps), not the adjectives.

Then pick a move:

- **Iterate** when the answer is close and one thing needs fixing. Stay in the chat and send a specific follow-up.
- **Restart** when the chat has drifted or the first prompt was so far off that patching would be slower. Sam has gone back and forth twelve times and Claude keeps blending old and new versions. A thirteenth patch will not help. Better to ask for a short summary of what is settled, open a new chat, and paste a cleaner prompt.
- **Change approach** when the strategy was wrong.

Change one thing at a time. If Sam fixes length, tone and payment line in one follow-up and the reply gets worse, nobody knows which change did it.

Try one. Mia asked for a menu description and got a long flowery paragraph when she wanted two plain lines. The gap is an ambiguous instruction, or an absent limit on length and tone. The move is to iterate with one specific follow-up: "two plain lines, no adjectives."

Expect the exam to show a prompt and a disappointing output and ask for the cause or the next move. Check the four gaps, then match the move. Rewording the same prompt louder is the trap.

One habit helps across all of this. In scenario questions the options are often all things you could do, so read the story for the cause first and then pick the option that fixes it.

## Try it

Lab 1 has you rewrite a deliberately weak promo prompt for the cafe's lunch box, then split a school-fair event plan into steps with a checkpoint after the first one. Go to [../labs/lab1](../labs/lab1). The sample data is invented, so you can use any Claude account.

## Check yourself

1. A prompt says only "write a promo for our new lunch box". The reply invents a free drink the cafe never offers. Which parts of the order slip were missing, and what single addition would most reduce the invention?
2. A team asks Claude for a proposal, price table, schedule and cover email in one very long prompt. The schedule contradicts the menu. What would you change, and why not just make the prompt longer?
3. After a dozen follow-ups, a chat keeps mixing an old draft with the new one. Which move fits best, and what do you carry across?

<details>
<summary>Answers</summary>

1. Role, audience, format and, most of all, the real source material (what is in the box and its price). Supplying the real contents and price gives Claude nothing to invent.
2. Split it into ordered steps (menu, then prices, then schedule, then email), hand each result forward, and check between steps. Length is not structure: a longer prompt still gives Claude four jobs at once with no checkpoint.
3. Restart in a new chat. Ask Claude for a short summary of what is settled and which rules to keep, and paste that with a cleaner prompt.

</details>

---

Previous: [00 Exam basics](00-exam-basics.md) | Next: [02 Output evaluation and quality control](02-output-evaluation-and-quality-control.md)
