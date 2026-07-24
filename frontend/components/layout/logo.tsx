import Image from "next/image";
import Link from "next/link";
import { cn } from "@/lib/cn";

export function Logo({ compact = false, className }: { compact?: boolean; className?: string }) {
  return <Link href="/" className={cn("inline-flex items-center gap-3", className)}><span className="relative grid h-10 w-10 place-items-center overflow-hidden rounded-xl border border-[var(--border-strong)] bg-[#071525]"><Image src="/ecotensor-logo-v2.png" alt="EcoTensor AI" width={40} height={40} className="h-8 w-8 object-contain" priority /></span>{!compact && <span><span className="block text-sm font-semibold tracking-wide text-white">EcoTensor AI</span><span className="block text-[10px] uppercase tracking-[.18em] text-[var(--muted)]">Decision Intelligence</span></span>}</Link>;
}
