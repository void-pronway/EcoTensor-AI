"use client";

import { Activity, Cpu, Pause, Play, Power, Thermometer } from "lucide-react";
import { useState } from "react";
import { TelemetryTrend } from "@/components/charts/telemetry-trend";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { GpuCard } from "@/components/ui/gpu-card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { ErrorState, LoadingCards, LoadingPanel } from "@/components/ui/state";
import { useCluster, useTelemetryHistory } from "@/lib/queries";
import { formatNumber } from "@/lib/format";

export function ClusterPage() {
  const [live, setLive] = useState(true);
  const cluster = useCluster(live);
  const history = useTelemetryHistory();
  if (cluster.isError) return <div className="space-y-6"><PageHeader eyebrow="Infrastructure" title="GPU Cluster" description="Live synthetic telemetry and thermal awareness across every GPU block." /><ErrorState message={cluster.error.message} retry={() => cluster.refetch()} /></div>;
  const s = cluster.data?.summary;
  return <div className="space-y-8"><PageHeader eyebrow="Infrastructure" title="GPU Cluster" description="Track thermal state, utilization, power draw, idle opportunity, and current allocation in one operational view." actions={<Button variant="secondary" onClick={() => setLive(!live)}>{live ? <Pause className="h-4 w-4" /> : <Play className="h-4 w-4" />}{live ? "Pause live updates" : "Resume live updates"}</Button>} />
    {s ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><MetricCard label="GPU inventory" value={s.total_gpus} helper={`${s.active_gpus} active · ${s.idle_gpus} idle`} icon={Cpu} /><MetricCard label="Avg temperature" value={formatNumber(s.average_temperature)} suffix="°C" helper={`${s.hottest_gpu_id} hottest at ${s.hottest_gpu_temperature}°C`} icon={Thermometer} accent={s.hottest_gpu_temperature >= 75 ? "warning" : "success"} /><MetricCard label="Avg utilization" value={formatNumber(s.average_utilization)} suffix="%" helper="Across all GPU blocks" icon={Activity} accent="cyan" /><MetricCard label="Power demand" value={formatNumber(s.total_power_usage,0)} suffix="W" helper="Synthetic real-time draw" icon={Power} accent="brand" /></div> : <LoadingCards />}
    <div><div className="mb-4 flex items-center justify-between"><div><h2 className="text-lg font-semibold">GPU topology</h2><p className="mt-1 text-sm text-[var(--muted)]">Each block updates independently while preserving its workload state.</p></div><Badge tone={live ? "success" : "warning"}>{live ? "Live · 2 seconds" : "Updates paused"}</Badge></div>{cluster.data ? <div className="grid gap-4 md:grid-cols-2 2xl:grid-cols-4">{cluster.data.telemetry.map((gpu) => <GpuCard key={gpu.gpu_id} gpu={gpu} />)}</div> : <LoadingCards />}</div>
    <div className="grid gap-6 xl:grid-cols-2"><Card><CardHeader><div><p className="font-semibold">Temperature trend</p><p className="mt-1 text-xs text-[var(--muted)]">Cluster average temperature over recent cycles</p></div></CardHeader><CardContent>{history.data ? <TelemetryTrend data={history.data.items} metric="average_temperature" label="Average temperature" unit="°C" /> : <LoadingPanel className="h-64" />}</CardContent></Card><Card><CardHeader><div><p className="font-semibold">Utilization trend</p><p className="mt-1 text-xs text-[var(--muted)]">Average useful GPU activity across the fleet</p></div></CardHeader><CardContent>{history.data ? <TelemetryTrend data={history.data.items} metric="average_utilization" label="Average utilization" unit="%" /> : <LoadingPanel className="h-64" />}</CardContent></Card></div>
    <Card><CardHeader><div><p className="font-semibold">Operational thresholds</p><p className="mt-1 text-xs text-[var(--muted)]">The existing backend classification remains the source of truth.</p></div></CardHeader><CardContent><div className="grid gap-4 md:grid-cols-4">{[{label:"Low",range:"Below 60°C",detail:"Normal thermal state",tone:"text-[var(--success)]"},{label:"Medium",range:"60–74°C",detail:"Monitor placement",tone:"text-[var(--warning)]"},{label:"High",range:"75–84°C",detail:"Move workload",tone:"text-[var(--danger)]"},{label:"Critical",range:"85°C and above",detail:"Safety override",tone:"text-[var(--critical)]"}].map((item)=><div key={item.label} className="rounded-xl border border-[var(--border)] bg-white/[.025] p-4"><p className={`font-semibold ${item.tone}`}>{item.label}</p><p className="mt-2 text-sm text-white">{item.range}</p><p className="mt-1 text-xs text-[var(--muted)]">{item.detail}</p></div>)}</div></CardContent></Card>
  </div>;
}
