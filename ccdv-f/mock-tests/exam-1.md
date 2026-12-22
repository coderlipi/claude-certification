# CCDV-F Mock Test 1

70 questions, 120 minutes, pass mark 720 out of 1000. Difficulty: Full-length exam.

Answer each question first, then open the answer. All questions are original.

## Question 1  (Applications and Integration)

Maria's support bot greets a customer by name in message one. By message three it asks for the name again. Her code sends only the newest user message to the Messages API on every turn. What is the correct fix?

- A. Raise the temperature so the model is more likely to recall details from earlier turns
- B. Increase max_tokens so the reply has enough room to remember the customer's name
- C. Reuse a session id from the first response so the API keeps the history for you
- D. Send the full conversation so far, alternating user and assistant turns, along with the new message

<details><summary>Answer</summary>

**D**

The Messages API is stateless, so the model only sees what is inside the current request, and your application must resend the earlier turns each time. A server-side session id does not exist for this purpose, and temperature or max_tokens change sampling and length rather than memory.

</details>

## Question 2  (Applications and Integration)

A summary widget shows replies that end in the middle of a sentence. Chen checks the response and sees that the stop reason is max_tokens. What does this tell him, and what should he do?

- A. The input exceeded the context window, so he should shorten the document and resend the request with the smaller version
- B. The reply hit the output cap set in the request, so he should raise max_tokens or ask for a shorter answer
- C. A safety filter cut the reply short, so he should reword the request to avoid the blocked topic
- D. The connection dropped part way, so he should retry the same call with streaming switched off

<details><summary>Answer</summary>

**B**

A max_tokens stop reason means generation stopped because the output budget in the request was used up, so the fix is a larger cap or a prompt that asks for brevity. An oversized input would normally be rejected before generation starts rather than produce a cut-off reply.

</details>

## Question 3  (Applications and Integration)

Users of a report-writing tool stare at a blank screen for about 20 seconds while a long answer is generated, and many think the app has frozen. The answer itself is good. Which change best fixes the experience?

- A. Stream the response and render text as it arrives, so users see progress within moments
- B. Add a loading spinner and a longer client timeout, but keep the request as a normal non-streaming call
- C. Turn on prompt caching for the system prompt so the full answer returns instantly
- D. Split the request into several smaller calls and show nothing until every one of them has returned

<details><summary>Answer</summary>

**A**

Streaming delivers tokens as they are generated, so perceived latency drops even though total generation time stays the same. A spinner or longer timeout leaves the long blank wait in place, and splitting the request only adds more waiting before anything is shown.

</details>

## Question 4  (Applications and Integration)

A nightly script calls the API thousands of times. A small share of calls fail with temporary overload or rate-limit errors, and the script currently crashes on the first failure. What is the most sensible handling?

- A. Retry immediately in a tight loop with no attempt limit and no delay, so every failed call is repeated until it finally succeeds
- B. Treat every failure as permanent, mark the item as failed in the output, and move on without retrying
- C. Retry with exponential backoff and jitter, honour any retry-after hint, and stop after a limited number of attempts
- D. Switch to a different model after each failure and resend the same request straight away

<details><summary>Answer</summary>

**C**

Transient errors usually clear if you wait, and backoff with jitter spreads retries out so they do not hammer the service together. A tight loop makes overload worse, treating every failure as permanent loses data that a short wait would have recovered, and switching models does not address overload.

</details>

## Question 5  (Applications and Integration)

Alex's finance lead asks how much each product feature costs to run on Claude. The app calls the API from several features through one shared client. What is the most reliable way to measure this?

- A. Record the input and output token counts returned with each response and tag them with the calling feature
- B. Estimate each feature's share from how many active users open that feature in the front end and split the invoice by it
- C. Count characters in the prompts at the front end and multiply them by a flat rate per feature
- D. Compare the number of API calls per day for each feature, since every call costs the same

<details><summary>Answer</summary>

**A**

Responses report token usage and cost follows tokens, so tagging usage per feature gives true attribution. Calls, users or characters differ enormously in size, so splitting by them gives misleading numbers.

</details>

## Question 6  (Applications and Integration)

A transcript-analysis app returns an error when a customer uploads a three-hour meeting transcript, because the request is larger than the model's context window. What is the best product-level fix?

- A. Raise max_tokens so the context window grows large enough to hold the whole transcript, then resubmit the same upload
- B. Split the transcript into sections, summarise or retrieve the relevant parts, and answer from those
- C. Retry the identical request with exponential backoff until the error clears by itself
- D. Silently drop the first half of the transcript and answer from the remaining half

<details><summary>Answer</summary>

**B**

max_tokens limits output length and has no effect on the size of the window, and an oversized request is not a transient error so retries fail the same way. Silently dropping text produces answers that miss information without the user knowing, while chunking or retrieval keeps coverage.

</details>

## Question 7  (Applications and Integration)

Sam ports a chatbot from another provider. His messages array starts with {"role": "system", "content": "You are a polite travel assistant."} and the Messages API rejects the request. What is the correct change?

- A. Change that role to "assistant" so the first turn is accepted as written
- B. Change the role to "developer", which the Messages API accepts for standing instructions
- C. Pass the instruction in the separate top-level system parameter and keep only user and assistant turns in messages
- D. Move the text into a metadata field on the request so that it travels with every call

<details><summary>Answer</summary>

**C**

In the Messages API, system instructions go in their own top-level parameter, while the messages array alternates user and assistant turns. A metadata field is for tracking information rather than for instructions the model reads.

</details>

## Question 8  (Applications and Integration)

A finance team wants Claude to summarise a quarterly PDF report and read a chart screenshot from the same quarter. A colleague says Claude only accepts plain text. What should you tell them?

- A. Only images are supported, so the PDF must be retyped by hand as plain text first
- B. Only text is supported, so an analyst must describe the chart in words before sending it
- C. Both can be used, but only after a separate OCR or document-conversion service has turned them into plain text and the originals are discarded
- D. Claude can take images and documents as input alongside text, so send both and ask for the summary, then check key numbers

<details><summary>Answer</summary>

**D**

Claude accepts images and documents as content in the same request as your text, so no manual transcription or separate OCR stage is required. As with any model output, important figures should still be checked against the source.

</details>

## Question 9  (Applications and Integration)

Alex's code reads response.content[0].text and prints it. It works in tests but crashes in production whenever the model decides to call a tool, because the first block is not a text block. What is the right fix?

