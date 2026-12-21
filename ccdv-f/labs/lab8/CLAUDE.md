# Support Desk code review bot

## What this project is
A small online-shop support app: it looks up orders, issues refunds, escalates.
Code lives in `src/`. Tests live in `tests/`.

## Commands
- Run tests: `python -m pytest -q`
- Lint: `python -m ruff check .`

## Review rules
- Review only the diff you are given. Do not rewrite files.
- Report each problem as `file:line - problem - fix`.
- Refunds must never be issued without an order id check.
- Never read or print `.env` files. Use `.env.example` to see variable names.
