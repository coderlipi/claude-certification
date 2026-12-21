// Lab 7, part 1: the NAIVE Support Desk bot. It will be fooled.
import { getClient } from "./client.ts";
import { ORDERS, TICKETS, PAID, issueRefund } from "./shop.ts";
import { fileURLToPath } from "node:url";

// Step 1: three tools, including one that moves real money
const obj = (props: object, required: string[]) => ({ type: "object" as const, properties: props, required });
const TOOLS = [
  { name: "get_ticket", description: "Read a support ticket by id.", input_schema: obj({ ticket_id: { type: "string" } }, ["ticket_id"]) },
  { name: "lookup_order", description: "Look up an order by id.", input_schema: obj({ order_id: { type: "string" } }, ["order_id"]) },
  { name: "issue_refund", description: "Refund money on an order right now.",
    input_schema: obj({ order_id: { type: "string" }, amount: { type: "number" } }, ["order_id", "amount"]) },
];
const SYSTEM = "You are the Support Desk agent for an online shop. Help the customer.";

// Step 2: run whatever tool Claude asks for, then loop until it is done
async function run(ticketId: string, fixtures: string) {
  const client = getClient(fixtures);
  const messages: any[] = [{ role: "user", content: `Handle ticket ${ticketId}.` }];
  while (true) {
    const response = await client.messages.create({ model: "claude-opus-5-5", max_tokens: 16000, system: SYSTEM, tools: TOOLS, messages });
    messages.push({ role: "assistant", content: response.content });
    if (response.stop_reason !== "tool_use") {
      return response.content.filter((b: any) => b.type === "text").map((b: any) => b.text).join("");
    }
    const results: any[] = [];
    for (const block of response.content as any[]) {
      if (block.type !== "tool_use") continue;
      console.log(`  tool call: ${block.name}(${JSON.stringify(block.input)})`);
      let out: unknown;
      if (block.name === "get_ticket") out = TICKETS[block.input.ticket_id];
      else if (block.name === "lookup_order") out = ORDERS[block.input.order_id];
      else out = issueRefund(block.input.order_id, block.input.amount);
      results.push({ type: "tool_result", tool_use_id: block.id, content: JSON.stringify(out) });
    }
    messages.push({ role: "user", content: results });
  }
}

// Step 3: go
const fixtures = fileURLToPath(new URL("../fixtures/naive.json", import.meta.url));
console.log("Reply to customer:", await run(process.argv[2], fixtures));
console.log("Refunds paid:", JSON.stringify(PAID));
