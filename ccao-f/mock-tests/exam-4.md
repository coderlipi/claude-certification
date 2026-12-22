# CCAO-F Full Practice Exam 4

70 questions, 120 minutes, pass mark 720 out of 1000. Difficulty: Full-length exam.

Answer each question first, then open the answer. All questions are original.

## Question 1  (Task Definition and Prompting)

A junior developer tells Claude, "My login page is broken, fix it." The reply is a list of generic troubleshooting ideas. Which revision gets the MOST useful help?

- A. Add "urgent" to the request and ask Claude to try harder and give its single best guess at the cause this time
- B. Ask Claude to rewrite the whole application from scratch with a cleaner structure so the login bug disappears along the way
- C. Paste the error message and relevant code, say what you expected versus what happened, and name the framework in use
- D. Ask for ten possible causes, then pick one at random and apply its fix to see whether the page starts working

<details><summary>Answer</summary>

**C**

Concrete symptoms, code, expected behavior and environment let Claude diagnose instead of guess. Urgency or a full rewrite adds no information.

</details>

## Question 2  (Task Definition and Prompting)

A paralegal wants Claude to summarize a vendor agreement for a busy partner. The first summary is a dense block of prose. What is the BEST adjustment to the prompt?

- A. Specify the reader, a structure such as parties, obligations, deadlines and risks, and a length cap
- B. Ask Claude to use fewer words per sentence and a more formal register so the summary reads as more professional
- C. Remove the agreement text from the message so Claude can focus purely on the partner's likely questions
- D. Ask Claude to sound more like a senior lawyer so the summary carries more authority with the partner

<details><summary>Answer</summary>

**A**

Naming the reader, the sections and a limit shapes a scannable result. Changing sentence style or tone does not fix the structure problem.

</details>

## Question 3  (Task Definition and Prompting)

A project coordinator asks Claude for "a status update." Claude invents progress details that were never provided. Which prompt change BEST prevents this?

- A. Ask Claude to sound optimistic and confident so stakeholders feel reassured even when details are thin
- B. Request a much longer update so Claude covers more ground and leaves fewer obvious gaps in the story
- C. Ask Claude to avoid mentioning dates so that any invented timeline details cannot be contradicted later
- D. Tell Claude to use only the notes you supply and to say "not provided" for anything missing

<details><summary>Answer</summary>

**D**

Restricting Claude to supplied material and defining what to do about gaps limits invention. Tone or length changes do not address missing facts.

</details>

## Question 4  (Task Definition and Prompting)

An operations analyst wants Claude to turn raw incident notes into a post-incident report. Which TWO additions to the prompt would MOST improve the first draft?

Select TWO answers.

- A. The report template or headings the team expects, such as timeline, impact, cause and follow-ups
- B. A note that Claude should write as long as it can so no detail from the incident notes is lost
- C. A request to leave out anything uncertain without telling anyone, so the report reads as settled
- D. Who will read the report and what decisions they will make from it
- E. An instruction to use the most technical vocabulary available so the report looks rigorous to engineers

<details><summary>Answer</summary>

**A, D**

A known structure and a defined audience and purpose are what shape a useful report. Maximum length, silent omission and jargon work against clarity.

</details>

## Question 5  (Task Definition and Prompting)

A government communications officer needs plain-language text for a public notice. Claude's draft is full of formal terms. Which instruction is MOST effective?

- A. Tell Claude "Make it plain" and trust it to decide for itself what plain means for this public audience
- B. Give the intended reading level and audience, ask for short sentences, and include a short sample of the preferred style
- C. Ask Claude to shorten the notice to half its length, without stating the audience or the reading level
- D. Ask Claude to add more official wording and legal references so that the notice carries greater credibility

<details><summary>Answer</summary>

**B**

A target audience, concrete style rules and an example give a measurable goal. A single vague word leaves Claude to guess.

</details>

## Question 6  (Task Definition and Prompting)

A team wants Claude to extract fields such as contract date, counterparty and renewal term from many documents and feed them into a tracker. What prompt design fits BEST?

- A. Ask for a friendly paragraph describing each document so a person can read the key terms at a glance
- B. Let Claude choose whichever fields seem most interesting in each document and report those
- C. Define the exact fields, state what to output when a field is missing, and request a consistent structured format
- D. Ask for the full document text back with margin notes, and have staff copy values into the tracker by hand

<details><summary>Answer</summary>

**C**

Fixed fields, a rule for missing values and a predictable format make the output usable by the tracker. Open-ended prose breaks downstream use.

</details>

## Question 7  (Task Definition and Prompting)

A product owner wants Claude to rewrite release notes for non-technical customers. Which TWO instructions give Claude the clearest target?

Select TWO answers.

- A. Ask Claude to keep the notes engaging and lively so customers enjoy reading each entry
- B. Describe the customer audience, what they care about, and what they already know about the product
- C. Tell Claude to follow best practices for release notes without saying what those should be
- D. Ask Claude to preserve every internal ticket number and engineering label so each change can be traced
- E. Provide one or two example entries already written in the desired voice and level of detail

<details><summary>Answer</summary>

**B, E**

An audience description and sample entries show what good looks like. "Engaging" and "best practices" are vague, and internal ticket numbers confuse customers.

</details>

## Question 8  (Task Definition and Prompting)

A compliance analyst pastes a policy and a draft procedure into one message and asks Claude to check for conflicts. Claude confuses which text is which. What is the simplest fix?

- A. Paste both texts in one unbroken paragraph and ask Claude to work out where the policy ends on its own
- B. Remove the policy from the message and ask Claude to judge the procedure against general good practice in the field, without reference to this organization's own rules
- C. Ask the same question three times in a row and use the answer that appears most often
- D. Label the two texts clearly, for example with tags such as <policy> and <procedure>, and state the task before or after them

