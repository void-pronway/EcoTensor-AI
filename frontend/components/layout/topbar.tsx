"use client";

import { Menu, Radio, Wifi, WifiOff } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { useHealth, useSettings } from "@/lib/queries";

export function Topbar({ onOpenNavigation }: { onOpenNavigation: () => void }) {
  const health = useHealth();
  const settings = useSettings();
  const connected = health.isSuccess;
  return <header className="sticky top-0 z-30 flex h-16 items-center justify-between border-b border-[var(--border)] bg-[#050c16]/80 px-4 backdrop-blur-xl md:px-6"><div className="flex items-center gap-3"><button onClick={onOpenNavigation} className="rounded-lg border border-[var(--border)] p-2 text-[var(--muted)] lg:hidden" aria-label="Open navigation"><Menu className="h-5 w-5" /></button><div className="hidden items-center gap-2 text-xs text-[var(--muted)] sm:flex"><Radio className="h-4 w-4 text-[var(--cyan)]" /><span>Live simulator</span><span className="h-1 w-1 rounded-full bg-[var(--muted)]" /><span>2s refresh</span></div></div><div className="flex items-center gap-2"><Badge tone={connected ? "success" : "danger"}>{connected ? <Wifi className="h-3.5 w-3.5" /> : <WifiOff className="h-3.5 w-3.5" />}{connected ? "API connected" : "API offline"}</Badge><Badge tone="brand">{settings.data?.mode ?? "Balanced"} mode</Badge></div></header>;
}
