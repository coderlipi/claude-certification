// Gives the lab a client. LAB_MODE=fixture replays saved replies: no key, no cost.
import Anthropic from "@anthropic-ai/sdk";
import { readFileSync } from "node:fs";

export function getClient(fixtures: string): Anthropic {
  if (process.env.LAB_MODE !== "fixture") return new Anthropic();
  const replies = JSON.parse(readFileSync(fixtures, "utf-8"));
  let i = 0;
  const fakeFetch = async () => {
    const item = replies[Math.min(i++, replies.length - 1)];
    return new Response(JSON.stringify(item), { status: 200, headers: { "content-type": "application/json" } });
  };
  return new Anthropic({ apiKey: "fixture-mode-not-a-real-key", fetch: fakeFetch as any });
}
