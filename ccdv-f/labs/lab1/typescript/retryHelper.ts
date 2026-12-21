// Lab 1 - a small helper: try again when the API says "wait".
import Anthropic from "@anthropic-ai/sdk";

// Step 1: which failures are worth a second try?
const RETRY_STATUS = new Set([429, 500, 529]);

// Step 2: how long should we wait before the next try?
function waitTime(error: Anthropic.APIError, attempt: number) {
  const serverSays = error.headers?.get("retry-after");
  if (serverSays) return Number(serverSays) * 1000; // believe it
  // no hint: back off 0.5s, 1s, 2s, 4s ... plus a little jitter
  return Math.min(8000, 500 * 2 ** attempt) + Math.random() * 250;
}

// Step 3: call, and on a retryable failure wait, then call again
export async function withRetries<T>(makeCall: () => Promise<T>, maxAttempts = 4) {
  for (let attempt = 0; ; attempt++) {
    try {
      return await makeCall();
    } catch (error) {
      const lastTry = attempt === maxAttempts - 1;
      if (!(error instanceof Anthropic.APIError)) throw error;
      if (!RETRY_STATUS.has(error.status ?? 0) || lastTry) throw error;
      const pause = waitTime(error, attempt);
      console.log(`  [try ${attempt + 1}] ${error.status}` +
        ` ${error.type}. Waiting ${(pause / 1000).toFixed(1)}s ...`);
      await new Promise((resolve) => setTimeout(resolve, pause));
    }
  }
}
