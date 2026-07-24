"use client";

import { CheckCircle2, Download, FileClock, Filter, Search, ShieldCheck, UserRoundCheck, XCircle } from "lucide-react";
import { useMemo, useState } from "react";
import { ActionChart } from "@/components/charts/action-chart";
import { Badge, RiskBadge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { EmptyState, ErrorState, LoadingCards, LoadingPanel } from "@/components/ui/state";
import { formatDateTime, formatNumber, titleCase } from "@/lib/format";
import { useHistory } from "@/lib/queries";

function escapeCsv(value: unknown) {
  const text = String(value ?? "");
  return `"${text.replaceAll('"', '""')}"`;
}

export function AuditPage() {
  const history = useHistory();
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState("All");
  const items = useMemo(() => {
    const all = history.data?.items ?? [];
    return all.filter((item) => {
      const haystack = `${item.workload_name ?? ""} ${item.workload_id ?? ""} ${item.selected_gpu_id ?? ""} ${item.operator_action ?? ""} ${item.recommended_action ?? ""}`.toLowerCase();
      const matchesSearch = haystack.includes(query.toLowerCase());
      const matchesFilter = filter === "All" || (filter === "Decision" && item.event_type === "decision_record") || (filter === "Operator" && item.event_type === "operator_action") || item.operator_action === filter.toLowerCase();
      return matchesSearch && matchesFilter;
    });
  }, [history.data, query, filter]);

  function downloadCsv() {
    if (!history.data) return;
    const headers = ["timestamp","event_type","operator_action","workload_id","workload_name","selected_gpu_id","operating_mode","recommended_action","ecoscore","overall_risk","assignment_applied","operator_note"];
    const rows = history.data.items.map((item) => headers.map((header) => escapeCsv(item[header as keyof typeof item])).join(","));
    const blob = new Blob([[headers.join(","), ...rows].join("\n")], { type: "text/csv;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = `ecotensor-audit-${new Date().toISOString().slice(0,10)}.csv`;
    anchor.click();
    URL.revokeObjectURL(url);
  }

  if (history.isError) return <div className="space-y-6"><PageHeader eyebrow="Governance" title="Audit Log" description="Trace recommendations, operator actions, assignments, and decision history." /><ErrorState message={history.error.message} retry={() => history.refetch()} /></div>;
  const s = history.data?.summary;
  return <div className="space-y-8"><PageHeader eyebrow="Governance" title="Audit Log" description="Every recorded recommendation and human action remains inspectable for review and demonstration." actions={<Button variant="secondary" onClick={downloadCsv} disabled={!history.data?.items.length}><Download className="h-4 w-4" />Export CSV</Button>} />
    {s ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><MetricCard label="Decision records" value={s.total_decisions} helper={`${s.safe_placements} safe placements`} icon={FileClock} /><MetricCard label="Operator actions" value={s.operator_actions} helper={`${s.approvals} approvals`} icon={UserRoundCheck} accent="brand" /><MetricCard label="Assignments applied" value={s.approved_assignments} helper="Persisted decision outputs" icon={CheckCircle2} accent="success" /><MetricCard label="Average EcoScore" value={formatNumber(s.average_ecoscore,1)} suffix="/100" helper="Across stored decisions" icon={ShieldCheck} accent="cyan" /></div> : <LoadingCards />}
    <div className="grid gap-6 xl:grid-cols-[1fr_20rem]"><Card><CardHeader><div><p className="font-semibold">Decision and operator timeline</p><p className="mt-1 text-xs text-[var(--muted)]">Newest events appear first.</p></div><Badge tone="brand">{items.length} events</Badge></CardHeader><CardContent><div className="mb-5 flex flex-col gap-3 md:flex-row"><label className="relative flex-1"><Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-[var(--muted)]" /><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search workload, GPU, or action" className="h-11 w-full rounded-xl border border-[var(--border)] bg-white/[.025] pl-10 pr-4 text-sm outline-none focus:border-[var(--brand)]" /></label><div className="flex items-center gap-2 overflow-x-auto"><Filter className="h-4 w-4 shrink-0 text-[var(--muted)]" />{["All","Decision","Operator","Approve","Reject","Escalate"].map((item) => <button key={item} onClick={() => setFilter(item)} className={`rounded-xl border px-3 py-2 text-xs font-semibold ${filter===item ? "border-[var(--brand)] bg-[rgba(47,127,211,.13)] text-white" : "border-[var(--border)] text-[var(--muted)]"}`}>{item}</button>)}</div></div>{!history.data ? <LoadingPanel className="h-[32rem]" /> : items.length === 0 ? <EmptyState title="No matching audit events" description="Change the current search or filter." /> : <div className="space-y-3">{items.map((item,index) => { const operatorEvent = item.event_type === "operator_action"; const action = item.operator_action; return <div key={`${item.timestamp}-${item.event_id ?? index}`} className="relative rounded-xl border border-[var(--border)] bg-white/[.022] p-4 transition hover:border-[var(--border-strong)]"><div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between"><div className="flex gap-3"><div className={`mt-0.5 grid h-9 w-9 shrink-0 place-items-center rounded-lg ${action === "approve" ? "bg-[rgba(53,212,154,.1)] text-[var(--success)]" : action === "reject" ? "bg-[rgba(240,107,120,.1)] text-[var(--danger)]" : operatorEvent ? "bg-[rgba(242,184,75,.1)] text-[var(--warning)]" : "bg-[rgba(47,127,211,.12)] text-[var(--brand-bright)]"}`}>{action === "approve" ? <CheckCircle2 className="h-4 w-4" /> : action === "reject" ? <XCircle className="h-4 w-4" /> : operatorEvent ? <UserRoundCheck className="h-4 w-4" /> : <FileClock className="h-4 w-4" />}</div><div><div className="flex flex-wrap items-center gap-2"><p className="font-semibold">{item.workload_name ?? "Decision event"}</p><Badge tone={operatorEvent ? "warning" : "brand"}>{operatorEvent ? titleCase(action ?? "operator action") : "Decision record"}</Badge>{item.overall_risk && <RiskBadge risk={item.overall_risk} />}</div><p className="mt-1 text-xs text-[var(--muted)]">{item.workload_id ?? "—"} · {item.selected_gpu_id ?? "No GPU"} · {item.operating_mode ?? "Unknown mode"}</p><p className="mt-3 text-sm text-white">{item.recommended_action ?? item.explanation ?? "Recorded action"}</p>{item.operator_note && <p className="mt-2 rounded-lg bg-white/[.03] px-3 py-2 text-xs italic text-[var(--muted)]">“{item.operator_note}”</p>}</div></div><div className="text-left sm:text-right"><p className="text-xs text-[var(--muted)]">{formatDateTime(item.timestamp)}</p>{item.ecoscore !== undefined && <p className="metric-number mt-2 text-lg font-semibold">{item.ecoscore}<span className="text-xs font-normal text-[var(--muted)]">/100</span></p>}</div></div></div>; })}</div>}</CardContent></Card><Card className="h-fit"><CardHeader><div><p className="font-semibold">Action distribution</p><p className="mt-1 text-xs text-[var(--muted)]">Stored recommendation outcomes</p></div></CardHeader><CardContent>{s ? <><ActionChart counts={s.action_counts} /><div className="space-y-2">{Object.entries(s.action_counts).map(([action,count]) => <div key={action} className="flex items-center justify-between rounded-lg bg-white/[.025] px-3 py-2 text-sm"><span className="text-[var(--muted)]">{action}</span><span className="font-semibold">{count}</span></div>)}</div></> : <LoadingPanel className="h-72" />}</CardContent></Card></div>
  </div>;
}
