# Repo plan

1. One top-level folder per exam code, lowercase (matches the website slugs).
2. Same five subfolders in each exam, so links and automation stay simple.
3. Labs: `labs/labN-name/README.md` (goal, steps, "what good looks like", practice questions). Shared sample files in `sample-data/`.
4. Mock tests: `mock-tests/set-a.md`, `set-b.md` ... each question with answer and reason. Keep a machine-readable `questions.json` beside them so the website can import it.
5. Tutorial: `tutorial/01-<domain>.md` per exam domain, weights from the official guide, plus `study-plan.md`.
6. Never copy official sample or real exam questions. State the source and check date for exam facts.
7. `shared/` for things used by several exams (glossary, contributing guide, licence notes).
8. Licence: MIT for code, CC BY-NC-SA 4.0 for written material (decide before publishing).
9. Order of work: CCAO-F and CCDV-F fill in first (mock tests, tutorial, cheat sheet), then CCAR-F, CCAR-P, CCDV-P as their courses are built.