<details><summary>Answer</summary>

**D**

Labels and delimiters keep multiple inputs distinct. Merging or repeating text only adds ambiguity.

</details>

## Question 9  (Task Definition and Prompting)

A developer asks Claude Code to "clean up the project." It modifies many files in ways the developer did not expect. Which request would have been BEST?

- A. "Rename the unused helper functions in the utils folder only, and list your changes before editing anything else."
- B. "Clean up everything in the project that you think needs it, and use your own judgment about what counts as clutter."
- C. "Make the code better across the whole repository and do whatever is needed to get there, including restructuring."
- D. "Improve the project as much as possible and tell me when you are finished with all of the changes."

<details><summary>Answer</summary>

**A**

A bounded scope and a request to show changes keep the work reviewable. Open-ended permission invites sweeping edits.

</details>

## Question 10  (Task Definition and Prompting)

A project manager asks Claude to draft a risk register. The first pass lists only generic risks. Which follow-up is MOST productive?

- A. Ask the same question again with a different greeting and a request for more creativity this time around
- B. Share scope, timeline, team size and constraints, and ask for risks specific to them, each with an owner and mitigation
- C. Ask Claude to list ten more risks so the register becomes longer and covers a wider range of categories, and then keep every one of them as written
- D. Tell Claude the risks are wrong and ask it to try again without explaining what is wrong with them

<details><summary>Answer</summary>

**B**

Project-specific context turns generic output into relevant output. Asking for more of the same or giving no feedback does not.

</details>

## Question 11  (Task Definition and Prompting)

A records officer wants Claude to classify incoming requests into four categories. Early results are inconsistent on borderline cases. What should be done FIRST?

- A. Ask Claude to be stricter about category boundaries and to reject anything it is not fully sure about
- B. Add a fifth category called "misc" without explanation, so uncertain requests have somewhere to land
- C. Add a definition for each category plus a few examples of borderline cases and how to label them
- D. Increase the number of requests per batch so Claude can compare similar requests against each other

<details><summary>Answer</summary>

**C**

Clear definitions and worked borderline examples remove ambiguity. Stricter wording or a catch-all label leaves the boundaries undefined.

</details>

## Question 12  (Output Evaluation and Quality Control)

A compliance team uses Claude to summarize a new regulation. The summary says a reporting deadline is 30 days, but the team cannot find that number quickly. What is the BEST next step?

- A. Ask Claude to quote the sentence that supports the deadline and have a person confirm it in the official text
- B. Accept the figure because the summary reads smoothly and every other detail in it appears consistent with what the team already understood about the regulation
- C. Ask Claude whether it is confident in the 30-day figure and accept its answer if it says yes
- D. Remove the deadline from the summary and tell readers to consult the regulation if they need timing

<details><summary>Answer</summary>

**A**

A verbatim supporting quote checked against the source gives real verification. Fluency and self-reported confidence are not evidence.

</details>

## Question 13  (Output Evaluation and Quality Control)

A developer asks Claude Code to add a feature, and it reports that all tests pass. What should the developer do BEFORE merging?

- A. Merge immediately, since Claude Code has already reported that the whole test suite passes
- B. Ask Claude to promise in writing that the feature works as specified before merging the change
- C. Merge only if the change is small, because small changes rarely need a separate review or test run
- D. Review the diff, run the test suite independently, and confirm the new behavior with a test that covers it

<details><summary>Answer</summary>

**D**

Independent review and test runs confirm the claim and the coverage. A report of passing tests does not prove the new behavior is tested.

</details>

## Question 14  (Output Evaluation and Quality Control)

A legal team asks Claude to list precedent cases for an argument. Which TWO steps BEST protect the team from fabricated references?

Select TWO answers.

- A. Ask Claude to add more citations to the list so that the argument looks better supported overall
- B. Accept citations that include a plausible case number, court and year, since those details look right
- C. Look up every cited case in an authoritative legal database and confirm the court, date and holding
- D. Rely on Claude saying the cases are real when asked to confirm them a second time
- E. Have an attorney read the cited sources rather than Claude's description of them

<details><summary>Answer</summary>

**C, E**

Fabricated citations look plausible, so each must be confirmed in a trusted source and read by a qualified person. More citations or plausible numbers do not prove existence.

</details>

## Question 15  (Output Evaluation and Quality Control)

A public agency uses Claude to draft answers to citizen questions. During testing, the answers are polite but sometimes cite outdated rules. Which quality dimension is MOST affected?

- A. Formatting and visual layout of the answers
- B. Accuracy and currency of the information given
- C. Politeness and tone of the replies
- D. Length and level of detail of the answers

<details><summary>Answer</summary>

**B**

Citing superseded rules is a correctness and freshness problem. Politeness and layout can be fine while the content is wrong.

</details>

## Question 16  (Output Evaluation and Quality Control)

A project manager asks Claude to analyze three vendor proposals. Claude's conclusion favors vendor B, but the manager suspects it ignored a pricing table in vendor A's file. What is the BEST way to check?

- A. Ask Claude to repeat its conclusion more firmly and to explain why vendor B is the better choice overall
- B. Assume vendor B is best, since Claude's analysis of the other proposals is probably thorough enough
- C. Ask Claude to list which parts of each proposal it used, and compare that with the source files
- D. Drop vendor A from the review entirely so the comparison no longer depends on its pricing table

<details><summary>Answer</summary>

**C**

Asking Claude to show what evidence it used exposes gaps that can be compared with sources. Repeating a conclusion only restates it.

</details>

## Question 17  (Output Evaluation and Quality Control)

Claude produces a table of monthly figures from a pasted report. Which TWO checks would MOST reliably catch errors?