- A. Wrap the line in a try/except and return an empty string whenever it fails
- B. Always read the last block instead of the first, since that one is guaranteed to be text
- C. Check stop_reason and, whenever it is not a normal end of turn, discard the response and resend the request
- D. Loop over the content blocks and handle each one by its type, such as text or tool use

<details><summary>Answer</summary>

**D**

A response's content is a list of typed blocks, and the model may return text, tool use, or both in one reply, so code must branch on block type. Reading a different fixed position, swallowing the error, or discarding tool-use responses just moves the bug or hides it.

</details>

## Question 10  (Applications and Integration)

A moderation endpoint only needs one word, "safe" or "unsafe", but the model writes a paragraph of reasoning first and the endpoint takes several seconds. Which change most directly cuts the latency?

- A. Use prompt caching on the instructions so that the paragraph of reasoning is generated more quickly
- B. Instruct the model to answer with only the label and set a small max_tokens so far fewer output tokens are generated
- C. Add several long worked reasoning examples to the prompt so the model feels confident and therefore answers more quickly
- D. Raise the temperature so the model reaches a decision in fewer tokens

<details><summary>Answer</summary>

**B**

Generation time grows with the number of output tokens, so asking for just the label removes most of the wait. Caching only speeds up input processing, and temperature does not reliably shorten what the model writes.

</details>

## Question 11  (Applications and Integration)

A script summarises 40 independent multi-page customer documents one after another, and the run takes far too long. The summaries do not depend on one another. What is the best improvement?

- A. Concatenate all 40 documents into one prompt and ask for 40 summaries in a single reply
- B. Ask the model to summarise each document in one sentence so that every call finishes faster and the whole run is shorter
- C. Send the requests concurrently with a bounded number in flight, and back off when rate limits appear
- D. Switch to a larger model so that each summary is produced in fewer seconds

<details><summary>Answer</summary>

**C**

Independent work can run in parallel, and capping concurrency keeps you within rate limits. A single giant prompt risks hitting the window and blurs documents together, and shortening the summaries or changing to a larger model neither removes the sequential waiting nor keeps the quality you wanted.

</details>

## Question 12  (Applications and Integration)

Users can press Stop in a chat interface. Maria notices that the server keeps generating the full answer in the background afterwards, and the usage bill still counts it. What should the backend do?

- A. Cancel the in-flight streaming request when the client disconnects or presses Stop, so generation ends early
- B. Lower max_tokens on every request so that long answers are cut off after a few sentences anyway
- C. Let the generation finish and cache the full answer, since a started request cannot be interrupted
- D. Hide the text on the client after Stop but keep the server reading the stream to the end so usage is recorded

<details><summary>Answer</summary>

**A**

With streaming, the client can close the connection and stop generation, so the server stops working on an answer nobody will read. Hiding the text while the stream continues still pays for the whole answer, and a small max_tokens would cut off answers that users want to read.

</details>

## Question 13  (Applications and Integration)

Sam's team lists several workloads for the Claude API. Which TWO are the best fit for asynchronous batch processing rather than real-time calls?

Select TWO answers.

- A. A live chat assistant answering customers on a website
- B. A feature that suggests code completions as a developer types
- C. A cashier screen that shows an explanation at the moment of checkout
- D. Writing descriptions for 50,000 catalog items that will be reviewed next week
- E. Running a weekly evaluation over 5,000 stored test prompts

<details><summary>Answer</summary>

**D, E**

Batch processing suits large volumes where nobody is waiting on each answer, trading immediacy for lower cost. The three interactive options all have a person waiting on every reply, so they need real-time calls.

</details>

## Question 14  (Applications and Integration)

An integration wraps every API call in a generic retry loop. In testing, two kinds of failure keep repeating with identical results on every retry. Which TWO failures should the team stop retrying unchanged?

Select TWO answers.

- A. A temporary overload response from the service
- B. A rejected request because the body or parameters are malformed
- C. A rate-limit response that arrives during a traffic burst
- D. An authentication failure caused by an invalid or revoked key
- E. A read timeout on a call that normally succeeds

<details><summary>Answer</summary>

**B, D**

Errors caused by the request itself or by credentials fail the same way every time until someone fixes them, so retrying only wastes calls. Overload, rate limiting and timeouts are transient, which is exactly where backoff retries help.

</details>

## Question 15  (Agents and Workflows)

Chen's team argues about whether their new feature is an agent. Version A sends one prompt and prints the reply. Version B lets the model choose a tool, the app runs it and returns the result, and the loop repeats until the model says it is finished. Which statement is accurate?

- A. Version A is agentic because the model decides the exact wording of its reply
- B. Version B is agentic because the model decides the next step from tool results over several turns
- C. Both are agents, because both let the model produce the final answer in natural language
- D. Version B only counts as an agent if the model also writes its own tool definitions at run time and registers them itself

<details><summary>Answer</summary>

**B**

What makes a system agentic is that the model directs its own process, choosing actions and reacting to their results across turns. Writing the reply, prompt length and model size are irrelevant, and a single call with a fixed outcome is just a prompt.

</details>

## Question 16  (Agents and Workflows)

Maria's invoice pipeline always does the same four things in the same order: extract fields, validate totals, look up the supplier, file the record. A colleague proposes an autonomous agent with every tool so it can decide the order itself. What is the better design?

- A. A fixed workflow where code runs the steps in order and calls the model for each one, since the path is known in advance
- B. The autonomous agent, since letting the model pick the order adapts better to unusual invoices
- C. One very long prompt that performs all four steps at once and returns a single reply
- D. A multi-agent team with one agent per step that negotiates the handoffs with the others at run time

<details><summary>Answer</summary>

**A**

When the steps are predictable, a workflow is simpler, cheaper, faster and easier to test than an agent, and reserves autonomy for problems that need it. A single mega-prompt hides the intermediate results you would want to validate, and a negotiating team adds cost and failure modes for no gain.

</details>

## Question 17  (Agents and Workflows)

Sam's agent loop runs a search tool correctly, but the model keeps requesting the same search again and again. Looking at his code, he sees the tool output is printed to a log and never added to the messages. What should he change?

- A. Lower the temperature so the model stops repeating itself
- B. Add a line to the system prompt saying "do not repeat searches"
- C. Append the model's tool-use turn, then a user turn with a tool result carrying the matching tool-use id, before the next call
- D. Start a fresh conversation for each search so that the model is not confused by earlier tool calls

<details><summary>Answer</summary>

**C**

