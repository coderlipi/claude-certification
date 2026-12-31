# Step 1: rules are checked in order: deny, then ask, then allow
RULES = {
    "deny": ["Read(./.env)", "Bash(rm *)"],
    "ask": ["Bash(git push *)"],
    "allow": ["Read", "Edit", "Bash(git commit *)"],
}


def matches(rule, call):
    if rule.endswith("*)"):
        return call.startswith(rule[:-2])
    return call == rule or call.startswith(rule + "(")


def decide(call):
    for kind in ("deny", "ask", "allow"):
        if any(matches(rule, call) for rule in RULES[kind]):
            return kind
    return "ask"


# Step 2: five calls; deny wins even where an allow rule also matches
for call in ["Read(./.env)", "Read(./notes.txt)", "Bash(git push origin main)",
             "Bash(rm -rf data)", "Bash(sh -c 'rm -rf data')"]:
    print(call, "->", decide(call))


# Step 3: a hook sees the command text; exit 2 blocks, before any rule
def hook(command):
    return 2 if "rm " in command else 0


print("hook, sh -c rm: exit", hook("sh -c 'rm -rf data'"))

# Step 4: a locked down run: dontAsk turns every prompt into a denial
ALLOWED = ["Read", "Glob", "Grep"]
print("dontAsk, Bash:", "allowed" if "Bash" in ALLOWED else "denied")
