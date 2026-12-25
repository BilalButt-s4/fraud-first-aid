"use client"; // runs in the browser, because it loads data after opening

import { useEffect, useState } from "react";
import type { Health } from "@/lib/types";

export default function StatusPage() {
  const [health, setHealth] = useState<Health | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    // The browser only knows this address. It never calls Python or Ollama.
    fetch("/api/health")
      .then((reply) => (reply.ok ? reply.json() : Promise.reject()))
      .then(setHealth)
      .catch(() => setFailed(true));
  }, []);

  return (
    <>
      <h1>Service status</h1>
      {!health && !failed && <p>Checking…</p>}
      {failed && <p role="alert">The AI service is not running.</p>}
      {health && (
        <dl>
          <dt>AI service</dt>
          <dd>{health.api}</dd>
          <dt>Ollama</dt>
          <dd>{health.ollama}</dd>
          <dt>Model</dt>
          <dd>
            {health.model} ({health.model_ready ? "ready" : "not available"})
          </dd>
        </dl>
      )}
    </>
  );
}
