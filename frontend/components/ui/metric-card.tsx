import type { LucideIcon } from "lucide-react";
import { Card } from "@/components/ui/card";
import { cn } from "@/lib/cn";

export function MetricCard({ label, value, suffix, helper, icon: Icon, accent = "brand" }: { label: string; value: string | number; suffix?: string; helper?: string; icon: LucideIcon; accent?: "brand" | "cyan" | "success" | "warning" }) {
  const accents = { brand: "text-[var(--brand-bright)] bg-[rgba(47,127,211,.13)]", cyan: "text-[var(--cyan)] bg-[rgba(72,212,232,.11)]", success: "text-[var(--success)] bg-[rgba(53,212,154,.11)]", warning: "text-[var(--warning)] bg-[rgba(242,184,75,.11)]" };
  return <Card className="group relative overflow-hidden p-5 transition hover:-translate-y-0.5 hover:border-[var(--border-strong)]"><div className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-white/20 to-transparent opacity-0 transition group-hover:opacity-100" /><div className="flex items-start justify-between"><div><p className="text-xs font-semibold uppercase tracking-[.16em] text-[var(--muted)]">{label}</p><div className="mt-3 flex items-end gap-1"><span className="metric-number text-3xl font-semibold">{value}</span>{suffix && <span className="mb-1 text-sm text-[var(--muted)]">{suffix}</span>}</div>{helper && <p className="mt-2 text-xs text-[var(--muted)]">{helper}</p>}</div><div className={cn("grid h-10 w-10 place-items-center rounded-xl", accents[accent])}><Icon className="h-5 w-5" /></div></div></Card>;
}
