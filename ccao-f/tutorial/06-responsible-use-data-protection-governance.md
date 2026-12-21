# Domain 6: Responsible use, data protection and governance

**Exam weight: 17%.** Facts checked 19 Dec 2026 against exam guide v1.1.

Three skills sit in this domain: deciding whether a use of Claude is a good idea at all, protecting data before it goes anywhere, and spotting what is going wrong in how a team really works. The first is about the idea, the second about the file, the third about the habits.

One note before we start. Anything the exam says about your own organisation's policy means *your* policy. We cannot tell you what yours says. What we can teach is how to reason when the policy is clear, and what to do when it is not.

## Is this a good use of Claude?

Alex arrives with four ideas for the week. Draft the autumn menu. Read the guest allergy forms and decide who may eat at the wedding. Let a free add-on tidy the invoices. Screen job applicants and reject the weak ones automatically.

Some of these are fine and some are not. The exam wants you to sort them and say why. A traffic light works as a model: green is appropriate, amber is appropriate with safeguards, red is inappropriate. The reason matters more than the colour. "Amber, because Claude only sorts the allergy forms and a person checks every guest before the event" can be read, agreed with or argued about, while a bare colour cannot. The guide calls this a documented rationale.

Four tests decide the colour.

**Is the task suited to Claude?** Language work such as drafting, rewriting and summarising is a good fit, so the menu draft is green. Deciding who may safely eat what is a different animal. It is about real people and exact facts that Claude cannot check, and a wrong guess can hurt someone.

**Who stays accountable?** A new helper can sort the pile, but the owner signs the cheque. Claude can prepare, and a person decides, especially when the choice touches someone's job, health or money. Rejecting applicants automatically, with nobody owning the call, fails. Claude shortlisting while a person makes the final decision and checks for unfair patterns can pass.

**Do you trust the add-on?** A Skill gives Claude new instructions. A connector gives Claude a way into your files or mail. A free add-on from a stranger is like handing someone a key to the back door. Before switching it on, ask who made it, what it can reach and whether your organisation has approved it. Approved items are known and reviewed; the stranger's tool has no such history.

**Does it fit the Anthropic Usage Policy?** The policy sets out what Claude may be used for. If an idea breaks it, no safeguard rescues it, and it is red. Check this one first, since it ends the discussion early.

Here is Alex's list, sorted:

| Idea | Box | Reason |
|---|---|---|
| Autumn menu draft | Green | A language job |
| Allergy decisions | Amber | Claude may help organise forms; a person checks every real allergy |
| Free invoice add-on | Red for now | Maker and reach unknown; fine once reviewed and approved |
| Auto-reject applicants | Red as designed | No person owns the call. Amber if Claude only shortlists and a person decides |

Amber always needs named safeguards: a person checks the facts, Claude prepares and a person decides, only approved tools.

A quick one to try. Sam wants Claude to summarise a pile of complaint emails (they contain guest names) and send replies without anyone reading them. Summarising is a language job, and the guest names fall under the data rules in the next section. The problem is replies going out unread. Amber, once a person reads every reply first.

On the exam you classify a proposed use or pick the safeguard that makes it acceptable. Work out which test it fails. Answers that jump straight to a ban or to full trust are usually wrong, because the best one keeps the useful work and adds the missing safeguard.

## Protecting data before it leaves your hands

Sam wants to know which catering events earn the most. His spreadsheet has client names, phone numbers, home delivery addresses, allergy notes and the money columns. He is about to drag the whole file into a chat. This is the moment to stop. The job needs event type, date, revenue, cost and guest numbers. It does not need names, phones or addresses. Send what the job needs, not everything you have.

**Step one: classify.** Think of the labelled jars in the kitchen: salt, sugar, and one marked allergen. You handle each jar by its label. Organisations label information by sensitivity, for example public, internal or confidential, and your policy names the labels and says what each allows. Guest personal details and staff pay usually land in confidential. Go through Sam's sheet column by column:

| Column | Label | Handling |
|---|---|---|
| Client name | Confidential | Replace with a code |
| Phone number | Confidential | Remove |
| Delivery address | Confidential | Remove, or keep area only |
| Allergy note | Confidential (health detail, extra care) | Remove or check by eye |
| Event type, date | Internal | Keep |
| Revenue, cost | Internal | Keep |

**Step two: protect what is left.** Redaction is the black marker, covering or removing sensitive parts. Anonymization goes further: swap every name tag for a number badge, so Alice Brown becomes Guest G1 and the person can no longer be found. There is a catch. Details can still point to someone. A free-text notes column might say "the lady with the red scooter at number twelve". Read those. And a code is only protection if the key is not travelling with it. A "code to name" tab saved in the same file you upload undoes the whole job.

**Step three: upload judgment.** With code-executed analysis Claude works through a file you upload, counting, sorting and charting. That is powerful, and it means the file really does go to Claude. So decide first. Is it the right file? Does it hold only what the question needs? Is it protected the way policy requires?

