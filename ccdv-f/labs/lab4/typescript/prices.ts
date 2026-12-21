// Step 1: dollars per one million tokens.
export const PRICES: Record<string, { input: number; output: number; write: number; read: number }> = {
  "claude-fable-5-2": { input: 8.0, output: 40.0, write: 10.0, read: 0.2 },
  "claude-opus-5-5": { input: 4.0, output: 20.0, write: 5.0, read: 0.2 },
  "claude-sonnet-5-5": { input: 2.0, output: 10.0, write: 2.5, read: 0.1 },
  "claude-haiku-5-5": { input: 0.1, output: 0.5, write: 0.125, read: 0.01 },
};

// Step 2: the Batch API charges half.
export const BATCH_DISCOUNT = 0.5;
