// Lab 3 - flag fields that were guessed.

// Step 1: a value is "supported" if it really appears in the invoice text
function supported(value: unknown, text: string): boolean {
  if (typeof value === "number") return text.includes(value.toFixed(2));
  return text.includes(String(value));
}

// Step 2: check every field that is not null
export function findGuesses(data: Record<string, unknown>, text: string): string[] {
  return Object.entries(data)
    .filter(([, value]) => value !== null && !supported(value, text))
    .map(([name]) => name);
}
