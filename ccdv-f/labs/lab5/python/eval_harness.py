"""Lab 5: a 30-case eval harness. Runs two prompt versions and compares them."""
import json, os, sys, time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
from claude_client import get_client
from graders import grade_schema, grade_action, grade_judge
from prompts import PROMPT_V1, PROMPT_V2

FIX = HERE.parent / "fixtures"
OUT = HERE.parent / "results"; OUT.mkdir(exist_ok=True)
FIXTURE = os.environ.get("LAB_MODE") == "fixture"

# Step 1: load the 30 test cases
cases = json.loads((FIX / "testset.json").read_text(encoding="utf-8"))

# Step 2: one wrapper for every Claude call, so each call is logged
def make_caller(client, version):
    def call(label, **kwargs):
        start = time.perf_counter()
        response = client.messages.create(**kwargs)
        record = {"case": label, "version": version, "model": response.model,
                  "request_id": getattr(response, "_request_id", None),
                  "stop_reason": response.stop_reason, "in": response.usage.input_tokens,
                  "out": response.usage.output_tokens, "ms": round((time.perf_counter() - start) * 1000)}
        with open(OUT / "eval_log.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
        return response
    return call

# Step 3: get the support reply (saved reply in fixture mode, real call otherwise)
def get_reply(call, version, prompt, case):
    if FIXTURE:
        return json.loads((FIX / f"replies_{version}.json").read_text(encoding="utf-8"))[case["id"]]
    r = call(case["id"], model="claude-sonnet-5-5", max_tokens=500, system=prompt,
             messages=[{"role": "user", "content": case["message"] or "(empty message)"}])
    return "".join(b.text for b in r.content if b.type == "text")

# Step 4: grade one case: schema, then exact match, then the judge
def grade_case(call, case, reply):
    ok, why, data = grade_schema(reply)
    if ok:
        ok, why = grade_action(data, case["expect_action"])
    if ok and case["judge"]:
        ok, why = grade_judge(call, case, reply)
    return ok, why

# Step 5: run all cases for one prompt version
def run_version(version, prompt):
    client = get_client(fixtures=str(FIX / f"judge_{version}.json"))
    call = make_caller(client, version)
    results = {}
    for case in cases:
        reply = get_reply(call, version, prompt, case)
        ok, why = grade_case(call, case, reply)
        results[case["id"]] = {"pass": ok, "why": why}
    (OUT / f"results_{version}.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    return results

# Step 6: the report: pass rate per category, then what changed
def report(r1, r2):
    cats = list(dict.fromkeys(c["category"] for c in cases))
    print(f"{'category':<14}{'v1':>8}{'v2':>8}")
    for cat in cats:
        ids = [c["id"] for c in cases if c["category"] == cat]
        a = sum(r1[i]["pass"] for i in ids); b = sum(r2[i]["pass"] for i in ids)
        print(f"{cat:<14}{f'{a}/{len(ids)}':>8}{f'{b}/{len(ids)}':>8}")
    a = sum(v["pass"] for v in r1.values()); b = sum(v["pass"] for v in r2.values())
    n = len(cases)
    print(f"{'TOTAL':<14}{f'{a}/{n}':>8}{f'{b}/{n}':>8}   ({a/n:.0%} -> {b/n:.0%})")
    regressions = [i for i in r1 if r1[i]["pass"] and not r2[i]["pass"]]
    fixed = [i for i in r1 if not r1[i]["pass"] and r2[i]["pass"]]
    print("\nREGRESSIONS (passed in v1, fail in v2):")
    for i in regressions:
        print(f"  {i}: {r2[i]['why']}")
    print("FIXED (failed in v1, pass in v2):", ", ".join(fixed) or "none")
    return regressions

if __name__ == "__main__":
    (OUT / "eval_log.jsonl").unlink(missing_ok=True)
    r1 = run_version("v1", PROMPT_V1)
    r2 = run_version("v2", PROMPT_V2)
    regressions = report(r1, r2)
    sys.exit(1 if regressions else 0)