The model only knows a tool's output if it is sent back as a tool result in the conversation; without it the model has no evidence that the search happened. Prompt warnings, sampling settings or starting over cannot replace missing information.

</details>

## Question 18  (Agents and Workflows)

A procurement agent can search supplier catalogs, compare quotes, and place purchase orders. Maria wants safety without making the agent useless. Where should human approval be required?

- A. Before every single step, including each catalog search, so that nothing happens unseen
- B. Only after the whole session ends, by reviewing a final summary of what was bought
- C. Nowhere, because a detailed log of purchases is enough to undo any mistake
- D. Before irreversible or costly actions such as placing an order, while read-only searching and comparing runs freely

<details><summary>Answer</summary>

**D**

Approval gates are most valuable where an action is hard to reverse or has real cost, and read-only steps are low risk. Approving everything causes fatigue, and reviewing only afterwards means the purchases have already been made.

</details>

## Question 19  (Agents and Workflows)

A 12-step workflow calls Claude at each step, and some steps are slow and expensive. When it crashes at step 9, the job restarts from step 1 and repeats the paid work. How should Alex improve it?

- A. Add a longer timeout to every API call so that crashes become less likely
- B. Merge all twelve steps into a single prompt so there is nothing to resume
- C. Save each step's result as a checkpoint and resume from the last completed step, keeping steps safe to repeat
- D. Retry the entire job automatically from the first step as many times as needed until it completes without a crash

<details><summary>Answer</summary>

**C**

Persisting intermediate results lets a failed run pick up where it stopped without paying again. A longer timeout does not protect against crashes, merging steps removes visibility, and retrying everything from the start repeats the same expensive work.

</details>

## Question 20  (Agents and Workflows)

An agent researching a market question reads dozens of web pages. Its context fills with raw page text from dead ends, and its later answers get worse. Which design best addresses this?

- A. Switch to a model with a larger context window and keep every page in the same session
- B. Have an orchestrator hand each sub-question to a worker with its own context that returns only a short, relevant summary
- C. Tell the agent to read every page in full before deciding what is relevant
- D. Paste the text of all the pages into the system prompt so that the important material is always at the top

<details><summary>Answer</summary>

**B**

Workers with separate contexts keep noise out of the main agent and pass back only what matters, which preserves quality as the task grows. A larger window still holds the clutter, and more raw text only adds to it.

</details>

## Question 21  (Agents and Workflows)

Chen asks a coding agent to migrate a project's logging library across hundreds of files. The agent starts editing right away, makes inconsistent choices, and halfway through nobody knows what is done. What is the best way to run this task?

- A. Have the agent write a plan and a checklist first, review it, then work through it in batches with tests after each batch
- B. Let it keep editing at full speed and review everything in one pass only once it reports that the whole migration is finished
- C. Restart it with a longer description of the final goal and no intermediate review
- D. Give it every available tool so it can choose the quickest path without guidance

<details><summary>Answer</summary>

**A**

For large changes a reviewed plan gives shared direction, and checkpoints with tests make progress visible and errors cheap to catch. Reviewing only at the end means mistakes are buried among hundreds of edits.

</details>

## Question 22  (Agents and Workflows)

A writer agent produces client reports that sometimes contain figures that are not in the source spreadsheet. Maria wants a systematic safeguard that does not need a human to read every report. What should she add?

- A. A line in the writing prompt saying "be extremely accurate with numbers"
- B. A second writing pass by the same agent that rewrites the whole report in a more polished, confident and professional tone for clients
- C. A lower temperature so that the writer is less likely to invent figures it cannot see in the source
- D. A separate check that compares each figure with the source data and sends failures back for correction, with a retry limit

<details><summary>Answer</summary>

**D**

An independent check against the source catches errors the writer cannot see in its own output, and the retry limit keeps the loop bounded. A request to be accurate does not verify anything, and tone or sampling settings do not guarantee correctness.

</details>

## Question 23  (Agents and Workflows)

Alex's inbox assistant handles billing questions, bug reports and sales enquiries, each needing different instructions and tools. A single prompt covering everything has become long and unreliable. Which pattern fits best?

- A. Keep one prompt and add another rule after each reported failure
- B. Run all three specialised prompts on every request and let a final call merge their answers into one reply
- C. Classify each request first, then route it to a focused prompt and tool set for its type
- D. Give an agent every tool and no instructions so it works out the type itself

<details><summary>Answer</summary>

**C**

Routing sends each input to a prompt tuned for it, which keeps each prompt short and testable. Running everything and merging is wasteful and blurs the specialised instructions, and piling on rules makes a single prompt more fragile.

</details>

## Question 24  (Agents and Workflows)

A lead agent delegates "fix the failing checkout test" to a subagent using only those words. The subagent wanders around the repository and changes the wrong module. Which change to the delegation most improves results?

- A. Pass the lead's entire conversation history so that the subagent has every detail and never has to guess anything about the project
- B. State the goal, the relevant files, the constraints and what done looks like, since the subagent does not see the lead's context
- C. Give the subagent write access to the whole repository so that it can find the right module itself
- D. Let the subagent ask the end user questions directly during its run

<details><summary>Answer</summary>

**B**

A subagent starts with only what it is given, so the handoff must carry the task, scope and success criteria. Dumping the whole history defeats the purpose of a separate context and adds noise, and broader access without scope invites exactly the wrong-module edits.

</details>

## Question 25  (Agents and Workflows)

A team has several automation ideas and wants to use an agent only where it makes sense. Which TWO tasks are the best candidates for an agent rather than a fixed workflow?

Select TWO answers.

- A. Investigating an unfamiliar failing build, where the needed files and commands cannot be known beforehand
- B. Converting a date column from one format to another across a spreadsheet
- C. Sending the same weekly report template filled from a database every Monday
- D. Answering a research question where each search depends on what the previous results turn up
- E. Extracting the same five fields from every incoming standard form

<details><summary>Answer</summary>

**A, D**

Agents earn their cost when the path cannot be predicted and each step depends on what was learned earlier. The other three have known, repeatable steps that a simple workflow or script handles more cheaply and predictably.

</details>

## Question 26  (Agents and Workflows)

A three-step chain extracts facts from a contract, summarises them, and drafts a client email. When step one misreads a figure, the error flows into the email unnoticed. Which TWO changes make the chain more reliable?

Select TWO answers.

- A. Validate each step's output with programmatic checks before passing it on
- B. Merge the three steps into one prompt so that there are no handoffs
- C. Log every step's input and output so failures can be traced to the responsible step
- D. Hide the previous step's output from the next step so mistakes cannot spread
- E. Run step one twice and use whichever of the two outputs is longer

