<div align="center">

<img src="assets/banner.svg" alt="Claude Certification: free labs, mock tests, exam tutorials and cheat sheets" width="100%">

# Claude Certification Study Kit

**Free labs, original mock tests, exam tutorials and cheat sheets for the Claude certification exams.**

[Which exam?](#which-exam-should-you-take) · [The five exams](#the-five-certifications) · [What is inside](#what-is-inside) · [How to study](#how-to-study) · [Exam rules](#exam-rules-in-one-place) · [Official links](#official-links) · [FAQ](#faq)

![Exams covered](https://img.shields.io/badge/exams-5-blue)
![Ready now](https://img.shields.io/badge/ready%20now-CCAO--F%20%7C%20CCDV--F-brightgreen)
![Mock questions](https://img.shields.io/badge/mock%20questions-860-orange)
![Content](https://img.shields.io/badge/content-original-lightgrey)

</div>

---

> This is an independent study project by **CoderLipi**. It is not affiliated with, endorsed by or sponsored by Anthropic. Every question, lab and tutorial here is written from scratch. Nothing is copied from the real exams, and no real exam questions are shared. For the official rules and prices, always use the [Partner Academy](https://anthropic-partners.skilljar.com/page/partner-certifications).

## Start in one minute

| You want to | Go here |
|---|---|
| Pass the **Associate** exam (no code) | [ccao-f](ccao-f/README.md) |
| Pass the **Developer Foundations** exam (code, API, agents) | [ccdv-f](ccdv-f/README.md) |
| Test yourself right now | [CCAO-F mini exam, 30 questions](ccao-f/mock-tests/mini-exam-30.md) or [CCDV-F Mock Test 1, 70 questions](ccdv-f/mock-tests/exam-1.md) |
| Revise the night before | [CCAO-F cheat sheet](ccao-f/cheat-sheet/cheat-sheet.md) · [CCDV-F cheat sheet](ccdv-f/cheat-sheet/cheat-sheet.md) |
| Watch the full video course | [CCDV-F full course on YouTube](https://www.youtube.com/watch?v=q7AYqEiq0jI) |

## The five certifications

<img src="assets/exam-map.svg" alt="The five Claude certifications with fees and who each one is for" width="100%">

| Certification | Code | Level | Fee (USD) | Languages | Our folder | Status |
|---|---|---|---|---|---|---|
| Claude Certified Associate: Foundations | **CCAO-F** | Foundations | $99 | English, Japanese | [ccao-f](ccao-f) | Ready: 6 labs, 6 full mock exams, mini exam, 8 tutorial chapters |
| Claude Certified Developer: Foundations | **CCDV-F** | Foundations | $125 | English, Japanese | [ccdv-f](ccdv-f) | Ready: 8 labs, 5 full mock tests, 60-question practice set, 10 tutorial chapters |
| Claude Certified Architect: Foundations | **CCAR-F** | Foundations | $125 | English, Japanese | [ccar-f](ccar-f) | Planned |
| Claude Certified Developer: Professional | **CCDV-P** | Professional | $175 | English, Japanese | [ccdv-p](ccdv-p) | Planned |
| Claude Certified Architect: Professional | **CCAR-P** | Professional | $175 | English, Japanese | [ccar-p](ccar-p) | Planned |

Fees and languages are taken from the official [Partner Certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications). You register once and choose English or Japanese when you schedule. Fees can change, so check the page before you book.

## Which exam should you take?

```mermaid
flowchart TD
    Q{What do you do with Claude?}
    Q -->|I use it at work: writing, analysis, support, ops| A[CCAO-F<br/>Associate Foundations]
    Q -->|I build with the API, tools, MCP or Claude Code| D[CCDV-F<br/>Developer Foundations]
    Q -->|I design whole solutions for a team or customer| R[CCAR-F<br/>Architect Foundations]
    D -. then .-> DP[CCDV-P<br/>Developer Professional]
    R -. then .-> RP[CCAR-P<br/>Architect Professional]
```

A simple rule: take the Foundations paper that matches your daily work first. Move to a Professional paper only when you build or design Claude systems in real projects.

## What is inside

Every exam folder has the same five parts, so once you know one you know them all.

| Folder | What you get |
|---|---|
| `labs/` | Hands-on labs. One folder per lab, each with a README, steps, and files you can run. |
| `mock-tests/` | Original practice questions with the right answer and a reason for every wrong option. Markdown and JSON. |
| `tutorial/` | Exam tutorial chapters, one per domain, plus a study plan and a chapter on how to read exam questions. |
| `cheat-sheet/` | A one-page revision sheet for the last week. |
| `sample-data/` | Invented files the labs and questions use (a small cafe, a support desk). No real data. |

### Numbers at a glance

| | CCAO-F | CCDV-F |
|---|---|---|
| Labs | 6 | 8 (plus a setup lab) |
| Practice questions | 450 (6 exams of 70, plus a 30-question mini exam) | 410 (5 mock tests of 70, plus a 60-question set) |
| Tutorial chapters | 8 and a study plan | 10 and a study plan |
| Domains | 6 | 8 |

## How to study

<img src="assets/study-flow.svg" alt="Study flow: read the chapter, do the lab, take the mock test, revise with the cheat sheet" width="100%">

1. **Read** the tutorial chapter for one domain.
2. **Do** the matching lab. Typing the steps yourself is what makes them stick.
3. **Test** yourself with the mock exam, then read the reason behind every wrong answer.
4. **Revise** with the cheat sheet in the final week.

New to the exam? Open the exam basics chapter first: [CCAO-F](ccao-f/tutorial/00-exam-basics.md) or [CCDV-F](ccdv-f/tutorial/00-exam-basics-and-foundations.md). Then follow the study plan: [CCAO-F plan](ccao-f/tutorial/study-plan.md) or [CCDV-F plan](ccdv-f/tutorial/study-plan.md).

### Where the marks are

<table>
<tr>
<td width="50%"><img src="assets/ccao-f-weights.svg" alt="CCAO-F domain weights"></td>
<td width="50%"><img src="assets/ccdv-f-weights.svg" alt="CCDV-F domain weights"></td>
</tr>
</table>

Weights come from the exam guides effective 7 December 2026 (v1.1). Study the heavy domains first, but do not skip a light one.

## Exam rules in one place

These apply to every Claude certification exam. They come from the official [certification policies](https://anthropic-partners.skilljar.com/page/policies-certifications) and exam guides. Facts checked 19 to 21 December 2026.

| Topic | Rule |
|---|---|
| Who can register | Through a Claude Partner Network organization, using a work email |
| Where | Online proctored or at a test centre, through Pearson VUE |
| Length | 120 minutes |
| Pass mark | 720 on a scale of 1000 (confirm in the guide for your exam) |
| Valid for | 12 months, with a free open-book renewal |
| Retakes | Wait 14 days after a first fail, 30 days after a second, 90 days after a third. Up to four attempts per exam in any 12 months, and each attempt costs the standard fee |
| Cancel or reschedule | Free up to 1 hour before an online exam, or 48 hours before a test-centre exam |

Item counts for the two ready exams: 70 items, of which 60 are scored and 10 are unscored trial items.

## Official links

| What | Link |
|---|---|
| All certifications, fees, registration | [Partner Certifications](https://anthropic-partners.skilljar.com/page/partner-certifications) |
| Who is eligible | [Certification eligibility](https://anthropic-partners.skilljar.com/page/certification-eligibility) |
| Retake and exam policies | [Certification policies](https://anthropic-partners.skilljar.com/page/policies-certifications) |
| Become a Claude Partner | [claude.com/partners](https://claude.com/partners) |
| Free learning platform | [Claude Academy](https://academy.claude.com/) |
| Exam provider | [Pearson VUE for Anthropic](https://www.pearsonvue.com/us/en/anthropic.html) |

### Exam pages, prep courses and official guides

| Exam | Register | Prep courses | Official exam guide |
|---|---|---|---|
| CCAO-F | [Exam page](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification) | [Courses](https://anthropic-partners.skilljar.com/path/claude-certified-associate-foundations) | [PDF](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) |
| CCDV-F | [Exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) | [Courses](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations) | [PDF](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) |
| CCAR-F | [Exam page](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) | [Courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses) | [PDF](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf) |
| CCDV-P | [Exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification) | [Courses](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional) | [PDF](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) |
| CCAR-P | [Exam page](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification) | [Courses](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) | [PDF](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) |

Read the official guide for your exam before you start. It is the final word on what is tested.

### Useful Claude documentation

- [Claude Code docs](https://code.claude.com/docs/en/overview) · [setup](https://code.claude.com/docs/en/setup) · [best practices](https://code.claude.com/docs/en/best-practices)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Claude help centre](https://support.claude.com/)

## Why this kit is different

- **Labs, not just questions.** You build the same small project step by step, so the ideas connect.
- **Reasons for every option.** Each mock question explains why the right answer is right and why each wrong one is wrong.
- **Written like a person.** Plain language, real examples, common mistakes named. See the [style guide](STYLE.md).
- **Original only.** No leaked or copied exam content. Please never send us any.

## FAQ

**Is this free?** Yes. Everything in this repo is free to read and use.

**Will this guarantee a pass?** No. It is practice and explanation. The exam is scenario-based, so understanding beats memorising.

**Are the questions the real exam questions?** No. They are original, written to match the published domains and weights.

**An answer or fact looks wrong or out of date.** Please open an issue with the [wrong answer](../../issues/new?template=wrong-answer.yml) or [outdated fact](../../issues/new?template=outdated-fact.yml) form.

**When will the Professional and Architect exams be added?** They are planned. Watch the repo, and see [PLAN.md](PLAN.md) and the [changelog](CHANGELOG.md).

## Contribute

Fixes and ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [STYLE.md](STYLE.md) first.

## Video course

The CCDV-F full course (8 labs and 60 practice questions) is on the CoderLipi YouTube channel: [watch it here](https://www.youtube.com/watch?v=q7AYqEiq0jI). The CCAO-F course follows the same format.

---

<div align="center">

Independent study material by **CoderLipi**. Claude and Anthropic are trademarks of Anthropic, PBC.

</div>
