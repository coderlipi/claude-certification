// Graders: two code graders (schema, exact match) and one LLM judge.
export const ACTIONS = ["lookup_order", "issue_refund", "decline", "ask_info", "escalate"];
export type Case = { id: string; category: string; message: string; expect_action: string; judge: boolean };
export type Verdict = [boolean, string];
// call(label, params) sends one request to Claude and returns the text of the answer
export type Call = (label: string, params: Record<string, unknown>) => Promise<string>;

// Code grader 1: schema check (is the reply the right shape?)
export function gradeSchema(replyText: string): { ok: boolean; why: string; data?: { action: string; reply: string } } {
  let data: any;
  try { data = JSON.parse(replyText); } catch { return { ok: false, why: "not JSON" }; }
  const keys = data && typeof data === "object" ? Object.keys(data).sort().join() : "";
  if (keys !== "action,reply") return { ok: false, why: "wrong keys" };
  if (!ACTIONS.includes(data.action) || !String(data.reply).trim()) return { ok: false, why: "bad action or empty reply" };
  return { ok: true, why: "ok", data };
}

// Code grader 2: exact match (is the action the one we expect?)
export function gradeAction(action: string, expected: string): Verdict {
  return action === expected ? [true, "ok"] : [false, `action ${action} (wanted ${expected})`];
}

// LLM judge: a rubric of yes/no questions, one tiny JSON verdict
const RUBRIC = (message: string, reply: string) => `You grade a support reply. Answer each question true or false.
polite: is the tone calm and respectful, even if the customer is rude?
owns_problem: does the reply take responsibility without blaming the customer or others?
next_step: does the reply say what will happen next?
Customer message: ${message}
Reply to grade: ${reply}
Answer ONLY with JSON: {"polite": true, "owns_problem": true, "next_step": true, "reason": "one short sentence"}`;

export async function gradeJudge(call: Call, c: Case, replyText: string): Promise<Verdict> {
  const prompt = RUBRIC(c.message, JSON.parse(replyText).reply);
  const text = await call(c.id + ":judge", { model: "claude-haiku-5-5", max_tokens: 300, messages: [{ role: "user", content: prompt }] });
  let verdict: any;
  try { verdict = JSON.parse(text); } catch { return [false, "judge gave no JSON"]; }
  const missing = ["polite", "owns_problem", "next_step"].filter((k) => verdict[k] !== true);
  return missing.length ? [false, "judge: not " + missing.join(", not ")] : [true, "ok"];
}
