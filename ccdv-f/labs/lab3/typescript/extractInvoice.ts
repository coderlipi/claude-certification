// Lab 3 - extraction prompt that stops guessing.
import Anthropic from "@anthropic-ai/sdk";
import { readFileSync } from "node:fs";
import { buildPrompt } from "./prompt.ts";
import { findGuesses } from "./checkGuess.ts";

const which = process.argv[2] ?? "good";

// Step 1: read the invoice and get a client (fixture mode needs no key)
const invoice = readFileSync(new URL("../fixtures/invoice.txt", import.meta.url), "utf8");
const client =
  process.env.LAB_MODE === "fixture"
    ? new Anthropic({
        apiKey: "fixture-mode-not-a-real-key",
        fetch: async () => {
          const replies = JSON.parse(readFileSync(new URL(`../fixtures/${which}.json`, import.meta.url), "utf8"));
          return new Response(JSON.stringify(replies[0]), { headers: { "content-type": "application/json" } });
        },
      })
    : new Anthropic();

// Step 2: send the prompt
const response = await client.messages.create({
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages: [{ role: "user", content: buildPrompt(invoice) }],
});

// Step 3: find the text block and read the JSON
const block = response.content.find((b) => b.type === "text");
const data = JSON.parse(block && block.type === "text" ? block.text : "{}");
for (const [name, value] of Object.entries(data)) console.log(name.padEnd(15), JSON.stringify(value));

// Step 4: run the checker
const guessed = findGuesses(data, invoice);
console.log("GUESSED FIELDS:", guessed.length ? guessed : "none");
