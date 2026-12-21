// Lab 5: a 30-case eval harness. Runs two prompt versions and compares them.
import { readFileSync, writeFileSync, appendFileSync, mkdirSync, rmSync } from "node:fs";
import { gradeSchema, gradeAction, gradeJudge, type Case, type Call } from "./graders.ts";
import { PROMPT_V1, PROMPT_V2 } from "./prompts.ts";

const FIX = new URL("../fixtures/", import.meta.url);
const OUT = new URL("../results-ts/", import.meta.url);
mkdirSync(OUT, { recursive: true });
const FIXTURE = process.env.LAB_MODE === "fixture";
const load = (name: string) => JSON.parse(readFileSync(new URL(name, FIX), "utf-8"));

// Step 1: load the 30 test cases
const cases: Case[] = load("testset.json");

// Step 2: one wrapper for every Claude call, so each call is logged
async function makeCaller(version: string): Promise<Call> {
  const fakeJudge = FIXTURE ? load(`judge_${version}.json`) : [];
  let n = 0;
  const client = FIXTURE ? null : new (await import("@anthropic-ai/sdk")).default();
  return async (label, params) => {
    const start = performance.now();
    let response: any;
    if (client) response = await (client as any).messages.create(params);
    else response = fakeJudge[Math.min(n++, fakeJudge.length - 1)];
    const record = { case: label, version, model: response.model, request_id: response._request_id ?? null,
      stop_reason: response.stop_reason, in: response.usage.input_tokens, out: response.usage.output_tokens,
      ms: Math.round(performance.now() - start) };
    appendFileSync(new URL("eval_log.jsonl", OUT), JSON.stringify(record) + "\n");
    return response.content.filter((b: any) => b.type === "text").map((b: any) => b.text).join("");
  };
}

// Step 3: get the support reply (saved reply in fixture mode, real call otherwise)
async function getReply(call: Call, version: string, prompt: string, c: Case): Promise<string> {
  if (FIXTURE) return load(`replies_${version}.json`)[c.id];
  return call(c.id, { model: "claude-sonnet-5-5", max_tokens: 500, system: prompt,
    messages: [{ role: "user", content: c.message || "(empty message)" }] });
}

// Step 4: grade one case: schema, then exact match, then the judge
async function gradeCase(call: Call, c: Case, reply: string): Promise<[boolean, string]> {
  const s = gradeSchema(reply);
  if (!s.ok) return [false, s.why];
  let [ok, why] = gradeAction(s.data!.action, c.expect_action);
  if (ok && c.judge) [ok, why] = await gradeJudge(call, c, reply);
  return [ok, why];
}

// Step 5: run all cases for one prompt version
type Results = Record<string, { pass: boolean; why: string }>;
async function runVersion(version: string, prompt: string): Promise<Results> {
  const call = await makeCaller(version);
  const results: Results = {};
  for (const c of cases) {
    const reply = await getReply(call, version, prompt, c);
    const [pass, why] = await gradeCase(call, c, reply);
    results[c.id] = { pass, why };
  }
  writeFileSync(new URL(`results_${version}.json`, OUT), JSON.stringify(results, null, 2));
  return results;
}

// Step 6: the report: pass rate per category, then what changed
function report(r1: Results, r2: Results): string[] {
  const cats = [...new Set(cases.map((c) => c.category))];
  const count = (r: Results, ids: string[]) => ids.filter((i) => r[i].pass).length;
  console.log("category".padEnd(14) + "v1".padStart(8) + "v2".padStart(8));
  for (const cat of cats) {
    const ids = cases.filter((c) => c.category === cat).map((c) => c.id);
    console.log(cat.padEnd(14) + `${count(r1, ids)}/${ids.length}`.padStart(8) + `${count(r2, ids)}/${ids.length}`.padStart(8));
  }
  const all = cases.map((c) => c.id), n = all.length, a = count(r1, all), b = count(r2, all);
  console.log("TOTAL".padEnd(14) + `${a}/${n}`.padStart(8) + `${b}/${n}`.padStart(8) + `   (${Math.round((a / n) * 100)}% -> ${Math.round((b / n) * 100)}%)`);
  const regressions = all.filter((i) => r1[i].pass && !r2[i].pass);
  const fixed = all.filter((i) => !r1[i].pass && r2[i].pass);
  console.log("\nREGRESSIONS (passed in v1, fail in v2):");
  for (const i of regressions) console.log(`  ${i}: ${r2[i].why}`);
  console.log("FIXED (failed in v1, pass in v2):", fixed.join(", ") || "none");
  return regressions;
}

rmSync(new URL("eval_log.jsonl", OUT), { force: true });
const r1 = await runVersion("v1", PROMPT_V1);
const r2 = await runVersion("v2", PROMPT_V2);
process.exit(report(r1, r2).length ? 1 : 0);