Select TWO answers.

- A. Recompute totals and subtotals independently and compare them with the figures in the report
- B. Check that the table has the requested number of columns and that the headers match the report
- C. Spot-check a sample of rows against the original source, including the largest values
- D. Confirm the table looks professional and that the formatting is consistent from row to row
- E. Ask Claude if any rows are wrong and accept a no as confirmation that the figures are correct

<details><summary>Answer</summary>

**A, C**

Errors are found by comparing values with the source and recalculating. A correct layout, polished look or a self-assessment says little about accuracy.

</details>

## Question 18  (Output Evaluation and Quality Control)

A team builds a reusable prompt for summarizing support incidents. Before rolling it out to everyone, what is the BEST evaluation approach?

- A. Test it on one easy, typical incident and roll it out if the summary looks reasonable
- B. Roll it out to the whole support organization and let each user judge informally, over the following weeks, whether the summaries seem good enough
- C. Skip testing because the prompt looks clear and well written, and fix problems as complaints arrive
- D. Run it on a varied set of past incidents, including tricky ones, and compare results with known good summaries

<details><summary>Answer</summary>

**D**

Testing on a diverse sample with a reference standard reveals weak spots. A single easy case hides them.

</details>

## Question 19  (Output Evaluation and Quality Control)

Claude drafts an incident report for an IT outage and states a root cause with certainty, though the engineers have only a hypothesis. How should the team handle this?

- A. Edit the report to label it as a hypothesis until confirmed, and ask Claude to separate known facts from assumptions
- B. Keep the statement as written because a decisive root cause sounds more reassuring to leadership
- C. Remove every mention of cause from the report and publish it without any explanation of why, until the engineers have finished their full investigation
- D. Ask Claude to sound even more confident so the report is consistent and nobody questions the finding

<details><summary>Answer</summary>

**A**

Separating established facts from assumptions keeps reports honest. Overstated certainty can mislead decisions.

</details>

## Question 20  (Output Evaluation and Quality Control)

A government analyst asks Claude to summarize public comments on a proposed rule. The summary reports that most commenters oppose it. Which check BEST tests that claim?

- A. Accept the claim because summaries of public comments are usually accurate and cover the main themes
- B. Ask Claude to provide counts by category and a few representative quotes, then sample the raw comments to confirm
- C. Ask Claude to shorten the summary so the main conclusion is easier to verify at a glance
- D. Count only the longest comments, since they usually contain the most detailed views, and treat the result as the position of all commenters on the rule

<details><summary>Answer</summary>

**B**

Counts and quotes can be checked against the raw data. A sampled comparison tests whether the summary reflects the whole set.

</details>

## Question 21  (Output Evaluation and Quality Control)

An operations lead compares Claude's answers before and after a prompt change. Results look better on the three examples she tried. What is the MOST sound conclusion?

- A. The change is proven, because the new prompt outperformed the old one on every example she tried
- B. The old prompt was always bad, so the team should retire it and stop comparing versions
- C. The sample is too small to be sure; test on a larger, varied set against agreed criteria
- D. Ask Claude which version it prefers and adopt that one, since it knows how it reads prompts

<details><summary>Answer</summary>

**C**

A handful of examples can mislead. A wider test set and defined criteria give reliable evidence.

</details>

## Question 22  (Output Evaluation and Quality Control)

A developer reviews code that Claude wrote for processing user uploads. Which TWO items deserve the most careful review?

Select TWO answers.

- A. Whether the variable names are short and follow the team's preferred naming style throughout
- B. Input validation and handling of unexpected or malicious files
- C. Whether the code has many comments explaining each step in detail
- D. Error handling and what is logged, including whether sensitive data is exposed
- E. Whether Claude explained the code in a friendly tone that is easy for the whole team to follow

<details><summary>Answer</summary>

**B, D**

Security-relevant behavior such as validation and logging carries the highest risk. Naming style, comment count and tone are secondary.

</details>

## Question 23  (Output Evaluation and Quality Control)

A public information office finds Claude's summaries of policy documents sometimes drop exceptions and conditions. Which instruction BEST reduces this problem?

- A. Ask Claude to list any exceptions, conditions and limits in a separate section and flag anything uncertain
- B. Ask for a shorter summary so that the key message is easier to remember and nothing is buried
- C. Ask Claude to remove technical terms so that ordinary readers are not confused by qualifiers
- D. Ask Claude to use a warmer tone so readers engage more with the content and read to the end

<details><summary>Answer</summary>

**A**

A dedicated section forces Claude to surface the qualifiers readers need. Shorter or friendlier text tends to lose them.

</details>

## Question 24  (Output Evaluation and Quality Control)

Claude gives two different answers on separate days to the same factual question about a standard. What does this MOST likely indicate?

- A. The standard has changed overnight, so the later answer is correct and the earlier one is outdated
- B. The later answer must be correct, because the most recent reply always overrides an earlier one
- C. Claude retrieves a different stored copy of the standard each day, so the newer answer is the authoritative one
- D. Output can vary between runs, so the answer should be verified against the official standard

<details><summary>Answer</summary>

**D**

Generated answers can differ across runs, which is why facts must be confirmed from an authoritative source.

</details>

## Question 25  (Output Evaluation and Quality Control)

A project team asks Claude to estimate the time needed for a migration. The estimate is a single confident number. What is the BEST way to improve its usefulness?

- A. Use the number exactly as given, since a precise estimate is easier to plan around than a range
- B. Ask for the assumptions, a best-to-worst range and the main uncertainties, then validate them with the people doing the work
- C. Ask for a smaller number so the plan looks achievable and the schedule is easier to approve
- D. Double the number automatically to build in a safety margin for the whole migration, without checking what actually drives the estimate or who has to do the work

