import { callAiService } from "@/lib/ai-service";
import type { Health } from "@/lib/types";

export const dynamic = "force-dynamic";

export async function GET() {
  try {
    return Response.json(await callAiService<Health>("/health"));
  } catch {
    // 502 means "I am fine, but the server behind me is not".
    return Response.json({ code: "AI_SERVICE_DOWN" }, { status: 502 });
  }
}
