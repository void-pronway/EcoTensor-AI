"use client";

import { AlertTriangle, RotateCcw } from "lucide-react";

export default function GlobalError({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <html lang="en"><body><main className="grid min-h-screen place-items-center p-6"><div className="glass max-w-lg rounded-3xl p-8 text-center"><AlertTriangle className="mx-auto mb-5 h-12 w-12 text-[var(--warning)]" /><h1 className="text-2xl font-semibold">The interface hit an unexpected error</h1><p className="mt-3 text-sm leading-6 text-[var(--muted)]">The simulator and backend have not been changed. Reload this interface state and try again.</p><button onClick={reset} className="mt-6 inline-flex items-center gap-2 rounded-xl bg-[var(--brand)] px-4 py-2.5 font-medium text-white"><RotateCcw className="h-4 w-4" />Try again</button></div></main></body></html>
  );
}