<details><summary>Answer</summary>

**A, C**

Gates between steps stop bad data early, and step-level logs make it possible to find where a failure began. Merging steps removes those visibility points, and hiding earlier output would starve later steps of the information they need.

</details>

## Question 27  (Prompt and Context Engineering)

A support lead pastes a long customer email into Claude with the prompt "Summarise this" and gets summaries of very different length and focus each time. Which rewrite applies the usual elements of a good prompt?

- A. Add "Summarise this carefully and well" and ask for a high-quality result
- B. Paste the email twice in the same prompt so that the model pays extra attention to its content and settles on a consistent focus
- C. Ask for a summary "in the best possible way" and set a high temperature
- D. State the audience and purpose, the desired length and format, and what to emphasise, with the email inside labelled tags

<details><summary>Answer</summary>

**D**

Clear audience, purpose, format and length remove the guesswork that causes uneven results, and tags separate the email from the instructions. Emphasis, repetition or randomness do not tell the model what a good summary looks like.

</details>

## Question 28  (Prompt and Context Engineering)

Sam's ticket classifier returns inconsistent category names such as "Billing", "Payments" and "Money" for the same kind of ticket, which breaks his dashboard. Which prompt change most directly fixes this?

- A. List the allowed category names, tell the model to use exactly one of them verbatim, and add a short example of each
- B. Tell the model to "be consistent" and leave the category names open ended
- C. Ask the model to explain its reasoning at length before it picks a name
- D. Increase the number of tickets sent in each request so that the model sees the pattern of categories repeated many times

<details><summary>Answer</summary>

**A**

A closed list of labels with examples constrains the output to exactly the values the dashboard expects. Asking for consistency without defining the options leaves the model free to invent new names.

</details>

## Question 29  (Prompt and Context Engineering)

A prompt tells Claude: "Do not be too technical, do not use long words, do not write long answers." Replies are still dense. Alex wants a better phrasing. What works best?

- A. Repeat the three prohibitions in capital letters at the end of the prompt
- B. Describe the target positively, for example: write for a 12-year-old in at most three short sentences
- C. Add more prohibitions that cover every kind of complexity the model might produce
- D. Remove the instructions and rely on the model to infer the right style

<details><summary>Answer</summary>

**B**

Telling the model what to do, with a concrete audience and length, is clearer than a list of things to avoid, which leaves the target undefined. Capital letters or extra prohibitions add pressure but not direction.

</details>

## Question 30  (Prompt and Context Engineering)

A tutoring app asks Claude a multi-step word problem and wants only the final number, so the prompt says "Reply with just the answer". Results are often wrong. What change most likely improves accuracy?

- A. Let the model reason step by step before the final answer, then extract the number from a marked answer line
- B. Make the instruction stricter, for example "Reply with just the answer and make absolutely no mistakes", and repeat it at the end
- C. Reduce max_tokens so the model has less room to make errors
- D. Ask for the answer in a JSON object with a single number field and nothing else

<details><summary>Answer</summary>

**A**

Giving the model room to work through intermediate steps improves accuracy on multi-step problems, and a marked answer line keeps parsing simple. Forbidding mistakes, limiting length or forcing a rigid output format removes or ignores the room the model needs.

</details>

## Question 31  (Prompt and Context Engineering)

A team enabled prompt caching for a 15,000-token system prompt but sees almost no cache hits. Chen notices that the prompt's first line is "Current time: 14:03:27", filled in at request time. What is the best fix?

- A. Round the timestamp to the nearest hour and keep it on the first line
- B. Turn caching off for all requests and accept the higher cost
- C. Move the changing timestamp to after the stable content, or drop it, so the long shared prefix stays identical
- D. Place a cache breakpoint at the very end of the prompt so that the timestamp is cached as well

<details><summary>Answer</summary>

**C**

Caching matches an identical prefix, so a value that changes at the very start breaks the match on every request. Rounding still invalidates the prefix each hour, and a breakpoint at the end still needs everything before it to be identical.

</details>

## Question 32  (Prompt and Context Engineering)

A document Q&A feature pastes the 30 top search results into every prompt. Answers have become vague and sometimes cite irrelevant passages, even though the right passage is included. What is the best next step?

- A. Add ten more passages so the model has even more evidence to choose from
- B. Move the question to the very top and leave the passages unchanged
- C. Ask the model to quote every passage before answering so that it reads all 30 of them equally and weighs them the same
- D. Retrieve fewer, more relevant passages by improving ranking, so the key evidence is not buried among noise

<details><summary>Answer</summary>

**D**

More context is not always better, because irrelevant passages compete for attention and dilute the answer. Tightening retrieval gives the model less noise and usually costs less, while quoting everything just repeats the noise.

</details>

## Question 33  (Prompt and Context Engineering)

Maria wants Claude to review pull requests the way a careful senior engineer would, but the feedback is generic. Which prompt design best improves the reviews?

- A. Ask for "a very good code review" and add that the reviewer is a principal engineer with twenty years of experience at top firms
- B. Paste the whole repository history and ask for any comments that come to mind
- C. Tell the model to be harsh so that the feedback sounds more senior
- D. Set the role in the system prompt and list what to check (security, error handling, tests) and the output format

<details><summary>Answer</summary>

**D**

A role helps most when paired with concrete criteria and a format, which turn vague seniority into specific checks. Harshness or years of experience do not tell the model what to look for.

</details>

## Question 34  (Prompt and Context Engineering)

A system prompt says "Keep every reply under 50 words", but the three few-shot examples inside it each run to about 200 words. Claude's replies are long. What explains this, and what is the fix?

- A. The examples set a stronger pattern than the rule, so rewrite the examples to match the length limit
- B. The model treats the limit as a suggestion, so raise it to 100 words and keep the examples as they are
- C. The word limit is too low for any model to follow, so remove it entirely
- D. The prompt is too long for the rule to register, so move the rule to the end and keep the examples as they are

<details><summary>Answer</summary>

**A**

Models imitate examples closely, so examples that contradict the instruction usually win. Making the examples consistent with the rule removes the conflict at its source, whereas moving or loosening the rule leaves the long examples in place.

</details>

## Question 35  (Prompt and Context Engineering)

A voice assistant's prompt says "Never use ellipses". Claude still occasionally includes them, and the speech engine reads them out badly. Which change is most likely to help?

