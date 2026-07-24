import { cn } from "@/lib/cn";
import type { RiskLevel } from "@/types/api";

export function Badge({ children, className, tone = "neutral" }: { children: React.ReactNode; className?: string; tone?: "neutral" | "brand" | "success" | "warning" | "danger" }) {
  const tones = {
    neutral: "border-white/10 bg-white/[.045] text-[var(--muted)]",
    brand: "border-[rgba(112,189,242,.25)] bg-[rgba(47,127,211,.12)] text-[#9dd5ff]",
    success: "border-[rgba(53,212,154,.25)] bg-[rgba(53,212,154,.1)] text-[#7be6bd]",
    warning: "border-[rgba(242,184,75,.3)] bg-[rgba(242,184,75,.1)] text-[#ffd279]",
    danger: "border-[rgba(240,107,120,.3)] bg-[rgba(240,107,120,.1)] text-[#ff9aa5]",
  };
  return <span className={cn("inline-flex items-center gap-1.5 rounded-full border px-2.5 py-1 text-xs font-semibold", tones[tone], className)}>{children}</span>;
}

export function RiskBadge({ risk }: { risk: RiskLevel | string }) {
  const tone = risk === "Low" ? "success" : risk === "Medium" ? "warning" : "danger";
  return <Badge tone={tone}>{risk}</Badge>;
}
