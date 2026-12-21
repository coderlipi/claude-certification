# Lab 3 - An extraction prompt that stops guessing

Goal: read an invoice into JSON. If a field is not written on the invoice, the answer is `null`, never a guess.

## Files
- `python/prompt.py` / `typescript/prompt.ts` - the prompt: XML tags, two examples, a null rule
- `python/check_guess.py` / `typescript/checkGuess.ts` - flags fields whose value is not in the invoice text
- `python/extract_invoice.py` / `typescript/extractInvoice.ts` - the lab
- `fixtures/invoice.txt` - the invoice (no due date, no PO number)
- `fixtures/good.json` - a reply that uses null; `fixtures/guessing.json` - a reply that invents two fields

## Run (fixture mode, free, no key)
Python (PowerShell):
```powershell
$env:LAB_MODE = "fixture"
python python/extract_invoice.py good
python python/extract_invoice.py guessing
```
TypeScript (Node 24 or newer, `npm install` first):
```powershell
$env:LAB_MODE = "fixture"
node typescript/extractInvoice.ts good
node typescript/extractInvoice.ts guessing
```
Expected: `good` prints `GUESSED FIELDS: none`; `guessing` prints `['due_date', 'po_number']`.

## Go live
Remove `LAB_MODE`, sign in with `ant auth login` (or set `ANTHROPIC_API_KEY`) and run again. The file name argument is ignored.

## Exercises
1. Delete the null rule from `INSTRUCTIONS`. Run live. Does Claude guess?
2. Add a third example where the total is missing.
3. Make the checker also flag a total that does not match the item lines.
