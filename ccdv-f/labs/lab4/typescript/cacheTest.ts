// Lab 4 - cost calculator and cache test (TypeScript).
import { readFileSync } from "node:fs";
import { costOf, costWithoutCache, type Usage } from "./costCalc.ts";

const MODEL = "claude-opus-5-5";
const system = [
  {
    type: "text" as const,
    text: "You are the Support Desk agent for an online shop. " + "Refund policy and tone rules. ".repeat(150),
    cache_control: { type: "ephemeral" as const }, // Step 1: the cache breakpoint
  },
];
const questions = ["Where is order 4521?", "Where is order 4522?"];

// Step 2: get two usage objects. Fixture mode replays saved replies (no key, no cost).
async function getUsages(): Promise<{ counted: number; usages: Usage[] }> {
  if (process.env.LAB_MODE === "fixture") {
    const file = process.argv[2] ?? "cache_test.json";
    const saved = JSON.parse(readFileSync(new URL(`../fixtures/${file}`, import.meta.url), "utf-8"));
    return { counted: saved[0].input_tokens, usages: [saved[1].usage, saved[2].usage] };
  }
  const { default: Anthropic } = await import("@anthropic-ai/sdk");
  const client = new Anthropic();
  const counted = (
    await client.messages.countTokens({ model: MODEL, system, messages: [{ role: "user", content: questions[0] }] })
  ).input_tokens;
  const usages: Usage[] = [];
  for (const q of questions) {
    const r = await client.messages.create({ model: MODEL, max_tokens: 300, system, messages: [{ role: "user", content: q }] });
    usages.push(r.usage as Usage);
  }
  return { counted, usages };
}

const { counted, usages } = await getUsages();
console.log("count_tokens says:", counted, "input tokens");

// Step 3: print the cache fields and the money for each request
usages.forEach((u, i) => {
  const paid = costOf(u, MODEL);
  const plain = costWithoutCache(u, MODEL);
  console.log(`\nRequest ${i + 1}: ${questions[i]}`);
  console.log(`  input_tokens                : ${u.input_tokens}`);
  console.log(`  cache_creation_input_tokens : ${u.cache_creation_input_tokens}`);
  console.log(`  cache_read_input_tokens     : ${u.cache_read_input_tokens}`);
  console.log(`  output_tokens               : ${u.output_tokens}`);
  console.log(`  cost with cache   : $${paid.toFixed(6)}`);
  console.log(`  cost without cache: $${plain.toFixed(6)}`);
  console.log(`  saving            : $${(plain - paid).toFixed(6)}`);
});

// Step 4: the cache test. Request 2 must READ from the cache.
const second = usages[1];
if (!((second.cache_read_input_tokens ?? 0) > 0)) throw new Error("cache miss: something in the prefix changed");
console.log("\nPASS: request 2 read", second.cache_read_input_tokens, "tokens from the cache");
