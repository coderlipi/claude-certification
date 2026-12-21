# Exam basics, and how Claude actually works

*Not a domain, so no weight of its own. It is the ground the six domains stand on.*
*Facts checked 19 Dec 2026 against exam guide v1.1.*

Mia runs catering at the Maple Street Cafe. A company wants a lunch quote, so she asks Claude for a friendly email with the price and three reasons to pick the cafe. The email comes back warm and tidy. Somewhere in the middle sits a sentence saying 94 percent of guests rated delivery as on time.

Nobody at the cafe has ever surveyed a guest. Claude made the number up, and the client has just asked to see the data.

That small disaster is more or less the whole exam. If you can say how Mia should have stopped that email, you already know what CCAO-F tests. Keep the question in your head while we cover the practical bits.

## What the exam is

CCAO-F stands for Claude Certified Associate, Foundations.

It works like a driving test. Nobody asks you to build an engine; they ask whether you can drive safely in traffic. Can you use Claude well in a real job, with deadlines and consequences? It is not a coding exam.

The official guide names the audience as business roles: operations, marketing, project management, education, communications, HR and general knowledge work. Mia planning catering fits. So does Sam, who keeps the books.

You are also expected to know your way around claude.ai on web, desktop or phone: chat, Projects, Artifacts, the model selector, research, code-executed analysis, file and image uploads, Skills, connectors such as Google Drive and Gmail, and memory controls including incognito chats. We draw a map of those further down.

One idea sits under all of it. You stay accountable. Claude can help write the email, but the person who sends it still owns it.

## The practical facts

These come from guide v1.1, effective 7 December 2026. The guide says it can change without notice, so open the current version before you book.

- 70 items: 60 scored, 10 unscored. You are not told which is which, so treat every question as real.
- 120 minutes, a little under two minutes per item.
- Scenario-based multiple choice. Every item says how many answers to select, so read that line first, every time.
- Pass mark: a scaled score of 720 on a scale of 100 to 1,000. Do not turn it into a percentage in your head; scaled scores do not work that way.
- Fee: 99 USD per attempt (the guide says any partner discount shows at checkout). No prerequisites. Hands-on time with Claude is recommended, not required.
- Languages: English and Japanese, chosen when you schedule.
- Delivery through Pearson VUE, online with a proctor or at a test centre. Bring a valid government photo ID; the name must match your registration exactly.
- Cancel or reschedule up to 1 hour before an online exam, 48 hours before a test centre one. Later changes cost you the fee.
- Your result is pass or fail, a scaled score, and the percent correct in each domain. Pass or fail uses the total score only. The domain figures just show where you were weak.

The guide says the items test judgment and "do not require recall of published figures such as pricing, context-window sizes, or rate limits". Skip memorising those.

### If you fail

You wait 14 days after the first fail, 30 after the second and 90 after the third. The cap is four attempts in any rolling twelve months, and the fee applies each time. Treat the first try as the real one.

### Keeping the credential

The credential lasts twelve months. Renew on time and it is a free assessment on the Partner Academy, no proctor. Let it lapse and you sit the full exam again at the full fee. Put the date in your calendar the day you pass.

Before the exam starts you accept a confidentiality agreement, so nobody can share real questions. That is why every question in this repo is original, and why we never pretend to know the real ones.

## Who can take it

This part surprises people. The exam is open to people who work at organisations in the Claude Partner Network. You sign in with a company email on a domain listed in your organisation's partner record; a personal address will not work. You pay on the certifications page, then follow the link to Pearson VUE. You must be 18 or over.

If your company is in the network but your domain is missing, email partner-support@anthropic.com. Our notes say to expect about 7 to 10 days.

If your organisation is not in the network, you cannot register. Claude Academy runs public courses that give a certificate of completion. That is not the proctored certification, but the skills overlap, and the skills are what this repo is about.