Do the protecting *before* the file leaves your hands. Upload first and ask Claude to clean it afterwards, and Claude has already seen everything. That is asking a stranger to close their eyes after they have looked. And if your policy says this kind of data may not go to Claude at all, even cleaned, there is no clever workaround. Ask the person who owns the policy.

**Step four: memory and incognito.** Memory can carry details from one chat to the next, so what you type may be remembered. Review it now and then and delete what should not be there. An incognito chat stays out of history and memory, which is good for sensitive work. But incognito does not change what you disclosed. Claude still saw the file. It is a retention tool, not a protection tool. On the exam these two get confused all the time; the confusion pair is "incognito versus de-identifying".

Above all of this sits one rule: stay consistent with organisational policy. Claude's settings help you follow it; they never replace it. When the policy is silent or unclear, do not guess. Ask whoever owns it, and wait.

Try one. A staff sheet has name, pay, hours and shift. You want a chart of hours worked per shift. Upload hours and shift. Leave out name and pay: the question does not need them.

The exam pattern: sensitive data, a tempting shortcut and a policy. The answer that protects first, keeps only what the question needs and matches the written policy wins. "Share first, protect later", "rely on incognito alone" and "skip the work out of fear" are the usual losers.

## Spotting the gap in how a team works

A month on, Alex looks at how the cafe actually uses Claude. Mia pasted a guest's phone number into a chat. Sam sent a client an email Claude wrote without reading it. Claude's applicant shortlist came out almost entirely from one neighbourhood. Three habits, three different problems.

Checking real use against the organisation's AI policy turns up a few kinds of problem. The pasted phone number is a compliance gap: practice breaks a written rule. The lopsided shortlist is an ethical risk, bias here, where results treat people unfairly. The unread email is a diligence lapse, because nobody checked the work. The fourth kind, a transparency failure, is when people who should have been told Claude was used were not. More on that below.

Diligence is the fourth of the four Ds in the framework behind the exam: Delegation, Description, Discernment, Diligence. It means taking responsibility for what you send out, and being open about how it was made. If Claude wrote it and you sent it, your name is on it.

Transparency is easy to miss. A client emails Sam: "Did a person write this?" Sam had Claude draft the message and sent it as it was, and the cafe has no rule about telling clients. When Claude shapes something that matters to the reader, the team needs a clear rule on when to say so, and people need to follow it.

Bias deserves its own look. Nearly everyone on Mia's shortlist came from one area. Maybe the criteria rewarded a short commute, maybe the pool was lopsided to begin with. Either way a person should read the criteria, compare with the full pool and make the final call. A tidy shortlist is not a neutral one.

### Policy gap or training gap?

This is the distinction the exam loves. A **policy gap** means the rule is missing, vague or out of date, so people had nothing clear to follow. Fix the policy. A **training gap** means the rule is clear but people were never shown it or never learned how to follow it. Teach the people.

Apply it to Mia's phone number. If the cafe's policy says nothing about guest details, that is a policy gap, so write the rule. If it clearly says never paste guest details but nobody told Mia, that is a training gap, so teach it, with cafe examples. Punishing Mia closes neither gap, and banning Claude for everyone throws away its value along with the risk.

The exam gives you a pattern in how a team uses Claude and asks what is wrong and what closes it. Name the kind of problem, decide policy gap or training gap, and pick the action that fits rather than the loudest one.

## What to remember

- Sort every idea green, amber or red, and write the reason in one line. Test the task, accountability, the add-on and the Usage Policy.
- Classify the data, redact or anonymize, check for hidden clues, keep keys apart, upload only what is needed. Incognito and memory controls sit under your policy, not above it.
- Name the problem (compliance, bias, transparency, diligence), then decide policy gap or training gap, then choose the action that closes exactly that gap.

**Try it:** de-identify a guest and staff sheet in [Lab 6](../labs/lab6/README.md).

## Check yourself

1. Jordan wants Claude to read each incoming job application and send a rejection to anyone who does not meet the criteria, with nobody looking at the pile. Which box, and what would move it?
2. Mia has a sheet of event bookings with a column of codes for guests, and a second tab mapping codes to real names. She uploads the whole workbook to a normal chat and says it is anonymized. What is wrong?
3. The cafe's written rule says to read every Claude draft before sending. Two staff keep skipping it. Nobody can remember it being mentioned at onboarding. What kind of gap is this and what do you do?

<details>
<summary>Answers</summary>

1. Red as designed, because nobody owns the decision and unfair patterns would go unseen. Having Claude shortlist while a person makes the final call and checks the pattern would make it amber.
2. The key travels with the data, so anyone with the file can turn codes back into names. It is not anonymous. Keep the key separate and upload only the coded data.
3. A training gap. The rule exists and is clear; people were not taught it. Teach it with an example of a good review. Rewriting the rule or banning Claude would not address the cause.

</details>

---

Previous: [Domain 5, configuration and knowledge management](05-configuration-and-knowledge-management.md) | Next: [How to answer exam questions](07-how-to-answer-exam-questions.md)
