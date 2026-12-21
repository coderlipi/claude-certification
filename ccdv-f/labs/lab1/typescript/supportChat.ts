// Lab 1 - Support Desk chat: history, streaming, retries, structure.
import Anthropic from "@anthropic-ai/sdk";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";
import { z } from "zod";
import { getClient } from "./claudeClient.ts";
import { withRetries } from "./retryHelper.ts";

const MODEL = "claude-opus-5-5";
const SYSTEM = "You are a friendly support agent for an online shop. " +
  "Keep answers short.";

// Step 1: a client that shows every failure (SDK retries off)
const fixture = process.env.LAB_FIXTURE ?? "fixtures/lab1.json";
const { client, sent } = getClient(fixture, 0);

// Step 2: the conversation lives in OUR list. The API forgets.
const history: Anthropic.MessageParam[] = [];

async function ask(text: string) {
  history.push({ role: "user", content: text });
  console.log(`Customer: ${text}`);

  // Step 3: stream the reply, and retry it all if it fails
  const reply = await withRetries(async () => {
    const stream = client.messages.stream({
      model: MODEL, max_tokens: 1024, system: SYSTEM, messages: history,
    });
    let first = true;
    stream.on("text", (piece) => {
      if (first) process.stdout.write("Agent: ");
      first = false;
      process.stdout.write(piece);
    });
    return await stream.finalMessage();
  });
  console.log();

  // Step 4: read stop_reason before trusting the reply
  if (reply.stop_reason !== "end_turn") {
    console.log(`  (stopped early: ${reply.stop_reason})`);
  }
  const texts = reply.content.flatMap((b) => (b.type === "text" ? [b.text] : []));
  history.push({ role: "assistant", content: texts.join("") });
}

// Step 5: the shape of the final answer, as a schema
const TicketSummary = z.object({
  status: z.string(),
  refund_eligible: z.boolean(),
  next_step: z.string(),
  message_to_customer: z.string(),
});

async function summarize() {
  const askFor: Anthropic.MessageParam = {
    role: "user", content: "Summarize this ticket.",
  };
  const result = await withRetries(() =>
    client.messages.parse({
      model: MODEL, max_tokens: 1024, system: SYSTEM,
      messages: [...history, askFor],
      output_config: { format: zodOutputFormat(TicketSummary) },
    }),
  );
  if (result.stop_reason !== "end_turn") {
    throw new Error(`No clean summary: ${result.stop_reason}`);
  }
  return result.parsed_output;
}

// Step 6: run the whole chat
try {
  await ask("Hi, where is my order 4521?");
  await ask("Great. Can I return it for a refund?");
  console.log("Ticket:", await summarize());
} catch (error) {
  if (!(error instanceof Anthropic.APIError)) throw error;
  console.log(`Giving up: ${error.status} ${error.type}.`);
  console.log("Tell the customer we are busy.");
}
console.log("Requests sent:", sent.length);
console.log("Messages in last request:", sent.at(-1).messages.length);
