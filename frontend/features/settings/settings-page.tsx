"use client";

import { Activity, AlertTriangle, Database, Gauge, Leaf, RefreshCw, ShieldCheck, SlidersHorizontal, TimerReset, Zap } from "lucide-react";
import { useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { Modal } from "@/components/ui/modal";
import { PageHeader } from "@/components/ui/page-header";
import { ErrorState, LoadingPanel, WarningCallout } from "@/components/ui/state";
import { useHealth, useResetDemo, useSetMode, useSettings } from "@/lib/queries";
import type { OperatingMode } from "@/types/api";

const modeIcons = { Performance: Zap, Balanced: SlidersHorizontal, Eco: Leaf };

export function SettingsPage() {
  const settings = useSettings();
  const health = useHealth();
  const setMode = useSetMode();
  const resetDemo = useResetDemo();
  const [resetOpen, setResetOpen] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);

  if (settings.isError) return <div className="space-y-6"><PageHeader eyebrow="Policy and simulation" title="Settings" description="Choose the operating priority and inspect the prototype environment." /><ErrorState message={settings.error.message} retry={() => settings.refetch()} /></div>;

  function chooseMode(mode: OperatingMode) {
    setMode.mutate(mode, { onSuccess: () => setNotice(`${mode} mode is now active.`) });
  }

  function confirmReset() {
    resetDemo.mutate(true, { onSuccess: (result) => { setResetOpen(false); setNotice(result.message); } });
  }

  return <div className="space-y-8"><PageHeader eyebrow="Policy and simulation" title="Settings" description="Control the recommendation policy without changing the existing decision engine or physical infrastructure." />
    {notice && <div className="flex items-center gap-3 rounded-xl border border-[rgba(53,212,154,.25)] bg-[rgba(53,212,154,.08)] p-4 text-sm text-[#8be9c4]"><ShieldCheck className="h-4 w-4" />{notice}</div>}
    <div><div className="mb-4"><h2 className="text-lg font-semibold">Operating mode</h2><p className="mt-1 text-sm text-[var(--muted)]">Safety boundaries override every policy mode.</p></div>{settings.data ? <div className="grid gap-4 lg:grid-cols-3">{settings.data.available_modes.map((config) => { const Icon=modeIcons[config.mode]; const active=settings.data?.mode===config.mode; return <button key={config.mode} onClick={() => chooseMode(config.mode)} disabled={setMode.isPending} className={`glass relative rounded-2xl p-6 text-left transition hover:-translate-y-0.5 ${active ? "border-[var(--brand-bright)] shadow-[0_0_36px_rgba(77,156,230,.15)]" : "hover:border-[var(--border-strong)]"}`}><div className="flex items-start justify-between"><div className="grid h-11 w-11 place-items-center rounded-xl bg-[rgba(47,127,211,.12)] text-[var(--brand-bright)]"><Icon className="h-5 w-5" /></div>{active && <Badge tone="success">Active</Badge>}</div><h3 className="mt-6 text-xl font-semibold">{config.mode}</h3><p className="mt-3 min-h-12 text-sm leading-6 text-[var(--muted)]">{config.description}</p><div className="mt-5 space-y-3">{[{label:"Performance",value:config.performance_weight},{label:"Efficiency",value:config.efficiency_weight},{label:"Thermal",value:config.thermal_weight}].map((item) => <div key={item.label}><div className="mb-1.5 flex justify-between text-xs"><span className="text-[var(--muted)]">{item.label}</span><span>{Math.round(item.value*100)}%</span></div><div className="h-1.5 overflow-hidden rounded-full bg-white/[.06]"><div className="h-full rounded-full bg-gradient-to-r from-[var(--brand)] to-[var(--cyan)]" style={{width:`${item.value*100}%`}} /></div></div>)}</div><div className="mt-5 border-t border-[var(--border)] pt-4 text-xs text-[var(--muted)]">Optional delay: <span className={config.allow_delay ? "text-[var(--success)]" : "text-[var(--warning)]"}>{config.allow_delay ? "Allowed when safe" : "Disabled"}</span></div></button>; })}</div> : <LoadingPanel className="h-80" />}</div>

    <div className="grid gap-6 xl:grid-cols-2"><Card><CardHeader><div><p className="font-semibold">Simulation environment</p><p className="mt-1 text-xs text-[var(--muted)]">The frontend displays the current prototype boundary clearly.</p></div><Badge tone="warning">Prototype</Badge></CardHeader><CardContent className="space-y-3">{[{label:"Telemetry source",value:"Synthetic GPU telemetry",icon:Activity},{label:"Refresh interval",value:`${settings.data?.simulation.telemetry_refresh_seconds ?? 2} seconds`,icon:TimerReset},{label:"Decision persistence",value:settings.data?.simulation.persistence ?? "JSONL",icon:Database},{label:"Physical GPU control",value:settings.data?.simulation.real_gpu_control ? "Enabled" : "Disabled",icon:Gauge}].map((item) => { const Icon=item.icon; return <div key={item.label} className="flex items-center justify-between gap-4 rounded-xl bg-white/[.025] p-4"><div className="flex items-center gap-3"><Icon className="h-4 w-4 text-[var(--brand-bright)]" /><span className="text-sm text-[var(--muted)]">{item.label}</span></div><span className="text-right text-sm font-semibold">{item.value}</span></div>; })}<WarningCallout>The interface never claims to control real hardware. Production telemetry, authentication, infrastructure integrations, and durable multi-user storage remain roadmap work.</WarningCallout></CardContent></Card>

      <Card><CardHeader><div><p className="font-semibold">API readiness</p><p className="mt-1 text-xs text-[var(--muted)]">Browser-to-Python adapter status</p></div><Badge tone={health.isSuccess ? "success" : "danger"}>{health.isSuccess ? "Connected" : "Offline"}</Badge></CardHeader><CardContent>{health.data ? <div className="space-y-3"><div className="grid gap-3 sm:grid-cols-2">{[{label:"Service",value:health.data.service},{label:"Mode",value:health.data.operating_mode},{label:"Uptime",value:`${health.data.uptime_seconds}s`},{label:"Real GPU control",value:health.data.real_gpu_control ? "Yes" : "No"}].map((item) => <div key={item.label} className="rounded-xl bg-white/[.025] p-4"><p className="text-xs text-[var(--muted)]">{item.label}</p><p className="mt-1 text-sm font-semibold">{item.value}</p></div>)}</div><div className="rounded-xl border border-[var(--border)] p-4"><p className="text-sm font-semibold">Demo reset</p><p className="mt-2 text-xs leading-5 text-[var(--muted)]">Restore the initial GPU snapshot, workload assignments, Balanced mode, and API-specific operator events.</p><Button variant="danger" className="mt-4" onClick={() => setResetOpen(true)}><RefreshCw className="h-4 w-4" />Reset simulation</Button></div></div> : <div className="flex gap-3 rounded-xl border border-[rgba(240,107,120,.25)] bg-[rgba(240,107,120,.07)] p-4 text-sm text-[var(--danger)]"><AlertTriangle className="h-4 w-4" />Start FastAPI on port 8000 to manage settings.</div>}</CardContent></Card></div>

    <Card><CardHeader><div><p className="font-semibold">Safety hierarchy</p><p className="mt-1 text-xs text-[var(--muted)]">How policy and risk interact</p></div></CardHeader><CardContent><div className="grid gap-4 md:grid-cols-4">{[{n:"01",title:"Thermal safety",text:"High or critical thermal risk can force workload movement."},{n:"02",title:"Deadline safety",text:"Unsafe deadline risk blocks optional delay."},{n:"03",title:"Workload safety",text:"Real-time and high-priority jobs receive stronger protection."},{n:"04",title:"Mode preference",text:"Performance, Balanced, or Eco applies only after safety checks."}].map((item) => <div key={item.n} className="rounded-xl border border-[var(--border)] bg-white/[.02] p-5"><span className="text-xs font-semibold text-[var(--brand-bright)]">{item.n}</span><h3 className="mt-4 font-semibold">{item.title}</h3><p className="mt-2 text-sm leading-6 text-[var(--muted)]">{item.text}</p></div>)}</div></CardContent></Card>

    <Modal open={resetOpen} onClose={() => setResetOpen(false)} title="Reset the simulation?" description="This clears API-specific operator audit events and returns in-memory state to the initial demonstration snapshot. Existing project source files remain unchanged." footer={<><Button variant="ghost" onClick={() => setResetOpen(false)}>Cancel</Button><Button variant="danger" onClick={confirmReset} disabled={resetDemo.isPending}>{resetDemo.isPending ? "Resetting…" : "Reset simulation"}</Button></>} />
  </div>;
}
