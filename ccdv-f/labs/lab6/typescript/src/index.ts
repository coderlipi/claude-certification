// Lab 6 - the same orders server in TypeScript.
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

// A tiny helper: wrap a string as MCP text content
const text = (t: string) => ({ type: "text" as const, text: t });

// Step 1: some fake orders
const ORDERS: Record<string, { customer: string; item: string; status: string }> = {
  "A-1001": { customer: "Alex", item: "Blue kettle", status: "shipped" },
  "A-1002": { customer: "Mia", item: "Desk lamp", status: "packing" },
  "A-1003": { customer: "Sam", item: "Backpack", status: "delivered" },
};

// Step 2: serveStdio asks for a fresh server each time, so build it in a function
function createServer() {
  const server = new McpServer({ name: "orders", version: "1.0.0" });

  // Step 3: the lookup tool
  server.registerTool(
    "lookup_order",
    {
      description: "Look up ONE order by its id, for example A-1001. Returns customer, item and status. Does not change anything.",
      inputSchema: z.object({ order_id: z.string().describe("The order id, like A-1001") }),
    },
    async ({ order_id }) => {
      const o = ORDERS[order_id.toUpperCase()];
      if (!o) {
        return { content: [text(`No order ${order_id}. Call list_orders to see valid ids.`)], isError: true };
      }
      return { content: [text(`${order_id.toUpperCase()}: ${o.customer} ordered ${o.item} - ${o.status}`)] };
    },
  );

  // Step 4: the list tool
  server.registerTool(
    "list_orders",
    {
      description: "List order ids. Pass a status (shipped, packing, delivered) to filter.",
      inputSchema: z.object({ status: z.string().optional().describe("Only orders with this status") }),
    },
    async ({ status }) => {
      const ids = Object.keys(ORDERS).filter((i) => !status || ORDERS[i].status === status);
      return { content: [text(ids.length ? ids.join(", ") : `No orders with status ${status}.`)] };
    },
  );
  return server;
}

// Step 5: serve over stdio. Log with console.error, never console.log.
serveStdio(createServer, { onerror: (e) => console.error("orders server error:", e) });
console.error("orders server running on stdio");