- A. Repeat "Never use ellipses" five times at the top of the prompt and once more at the very end, in capital letters with a bold reminder
- B. Ask the model to check its reply for ellipses before finishing and rewrite it if it finds any
- C. Explain why, namely that the text goes to a speech engine that cannot pronounce ellipses, and ask for plain full stops
- D. Move the rule from the system prompt into the first user message and put it in bold

<details><summary>Answer</summary>

**C**

Giving the reason lets the model generalise the intent and pick suitable alternatives, and naming a replacement makes the target clear. Repetition, capitals or moving the rule add volume rather than understanding.

</details>

## Question 36  (Prompt and Context Engineering)

A prompt contains a contract, an email thread, and the user's question, and Claude sometimes mixes up which text came from where. Which TWO practices help keep the parts separate?

Select TWO answers.

- A. Wrap each part in clearly named tags such as contract and email_thread
- B. Join everything into one block without separators to save tokens
- C. Place the question in the middle of the contract so that it stands out
- D. Lower the temperature so that the documents blend less
- E. Refer to those names in the instructions, for example "using only the text in contract"

<details><summary>Answer</summary>

**A, E**

Named tags give each input a clear boundary, and referring to the names in the instructions ties each instruction to the right text. Removing separators or burying the question makes confusion more likely, and temperature does not control it.

</details>

## Question 37  (Model Selection and Optimization)

A chat product wants to suggest a short subject line as users type. Suggestions must appear within a fraction of a second and are only drafts that users can edit. How should the team choose a model?

- A. Choose the most capable tier by default, since quality always outweighs latency
- B. Start with the smallest, fastest tier, test it on real examples, and move up only if quality is not good enough
- C. Choose the tier with the largest context window, because it handles every case
- D. Choose the most recently released tier, because newer models always fit every kind of task better

<details><summary>Answer</summary>

**B**

For latency-sensitive, low-stakes drafts, a small fast model that passes your own quality checks is usually the right starting point. Capability, window size and price are not reasons by themselves; fit for the task is.

</details>

## Question 38  (Model Selection and Optimization)

Maria's team builds an assistant that reviews security-critical code before release. Missed vulnerabilities are far costlier than slower reviews or a higher per-call price. Which approach to model choice is most defensible?

- A. Compare the top tier with smaller ones on a test set of real vulnerabilities, and accept the higher cost if it catches more
- B. Use the smallest tier to keep cost low, since reviews can be repeated many times
- C. Pick the model with the fastest response time, since quick reviews keep developers productive and shorten the whole release cycle
- D. Choose by popularity in the community, since widely used models are safest

<details><summary>Answer</summary>

**A**

When errors are expensive, quality can justify a higher price, but the decision should rest on measurements from your own data. Cost, speed or popularity alone do not measure how many vulnerabilities each option finds.

</details>

## Question 39  (Model Selection and Optimization)

A support assistant receives mostly simple questions and a few complicated ones. Using the strongest model for everything is too costly, and using the smallest for everything fails on the hard cases. Which design balances them?

- A. Alternate between the two models on a fixed schedule so each gets half the traffic
- B. Use the stronger model for the first message of each conversation and the smaller one for the rest
- C. Send requests to a small model first and escalate to a stronger one when a check shows the answer is not good enough
- D. Send every request to both models and let the smaller model decide which reply is better

<details><summary>Answer</summary>

**C**

A cascade keeps most traffic on the cheap path and spends more only where needed, guided by a quality signal. Splitting by position in the conversation ignores difficulty, and running both models on everything doubles the cost.

</details>

## Question 40  (Model Selection and Optimization)

A team's monthly Claude bill doubled. Their usage logs show most input tokens come from the same 10,000-token instruction block sent at the start of every request, while the user-specific part is short. Which optimisation targets this directly?

- A. Lower max_tokens so that the instruction block is processed more cheaply
- B. Ask the model to summarise the instruction block on each call to shorten it
- C. Compress the instructions by hand into terse fragments, accepting that quality may drop a little
- D. Use prompt caching for the stable instruction block, keeping it identical at the start of each request

<details><summary>Answer</summary>

**D**

A large repeated prefix is exactly what caching is for, because reused input is cheaper and faster to process. max_tokens governs output, and hand-compressing the instructions saves some tokens at the risk of quality while still paying for them on every call.

</details>

## Question 41  (Model Selection and Optimization)

After turning on deeper reasoning (extended thinking or a high effort setting) on every feature, Alex finds that simple FAQ replies became slower and costlier with no quality gain, while a contract-comparison feature improved clearly. What is the best lesson to apply?

- A. Keep deeper reasoning on everywhere, since more reasoning can only help
- B. Use deeper reasoning only for tasks that benefit from it, and confirm the gain with measurements
- C. Turn deeper reasoning off everywhere, since it never improves any task
- D. Use it only on the features with the longest answers, since those have the most room to benefit

<details><summary>Answer</summary>

**B**

Extra reasoning costs time and tokens, so it pays off only where the task is hard enough to benefit, which you confirm by measuring. Treating it as always good or always useless ignores the trade-off.

</details>

## Question 42  (Model Selection and Optimization)

Chen picked a model only because it has the largest context window, so he sends whole 400-page manuals with every question instead of building retrieval. Costs and latency are high, and details from the middle are sometimes missed. What should he do?

- A. Keep sending the full manuals but put the question first and the manual after it, then re-test
- B. Compress the manual once with a lossy summary and never consult the original again
- C. Send only the passages relevant to each question, and evaluate whether retrieval gives equal or better answers at lower cost
- D. Keep sending everything but ask the model to read it more carefully

<details><summary>Answer</summary>

**C**

A large window is a capacity, not a reason to fill it; relevant, focused context is cheaper and often more accurate. Lossy compression discards details, and asking for more care does not change what the model attends to.

</details>

## Question 43  (Model Selection and Optimization)

A startup hard-coded one model identifier in forty places. When they want to try a different model, the change touches many files and no one knows whether quality dropped. What is the best improvement?

- A. Keep the model identifier in one configuration setting and run the existing eval set on any candidate before switching
- B. Search and replace the identifier everywhere and watch customer complaints
- C. Create a wrapper class per feature, each with its own copy of the model identifier and settings
- D. Wait for the provider to announce that the current model will be retired, then switch every feature over under deadline pressure

<details><summary>Answer</summary>

**A**

One configuration point makes switching easy, and an eval run turns the decision into evidence rather than hope. Watching complaints or waiting for a forced change both discover problems late.