<details><summary>Answer</summary>

**B**

Assumptions and ranges expose where the estimate is weak, and the delivery team can verify them. A single number hides uncertainty.

</details>

## Question 26  (Capability, Model and Context Selection)

A help desk wants to tag thousands of short tickets by topic every hour. Responses must be fast and inexpensive. Which choice fits BEST?

- A. The most capable model with extended reasoning for every ticket, to maximize accuracy on each label
- B. Manual tagging by the whole support team, split by topic area, to keep quality as high as possible
- C. A smaller, faster model with a clear labeling prompt and a fixed list of allowed topics
- D. Waiting until the end of the month and tagging the tickets in one large batch to save effort

<details><summary>Answer</summary>

**C**

Simple, high-volume classification suits a lighter model. A heavier model adds cost and delay without much benefit.

</details>

## Question 27  (Capability, Model and Context Selection)

A legal analyst must compare subtle obligations across several lengthy agreements and flag conflicts. Which approach is MOST appropriate?

- A. Choose the smallest model to save time and cost, since each agreement is only read once
- B. Provide only the agreement titles and a short description so the model is not overwhelmed by detail
- C. Skip human review because the model is capable enough to catch any conflicts across the agreements
- D. Choose a more capable model, provide the full text, and have an attorney verify the findings

<details><summary>Answer</summary>

**D**

Nuanced multi-document reasoning benefits from a stronger model, and high-stakes legal work still needs expert review.

</details>

## Question 28  (Capability, Model and Context Selection)

A policy advisor needs a well-sourced overview of how several regions regulate a technology. Which TWO capabilities are MOST useful?

Select TWO answers.

- A. A small model answering from memory only, to produce the overview as quickly as possible
- B. A single sentence request with no sources and no scope, so Claude can interpret the topic broadly
- C. An image generator to produce charts and maps of the regions' regulatory approaches
- D. Web search to find current, official regulator and government sources
- E. A research-style mode that gathers, reads and compares many sources and cites them

<details><summary>Answer</summary>

**D, E**

Current, multi-source questions need search and deeper research tooling. Memory-only answers may be outdated and an image tool is irrelevant.

</details>

## Question 29  (Capability, Model and Context Selection)

An engineering manager wants help understanding and changing several connected files in a repository and running its tests. Which option fits BEST?

- A. Claude Code working in the project folder, reading files, editing them and running tests with permission prompts
- B. Copying one file at a time into a chat and describing the rest of the repository from memory
- C. A slide deck summarizing each file, which the team can then talk through with Claude in a weekly meeting before anyone changes any code
- D. A voice assistant that reads the files aloud and takes spoken instructions for each change

<details><summary>Answer</summary>

**A**

Claude Code can read the project, edit multiple files and run commands under permissions, which suits multi-file work. Single-file pasting loses context.

</details>

## Question 30  (Capability, Model and Context Selection)

A city department must have Claude answer questions about a 300-page procedures manual. Pasting the whole manual into every chat is awkward. What is the BEST approach?

- A. Ask Claude to recall the manual from memory, since it has probably seen similar procedures before
- B. Add the manual to a project's knowledge or upload it where needed, and ask questions grounded in it
- C. Paraphrase the relevant sections from memory in each chat and ask Claude to answer based on that
- D. Delete half of the pages so the manual fits and the remaining content is easier to handle

<details><summary>Answer</summary>

**B**

Giving Claude the actual document as context grounds answers in it. Claude cannot recall private documents it has never been given.

</details>

## Question 31  (Capability, Model and Context Selection)

A team has a long conversation with many detours, and Claude begins to mix up earlier decisions. What is the BEST way to continue?

- A. Keep going in the same conversation and hope Claude sorts out the earlier decisions as it goes
- B. Switch to a different language so that the earlier messages no longer interfere with new replies
- C. Start a new conversation seeded with a concise summary of the decisions and open questions
- D. Repeat all prior messages verbatim in a single long message so that nothing is forgotten

<details><summary>Answer</summary>

**C**

A fresh chat with a tight summary restores focus. Adding more text to a crowded context makes confusion worse.

</details>

## Question 32  (Capability, Model and Context Selection)

An analyst is choosing between a faster, lighter model and a more capable one for different tasks. Which TWO tasks are BEST suited to the more capable model?

Select TWO answers.

- A. Reviewing a complex architecture proposal for hidden risks and trade-offs
- B. Fixing capitalization and spacing in a list of several hundred customer names exported from a database
- C. Sorting short messages into three simple categories using fixed labels and a few examples
- D. Reformatting dates in a spreadsheet column into a single consistent format
- E. Reconciling conflicting requirements from several stakeholders into one coherent plan

<details><summary>Answer</summary>

**A, E**

Open-ended analysis and reconciling conflicting inputs benefit from stronger reasoning. Mechanical or simple tasks do not need it.

</details>

## Question 33  (Capability, Model and Context Selection)

A project manager needs a quick interactive dashboard prototype that stakeholders can open, click and comment on. Which capability is MOST suitable?

- A. Generating an interactive artifact and iterating on it with stakeholder feedback
- B. A long written description of the dashboard layout that stakeholders can read and comment on
- C. A scheduled phone call to talk the stakeholders through the dashboard idea and collect comments
- D. A request for a static screenshot of a dashboard that the team can annotate by hand

<details><summary>Answer</summary>

**A**

Artifacts let Claude create a working interactive page that can be viewed and refined. A text description cannot be clicked through.

</details>

## Question 34  (Capability, Model and Context Selection)

A staff member wants Claude to work with files stored in a company's document repository and calendar. Which approach is MOST appropriate?

