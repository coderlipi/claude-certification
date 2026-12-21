// Shared helper. LAB_MODE=fixture -> a fake fetch replays saved replies in order
// (the last one repeats). Each item is a normal reply, {_status,_headers,_body}, or {_sse}.
import Anthropic from "@anthropic-ai/sdk";
import { readFileSync } from "node:fs";

export function getClient(fixtures: string, maxRetries = 2) {
  if (process.env.LAB_MODE !== "fixture") return { client: new Anthropic({ maxRetries }), sent: [] as any[] };
  const replies = JSON.parse(readFileSync(fixtures, "utf-8"));
  const sent: any[] = [];
  let i = 0;
  const fakeFetch = async (_url: any, init: any) => {
    sent.push(JSON.parse(init?.body ?? "{}"));
    const item = replies[Math.min(i++, replies.length - 1)];
    if (item._sse) return new Response(item._sse, { status: 200, headers: { "content-type": "text/event-stream" } });
    if (item._status) {
      return new Response(JSON.stringify(item._body ?? {}), {
        status: item._status,
        headers: { "content-type": "application/json", ...(item._headers ?? {}) },
      });
    }
    return new Response(JSON.stringify(item), { status: 200, headers: { "content-type": "application/json" } });
  };
  const client = new Anthropic({ apiKey: "fixture-mode-not-a-real-key", fetch: fakeFetch as any, maxRetries });
  return { client, sent };
}
