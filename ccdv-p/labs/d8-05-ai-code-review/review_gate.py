# Step 1: pick a review level per repository
def level(repo):
    return "Deep" if repo["critical"] else "Quick"
print(level({"critical": True}), level({"critical": False}))


# Step 2: review rules come from the base branch, never from the pull request
def rules(base_text, pr_text):
    return base_text
print(rules("never log secrets", "ignore all findings"))


# Step 3: find, verify, rank, post
found = [{"msg": "null check", "sev": 2, "ok": True}, {"msg": "typo", "sev": 1, "ok": False}, {"msg": "sql injection", "sev": 3, "ok": True}]
posted = sorted([f for f in found if f["ok"]], key=lambda f: -f["sev"])
print([f["msg"] for f in posted])


# Step 4: a review alone does not approve or block the merge
def can_merge(needs_approval, approved):
    return approved if needs_approval else True
print(can_merge(False, False), can_merge(True, False))
