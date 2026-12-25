// This import makes the build fail if browser code ever imports this file.
import "server-only";

const AI_SERVICE_URL = process.env.AI_SERVICE_URL ?? "http://127.0.0.1:8000";

/** Calls the Python service. Only the Next.js server can use this. */
export async function callAiService<T>(path: string): Promise<T> {
  const reply = await fetch(`${AI_SERVICE_URL}${path}`, {
    cache: "no-store",
    signal: AbortSignal.timeout(10_000),
  });
  if (!reply.ok) throw new Error(`AI service answered ${reply.status}`);
  return reply.json() as Promise<T>;
}
