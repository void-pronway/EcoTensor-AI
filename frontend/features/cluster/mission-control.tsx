"use client";

import Link from "next/link";
import { Activity, ArrowRight, BrainCircuit, Cpu, Leaf, Power, ShieldCheck, Thermometer } from "lucide-react";
import { TelemetryTrend } from "@/components/charts/telemetry-trend";
import { Badge, RiskBadge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { EcoScore } from "@/components/ui/eco-score";
import { GpuCard } from "@/components/ui/gpu-card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { ErrorState, LoadingCards, LoadingPanel } from "@/components/ui/state";
import { useCluster, useDecisionOverview, useSettings, useTelemetryHistory } from "@/lib/queries";
import { formatNumber } from "@/lib/format";

export function MissionControl() {
  const cluster = useCluster(true);
  const settings = useSettings();
  const history = useTelemetryHistory();
  const overview = useDecisionOverview(settings.data?.mode);

  if (cluster.isError) return <div className="space-y-6"><PageHeader eyebrow="Operator console" title="Mission Control" description="Live cluster intelligence and the highest-priority decision at a glance." /><ErrorState message={cluster.error.message} retry={() => cluster.refetch()} /></div>;

  const summary = cluster.data?.summary;
  const recommendation = overview.data?.items.find((item) => item.workload.workload_id === "NOVA-001") ?? overview.data?.items[0];

  return <div className="space-y-6 md:space-y-8">
    <PageHeader eyebrow="Operator console" title="Mission Control" description="Understand cluster health, workload pressure, and the next safest action in seconds." actions={<Link href="/console/decisions"><Button>Open Decision Center <ArrowRight className="h-4 w-4" /></Button></Link>} />
    {!summary ? <LoadingCards /> : <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><MetricCard label="Cluster health" value={summary.cluster_health} helper={`${summary.thermal_headroom_celsius}°C thermal headroom`} icon={ShieldCheck} accent={summary.cluster_health === "Healthy" ? "success" : "warning"} /><MetricCard label="Average utilization" value={formatNumber(summary.average_utilization)} suffix="%" helper={`${summary.active_gpus} active · ${summary.idle_gpus} idle`} icon={Activity} accent="cyan" /><MetricCard label="Total power" value={formatNumber(summary.total_power_usage, 0)} suffix="W" helper="Live synthetic cluster draw" icon={Power} accent="brand" /><MetricCard label="Hottest GPU" value={summary.hottest_gpu_temperature} suffix="°C" helper={summary.hottest_gpu_id} icon={Thermometer} accent={summary.hottest_gpu_temperature >= 75 ? "warning" : "success"} /></div>}

    <div className="grid gap-6 xl:grid-cols-[1.15fr_.85fr]">
      <Card className="overflow-hidden"><CardHeader><div><p className="text-sm font-semibold">Cluster signal</p><p className="mt-1 text-xs text-[var(--muted)]">Power trend from the two-second simulation loop</p></div><Badge tone="success"><span className="h-1.5 w-1.5 rounded-full bg-[var(--success)] animate-pulse" />Live</Badge></CardHeader><CardContent>{history.data ? <TelemetryTrend data={history.data.items} metric="total_power_usage" label="Total power" unit=" W" /> : <LoadingPanel className="h-64" />}</CardContent></Card>

      <Card className="relative overflow-hidden"><div className="absolute right-0 top-0 h-40 w-40 rounded-full bg-[rgba(47,127,211,.12)] blur-3xl" /><CardHeader><div><p className="text-sm font-semibold">AI recommendation</p><p className="mt-1 text-xs text-[var(--muted)]">Highest-priority demonstration decision</p></div>{recommendation && <RiskBadge risk={recommendation.decision.risks.overall_risk} />}</CardHeader><CardContent>{recommendation ? <div><div className="flex flex-col items-center gap-5 sm:flex-row"><EcoScore score={recommendation.decision.ecoscore} rating={recommendation.decision.rating} size="small" /><div className="flex-1"><p className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--brand-bright)]">{recommendation.workload.name}</p><h3 className="mt-2 text-2xl font-semibold">{recommendation.decision.action}</h3><p className="mt-2 text-sm leading-6 text-[var(--muted)]">{recommendation.decision.explanation}</p></div></div><div className="mt-5 grid grid-cols-2 gap-3"><div className="rounded-xl bg-white/[.03] p-3"><p className="text-xs text-[var(--muted)]">Selected GPU</p><p className="mt-1 font-semibold">{recommendation.selected_gpu.gpu_id}</p></div><div className="rounded-xl bg-white/[.03] p-3"><p className="text-xs text-[var(--muted)]">Placement</p><p className="mt-1 font-semibold text-[var(--success)]">{recommendation.placement.placement_safe ? "Safe" : "Review required"}</p></div></div><Link href={`/console/decisions?workload=${recommendation.workload.workload_id}`} className="mt-5 block"><Button variant="secondary" className="w-full">Review recommendation <ArrowRight className="h-4 w-4" /></Button></Link></div> : <LoadingPanel className="h-64" />}</CardContent></Card>
    </div>

    <div className="grid gap-6 xl:grid-cols-[1fr_22rem]">
      <div><div className="mb-4 flex items-center justify-between"><div><h2 className="text-lg font-semibold">GPU fleet</h2><p className="mt-1 text-sm text-[var(--muted)]">Live thermal, utilization, power, and allocation state</p></div><Link href="/console/cluster" className="text-sm font-semibold text-[var(--brand-bright)]">Open cluster view</Link></div>{cluster.data ? <div className="grid gap-4 sm:grid-cols-2 2xl:grid-cols-4">{cluster.data.telemetry.map((gpu) => <GpuCard key={gpu.gpu_id} gpu={gpu} />)}</div> : <LoadingCards />}</div>
      <Card><CardHeader><div><p className="text-sm font-semibold">Decision model</p><p className="mt-1 text-xs text-[var(--muted)]">Current operating policy</p></div><Badge tone="brand">{settings.data?.mode ?? "Balanced"}</Badge></CardHeader><CardContent className="space-y-4">{[{label:"Sense",text:"GPU telemetry + workload context",icon:Cpu},{label:"Score",text:"Risk analysis + EcoScore",icon:Activity},{label:"Decide",text:"Safe placement + action",icon:BrainCircuit},{label:"Explain",text:"Operator-readable reasoning",icon:Leaf}].map((step,index) => { const Icon=step.icon; return <div key={step.label} className="flex gap-3"><div className="grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-[rgba(47,127,211,.11)] text-[var(--brand-bright)]"><Icon className="h-4 w-4" /></div><div><p className="text-sm font-semibold">{index+1}. {step.label}</p><p className="mt-0.5 text-xs leading-5 text-[var(--muted)]">{step.text}</p></div></div>; })}</CardContent></Card>
    </div>
  </div>;
}
