// Lab 3 - the extraction prompt, built in small pieces.

// Step 1: the rules, in their own tag
const INSTRUCTIONS = `You read one invoice and fill in a JSON record.
Fields: invoice_number, vendor, invoice_date, total, currency, due_date, po_number.
Rule: copy a value only if it is written in the invoice.
If a field is not written in the invoice, use null. Never guess or calculate it.
Reply with the JSON only.`;

// Step 2: two examples - one complete, one with missing fields
const EXAMPLES = `<example>
<invoice>INVOICE 118 From: Blue Door Cafe Date: 2026-05-02 Due: 2026-06-01 PO: PO-77 Total due: 15.50 EUR</invoice>
<json>{"invoice_number": "118", "vendor": "Blue Door Cafe", "invoice_date": "2026-05-02", "total": 15.5, "currency": "EUR", "due_date": "2026-06-01", "po_number": "PO-77"}</json>
</example>
<example>
<invoice>INVOICE 9 From: Mia's Bakes Date: 2026-07-14 Total due: 8.00 USD</invoice>
<json>{"invoice_number": "9", "vendor": "Mia's Bakes", "invoice_date": "2026-07-14", "total": 8.0, "currency": "USD", "due_date": null, "po_number": null}</json>
</example>`;

// Step 3: put it all together with XML tags
export function buildPrompt(invoiceText: string): string {
  return `<instructions>\n${INSTRUCTIONS}\n</instructions>\n\n<examples>\n${EXAMPLES}\n</examples>\n\n<invoice>${invoiceText}</invoice>`;
}
