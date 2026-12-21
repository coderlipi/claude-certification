"""The same guard as a Claude Agent SDK hook. Reference only: needs pip install claude-agent-sdk and a real key."""
import asyncio
from claude_agent_sdk import ClaudeAgentOptions, HookMatcher, query
from guard import check_tool_call


async def refund_guard(input_data, tool_use_id, context):
    allowed, reason = check_tool_call(input_data["tool_name"].split("__")[-1], input_data["tool_input"])
    if allowed:
        return {}
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": reason}}


options = ClaudeAgentOptions(
    max_turns=8,
    hooks={"PreToolUse": [HookMatcher(matcher="mcp__desk__process_refund", hooks=[refund_guard])]},
)
# async for message in query(prompt="Refund order 4521", options=options): print(message)