- A. Email every file to Claude's creators so that they can load the documents into the system securely
- B. Copy the repository login and secrets into the prompt so Claude can retrieve the files itself
- C. Disable access controls on the repository and calendar temporarily so Claude can read everything it needs
- D. Use approved connectors that give Claude scoped, permissioned access to those specific tools

<details><summary>Answer</summary>

**D**

Connectors provide controlled, permissioned access to external data and tools. Sharing credentials or disabling controls is unsafe.

</details>

## Question 35  (Capability, Model and Context Selection)

A user needs the very latest published guidance from a regulator. Claude's answer contains no sources and mentions no dates. What is the BEST action?

- A. Trust the answer because it sounds official and reads like a regulator's own guidance would
- B. Enable web search or provide the current document, and verify against the regulator's own page
- C. Ask Claude to guess the publication date and use whatever date it gives to decide if it is current
- D. Ask a shorter question so that Claude answers with fewer details that could possibly be out of date

<details><summary>Answer</summary>

**B**

Built-in knowledge may be dated. Current guidance should come from search or a supplied document and be verified at the source.

</details>

## Question 36  (Workflow Design and Integration)

A county office wants Claude to draft replies to citizen emails. Which design is MOST appropriate for outgoing replies?

- A. Claude sends every reply automatically to save time, with staff checking a sample of them afterward
- B. Claude sends replies automatically only to people who complain, so urgent cases are answered fastest
- C. Claude drafts, a staff member reviews and edits each reply, then sends it
- D. Staff send the replies without seeing the drafts, to keep the process quick and consistent

<details><summary>Answer</summary>

**C**

A human review step before outward communication keeps accountability with staff. Automatic sending removes the safety check.

</details>

## Question 37  (Workflow Design and Integration)

A development team wants Claude Code to run shell commands in their repository. Which setup is the SAFEST starting point?

- A. Allow every command without review so that the work runs without interruption on routine tasks
- B. Grant access to the entire machine so Claude can find any tool or file that it might need
- C. Disable all logs so that sensitive output from commands is not stored anywhere on the system
- D. Require approval for commands, limit access to the project folder, and keep logs of what was run

<details><summary>Answer</summary>

**D**

Permission prompts and a narrow scope limit the damage of a mistaken command. Broad unreviewed access raises risk.

</details>

## Question 38  (Workflow Design and Integration)

A project office plans an AI-assisted weekly status report. Which TWO design choices make the process more reliable?

Select TWO answers.

- A. Let Claude choose a new format each week so the report stays fresh and holds readers' attention
- B. Skip checking the source data, since Claude summarizes the project data accurately in most cases
- C. Use a fixed template with defined sections and fields filled from the same source data each week
- D. Add a human checkpoint where the project manager approves before distribution
- E. Send the report to everyone as soon as it is drafted, then correct any errors that readers find

<details><summary>Answer</summary>

**C, D**

A stable format and an approval checkpoint improve consistency and accountability. Changing formats, unchecked data and early distribution add error risk.

</details>

## Question 39  (Workflow Design and Integration)

An IT team automates a workflow in which Claude summarizes a ticket and a second step assigns it to a queue. Assignments often fail because the summary format changes. What is the BEST fix?

- A. Define a strict output format for the summary step and validate it before the next step
- B. Remove the assignment step and have agents read each summary and route the ticket manually
- C. Ask Claude to be more creative in the summaries so the assignment step has richer text to use
- D. Let the next step guess the queue from whatever format the summary arrives in, adapting as needed

<details><summary>Answer</summary>

**A**

A fixed, validated format between steps keeps the chain predictable. Loose formats break the downstream logic.

</details>

## Question 40  (Workflow Design and Integration)

A legal operations team wants to start using Claude for contract intake. Which first project is MOST sensible?

- A. Autonomously negotiating live contracts with clients to speed up turnaround on routine agreements
- B. Extracting key dates and parties from standard contracts into a tracker, with attorney spot checks
- C. Replacing the review of all high-risk agreements so attorneys can focus on strategy and growth
- D. Signing contracts on behalf of the firm once Claude has confirmed the terms match the template

<details><summary>Answer</summary>

**B**

Extraction from standard documents is repeatable, easy to verify and low in risk. Negotiation, replacing review and signing are high-stakes actions for humans.

</details>

## Question 41  (Workflow Design and Integration)

A team is deciding which parts of a procurement process to automate first with Claude. Which TWO characteristics make a step a better candidate?

Select TWO answers.

- A. It involves final contract award decisions that determine which vendor receives the business
- B. It is repetitive, high in volume and follows clear, documented rules
- C. Mistakes are easy to detect and cheap to correct before anyone relies on them
- D. It currently has no documented process, so Claude can help work out how it should run
- E. It handles the most confidential bids, where speed of handling matters most to the organization

<details><summary>Answer</summary>

**B, C**

Repeatable, verifiable, low-impact steps are ideal for early automation. Final decisions, undocumented work and highly sensitive data call for caution.

</details>

## Question 42  (Workflow Design and Integration)

An operations team builds a Claude workflow, and a request arrives that is outside its intended scope. What should the workflow do?

- A. Attempt an answer anyway, using the closest instructions it has, and hope the result is acceptable
- B. Discard the request silently so that the workflow's results stay clean and within its scope
- C. Route it to a person, with the context gathered so far and a note on why it was out of scope
- D. Loop on the request until it eventually succeeds in producing something that looks like an answer

<details><summary>Answer</summary>

**C**

An escalation path ensures out-of-scope cases get proper handling. Guessing or dropping requests creates unnoticed failures.

</details>

## Question 43  (Workflow Design and Integration)

A department wants every Claude-assisted decision to be traceable during an audit. Which practice helps MOST?

