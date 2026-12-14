"use client";

import { useEffect, useState } from "react";
import { getApiHealth, ApiHealthResponse } from "@/src/lib/api/health";
import { ApiError } from "@/src/lib/api/api-error";

export default function Home() {
  const [health, setHealth] = useState<ApiHealthResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function checkBackend() {
      try {
        const result = await getApiHealth();
        setHealth(result);
      } catch (err) {
        setError(
          err instanceof ApiError
            ? `${err.message} (HTTP ${err.status})`
            : "Unable to connect to the backend.",
        );
      } finally {
        setLoading(false);
      }
    }

    void checkBackend();
  }, []);

  return (
    <main className="flex min-h-screen items-center justify-center p-8">
      <div className="w-full max-w-lg rounded-xl border p-8 shadow-sm">
        <h1 className="text-2xl font-bold">Distribo AI</h1>
        <p className="mt-2 text-gray-500">Frontend and backend connectivity</p>

        <div className="mt-8">
          {loading && <p>Checking backend connection...</p>}

          {health && (
            <div className="rounded-lg bg-green-50 p-4 text-green-800">
              <p className="font-semibold">Backend connected</p>
              <p>{health.message}</p>
              <p>Version: {health.version}</p>
            </div>
          )}

          {error && (
            <div className="rounded-lg bg-red-50 p-4 text-red-800">
              <p className="font-semibold">Connection failed</p>
              <p>{error}</p>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
