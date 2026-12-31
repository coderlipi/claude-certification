# Step 1: who may trigger the action
ALLOWED_BOTS = []
def may_run(actor):
    if actor["bot"]:
        return actor["name"] in ALLOWED_BOTS
    return actor["write"]
print(may_run({"name": "dev", "bot": False, "write": True}), may_run({"name": "stranger", "bot": False, "write": False}), may_run({"name": "helper-app", "bot": True, "write": True}))


# Step 2: pull requests from forks are skipped unless you opt in
def runs_for(pr, allow_fork_prs=False):
    return not pr["fork"] or allow_fork_prs
print(runs_for({"fork": True}), runs_for({"fork": True}, True))


# Step 3: find the dangerous trigger and checkout pair
def risky(wf):
    return wf["on"] in ("pull_request_target", "workflow_run") and "head" in wf["checkout_ref"]
print(risky({"on": "pull_request_target", "checkout_ref": "pull_request.head.sha"}), risky({"on": "pull_request", "checkout_ref": ""}))


# Step 4: code-running commands are denied for authors without write access
RUNS_CODE = {"npm", "pytest", "python", "bash"}
def allowed_cmd(cmd, author_write):
    return author_write or cmd not in RUNS_CODE
print(allowed_cmd("pytest", False), allowed_cmd("grep", False))