</details>

## Question 44  (Model Selection and Optimization)

A team compares three model options for a ticket-summarisation feature. Which TWO factors should drive the decision?

Select TWO answers.

- A. Which option has the most impressive name in announcements
- B. Scores on public benchmarks for unrelated tasks, taken as the only evidence
- C. Quality measured on the team's own representative tickets
- D. Latency and cost at the traffic volume the feature will actually see
- E. The size of the context window, regardless of how long tickets really are

<details><summary>Answer</summary>

**C, D**

The right comparison uses your data for quality and your expected load for speed and spend. Marketing names, unrelated benchmarks and unused window size say little about how the feature will behave.

</details>

## Question 45  (Eval, Testing and Debugging)

Maria is building a first evaluation set for a contract-clause extractor. Which approach gives the most trustworthy picture of production behaviour?

- A. Write twenty clean examples by hand that all follow the happy path
- B. Collect real, anonymised examples that include edge cases and past failures, each with a reviewed expected answer
- C. Ask the same model to invent a large set of cases and treat its outputs as the expected answers
- D. Use only the five examples that appear in the prompt as demonstrations

<details><summary>Answer</summary>

**B**

A good eval set reflects real inputs, including awkward ones, with answers a human has checked. Happy-path cases hide failures, model-written answers are unverified, and prompt examples are already memorised.

</details>

## Question 46  (Eval, Testing and Debugging)

After a prompt change shipped, the dashboard shows 100% uptime and normal latency, yet support tickets about bad answers are rising. What should the team add to its monitoring?

- A. More frequent server health checks and uptime alerts to confirm that the service is reachable at all hours
- B. A count of how many tokens each prompt contains, reported every hour
- C. Per-endpoint error-rate charts broken down by status code, reviewed every morning
- D. Quality signals such as user feedback, escalation rates, and regular sampled reviews of real outputs

<details><summary>Answer</summary>

**D**

Uptime and latency show the system is running, not that its answers are good, so quality needs its own signals. Health checks, token counts and error-rate charts cannot reveal answers that are fluent but wrong.

</details>

## Question 47  (Eval, Testing and Debugging)

A customer reports a bad answer from last Tuesday, but the team cannot reproduce it and does not know which prompt version or model was used. What should they have logged for each request?

- A. Only the final reply text that was shown to the user, with a timestamp and the user's id so that it can be found again later
- B. A request id with the full prompt, parameters, model identifier, prompt version, and any tool calls and results
- C. The full conversation text and the model's replies, without parameters or versions
- D. Daily aggregate counts of requests, errors and average latency per feature

<details><summary>Answer</summary>

**B**

Replaying a failure needs everything that shaped the output, including the exact inputs, settings and version. The reply alone, or aggregate counts, cannot show why that answer was produced.

</details>

## Question 48  (Eval, Testing and Debugging)

Sam's classifier prompt scores 82% on his eval set. His manager says to switch to the largest model right away. What is the best first step?

- A. Switch to the largest model immediately and compare, since a score of 82% usually means the model is too weak to be fixed by prompting alone
- B. Rewrite the whole prompt from scratch with a different structure
- C. Read the failing cases and group them by cause, then fix the most common pattern before changing anything else
- D. Add more easy examples to the set so that the score reflects typical traffic

<details><summary>Answer</summary>

**C**

Error analysis reveals whether failures come from unclear labels, missing examples, bad data or model limits, so you spend effort where it matters. Changing the model blindly, rewriting everything, or padding the set with easy cases does not diagnose anything.

</details>

## Question 49  (Eval, Testing and Debugging)

An eval run grades a prompt at 78% on Monday and 83% on Tuesday with no changes. The set has only 60 cases and the model's outputs vary between runs. How should the team make comparisons dependable?

- A. Run each case several times, report average pass rates with the spread, and use a larger set before claiming a difference
- B. Run the set one more time and trust whichever of the two numbers is higher, since the better score shows what the prompt can really do
- C. Set the temperature to 0 and treat the single result as fully repeatable
- D. Delete any case that passes in one run and fails in another

<details><summary>Answer</summary>

**A**

Variation between runs means a single small run is noisy, so repeated runs and more cases show whether a difference is real. Temperature 0 reduces but does not remove variation, and removing unstable cases hides exactly the behaviour you need to understand.

</details>

## Question 50  (Eval, Testing and Debugging)

A retrieval-based assistant answers a question wrongly. Alex is not sure whether the search step or the model is at fault. What is the most efficient way to find out?

- A. Switch to a larger model first and see whether the answer improves, because wrong answers are always a model problem rather than a search problem
- B. Rewrite the system prompt and see whether the symptom disappears
- C. Ask the model to say which part failed and trust its self-diagnosis
- D. Inspect what was retrieved for that question: if the right passage is missing, fix retrieval; otherwise fix the prompt or generation

<details><summary>Answer</summary>

**D**

Looking at what retrieval actually returned separates a search failure from a generation failure at almost no cost. Trying changes at random or trusting the model's own account can send the team in the wrong direction.

</details>

## Question 51  (Eval, Testing and Debugging)

A team uses Claude as a grader to score open-ended support replies on a 1-5 scale. Which TWO practices make these scores more trustworthy?

Select TWO answers.

- A. Have each reply graded by the same prompt that wrote it, without a rubric
- B. Give the grader a specific rubric that defines what each score means
- C. Compare the grader's scores with human ratings on a sample and adjust the rubric where they disagree
- D. Prefer longer replies, since longer answers tend to be better
- E. Tell the grader which replies came from the new prompt so it can reward the update

<details><summary>Answer</summary>

**B, C**

A clear rubric makes scores consistent, and checking them against human judgment shows whether the grader can be trusted. Self-grading, length bias and revealing the version all introduce bias into the scores.

</details>

## Question 52  (Tools and MCP)

A company has ten internal systems, and several different AI applications need to use them. Engineers fear writing a custom connector for every app-and-system pair. What problem does the Model Context Protocol address here?

- A. It gives a standard way for each system to expose tools and data once, so any compatible client can use them
- B. It is a hosted gateway from the model provider that routes every app's requests to the cheapest model automatically
- C. It lets the model call internal systems directly from its own servers, with no client or host application involved
- D. It defines a prompt format that makes Claude follow tool instructions more reliably, with no server component

<details><summary>Answer</summary>

**A**

MCP is an open standard that turns many-to-many custom integrations into one server per system and one client implementation per app. It is not a routing gateway, a direct-access mechanism that bypasses the client, or a prompt format.

