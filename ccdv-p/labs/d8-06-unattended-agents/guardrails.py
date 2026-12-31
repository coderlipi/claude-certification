# Step 1: a budget guard, because spend can pass the cap
def stop(spent, cap):
    return spent >= cap
print(stop(1.9, 2.0), stop(2.1, 2.0))


# Step 2: a hook that denies a dangerous command
def hook(cmd):
    if "rm -rf" in cmd:
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "no deleting"}}
    return None
print(hook("rm -rf /data")["hookSpecificOutput"]["permissionDecision"], hook("ls"))


# Step 3: a stop hook can only keep the agent going so many times in a row
CAP = 8
continued = 0
while continued < CAP:
    continued += 1
print("continued", continued)


# Step 4: a kill switch for the scheduler
def scheduler_on(env):
    return env.get("CLAUDE_CODE_DISABLE_CRON") != "1"
print(scheduler_on({}), scheduler_on({"CLAUDE_CODE_DISABLE_CRON": "1"}))
