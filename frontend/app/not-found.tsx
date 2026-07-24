import Link from "next/link";
import { ArrowLeft } from "lucide-react";

export default function NotFound() {
  return <main className="grid min-h-screen place-items-center p-6"><div className="text-center"><div className="text-7xl font-semibold text-gradient">404</div><h1 className="mt-3 text-2xl font-semibold">Screen not found</h1><p className="mt-2 text-[var(--muted)]">Return to EcoTensor AI Mission Control.</p><Link href="/console" className="mt-6 inline-flex items-center gap-2 rounded-xl border border-[var(--border-strong)] px-4 py-2.5"><ArrowLeft className="h-4 w-4" />Mission Control</Link></div></main>;
}
