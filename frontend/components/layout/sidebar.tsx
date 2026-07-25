"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Activity, BrainCircuit, ClipboardCheck, Gauge, History, LayoutDashboard, Leaf, Settings, Thermometer, X } from "lucide-react";
import { Logo } from "@/components/layout/logo";
import { cn } from "@/lib/cn";

const navigation = [
  { href: "/console", label: "Mission Control", icon: LayoutDashboard },
  { href: "/console/cluster", label: "GPU Cluster", icon: Thermometer },
  { href: "/console/workloads", label: "Workloads", icon: Activity },
  { href: "/console/decisions", label: "Decision Center", icon: BrainCircuit },
  { href: "/console/impact", label: "Impact", icon: Leaf },
  { href: "/console/proof", label: "Proof & Baseline", icon: ClipboardCheck },
  { href: "/console/audit", label: "Audit Log", icon: History },
  { href: "/console/settings", label: "Settings", icon: Settings },
];

export function Sidebar({ open = false, onClose }: { open?: boolean; onClose?: () => void }) {
  const pathname = usePathname();
  return <aside className={cn("fixed inset-y-0 left-0 z-50 flex w-72 flex-col border-r border-[var(--border)] bg-[#06111f]/95 p-4 backdrop-blur-xl transition-transform lg:translate-x-0", open ? "translate-x-0" : "-translate-x-full")}><div className="flex h-16 items-center justify-between px-2"><Logo /><button className="rounded-lg p-2 text-[var(--muted)] lg:hidden" onClick={onClose} aria-label="Close navigation"><X className="h-5 w-5" /></button></div><div className="mt-5 rounded-2xl border border-[rgba(72,212,232,.18)] bg-[rgba(72,212,232,.055)] p-4"><div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-[.14em] text-[var(--cyan)]"><Gauge className="h-4 w-4" />Simulation mode</div><p className="mt-2 text-xs leading-5 text-[var(--muted)]">Synthetic telemetry. No physical GPU control is enabled.</p></div><nav className="mt-6 flex-1 space-y-1">{navigation.map((item) => { const active = item.href === "/console" ? pathname === item.href : pathname.startsWith(item.href); const Icon = item.icon; return <Link key={item.href} href={item.href} onClick={onClose} className={cn("group flex items-center gap-3 rounded-xl px-3 py-3 text-sm font-medium transition", active ? "bg-[rgba(47,127,211,.15)] text-white ring-1 ring-inset ring-[rgba(112,189,242,.18)]" : "text-[var(--muted)] hover:bg-white/[.04] hover:text-white")}><Icon className={cn("h-4.5 w-4.5", active ? "text-[var(--brand-bright)]" : "group-hover:text-[var(--brand-bright)]")} />{item.label}</Link>; })}</nav><div className="rounded-xl border border-[var(--border)] bg-white/[.025] p-3 text-xs leading-5 text-[var(--muted)]"><span className="font-semibold text-white">Sense → Score → Decide → Explain</span><br />Human review remains in control.</div></aside>;
}
