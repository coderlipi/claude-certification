# Lab 1 - Support Desk chat: history, streaming, retries, structure.
import os

import anthropic
from pydantic import BaseModel

from claude_client import get_client
from retry_helper import with_retries

MODEL = "claude-opus-5-5"
SYSTEM = ("You are a friendly support agent for an online shop. "
          "Keep answers short.")

# Step 1: a client that shows every failure (SDK retries off)
base = get_client(os.environ.get("LAB_FIXTURE", "fixtures/lab1.json"))
client = base.with_options(max_retries=0)

# Step 2: the conversation lives in OUR list. The API forgets.
history = []


def ask(text):
    history.append({"role": "user", "content": text})
    print(f"Customer: {text}")

    # Step 3: stream the reply, and retry it all if it fails
    def call():
        with client.messages.stream(
            model=MODEL, max_tokens=1024,
            system=SYSTEM, messages=history,
        ) as stream:
            print("Agent: ", end="")
            for piece in stream.text_stream:
                print(piece, end="", flush=True)
            return stream.get_final_message()

    reply = with_retries(call)
    print()

    # Step 4: read stop_reason before trusting the reply
    if reply.stop_reason != "end_turn":
        print(f"  (stopped early: {reply.stop_reason})")
    texts = [b.text for b in reply.content if b.type == "text"]
    history.append({"role": "assistant", "content": "".join(texts)})


# Step 5: the shape of the final answer, as a class
class TicketSummary(BaseModel):
    status: str
    refund_eligible: bool
    next_step: str
    message_to_customer: str


def summarize():
    ask_for = {"role": "user", "content": "Summarize this ticket."}
    result = with_retries(
        lambda: client.messages.parse(
            model=MODEL, max_tokens=1024, system=SYSTEM,
            messages=history + [ask_for],
            output_format=TicketSummary,
        )
    )
    if result.stop_reason != "end_turn":
        raise RuntimeError(f"No clean summary: {result.stop_reason}")
    return result.parsed_output


# Step 6: run the whole chat
try:
    ask("Hi, where is my order 4521?")
    ask("Great. Can I return it for a refund?")
    ticket = summarize()
    print("Ticket:", ticket.model_dump())
except anthropic.APIStatusError as error:
    print(f"Giving up: {error.status_code} {error.type}.")
    print("Tell the customer we are busy.")
sent = base.sent
print("Requests sent:", len(sent))
print("Messages in last request:", len(sent[-1]["messages"]))