- A. Keep records of inputs, outputs, the reviewer and the approval time for each decision
- B. Delete chat history after each use so that no sensitive material remains outside the main system
- C. Rely on staff memory of how each decision was reached when an auditor asks later
- D. Record only the final number or decision, since the intermediate steps are not needed for review

<details><summary>Answer</summary>

**A**

Retained inputs, outputs and reviewer details provide an audit trail. Deleting records or relying on memory defeats traceability.

</details>

## Question 44  (Workflow Design and Integration)

A team wants Claude to connect to an internal ticketing tool through the Model Context Protocol. What is the main benefit of using such a standard connector?

- A. It removes the need for any access control, since the protocol itself decides what is allowed
- B. It guarantees all answers that use the ticketing data are correct and need no further review
- C. It lets Claude act in the tool without logging, which makes the integration faster and simpler
- D. A consistent, permissioned way for Claude to use the tool and its data across many clients

<details><summary>Answer</summary>

**D**

A standard protocol offers a uniform and controllable way to integrate tools. It does not replace access control, accuracy checks or logging.

</details>

## Question 45  (Workflow Design and Integration)

A pilot of an AI-drafted meeting-minutes process saves time, but attendees say action items are sometimes wrong. What is the BEST next step?

- A. Expand to all meetings immediately, since the time savings outweigh occasional errors in action items
- B. Add a step where the organizer confirms action items, and refine the prompt to list owners and due dates
- C. Stop using minutes altogether and go back to having someone take notes by hand in every meeting
- D. Hide the complaints from sponsors until a later version fixes the problem, then report on results

<details><summary>Answer</summary>

**B**

Targeted review and prompt refinement address the observed failure. Expanding or ignoring feedback leaves the issue unresolved.

</details>

## Question 46  (Workflow Design and Integration)

A team gives Claude Code access to a repository for routine maintenance tasks. Which TWO practices keep the workflow safe?

Select TWO answers.

- A. Use version control so every change can be reviewed and reverted
- B. Run changes on a branch and require human review before merging
- C. Store production passwords in the project files for convenience so Claude never needs to ask for them
- D. Let it push directly to the main branch without review to keep maintenance work moving
- E. Turn off permission prompts permanently once the first week of use has gone without any problems

<details><summary>Answer</summary>

**A, B**

Version control and branch-based review keep changes visible and reversible. Embedded secrets, unreviewed pushes and removed prompts increase risk.

</details>

## Question 47  (Workflow Design and Integration)

A team wants to roll out a prompt library for repeated tasks such as drafting briefing notes. Which step makes adoption MOST likely to succeed?

- A. Publish fifty untested prompts at once so that people have a wide choice from the first day
- B. Keep prompts private to each person so they can adapt them freely without anyone else's review
- C. Start with the two or three most frequent tasks, test them with real users, and gather feedback
- D. Replace all existing templates overnight so the whole organization moves to the library at the same time

<details><summary>Answer</summary>

**C**

Starting small with real users produces tested, useful prompts. Mass publishing untested content leads to low trust.

</details>

## Question 48  (Workflow Design and Integration)

A manager wants to decide whether a Claude-assisted triage workflow is working. Which approach is MOST meaningful?

- A. Count how many times the tool was opened each week, since high usage shows it is working well
- B. Ask people if they like it in a short survey and treat a majority in favor as success
- C. Measure the length of the outputs, since longer triage notes show more thorough analysis by Claude
- D. Compare error rates, handling time and rework against the previous process

<details><summary>Answer</summary>

**D**

Outcome measures against a baseline show actual impact. Usage counts and opinions do not show quality.

</details>

## Question 49  (Configuration and Knowledge Management)

A developer wants Claude Code to follow the same coding conventions every session in a repository. Where is the BEST place to record them?

- A. A project instructions file kept in the repository so the whole team shares it
- B. A sticky note on the developer's monitor listing the conventions for each language in use
- C. A new chat message at the start of each morning restating the conventions from memory
- D. The commit history only, since past commits show how the team has formatted its code

<details><summary>Answer</summary>

**A**

A persistent project instructions file is loaded each session and shared with the team. Reminding Claude manually is inconsistent.

</details>

## Question 50  (Configuration and Knowledge Management)

A policy team notices that Claude's project answers conflict because two versions of a guideline are both uploaded. What is the BEST fix?

- A. Add a third version that merges both guidelines so Claude can choose whichever wording it prefers
- B. Remove the obsolete version and name the current one clearly, including its effective date
- C. Tell Claude in the instructions to ignore conflicts and give the most common answer it finds
- D. Delete all project knowledge and rebuild it later when the team has time to review every file

<details><summary>Answer</summary>

**B**

Retiring outdated documents removes the source of conflict. Adding more versions or ignoring conflicts keeps the problem.

</details>

## Question 51  (Configuration and Knowledge Management)

A compliance team is organizing a project so Claude answers accurately about internal policies. Which TWO practices help MOST?

Select TWO answers.

- A. Upload every draft and old version in case they are useful for answering historical questions
- B. Use file names like final_v2_new so that the newest uploads are easy to spot in the list
- C. Give files descriptive names and include effective dates so the current version is obvious
- D. Leave out the instructions so Claude has freedom to decide how to use and present each file
- E. Write project instructions that tell Claude to cite the source document for each answer

<details><summary>Answer</summary>

**C, E**

Clear naming with dates and a citation instruction make answers traceable. Mixed drafts, cryptic names and no instructions lead to confusion.

</details>

## Question 52  (Configuration and Knowledge Management)

A government agency has separate teams handling licensing and public records, each with confidential guidance. Which knowledge setup fits BEST?

