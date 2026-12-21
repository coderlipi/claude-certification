import { PRICES, BATCH_DISCOUNT } from "./prices.ts";

export interface Usage {
  input_tokens: number;
  output_tokens: number;
  cache_creation_input_tokens?: number | null;
  cache_read_input_tokens?: number | null;
}

export function costOf(usage: Usage, model: string, batch = false): number {
  // Step 1: rates for this model
  const p = PRICES[model];
  // Step 2: the four token counts (cache fields may be missing)
  const written = usage.cache_creation_input_tokens ?? 0;
  const read = usage.cache_read_input_tokens ?? 0;
  // Step 3: tokens times rate, divided by one million
  const dollars =
    (usage.input_tokens * p.input + written * p.write + read * p.read + usage.output_tokens * p.output) / 1_000_000;
  // Step 4: batch requests cost half
  return batch ? dollars * BATCH_DISCOUNT : dollars;
}

export function costWithoutCache(usage: Usage, model: string): number {
  const p = PRICES[model];
  const totalIn = usage.input_tokens + (usage.cache_creation_input_tokens ?? 0) + (usage.cache_read_input_tokens ?? 0);
  return (totalIn * p.input + usage.output_tokens * p.output) / 1_000_000;
}