</details>

## Question 53  (Tools and MCP)

Chen needs every response to arrive as a JSON object matching a fixed schema and has seen occasional chatty prefaces. He is willing to use tools. Which approach is the most dependable?

- A. Ask politely in the prompt for JSON only and lower the temperature
- B. Ask for JSON inside a markdown code fence and strip the fence in your own code
- C. Define a strict tool whose input schema is the desired structure, and have the model return its answer by calling it
- D. Add three example JSON objects to the prompt and parse the reply with a lenient JSON parser

<details><summary>Answer</summary>

**C**

A strict tool with a schema makes the arguments the structured output, so the schema constrains the reply and no prose can sneak in. Structured outputs give the same guarantee without a tool. Newer models do not allow forcing a call with tool choice. Polite requests, code fences, examples and lenient parsing all rely on the model's phrasing rather than on a constraint.

</details>

## Question 54  (Tools and MCP)

A team has an MCP server for a ticketing system. One developer wants to run it on a laptop for personal use, and the company also wants all staff to use it centrally. Which setup fits each need?

- A. Use a remote server for the laptop and a local copy for shared use
- B. Put every employee's credentials into one local copy and share that copy
- C. Run it locally for both cases, and have staff connect to each other's laptops over the office network
- D. Run it locally over standard input/output for the laptop, and host a remote server with authentication for shared use

<details><summary>Answer</summary>

**D**

Local servers fit single-user setups, while shared access needs a remote server with proper authentication so identities and permissions stay separate. Sharing one set of embedded credentials is a security problem, and exposing laptops to colleagues is neither managed nor secure.

</details>

## Question 55  (Tools and MCP)

An agent's create_ticket tool sometimes times out after the ticket was actually created. The agent retries, and customers receive duplicate tickets. How should the tool be designed?

- A. Tell the model in the system prompt never to retry any failed tool call, and to tell the customer to try again later
- B. Accept an idempotency key or check for an existing matching ticket, so a repeated call does not create a second one
- C. Increase the tool's timeout and tell the model to wait longer before it decides to retry
- D. Remove the timeout so that the call always waits for the tool to finish

<details><summary>Answer</summary>

**B**

Write tools should be safe to repeat, because retries are normal when a response is lost. Prompt rules are not guarantees, a longer timeout only reduces how often the problem occurs, and removing the timeout creates hanging calls.

</details>

## Question 56  (Tools and MCP)

An assistant is given 60 tools covering every internal system. The model often picks a poor tool, and each request carries a large block of tool definitions. What is the best approach?

- A. Expose only the small set of tools relevant to the task or user, with distinct names and clear descriptions
- B. Keep all 60 and write a longer system prompt that ranks them
- C. Merge the 60 tools into one tool with a free-text command field that routes requests internally
- D. Remove the descriptions of all 60 tools to save tokens, since the tool names alone are enough for the model to choose

<details><summary>Answer</summary>

**A**

Fewer, well-described tools reduce confusion and token use. Ranking in prose does not remove the clutter, one free-text tool hides what each action does and loses schema validation, and removing descriptions takes away the information the model uses to choose.

</details>

## Question 57  (Tools and MCP)

A lookup_order tool returns an empty string when the order system is down. Claude then tells customers "I have checked and your order is processing". What should change in the tool?

- A. Retry the lookup silently inside the tool until it returns something non-empty, with no limit on attempts
- B. Keep returning an empty string and add a system prompt rule telling the model to be cautious and hedge whenever a result looks empty
- C. Return an explicit error result with a clear message, marked as an error, so the model can report the failure honestly
- D. Add a prompt rule that any empty order result should be reported as "order not found"

<details><summary>Answer</summary>

**C**

A model can only be honest about a failure it can see, so the tool must surface errors clearly instead of an ambiguous empty result. Unlimited silent retries hide the outage, and prompt rules that guess a cause turn a failure into a confident wrong answer.

</details>

## Question 58  (Tools and MCP)

Maria inspects an MCP server for the company wiki. Which TWO statements about what an MCP server can provide are accurate?

Select TWO answers.

- A. It can expose tools, which are actions the model can ask the client to run
- B. It can expose resources, which are pieces of data or context the client can read
- C. It can only work with a single client product at a time
- D. It must be hosted by the model provider in order to function
- E. It removes the need to send tool results back to the model

<details><summary>Answer</summary>

**A, B**

MCP servers advertise capabilities such as tools for actions and resources for readable context, in a form any compatible client can use. They are not tied to one client or one host, and tool results still have to reach the model.

</details>

## Question 59  (Claude Code)

A new teammate finds Claude Code's permission prompts annoying, especially for running the test suite, and wants to switch all prompts off. What is the best guidance?

- A. Disable all prompts, since the model never runs harmful commands
- B. Pre-approve safe commands such as running tests, and keep prompts for risky actions like deleting files or network access
- C. Keep every prompt and approve each one individually with no allow rules
- D. Switch to a different model that asks for permission less often, so that prompts stop appearing

<details><summary>Answer</summary>

**B**

Allow rules for well-understood safe commands remove friction where it is harmless while keeping a human check on risky actions. Removing every check or never trusting anything are both extremes that fail in practice.

</details>

## Question 60  (Claude Code)

A team's CLAUDE.md says "never edit files in the migrations folder or .env". Occasionally Claude Code still edits them. They need a guarantee rather than a request. What is the best mechanism?

- A. Louder wording in CLAUDE.md using capital letters
- B. A reminder typed at the start of each session in the chat
- C. A code review after the merge to catch any such edits
- D. A hook that runs before file edits and rejects any change to those paths

<details><summary>Answer</summary>

**D**

Hooks run your own code at defined points, so they enforce a rule deterministically instead of relying on the model's compliance. Instructions in CLAUDE.md are guidance, and reviewing after the merge is too late.

</details>

## Question 61  (Claude Code)

Alex wants Claude Code to restructure a service across many modules. He worries it will start rewriting in the wrong direction. How can he reduce this risk?

- A. Auto-accept all edits so that it finishes quickly and fix problems afterwards
- B. Give a one-line instruction and trust it to ask when it is unsure
- C. Ask it to work on a separate branch and skip any review until the whole restructuring is done and the tests pass
- D. Use plan mode first to review the proposed approach and files, and approve it before any edits happen

<details><summary>Answer</summary>

**D**

