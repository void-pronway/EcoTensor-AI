"use client";

import Link from "next/link";
import { ArrowRight, Clock3, Filter, Layers3, Search, ShieldAlert, TimerReset, Zap } from "lucide-react";
import { useMemo, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { EmptyState, ErrorState, LoadingCards, LoadingPanel } from "@/components/ui/state";
import { useWorkloads } from "@/lib/queries";

export function WorkloadsPage() {
  const workloads = useWorkloads();
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState("All");
  const filtered = useMemo(() => {
    const items = workloads.data?.items ?? [];
    return items.filter((item) => {
      const matchesQuery = `${item.name} ${item.workload_id} ${item.workload_type}`.toLowerCase().includes(query.toLowerCase());
      const matchesFilter = filter === "All" || item.priority === filter || (filter === "Urgent" && item.deadline_minutes !== null && item.deadline_minutes <= 10);
      return matchesQuery && matchesFilter;
    });
  }, [workloads.data, query, filter]);

  if (workloads.isError) return <div className="space-y-6"><PageHeader eyebrow="Workload intelligence" title="Workload Queue" description="Review deadlines, priorities, duration, and delay tolerance before requesting a decision." /><ErrorState message={workloads.error.message} retry={() => workloads.refetch()} /></div>;
  const s = workloads.data?.summary;
  return <div className="space-y-8"><PageHeader eyebrow="Workload intelligence" title="Workload Queue" description="Understand urgency and operational flexibility before matching a job to GPU capacity." actions={<Link href="/console/decisions"><Button>Analyze a workload <ArrowRight className="h-4 w-4" /></Button></Link>} />
    {s ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><MetricCard label="Queue depth" value={s.total_workloads} helper="Includes the NovaCart demo" icon={Layers3} /><MetricCard label="High priority" value={s.high_priority_workloads} helper="Protected by stronger safety rules" icon={ShieldAlert} accent="warning" /><MetricCard label="Urgent" value={s.urgent_workloads} helper="Deadline at or below 10 minutes" icon={TimerReset} accent="warning" /><MetricCard label="Delay tolerant" value={s.delay_tolerant_workloads} helper="Eligible for safe scheduling flexibility" icon={Clock3} accent="success" /></div> : <LoadingCards />}

    <Card><CardHeader className="items-center"><div><p className="font-semibold">Active queue</p><p className="mt-1 text-xs text-[var(--muted)]">Select any workload to open the Decision Center with its context.</p></div><Badge tone="brand">{filtered.length} shown</Badge></CardHeader><CardContent><div className="mb-5 flex flex-col gap-3 md:flex-row"><label className="relative flex-1"><Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-[var(--muted)]" /><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search workload, ID, or type" className="h-11 w-full rounded-xl border border-[var(--border)] bg-white/[.025] pl-10 pr-4 text-sm outline-none transition placeholder:text-[#60798f] focus:border-[var(--brand)]" /></label><div className="flex items-center gap-2 overflow-x-auto"><Filter className="h-4 w-4 shrink-0 text-[var(--muted)]" />{["All","High","Medium","Low","Urgent"].map((item) => <button key={item} onClick={() => setFilter(item)} className={`rounded-xl border px-3 py-2 text-xs font-semibold transition ${filter===item ? "border-[var(--brand)] bg-[rgba(47,127,211,.13)] text-white" : "border-[var(--border)] text-[var(--muted)] hover:text-white"}`}>{item}</button>)}</div></div>
      {!workloads.data ? <LoadingPanel className="h-96" /> : filtered.length === 0 ? <EmptyState title="No matching workloads" description="Change the search or priority filter." /> : <div className="overflow-x-auto scrollbar-thin"><table className="w-full min-w-[850px] border-separate border-spacing-y-2 text-left text-sm"><thead><tr className="text-xs uppercase tracking-[.12em] text-[var(--muted)]"><th className="px-4 py-2">Workload</th><th className="px-4 py-2">Type</th><th className="px-4 py-2">Priority</th><th className="px-4 py-2">Deadline</th><th className="px-4 py-2">Duration</th><th className="px-4 py-2">Flexibility</th><th className="px-4 py-2">Placement</th><th className="px-4 py-2" /></tr></thead><tbody>{filtered.map((workload) => { const urgent = workload.deadline_minutes !== null && workload.deadline_minutes <= 10; return <tr key={workload.workload_id} className="group bg-white/[.025] transition hover:bg-white/[.045]"><td className="rounded-l-xl px-4 py-4"><div className="font-semibold">{workload.name}</div><div className="mt-1 text-xs text-[var(--muted)]">{workload.workload_id}</div></td><td className="px-4 py-4"><Badge tone="brand">{workload.workload_type}</Badge></td><td className="px-4 py-4"><span className={workload.priority === "High" ? "text-[var(--danger)]" : workload.priority === "Medium" ? "text-[var(--warning)]" : "text-[var(--success)]"}>{workload.priority}</span></td><td className="px-4 py-4"><div className={`flex items-center gap-2 ${urgent ? "text-[var(--danger)]" : "text-white"}`}><Clock3 className="h-4 w-4" />{workload.deadline_minutes ?? "None"}{workload.deadline_minutes !== null && " min"}</div></td><td className="px-4 py-4">{workload.estimated_duration_minutes} min</td><td className="px-4 py-4">{workload.delay_tolerant ? <Badge tone="success">Delay tolerant</Badge> : <Badge tone="warning">Run-sensitive</Badge>}</td><td className="px-4 py-4">{workload.assigned_gpu_id ? <Badge tone="success">{workload.assigned_gpu_id}</Badge> : <span className="text-[var(--muted)]">Queued</span>}</td><td className="rounded-r-xl px-4 py-4 text-right"><Link href={`/console/decisions?workload=${workload.workload_id}`} className="inline-flex items-center gap-2 font-semibold text-[var(--brand-bright)] opacity-80 transition group-hover:opacity-100">Analyze <ArrowRight className="h-4 w-4" /></Link></td></tr>; })}</tbody></table></div>}
    </CardContent></Card>
    <div className="grid gap-4 md:grid-cols-3">{[{title:"Urgency first",text:"High-priority, real-time, and low-slack jobs receive stronger protection.",icon:Zap},{title:"Slack-aware",text:"Deadline minus estimated duration determines whether a delay is operationally safe.",icon:Clock3},{title:"Placement after context",text:"The engine compares the same workload against every GPU instead of choosing by availability alone.",icon:Layers3}].map((item) => { const Icon=item.icon; return <Card key={item.title} className="p-5"><Icon className="h-5 w-5 text-[var(--brand-bright)]" /><h3 className="mt-4 font-semibold">{item.title}</h3><p className="mt-2 text-sm leading-6 text-[var(--muted)]">{item.text}</p></Card>; })}</div>
  </div>;
}
