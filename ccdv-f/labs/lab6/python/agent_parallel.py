"""Lab 6 - one agent turn with two tool calls, both answered in ONE message."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from claude_client import get_client

# Step 1: the tool definition. The description tells Claude WHEN to use it.
TOOLS = [{
    "name": "lookup_order",
    "description": "Look up ONE order by its id, for example A-1001. Returns the "
                   "customer, item and status. Does not change anything.",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string", "description": "Order id like A-1001"}},
        "required": ["order_id"],
        "additionalProperties": False,
    },
}]
ORDERS = {"A-1001": "Alex ordered Blue kettle - shipped"}


# Step 2: the code that really runs the tool
def run_tool(name, tool_input):
    order_id = tool_input["order_id"].upper()
    if order_id not in ORDERS:
        return f"No order {order_id}. Call list_orders to see valid ids.", True
    return f"{order_id}: {ORDERS[order_id]}", False


client = get_client(str(Path(__file__).parent / "fixtures" / "parallel.json"))
messages = [{"role": "user", "content": "Check orders A-1001 and Z-9 for me."}]

# Step 3: ask Claude
reply = client.messages.create(model="claude-opus-5-5", max_tokens=16000, tools=TOOLS, messages=messages)
print("stop_reason:", reply.stop_reason)
calls = [b for b in reply.content if b.type == "tool_use"]
print("tool calls in this one turn:", len(calls))

# Step 4: run EVERY call and collect one tool_result per call
results = []
for call in calls:
    text, failed = run_tool(call.name, call.input)
    print(f"  {call.id} {call.name}({call.input['order_id']}) -> {text}  is_error={failed}")
    results.append({"type": "tool_result", "tool_use_id": call.id, "content": text, "is_error": failed})

# Step 5: send the answer back: the assistant turn, then ONE user message with all results
messages.append({"role": "assistant", "content": reply.content})
messages.append({"role": "user", "content": results})
final = client.messages.create(model="claude-opus-5-5", max_tokens=16000, tools=TOOLS, messages=messages)
print("user message holds", len(results), "tool_result blocks")
print("Claude says:", [b.text for b in final.content if b.type == "text"][0])
