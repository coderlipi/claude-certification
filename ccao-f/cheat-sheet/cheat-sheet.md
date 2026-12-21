# CCAO-F cheat sheet

Claude Certified Associate: Foundations. Facts checked 19 Dec 2026 against exam guide v1.1. Print it on one page, or copy it by hand, since writing it makes it stick.

## The exam
70 items (60 scored, 10 not, unmarked) | 120 minutes | scenario-based multiple choice, each item says how many to select | pass: scaled 720 on 100-1,000 | fee $99 USD | valid 12 months | judgment in work scenarios, no memorised figures (pricing, window sizes, rate limits)

Retakes: wait 14 days after the first fail, 30 after the second, 90 after the third. Four attempts in a rolling 12 months.

## The six domains

| # | Domain | Weight | Habit |
|---|---|---|---|
| 1 | Task Definition and Prompting | 15% | Say who it is for, what you want, the format and what Claude does not know. A weak result means a missing piece. |
| 2 | Output Evaluation and Quality Control | 20% | Check in proportion to the stakes. Verify specifics against a real source, not against Claude. |
| 3 | Capability, Model, and Context Selection | 15% | Match capability, model and context to the job. Crowded chat: summarise or restart. |
| 4 | Workflow Design and Integration | 18% | Stages: requirements, research, code for exact numbers, plan. Label each step AI-executed, human-retained or human-reviewed. |
| 5 | Configuration and Knowledge Management | 15% | Rules in instructions, facts in knowledge, repeatable jobs in a Skill. Quality drifted? Find the layer that changed. |
| 6 | Responsible Use, Data Protection, and Governance | 17% | Protect data before sharing it. Policy gap: new rule. Training gap: teach. |

Under all six sit the four Ds: Delegation, Description, Discernment, Diligence.

## Domain 4 in a few lines
- Delegation questions: reversible? stakes? needs empathy? who is accountable?
- Money, empathy and accountability stay with a person.
- Repeatable = Project + Skill + connector + code step, plus a written hand-off note.
- Explain Claude with what it does reliably, what it does not, the oversight that stays, a realistic result.

## Domain 5 in a few lines
- Instruction = how to behave. Knowledge = what is true. Skill = a job done the same way.
- Upload = fixed, but ages. Connector = current, but needs a tight scope.
- Fewer, cleaner files. One Project per work stream.
- Layers that drift: instructions, knowledge, Skill version, memory. Repair one, test again.

## Domain 6 in a few lines
- Green, amber, red, with a one-line reason. Tests: task, accountability, add-on, Usage Policy.
- Classify, redact or anonymize, check free text, keep the key apart, upload only what is needed.
- Incognito is about what is kept, not what you shared. Settings never replace policy.
- Problems: compliance gap, bias, transparency failure, diligence lapse.

## Confusion pairs
Memory vs Project | instructions vs files | iterate vs restart | research vs analysis | incognito vs de-identify | Claude checking itself vs a real source

## Reading a question
1. Last sentence first.
2. Hunt: stakes, reader, input, change.
3. Select exactly N.
4. Cross out with a reason: too extreme, skips the check, wrong tool, wrong layer.
5. Two left? Safe but useful: Claude does the work, a person keeps the judgment, check sized to the stakes.

## Traps in one line each
- Fast is not ready. A smooth answer can still be wrong.
- A citation is a pointer, not proof.
- Exact numbers come from code.
- A file is for looking up, not for obeying.
- Do not retype the handbook. Do not bake today's ticket into it.
- Do not blame the model first. Ask which layer changed.
- Do not clean data after you uploaded it.
- Do not ban and do not trust blindly. Add the missing safeguard.

## Exam day
Same care for every item | stuck? best answer, move on | breathe, keep moving

Full chapters: [tutorial](../tutorial/) | practice: [mock tests](../mock-tests/) | plan: [study plan](../tutorial/study-plan.md)
