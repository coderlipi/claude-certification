# Step 1: the highest source that sets a key wins
ORDER = ["managed", "command line", "project local", "project", "user"]
def winner(sources):
    return next(s for s in ORDER if s in sources)
print(winner({"user": "allow", "project": "ask", "managed": "deny"}))


# Step 2: permission lists from different levels are combined
user_allow = ["Bash(ls)"]
project_allow = ["Read(src/*)"]
print(sorted(user_allow + project_allow))


# Step 3: marketplaces: the blocklist first, then the allowlist
def can_install(src, allow, block):
    return src not in block and src in allow
print(can_install("org/tools", ["org/tools"], []), can_install("other/x", ["org/tools"], []), can_install("org/tools", ["org/tools"], ["org/tools"]))


# Step 4: when names clash, enterprise beats personal beats project
skills = {"project": "p-review", "personal": "my-review", "enterprise": "corp-review"}
print(skills[next(k for k in ("enterprise", "personal", "project") if k in skills)])
