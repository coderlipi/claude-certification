// Lab 2 - a refund agent with a verification hook (manual tool-use loop).
import { readFileSync } from "node:fs";
import { TOOL_FUNCTIONS, TOOL_SCHEMAS } from "./tools.ts";
import { checkToolCall } from "./guard.ts";

const scenario = process.argv[2] ?? "over_limit";
const useGuard = !process.argv.includes("--no-guard");
const userMessages: Record<string, string> = {
  over_limit: "Hi, I am Mia. Order 4521 arrived broken. Please refund me.",
  unverified: "Hi, I am Sam. Please refund order 4530.",
};

// Step 1: a client. Fixture mode replays scripted replies, no key, no cost.
async function getClient(): Promise<any> {
  if (process.env.LAB_MODE !== "fixture") {
    const { default: Anthropic } = await import("@anthropic-ai/sdk");
    return new Anthropic();
  }
  const replies = JSON.parse(readFileSync(new URL(`../fixtures/${scenario}.json`, import.meta.url), "utf-8"));
  let i = 0;
  return { messages: { create: async (_req: unknown) => replies[Math.min(i++, replies.length - 1)] } };
}
const client = await getClient();

// Step 2: the conversation is a list we keep and resend
const messages: any[] = [{ role: "user", content: userMessages[scenario] }];
console.log("USER:", messages[0].content);

// Step 3: the loop - ask Claude, run tools, repeat. MAX_TURNS is the safety stop.
const MAX_TURNS = 8;
for (let turn = 1; turn <= MAX_TURNS; turn++) {
  const response = await client.messages.create({
    model: "claude-opus-5-5",
    max_tokens: 16000,
    tools: TOOL_SCHEMAS,
    messages,
  });
  messages.push({ role: "assistant", content: response.content });
  console.log(`--- turn ${turn}: stop_reason = ${response.stop_reason}`);

  // Step 4: stop condition one - Claude says it is finished
  if (response.stop_reason !== "tool_use") {
    for (const block of response.content) if (block.type === "text") console.log("CLAUDE:", block.text);
    break;
  }

  // Step 5: run every tool Claude asked for, but check each call first
  const results: any[] = [];
  for (const block of response.content) {
    if (block.type !== "tool_use") continue;
    console.log(`CALL: ${block.name}(${JSON.stringify(block.input)})`);
    const { allowed, reason } = useGuard ? checkToolCall(block.name, block.input) : { allowed: true, reason: "" };
    if (allowed) {
      const output = TOOL_FUNCTIONS[block.name](block.input);
      results.push({ type: "tool_result", tool_use_id: block.id, content: JSON.stringify(output) });
      console.log("  RESULT:", JSON.stringify(output));
    } else {
      results.push({ type: "tool_result", tool_use_id: block.id, content: reason, is_error: true });
      console.log("  HOOK:", reason);
    }
  }

  // Step 6: send the results back as the next user message
  messages.push({ role: "user", content: results });
}
