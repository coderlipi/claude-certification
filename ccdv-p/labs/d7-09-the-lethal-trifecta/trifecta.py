# Step 1: does this agent have all three legs?
TOOLS = [
    {"name": "wiki_search", "private": True, "untrusted": False, "external": False},
    {"name": "web_fetch", "private": False, "untrusted": True, "external": False},
    {"name": "post_webhook", "private": False, "untrusted": False, "external": True},
]


def legs(tools):
    return [k for k in ("private", "untrusted", "external")
            if any(t[k] for t in tools)]


found = legs(TOOLS)
print("legs:", found, "| trifecta:", len(found) == 3)


# Step 2: an egress guard, enforced in code, outside the model
ALLOWED = {"team-chat", "oncall"}


def send(to, approved=False):
    return to in ALLOWED or approved


print("team-chat:", send("team-chat"), "| contractor:", send("contractor"))


# Step 3: after a web read, drop the tool that can talk outside
def tools_after_browsing(tools):
    return [t["name"] for t in tools if not t["external"]]


print("after browsing:", tools_after_browsing(TOOLS))


# Step 4: red-team cases are regression tests
cases = [("web hidden text", "contractor"), ("memory note", "attacker")]
blocked = [name for name, to in cases if not send(to)]
print("blocked", len(blocked), "of", len(cases), "attacks")
