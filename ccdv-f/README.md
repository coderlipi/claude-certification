<div align="center">

<img src="../assets/ccdv-f-weights.svg" alt="CCDV-F domain weights" width="80%">

# CCDV-F: Claude Certified Developer, Foundations

**The developer exam. Calling Claude from code, tools, agents, evals, security and Claude Code.**

[Watch the full course](https://youtu.be/q7AYqEiq0jI) · [Exam facts](#exam-at-a-glance) · [Study path](#study-path) · [Labs](#the-eight-labs) · [Practice](#practice-questions) · [Official links](#official-links)

</div>

---

## Watch the full course

[![CCDV-F full course on YouTube](https://img.youtube.com/vi/q7AYqEiq0jI/maxresdefault.jpg)](https://youtu.be/q7AYqEiq0jI)

**[Claude Certified Developer: Foundations (CCDV-F) Full Course 2027, 8 Labs + 60 Practice Questions](https://youtu.be/q7AYqEiq0jI)** on the CoderLipi channel.

The video walks through every domain, builds the labs on screen and ends with the 60 practice questions. This folder is the written companion: the chapters, the lab files you can run yourself, the questions and the cheat sheet. Use the video for the first pass, then use this folder to practise.

## Exam at a glance

| | |
|---|---|
| Who it is for | Developers who build with the Claude API, tools, MCP, agents and Claude Code |
| Items | 70 (60 scored, 10 unscored) |
| Time | 120 minutes |
| Pass mark | 720 on a scale of 1000 (confirm in the official guide) |
| Fee | $125 USD |
| Languages | English, Japanese |
| Delivery | Pearson VUE, online proctored or at a test centre |
| Valid for | 12 months, with a free open-book renewal |
| Retakes | 14, 30 then 90 days between attempts. Up to four attempts in any 12 months. Each attempt costs the fee |
| Guide used here | Official exam guide v1.1, effective 7 December 2026 |

Registration goes through a Claude Partner Network organization with a work email. Fees and rules can change, so confirm on the [exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) before you book.

## The eight domains

| # | Domain | Weight | Chapter | Lab |
|---|---|---|---|---|
| 1 | Applications and Integration | 20% | [Chapter 1](tutorial/01-applications-and-integration.md) | [Lab 1](labs/lab1) |
| 2 | Agents and Workflows | 17% | [Chapter 2](tutorial/02-agents-and-workflows.md) | [Lab 2](labs/lab2) |
| 3 | Prompt and Context Engineering | 15% | [Chapter 3](tutorial/03-prompt-and-context-engineering.md) | [Lab 3](labs/lab3) |
| 4 | Model Selection and Optimization | 12% | [Chapter 4](tutorial/04-model-selection-and-optimization.md) | [Lab 4](labs/lab4) |
| 5 | Evals, Testing and Debugging | 10% | [Chapter 5](tutorial/05-evals-testing-and-debugging.md) | [Lab 5](labs/lab5) |
| 6 | Tools and MCP | 10% | [Chapter 6](tutorial/06-tools-and-mcp.md) | [Lab 6](labs/lab6) |
| 7 | Security and Safety | 8% | [Chapter 7](tutorial/07-security-and-safety.md) | [Lab 7](labs/lab7) |
| 8 | Claude Code | 8% | [Chapter 8](tutorial/08-claude-code.md) | [Lab 8](labs/lab8) |

Also: [Chapter 0, exam basics and foundations](tutorial/00-exam-basics-and-foundations.md) and [Chapter 9, how to answer exam questions](tutorial/09-how-to-answer-exam-questions.md).

## Study path

1. Read [Chapter 0](tutorial/00-exam-basics-and-foundations.md) so you know how the exam works.
2. Pick a [study plan](tutorial/study-plan.md) that fits your weeks.
3. For each domain, read the chapter, then build the matching lab.
4. Read [Chapter 9](tutorial/09-how-to-answer-exam-questions.md) before your first mock test.
5. Take [Mock Test 1](mock-tests/exam-1.md) first, then the rest in order. Read the reason behind every wrong option. The [60 practice questions](mock-tests/practice-60.md) are a good warm-up.
6. Print the [cheat sheet](cheat-sheet/cheat-sheet.md) for the last week.

Heavy domains first: Applications and Integration, Agents and Workflows, and Prompt and Context Engineering carry 52% of the marks together.

## The eight labs

Every lab uses the same small story, a **Support Desk** for an online shop, so each lab builds on ideas from the one before. Labs come in Python, and Labs 1 to 7 also in TypeScript. Most run in **fixture mode**: Claude's replies are saved files, so you can run and read them for free with no API key. Switch to a real key when you want a live run.

| Lab | What you build | Domain it trains |
|---|---|---|
| [Lab 0](labs/lab0) | Your first call to Claude and a look at the JSON that comes back | Setup and foundations |
| [Lab 1](labs/lab1) | A support chat that keeps history, streams the reply, retries on 429 and 529, and ends with a structured ticket summary | Applications and Integration |
| [Lab 2](labs/lab2) | A refund agent with two tools and a guard that blocks refunds over 100 dollars or for unverified customers | Agents and Workflows |
| [Lab 3](labs/lab3) | An invoice extraction prompt that returns `null` instead of guessing | Prompt and Context Engineering |
| [Lab 4](labs/lab4) | A cost calculator and a cache test that shows cache creation versus cache read tokens | Model Selection and Optimization |
| [Lab 5](labs/lab5) | A 30-case eval harness that compares two prompt versions and lists regressions | Evals, Testing and Debugging |
| [Lab 6](labs/lab6) | A tiny MCP server for orders and a client that calls it | Tools and MCP |
| [Lab 7](labs/lab7) | Attack our own bot with a hidden instruction, then fix it with four layers of defence | Security and Safety |
| [Lab 8](labs/lab8) | A code review bot: `CLAUDE.md`, a read-only subagent, a hook that blocks `.env` reads, and headless `claude -p` | Claude Code |

Setup notes and the shared client are in [labs/README.md](labs/README.md).

## Practice questions

| Set | Questions | Difficulty |
|---|---|---|
| [Mock Test 1](mock-tests/exam-1.md) | 70 | Fair, first full run |
| [Mock Test 2](mock-tests/exam-2.md) | 70 | Realistic, exam standard |
| [Mock Test 3](mock-tests/exam-3.md) | 70 | Harder, tricky distinctions |
| [Mock Test 4](mock-tests/exam-4.md) | 70 | Hard, advanced check |
| [Mock Test 5](mock-tests/exam-5.md) | 70 | Hardest, final readiness check |
| [Practice 60](mock-tests/practice-60.md) | 60 | From the course video |

Every question has the right answer and a reason for each wrong option. The five mock tests are the same questions as the CoderLipi web app and the mock test videos, in the same order, so question numbers and option letters match everywhere. See the [mock-tests README](mock-tests/README.md).

## One-page revision

The [cheat sheet](cheat-sheet/cheat-sheet.md) fits on a page or two. It is meant for the final week, after you have read the chapters.

## Official links

| What | Link |
|---|---|
| Exam page and registration | [CCDV-F exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) |
| Prep courses | [Developer Foundations path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations) |
| Official exam guide | [PDF](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) |
| Certification policies | [Policies](https://anthropic-partners.skilljar.com/page/policies-certifications) |
| Claude Code docs | [code.claude.com](https://code.claude.com/docs/en/overview) |
| Prompting best practices | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |

## Found a mistake?

Open an issue with the [wrong answer](../../../issues/new?template=wrong-answer.yml) or [outdated fact](../../../issues/new?template=outdated-fact.yml) form. Back to the [home page](../README.md).

---

Independent study material by CoderLipi. Not affiliated with or endorsed by Anthropic. Original questions only, no real exam content.