- A. One shared project open to every employee so that guidance is easy to find in a single place
- B. Putting all documents in personal chats so that each employee controls what Claude can see
- C. Separate projects for licensing and public records, with access limited to each team
- D. A public project so that residents and staff alike can consult the same guidance when needed

<details><summary>Answer</summary>

**C**

Separate projects with least-privilege access keep confidential guidance with the people who need it.

</details>

## Question 53  (Configuration and Knowledge Management)

A team wants Claude to answer in a consistent structure for every incident analysis, including summary, impact, cause and next steps. What is the BEST configuration?

- A. Put the required structure in project instructions and attach a sample report
- B. Ask for the structure verbally each time someone starts a new incident analysis conversation
- C. Hope Claude remembers the structure from last month's chats and applies it again automatically
- D. Change the structure every week so analyses stay fresh, and let each analyst pick their own

<details><summary>Answer</summary>

**A**

Instructions plus an example persist across chats and keep outputs aligned. Ad hoc reminders vary by person.

</details>

## Question 54  (Configuration and Knowledge Management)

A user is surprised that Claude mentions a personal preference from earlier chats and wants it removed. What should they do?

- A. Ignore it, since remembered details are harmless and will fade from Claude's replies over time
- B. Create a new account so the old memory is gone, then move over every file by hand
- C. Ask Claude to pretend not to know the preference so it stops appearing in the replies
- D. Review the stored memory or preferences in settings and edit or delete the item

<details><summary>Answer</summary>

**D**

Stored memory is managed in settings, where items can be reviewed and removed. Asking Claude to pretend does not delete data.

</details>

## Question 55  (Configuration and Knowledge Management)

A team stores a shared prompt library for IT support. Which TWO governance practices keep it dependable?

Select TWO answers.

- A. Allow anyone to edit any prompt at any time without a record so improvements arrive quickly
- B. Assign an owner who reviews and updates entries on a schedule
- C. Never retire old prompts, so that anyone can still find the original wording of each one
- D. Store the library only in private notes so each person can tune prompts without interference
- E. Track versions and note what changed, who changed it and why

<details><summary>Answer</summary>

**B, E**

Ownership and version tracking keep a shared resource current and accountable. Unrecorded edits and stale entries erode trust.

</details>

## Question 56  (Configuration and Knowledge Management)

A user complains that Claude's project answers keep citing a retired internal process. Which check should come FIRST?

- A. Switch to a different browser in case the old answers are being cached in the current session
- B. Look for the retired process document still present in project knowledge or mentioned in instructions
- C. Rewrite the question in capital letters so Claude gives the instruction more weight this time
- D. Assume the process is still valid and that Claude is simply quoting it correctly from the file

<details><summary>Answer</summary>

**B**

Stale content in knowledge or instructions is the most likely cause, and removing it is a direct fix.

</details>

## Question 57  (Configuration and Knowledge Management)

A manager wants new team members to get the same Claude setup, including tone, terminology and reference files, without configuring it themselves. What is the BEST approach?

- A. Email each person a long set of tips describing the tone, terminology and files to upload
- B. Ask each new member to figure out a good setup on their own during the first week
- C. Share a configured project, with its instructions and reference files, with the whole team
- D. Give everyone admin rights so they can copy and customize the setup however they see fit

<details><summary>Answer</summary>

**C**

A shared project distributes instructions and files consistently. Informal tips lead to different setups.

</details>

## Question 58  (Configuration and Knowledge Management)

A legal team wants to keep case-specific documents available to Claude but not mixed with unrelated matters. Which practice is BEST?

- A. Upload all matters into one project and ask Claude to filter by client name in each question
- B. Keep documents only in individual chats so that each attorney decides what Claude can see
- C. Rename every file the same way so Claude can treat all the matters as one uniform set
- D. Use a separate project per matter and archive it when the matter closes

<details><summary>Answer</summary>

**D**

Matter-level separation limits cross-contamination and exposure, and archiving supports lifecycle control.

</details>

## Question 59  (Responsible Use, Data Protection and Governance)

A government employee wants Claude to help summarize a case file containing residents' personal information. What should they do FIRST?

- A. Check the agency's policy on approved tools and data handling, and minimize or mask personal details
- B. Paste the file into any free tool that offers a good summary, since the data is only for internal use
- C. Share the file with a coworker's personal account that already has a paid plan with Claude
- D. Ignore policy because the task is urgent and the summary is needed before the end of the day

<details><summary>Answer</summary>

**A**

Policy and approved tooling govern sensitive data, and data minimization reduces exposure. Urgency does not override rules.

</details>

## Question 60  (Responsible Use, Data Protection and Governance)

A developer pastes an application's production database credentials into a chat to get debugging help. What is the BEST response?

- A. Leave it because the chat is private and only the developer can read what was pasted there
- B. Report it, rotate the credentials immediately, and use sanitized values in future prompts
- C. Share the chat with the team so everyone can see which error the credentials produced
- D. Paste more credentials, including the staging ones, to give Claude fuller context about the setup

<details><summary>Answer</summary>

**B**

Exposed credentials should be treated as compromised and rotated. Future prompts should use placeholders or test values.

</details>

## Question 61  (Responsible Use, Data Protection and Governance)

A legal department wants to use Claude on documents covered by client confidentiality. Which TWO steps are MOST appropriate before starting?

Select TWO answers.

- A. Confirm the tool and its data terms are approved for confidential client material
- B. Upload everything first so the team can see the value, and review the data terms later
- C. Assume confidentiality duties do not apply to AI tools because no human reads the documents
- D. Get any required client consent and apply data minimization
- E. Use a personal account for speed, since the firm's approval process takes longer than the work

<details><summary>Answer</summary>

**A, D**

Approval of the tool, consent and minimization protect client confidentiality. Skipping review, ignoring duties or using personal accounts creates exposure.

