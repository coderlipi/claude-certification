from contextlib import contextmanager

# Step 1: a tiny tracer; spans are kept only after a provider is registered
SPANS, STACK, PROVIDER = [], [], {"on": False}


@contextmanager
def span(name, **attrs):
    record = {"name": name, "parent": STACK[-1] if STACK else None, "attrs": attrs}
    STACK.append(name)
    yield record
    STACK.pop()
    if PROVIDER["on"]:
        SPANS.append(record)


def create(conversation_id=None, tracing=True):
    if tracing:
        with span("anthropic.messages.create", **{"gen_ai.conversation.id": conversation_id}):
            pass
    return "reply"


create()
print("before register:", len(SPANS))
PROVIDER["on"] = True
create()
print("after register:", len(SPANS))


# Step 2: call inside your own span, and the SDK span nests under it
SPANS.clear()
with span("handle_ticket"):
    create("ticket-4821")
for s in SPANS:
    print(s["name"], "<-", s["parent"])


# Step 3: call outside your own span, and it becomes a separate root
SPANS.clear()
create("ticket-4821")
print("roots:", len([s for s in SPANS if s["parent"] is None]))


# Step 4: the conversation id is an attribute, and tracing can be switched off
print(SPANS[0]["attrs"]["gen_ai.conversation.id"])
SPANS.clear()
create("ticket-4821", tracing=False)
print("spans with tracing off:", len(SPANS))
