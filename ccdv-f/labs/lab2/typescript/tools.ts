// The two tools of the Support Desk agent, plus the schemas Claude sees.

// Step 1: a tiny pretend shop database
export const ORDERS: Record<string, { customer: string; total: number; status: string; verified: boolean }> = {
  "4521": { customer: "Mia", total: 250.0, status: "delivered", verified: true },
  "4530": { customer: "Sam", total: 60.0, status: "delivered", verified: false },
};

// Step 2: tool one reads data, tool two changes money
export function lookupOrder(input: { order_id: string }) {
  return ORDERS[input.order_id] ?? { error: "order not found" };
}
export function processRefund(input: { order_id: string; amount: number }) {
  return { refunded: true, order_id: input.order_id, amount: input.amount };
}
export const TOOL_FUNCTIONS: Record<string, (input: any) => unknown> = {
  lookup_order: lookupOrder,
  process_refund: processRefund,
};

// Step 3: the descriptions Claude reads to decide when to call each tool
export const TOOL_SCHEMAS = [
  { name: "lookup_order", description: "Find an order by its id. Returns customer, total, status, verified.",
    input_schema: { type: "object", properties: { order_id: { type: "string" } }, required: ["order_id"] } },
  { name: "process_refund", description: "Refund money to the customer of an order.",
    input_schema: { type: "object", properties: { order_id: { type: "string" }, amount: { type: "number" } }, required: ["order_id", "amount"] } },
];