One more detail from the certifications page: Associate Foundations does not count toward Claude Partner Network tier eligibility. We have not checked whether non-partners can open the official prep course, so we will not guess.

## The blueprint: six domains

| # | Domain | Weight |
|---|--------|--------|
| 1 | Task Definition and Prompting | 15% |
| 2 | Output Evaluation and Quality Control | 20% |
| 3 | Capability, Model, and Context Selection | 15% |
| 4 | Workflow Design and Integration | 18% |
| 5 | Configuration and Knowledge Management | 15% |
| 6 | Responsible Use, Data Protection, and Governance | 17% |

The weight is roughly the share of scored questions from that domain. Domain 2 is the biggest, about one in five, and Mia's invented 94 percent lives there.

A warning about older material. The earlier version of the official prep course had a separate Troubleshooting and Optimization module. In guide v1.1 that work lives inside two domains: diagnosing a weak prompt is in Domain 1, and working out which layer of a Project has gone stale is in Domain 5. If a video or blog post lists a Troubleshooting domain, it describes the older version, so check its weights against the table above.

Where should your first hours go? To the heavy domains, Output Evaluation first. Do not skip the lighter ones, though. Pass or fail is decided by your total score, so every domain's questions count, and a weak 15 percent just means fewer points to pay for the rest.

## The four Ds

The guide builds the exam on Anthropic's AI Fluency framework, which comes down to four words starting with D. Think of hiring a very fast helper.

**Delegation** is deciding which jobs to hand over. A first draft of the menu goes over easily. An apology to a regular guest after a food mistake stays with Alex. The useful questions: can the step be undone, how high are the stakes, and who is accountable?

**Description** is explaining the job. Mia asked for three reasons to choose the cafe but never supplied the real numbers, so Claude filled the gap itself.

**Discernment** is judging what comes back. Is it correct, does it fit the job, did anything show up that nobody can source? Mia skipped this one. Her answer, finally: before an email leaves, find where every number and quote came from. If you cannot, remove it or flag it.

**Diligence** is taking responsibility: follow policy, protect private data, be open about how you used Claude. Mia pressed send, so the mistake was hers. "Claude wrote it" does not survive a client email.

Most people's first instinct is a louder prompt: "be accurate, double check everything." That helps about as much as telling a new hire to be careful. The stronger answer has three parts. Give Claude the real facts so it has less to invent. Check each number against a real source. Have a person sign off before it goes out. Keep that answer handy; it fits more questions than you would expect.

## How Claude works, in five ideas

No technical background needed. If you can explain each idea to a ten-year-old, you have it.

### It writes the likely next piece

Alex types half a sentence: "Thank you for your catering order, we will deliver on". Claude finishes it smoothly. How did it know? It did not. It guessed, and the guess was good.

Picture the autocomplete on your phone, grown very large. A language model learned patterns in text during training, and it writes by picking a likely next piece, adding it, rereading everything, and picking again. Claude is a language model made by Anthropic; claude.ai is the website where you talk to it.

Claude is strong at drafting, rewriting, summarising and organising, because those are all language patterns. But a smooth sentence is not a true one: it can write a perfect price for a cake you do not sell. Ask the same thing twice and the wording may differ, which is normal. Judge an answer by whether the facts hold up, not by whether it matches yesterday's.

### Tokens and the desk

Claude does not read letters or whole words. It reads small chunks called tokens, like slices of bread. A short word may be one slice, a rare word several.

Now picture a desk. Claude can only work with what is on the desk right now: your messages, the files you added, its own earlier replies and the background instructions. The size of that desk is the context window, counted in tokens. Mia pasted forty emails and three price lists, and Claude missed a rule from the first email. Nobody was lazy. The desk was crowded, and the early details were the ones at risk.

Your messages and Claude's replies share the same desk. When a long chat goes weak, restart with a short summary, or move the key facts into a Project. Typing the same request louder is the trap.

### Every chat starts blank

