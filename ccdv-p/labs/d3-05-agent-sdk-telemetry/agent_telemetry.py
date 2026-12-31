from urllib.parse import quote


# Step 1: check the settings you pass to the agent before you run it
def check(env):
    problems = []
    if env.get("CLAUDE_CODE_ENABLE_TELEMETRY") != "1":
        problems.append("telemetry is off")
    if not [k for k in env if k.endswith("_EXPORTER")]:
        problems.append("no exporter")
    if "console" in env.values():
        problems.append("console breaks the SDK")
    if "OTEL_TRACES_EXPORTER" in env and env.get("CLAUDE_CODE_ENHANCED_TELEMETRY_BETA") != "1":
        problems.append("traces need the beta flag")
    return problems or ["ok"]


GOOD = {"CLAUDE_CODE_ENABLE_TELEMETRY": "1", "OTEL_TRACES_EXPORTER": "otlp", "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA": "1"}
BAD = {"OTEL_TRACES_EXPORTER": "console"}
print("good:", check(GOOD))
print("bad:", len(check(BAD)), "problems")


# Step 2: tag the run, and percent-encode the values
attrs = "enduser.id=" + quote("anna smith,a=b") + ",tenant.id=" + quote("acme")
print(attrs)


# Step 3: a short job can end before the first export
def lost(job_seconds, interval):
    return job_seconds < interval


print("20 s job, 60 s metrics:", lost(20, 60))
print("after lowering to 1 s:", lost(20, 1))


# Step 4: export errors are silent unless you switch diagnostics on
def export(endpoint_ok, diag):
    if endpoint_ok:
        return "sent"
    return "error: endpoint unreachable" if diag else ""


print("silent:", repr(export(False, False)))
print("diag on:", export(False, True))
