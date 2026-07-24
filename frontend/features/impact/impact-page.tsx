"use client";

import { useQuery } from "@tanstack/react-query";
import { Coins, Gauge, Leaf, Power, Thermometer, TrendingDown } from "lucide-react";
import { useMemo, useState } from "react";
import { ImpactComparisonChart } from "@/components/charts/impact-chart";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { ErrorState, LoadingCards, LoadingPanel, WarningCallout } from "@/components/ui/state";
import { api } from "@/lib/api";
import { formatNumber } from "@/lib/format";

export function ImpactPage() {
  const [duration, setDuration] = useState(60);
  const [rate, setRate] = useState(12);
  const [runsPerDay, setRunsPerDay] = useState(24);
  const impact = useQuery({ queryKey: ["impact", duration, rate], queryFn: () => api.impact(duration, rate) });
  const projection = useMemo(() => {
    if (!impact.data) return null;
    const factor = runsPerDay * 30;
    return {
      energy: impact.data.impact.energy_saved_kwh * factor,
      cost: impact.data.impact.cost_saved * factor,
    };
  }, [impact.data, runsPerDay]);

  if (impact.isError) return <div className="space-y-6"><PageHeader eyebrow="Impact intelligence" title="Before vs. After" description="Translate an infrastructure decision into simulated power, energy, cost, and thermal outcomes." /><ErrorState message={impact.error.message} retry={() => impact.refetch()} /></div>;
  const data = impact.data;
  return <div className="space-y-8"><PageHeader eyebrow="Impact intelligence" title="Before vs. After" description="Explore the estimated operational effect of moving a workload from a high-power baseline GPU to a more efficient placement." />
    <Card><CardContent className="grid gap-6 p-5 lg:grid-cols-3"><label><span className="text-xs font-semibold uppercase tracking-[.12em] text-[var(--muted)]">Evaluation duration</span><div className="mt-3 flex items-center gap-4"><input type="range" min="15" max="480" step="15" value={duration} onChange={(event) => setDuration(Number(event.target.value))} className="w-full accent-[#4d9ce6]" /><span className="w-20 rounded-lg bg-white/[.04] px-3 py-2 text-center text-sm font-semibold">{duration} min</span></div></label><label><span className="text-xs font-semibold uppercase tracking-[.12em] text-[var(--muted)]">Electricity rate</span><div className="mt-3 flex items-center gap-3"><span className="text-[var(--muted)]">৳</span><input type="number" min="0" step="0.5" value={rate} onChange={(event) => setRate(Number(event.target.value))} className="h-11 w-full rounded-xl border border-[var(--border)] bg-white/[.025] px-3 outline-none focus:border-[var(--brand)]" /><span className="whitespace-nowrap text-sm text-[var(--muted)]">per kWh</span></div></label><label><span className="text-xs font-semibold uppercase tracking-[.12em] text-[var(--muted)]">Monthly projection</span><div className="mt-3 flex items-center gap-4"><input type="range" min="1" max="100" value={runsPerDay} onChange={(event) => setRunsPerDay(Number(event.target.value))} className="w-full accent-[#48d4e8]" /><span className="w-24 rounded-lg bg-white/[.04] px-3 py-2 text-center text-sm font-semibold">{runsPerDay}/day</span></div></label></CardContent></Card>

    {!data ? <LoadingCards /> : <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><MetricCard label="Power reduction" value={formatNumber(data.impact.power_reduction_watts,0)} suffix="W" helper={`${data.impact.power_reduction_percent}% lower`} icon={TrendingDown} accent="success" /><MetricCard label="Energy saved" value={formatNumber(data.impact.energy_saved_kwh,4)} suffix="kWh" helper={`Across ${data.impact.duration_minutes} minutes`} icon={Leaf} accent="success" /><MetricCard label="Cost saved" value={`${data.currency_symbol}${formatNumber(data.impact.cost_saved,2)}`} helper={`${data.currency_symbol}${rate} per kWh`} icon={Coins} accent="brand" /><MetricCard label="Thermal improvement" value={formatNumber(data.impact.temperature_improvement_celsius)} suffix="°C" helper="Lower simulated temperature" icon={Thermometer} accent="cyan" /></div>}

    <div className="grid gap-6 xl:grid-cols-[1.15fr_.85fr]">{data ? <Card><CardHeader><div><p className="font-semibold">Operational comparison</p><p className="mt-1 text-xs text-[var(--muted)]">Baseline GPU-1 versus optimized GPU-3</p></div><Badge tone="success">Simulated improvement</Badge></CardHeader><CardContent><ImpactComparisonChart baselinePower={data.baseline_gpu.power_usage} optimizedPower={data.optimized_gpu.power_usage} baselineTemp={data.baseline_gpu.temperature} optimizedTemp={data.optimized_gpu.temperature} /><div className="mt-4 grid gap-3 md:grid-cols-2">{[{title:"Baseline",gpu:data.baseline_gpu,tone:"border-[rgba(240,107,120,.24)]"},{title:"Optimized",gpu:data.optimized_gpu,tone:"border-[rgba(53,212,154,.24)]"}].map((item) => <div key={item.title} className={`rounded-xl border ${item.tone} bg-white/[.025] p-4`}><div className="flex items-center justify-between"><p className="font-semibold">{item.title}</p><Badge tone={item.title === "Optimized" ? "success" : "danger"}>{item.gpu.gpu_id}</Badge></div><div className="mt-4 grid grid-cols-3 gap-2 text-center"><div><p className="metric-number text-xl font-semibold">{item.gpu.power_usage}</p><p className="mt-1 text-[10px] uppercase tracking-[.1em] text-[var(--muted)]">Watts</p></div><div><p className="metric-number text-xl font-semibold">{item.gpu.temperature}°</p><p className="mt-1 text-[10px] uppercase tracking-[.1em] text-[var(--muted)]">Celsius</p></div><div><p className="metric-number text-xl font-semibold">{item.gpu.utilization}%</p><p className="mt-1 text-[10px] uppercase tracking-[.1em] text-[var(--muted)]">Utilization</p></div></div></div>)}</div></CardContent></Card> : <LoadingPanel className="h-[31rem]" />}
      <Card><CardHeader><div><p className="font-semibold">30-day projection</p><p className="mt-1 text-xs text-[var(--muted)]">Illustrative repetition of this simulation</p></div><Gauge className="h-5 w-5 text-[var(--brand-bright)]" /></CardHeader><CardContent>{projection && data ? <div className="space-y-5"><div className="rounded-2xl border border-[rgba(53,212,154,.22)] bg-[rgba(53,212,154,.06)] p-5"><p className="text-xs uppercase tracking-[.14em] text-[var(--success)]">Projected energy reduction</p><p className="metric-number mt-2 text-4xl font-semibold">{formatNumber(projection.energy,2)} <span className="text-base font-normal text-[var(--muted)]">kWh</span></p></div><div className="rounded-2xl border border-[rgba(112,189,242,.22)] bg-[rgba(47,127,211,.06)] p-5"><p className="text-xs uppercase tracking-[.14em] text-[var(--brand-bright)]">Projected cost reduction</p><p className="metric-number mt-2 text-4xl font-semibold">{data.currency_symbol}{formatNumber(projection.cost,2)}</p></div><div className="grid grid-cols-2 gap-3"><div className="rounded-xl bg-white/[.03] p-4"><Power className="h-4 w-4 text-[var(--warning)]" /><p className="mt-3 text-xs text-[var(--muted)]">Simulations</p><p className="mt-1 font-semibold">{formatNumber(runsPerDay*30,0)}</p></div><div className="rounded-xl bg-white/[.03] p-4"><Leaf className="h-4 w-4 text-[var(--success)]" /><p className="mt-3 text-xs text-[var(--muted)]">Runs per day</p><p className="mt-1 font-semibold">{runsPerDay}</p></div></div><WarningCallout>These values are simulation estimates, not measured production savings. They depend on the selected duration, electricity rate, and repetition assumption.</WarningCallout></div> : <LoadingPanel className="h-96" />}</CardContent></Card>
    </div>
  </div>;
}