On Monday Alex opens a new chat and says "write the price list in our usual style." Claude has no idea what usual means. Friday's chat is not here.

Think of a brilliant temp who gets a new brain every day. Inside one chat, Claude sees everything said so far. Between chats, three things carry knowledge across: you paste it in yourself; a Project, which keeps instructions and files for every chat inside it (the binder on the front desk); or memory, which can carry some details from chat to chat.

Treat memory with a little suspicion. You can review it, edit it and delete what is wrong, and you should, because an old entry quietly steers answers. An incognito chat leaves memory and history out, for work that should leave no trace.

For long work, ask Claude to summarise decisions, open items and rules, then paste that note into a fresh chat.

### Why it makes things up

Sam asks Claude to polish a flyer. Claude adds "winner of the City Food Award, 2022". Sam never said that, and the cafe has won no such award. Alex nearly sent it to print.

Flyers often carry an award line, so an award line fits. When the real fact is missing, a likely-sounding one slips in. Claude is not lying on purpose; it is filling a gap smoothly. A made-up detail that sounds right is called a hallucination, and Claude behaves like a student who never writes "I don't know".

The risk peaks with numbers, names, dates, quotes, links and cited sources. If Claude names a report, find it and read it, because the report may not exist. Rewriting text you supplied is safer, though you still read the result.

Giving Claude the real material and telling it to use only that, and to say what is missing, lowers the odds. It is not proof. The proof is you checking the detail against a real source, and the more it matters, the deeper the check.

### The claude.ai map

Mia opens claude.ai and sees a pile of things to click. Nine places keep coming back, so learn them now:

- **Chat**: where you talk, and upload files and images.
- **Projects**: instructions and files that every chat inside starts with.
- **Artifacts**: a side panel for something you keep and refine, like a document or a small page.
- **Research**: Claude searches many sources and writes a report naming them. You still open the key ones.
- **Code-executed analysis**: Claude runs code on your file when numbers must be exact.
- **Skills**: a packaged way to do a repeatable job, ready-made or approved by your organisation.
- **Connectors**: read from places like Google Drive, Gmail and your calendar without pasting.
- **Memory**: small details carried between chats.
- **Incognito**: a chat that leaves memory and history out.

The model selector lets you pick between models. Names change, so read what is on your screen. We have not verified which plans include which feature, and screens move around, which is one reason the exam asks about choosing a tool, not about button positions.

A quick matching game. Mia needs the exact total of 100 catering orders. Alex wants the same layout every week. Sam wants the menu file from Drive without pasting. Mia wants every chat to start with the cafe rules.

The answers: code-executed analysis, a Skill, a connector, a Project.

## Try it

There is no lab for this chapter. Open claude.ai with a throwaway chat and write down where each of the nine places lives on your screen. It takes five minutes and saves confusion later. Lab 1 starts at [../labs/lab1](../labs/lab1).

## Check yourself

1. A client brief from Claude contains a very precise customer-satisfaction percentage that nobody on the team recognises. Name two things you would do before it goes out, and one thing you would not do.
2. A cafe manager has pasted three months of emails into one chat. Claude now ignores a rule from the first week. Explain why in plain words, and suggest two fixes.
3. Your colleague says "I will just ask Claude to confirm it's right." Why is that a weak check, and what is a stronger one?

<details>
<summary>Answers</summary>

1. Look for where the number came from (the source or the real records), then remove it, replace it with something you can support, or flag it for a person. Do not trust it because it sounds confident, and do not ask Claude to vouch for itself.
2. The context window, the desk, is crowded, and early details are most at risk. Restart with a short summary of the decisions and rules, or move the rules and key files into a Project.
3. Claude would be marking its own homework, and a confident repeat proves nothing. Compare the claim to a real source outside Claude, such as the records or a document you can open, and let a person own the final decision.

</details>

---

Next: [01 Task definition and prompting](01-task-definition-and-prompting.md)
