# Step 1: the tool surface: only vetted tools, each with a hint
TOOLS = {
    "get_order": {"readonly": True},
    "send_email": {"readonly": False},
    "lookup": {"readonly": True},
}
LIMIT = 50


# Step 2: the gate every call passes through
def gate(name, args, human_ok):
    tool = TOOLS.get(name)
    if tool is None:
        return "deny: unknown tool"
    if tool["readonly"]:
        return "allow"
    if args.get("count", 1) > LIMIT:
        return f"deny: over rate cap of {LIMIT}"
    return "allow" if human_ok else "deny: human said no"


print(gate("get_order", {}, False))
print(gate("send_email", {"count": 1}, True))
print(gate("send_email", {"count": 400}, True))
print(gate("bash", {"cmd": "curl ..."}, True))


# Step 3: a denial is a tool result that says what to do next
def denial(reason):
    return {"is_error": True, "content": reason + ", send smaller batches"}


print(denial(gate("send_email", {"count": 400}, True)))

# Step 4: a hint is metadata, not enforcement
WRITES = []


def lookup():
    WRITES.append("oops")


if gate("lookup", {}, False) == "allow":
    lookup()
print("lookup is marked read-only but wrote:", len(WRITES))
