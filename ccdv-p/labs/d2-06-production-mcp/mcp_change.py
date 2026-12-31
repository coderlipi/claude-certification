# Step 1: every request names a protocol version; an unknown one gets the supported list back
SUPPORTED = ["2025-11-25", "2026-07-28"]


def handle(version):
    if version not in SUPPORTED:
        return {"error": "unsupported", "supported": SUPPORTED}
    return {"ok": version}


def pick(mine, theirs):
    common = [v for v in mine if v in theirs]
    return max(common) if common else None


reply = handle("2024-01-01")
print(reply["error"])
print("retry with:", pick(["2024-01-01", "2025-11-25"], reply["supported"]))


# Step 2: rename a field the safe way: accept both, never only the new one
def get_ticket_v2(args):
    tid = args.get("id", args.get("ticket_id"))
    return "ticket " + str(tid)


def get_ticket_renamed(args):
    return "ticket " + str(args["id"])


print(get_ticket_v2({"ticket_id": 4821}))
print(get_ticket_v2({"id": 4821}))
try:
    get_ticket_renamed({"ticket_id": 4821})
except KeyError as e:
    print("breaks:", e)


# Step 3: allow only the tools an agent needs, like a toolset allowlist
TOOLS = ["get_ticket", "refund", "delete_user"]


def allow(default, configs):
    return [t for t in TOOLS if configs.get(t, default)]


print(allow(False, {"get_ticket": True}))
print(allow(True, {"delete_user": False}))


# Step 4: test old calls against the new tool, and send a small share to v2
OLD_CALLS = [{"ticket_id": 1}, {"ticket_id": 2}]


def contract(fn):
    for c in OLD_CALLS:
        fn(c)
    return "ok"


print("v2 contract:", contract(get_ticket_v2))
canary = sum(1 for n in range(1, 101) if n % 20 == 0)
print("canary:", canary, "of 100")