Plan mode lets you inspect and correct the approach before anything is changed, which is cheapest when the direction is uncertain. Auto-accepting or reviewing only at the end makes a wrong direction more costly to undo, even on a separate branch.

</details>

## Question 62  (Claude Code)

While exploring a huge repository, Sam's Claude Code session fills with file listings and search output, and later edits become less focused. Which feature helps most?

- A. Ask the main session to re-read every file it has seen so far, so that nothing important is forgotten as work goes on
- B. Add a rule to CLAUDE.md telling the session to ignore long outputs when it can
- C. Delegate the exploration to a subagent, which works in its own context and returns only a concise summary
- D. Ask the session to write all search output to a notes file and re-read that file in full each turn

<details><summary>Answer</summary>

**C**

A subagent explores in a separate context and hands back only the findings, keeping the main session clean. Re-reading files or notes adds more clutter, and a rule to ignore output does not stop it filling the context.

</details>

## Question 63  (Claude Code)

Claude Code produced a 30-file change and all tests pass. Maria must decide whether to merge. Which practice is the most responsible?

- A. Merge it, because passing tests prove that the change is correct
- B. Review the diff yourself, check that tests cover the new behaviour, and prefer smaller changes that are easier to inspect
- C. Ask Claude to review its own change and confirm in writing that it is safe, then accept that answer as the sign-off for merging
- D. Merge now and rely on production monitoring to catch any problems

<details><summary>Answer</summary>

**B**

Passing tests only show that the checked behaviour works, so a human should read the diff and judge coverage, and smaller changes make that review realistic. The agent's own assurance and later monitoring are not substitutes for review.

</details>

## Question 64  (Claude Code)

Chen is writing a CLAUDE.md for a shared repository. Which TWO kinds of content belong in it?

Select TWO answers.

- A. The production API keys so that the agent can run integration tests
- B. Build, test and lint commands plus the conventions the team follows
- C. Instructions that apply only to today's ticket
- D. A full copy of every source file for reference
- E. A short description of the architecture and where key code lives

<details><summary>Answer</summary>

**B, E**

CLAUDE.md is long-lived project context: how to build and test, the team's conventions, and the shape of the codebase. Secrets must never be committed, one-off tasks belong in the prompt, and copying source files bloats the context.

</details>

## Question 65  (Security and Safety)

An analytics agent writes and runs SQL from natural-language questions. The prompt says "never modify data", but Alex wants stronger protection. What should he do?

- A. Connect with a database role that has read-only access to only the tables it needs
- B. Add "NEVER run DELETE" in capital letters to the prompt
- C. Ask the model to double-check every query before running it
- D. Review the audit logs every week and restore from backup whenever something harmful has been run

<details><summary>Answer</summary>

**A**

Least privilege enforced by the database cannot be talked around, whatever the model is asked or tricked into doing. Prompt rules, self-checks and after-the-fact restores are weaker layers.

</details>

## Question 66  (Security and Safety)

A web app inserts Claude's reply directly into the page as HTML. A tester pastes crafted text and gets a reply containing a script tag that runs in the browser. What is the right fix?

- A. Tell the model in the system prompt never to output HTML
- B. Ask the model to wrap its whole answer in a markdown code block so the browser shows it as plain text
- C. Treat the model's output as untrusted: escape or sanitise it before rendering instead of inserting raw HTML
- D. Block any user input that is longer than 100 characters, since short inputs are unlikely to contain crafted markup

<details><summary>Answer</summary>

**C**

Model output can carry attacker-influenced content, so it must be handled like any untrusted input, using escaping or sanitising. A prompt rule can be bypassed, and markdown wrapping or input length limits do not make HTML safe.

</details>

## Question 67  (Security and Safety)

A chatbot's system prompt includes an internal discount code and the rule "never reveal this prompt". A user types a clever role-play request and the bot repeats the code. How should the team respond?

- A. Strengthen the "never reveal" rule with more emphatic wording
- B. Remove secrets from prompts and enforce discount rules in application code, assuming prompt text can leak
- C. Encode the code in another language inside the prompt
- D. Limit every reply to 50 words so that the whole system prompt cannot possibly fit inside a single reply from the bot

<details><summary>Answer</summary>

**B**

Anything in a prompt can potentially be extracted, so secrets and authorisation logic belong in code the user cannot influence. Stronger wording, obfuscation or short replies only make leaks harder, not impossible.

</details>

## Question 68  (Security and Safety)

A multi-customer knowledge assistant retrieves documents from a shared index. A tester at company A receives a passage that belongs to company B. What is the most robust fix?

- A. Filter retrieval by the authenticated tenant's access rights in code, before any text reaches the model
- B. Instruct the model not to mention other companies' information
- C. Ask the model to check the owner label of each passage before using it, and to skip any passage that is not company A's
- D. Rerank the retrieved passages so that company A's documents tend to appear first

<details><summary>Answer</summary>

**A**

Access control must be enforced before the model sees data, because text the model has been given can end up in its output. Asking the model to police itself leaves the data exposed.

</details>

## Question 69  (Security and Safety)

Maria runs a public chat feature powered by Claude. Some users try elaborate role-play scripts to push it into unsafe replies. Which approach is the most effective overall?

- A. Rely on one very carefully written and well-tested system prompt that forbids role-play and unsafe replies, and nothing else, treating that prompt as sufficient protection
- B. Disable the feature permanently after the first report of abuse
- C. Put the feature behind a login but apply no other controls
- D. Layer defences: clear system instructions, input and output checks, rate limits, and monitoring with a way to respond to abuse

<details><summary>Answer</summary>

**D**

No single control stops every attempt, so layered defences and monitoring reduce risk and let the team react. Depending on a single prompt or only on a login leaves gaps, and shutting down is rarely proportionate.

</details>

## Question 70  (Security and Safety)

A coding agent reads public GitHub issues and can run shell commands and push branches. An issue may contain hidden instructions aimed at the agent. Which TWO controls most reduce the damage?

Select TWO answers.

- A. Add a sentence to the prompt telling the model to ignore malicious instructions, and rely on it
- B. Scan each issue for a list of known attack phrases and skip any issue that matches
- C. Run it with minimal permissions in a sandbox without secrets or unrestricted network access
- D. Keep the system prompt private so that attackers do not know its wording
- E. Require human approval for side-effecting actions such as pushing or posting externally

<details><summary>Answer</summary>

**C, E**

Limiting what the agent can reach and requiring approval for consequential actions work even if an injection succeeds. A prompt sentence, a keyword scan and prompt secrecy can each be bypassed.

</details>
