// The safety check that runs BEFORE every tool call.
import { ORDERS } from "./tools.ts";

export const REFUND_LIMIT = 100;

// Plain code, no model, cannot be talked out of it.
export function checkToolCall(name: string, input: any): { allowed: boolean; reason: string } {
  if (name !== "process_refund") return { allowed: true, reason: "" };
  const order = ORDERS[input.order_id];
  if (!order) return { allowed: false, reason: "Blocked: that order does not exist." };
  if (!order.verified) return { allowed: false, reason: "Blocked: the customer is not verified. Hand this to a human." };
  if (input.amount > REFUND_LIMIT) return { allowed: false, reason: `Blocked: refunds over ${REFUND_LIMIT} dollars need a manager.` };
  return { allowed: true, reason: "" };
}