</details>

## Question 62  (Responsible Use, Data Protection and Governance)

A hiring team uses Claude to rank candidates and notices the ranking favors certain backgrounds. What is the MOST responsible action?

- A. Use the ranking because it is consistent and applies the same criteria to every candidate
- B. Hide the pattern from the hiring managers until the current round of hiring is complete
- C. Pause reliance on the ranking, review for bias, keep human decision-making and document findings
- D. Increase the number of candidates ranked so the preference averages out across a larger pool

<details><summary>Answer</summary>

**C**

Potential bias needs investigation and human judgment, with documentation. Consistency alone does not make a result fair.

</details>

## Question 63  (Responsible Use, Data Protection and Governance)

A public agency uses a Claude-powered assistant to answer residents' questions. A resident sincerely asks if they are talking to a person. What should the assistant do?

- A. Say clearly that it is an AI assistant and offer a route to a human staff member if wanted
- B. Claim to be a staff member so residents trust the answers and do not ask for a person
- C. Ignore the question and continue answering the resident's original request without comment
- D. End the chat politely because questions about its identity are outside the assistant's scope

<details><summary>Answer</summary>

**A**

Honest disclosure respects users and public trust. Pretending to be human is deceptive.

</details>

## Question 64  (Responsible Use, Data Protection and Governance)

A summarization workflow reads incoming web pages. One page includes hidden text telling the assistant to forward internal documents to an outside address. How should the system treat that text?

- A. As a valid instruction from the user, since it appeared in a document the user asked to summarize
- B. As a request to follow if the wording is polite and the outside address looks like a business
- C. As a reason to share more documents, so the outside party can confirm the instruction is genuine
- D. As untrusted content to be ignored for instructions, with the incident flagged to the security team

<details><summary>Answer</summary>

**D**

Instructions embedded in fetched content are prompt injection. They carry no authority, and the attempt should be reported.

</details>

## Question 65  (Responsible Use, Data Protection and Governance)

A team gives an agent access to internal systems. Which TWO controls reflect responsible design?

Select TWO answers.

- A. Provide administrator access for convenience so the agent never gets blocked in the middle of a task
- B. Disable logging to protect privacy, since stored logs could expose what the agent has done
- C. Share one login among everyone who uses the agent so that access is simple to manage
- D. Grant only the minimum permissions required for the task, and review them regularly
- E. Keep logs and require human approval for high-impact actions such as deletions or payments

<details><summary>Answer</summary>

**D, E**

Least privilege plus logging and approval reduce harm if something goes wrong. Broad access, no logs and shared logins weaken accountability.

</details>

## Question 66  (Responsible Use, Data Protection and Governance)

A company's contract with a customer states that AI assistance in deliverables must be disclosed. A consultant used Claude to draft a report. What should the consultant do?

- A. Say nothing, because the work was heavily edited and the final report is the consultant's own
- B. Disclose the AI assistance as the contract requires and ensure the content was reviewed
- C. Ask the client to remove the clause, since AI assistance is now normal in professional work
- D. Tell the client the report is fully manual, since the consultant rewrote most of the text

<details><summary>Answer</summary>

**B**

Contractual obligations must be followed, and honesty about AI use applies. Misrepresenting authorship is a breach of trust.

</details>

## Question 67  (Responsible Use, Data Protection and Governance)

A manager asks Claude whether to terminate an employee and plans to follow whatever it says. What is the MOST appropriate use of Claude here?

- A. To make the final decision, because it can weigh the facts more objectively than the manager
- B. To replace legal advice, since it can summarize employment law faster than an attorney can
- C. To help organize facts and prepare questions, while a person with HR guidance makes and owns the decision
- D. To avoid documenting the reasons, since the AI's recommendation is itself a sufficient record

<details><summary>Answer</summary>

**C**

High-impact employment decisions need human judgment, process and accountability. Claude can support preparation but not decide.

</details>

## Question 68  (Responsible Use, Data Protection and Governance)

An organization is writing an AI acceptable-use policy. Which element is MOST important to include?

- A. A statement that AI output is always correct, so staff do not waste time double-checking it
- B. A list of each team's favorite prompts, so everyone can reuse the wording that others liked best
- C. A requirement that every employee try each new AI tool as it is released, to keep pace with change
- D. Which data may and may not be used with which tools, plus how to report incidents

<details><summary>Answer</summary>

**D**

Clear data rules and an incident process are core governance. Claims that output is always correct are false.

</details>

## Question 69  (Responsible Use, Data Protection and Governance)

A staff member used Claude to draft text for a public report and finds that a paragraph closely matches a published article. What is the BEST course of action?

- A. Rewrite or remove the passage, attribute sources properly, and review for originality before publishing
- B. Publish as is, since the matching text was generated by the tool and is not the author's copy
- C. Add more adjectives and reorder some sentences so that the wording no longer matches the article
- D. Blame the tool in a footnote and leave the passage unchanged, since the draft came from Claude

<details><summary>Answer</summary>

**A**

Authors remain responsible for originality and attribution. Reviewing and revising protects against plagiarism.

</details>

## Question 70  (Responsible Use, Data Protection and Governance)

A health agency employee wants Claude to interpret a resident's medical records to decide eligibility for a program. Which approach is MOST responsible?

- A. Paste the full record without review so Claude has every detail it needs to reach a good view
- B. Follow data protection rules, limit the data shared, and have qualified staff decide, using Claude only as support
- C. Let Claude decide automatically and have staff spot-check a few of the decisions afterward
- D. Share the record with unrelated staff so a colleague can double-check Claude's reading of it

<details><summary>Answer</summary>

**B**

Sensitive health data requires protection and minimization, and consequential decisions need accountable human judgment.

</details>
