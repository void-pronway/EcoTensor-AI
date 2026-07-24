"use client";

import { useMutation, useQueryClient } from "@tanstack/react-query";
import { AlertTriangle, Check, ChevronDown, CircleHelp, Clock3, Cpu, RefreshCw, ShieldCheck, ThumbsDown, UserRoundCheck } from "lucide-react";
import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import { api } from "@/lib/api";
import { useSettings, useWorkloads } from "@/lib/queries";
import { Badge, RiskBadge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { EcoScore } from "@/components/ui/eco-score";
import { GpuCard } from "@/components/ui/gpu-card";
import { Modal } from "@/components/ui/modal";
import { PageHeader } from "@/components/ui/page-header";
import { ErrorState, LoadingPanel, WarningCallout } from "@/components/ui/state";
import type { OperatingMode } from "@/types/api";

export function DecisionCenter() {
  const params = useSearchParams();
  const queryClient = useQueryClient();
  const workloads = useWorkloads();
  const settings = useSettings();
  const [selectedId, setSelectedId] = useState("NOVA-001");
  const [confirmAction, setConfirmAction] = useState<"approve" | "reject" | "escalate" | null>(null);
  const [note, setNote] = useState("");
  const [feedback, setFeedback] = useState<string | null>(null);

  useEffect(() => {
    const requested = params.get("workload");
    if (requested) setSelectedId(requested);
  }, [params]);

  const mode = settings.data?.mode ?? "Balanced";
  const analyze = useMutation({ mutationFn: () => api.analyze(selectedId, mode) });
  const operator = useMutation({
    mutationFn: (action: "approve" | "reject" | "escalate") => api.operatorAction({ workloadId: selectedId, action, mode, note }),
    onSuccess: (result) => {
      setFeedback(result.event.assignment_applied ? `Approved and applied to ${result.event.selected_gpu_id}.` : `${result.event.operator_action} recorded. No assignment was applied.`);
      setConfirmAction(null);
      setNote("");
      void queryClient.invalidateQueries({ queryKey: ["cluster"] });
      void queryClient.invalidateQueries({ queryKey: ["workloads"] });
      void queryClient.invalidateQueries({ queryKey: ["history"] });
      void analyze.mutateAsync();
    },
  });

  useEffect(() => {
    if (selectedId && workloads.data && settings.data) analyze.mutate();
    // Intentionally re-run when the workload or operating mode changes.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedId, mode, workloads.data, settings.data]);

  const selectedWorkload = useMemo(() => workloads.data?.items.find((item) => item.workload_id === selectedId), [workloads.data, selectedId]);
  const analysis = analyze.data;

  if (workloads.isError || settings.isError) return <div className="space-y-6"><PageHeader eyebrow="Decision intelligence" title="Decision Center" description="Compare every GPU, inspect safety boundaries, and keep the operator in control." /><ErrorState message={(workloads.error ?? settings.error)?.message} retry={() => { void workloads.refetch(); void settings.refetch(); }} /></div>;

  return <div className="space-y-8">
    <PageHeader eyebrow="Decision intelligence" title="Decision Center" description="Select a workload, review the multi-factor recommendation, then approve, reject, or escalate it." actions={<Button variant="secondary" onClick={() => analyze.mutate()} disabled={analyze.isPending}><RefreshCw className={`h-4 w-4 ${analyze.isPending ? "animate-spin" : ""}`} />Recalculate</Button>} />

    <Card><CardContent className="grid gap-5 p-5 lg:grid-cols-[1.4fr_.6fr]"><div><label className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--muted)]">Workload under review</label><div className="relative mt-2"><select value={selectedId} onChange={(event) => { setSelectedId(event.target.value); setFeedback(null); }} className="h-14 w-full appearance-none rounded-xl border border-[var(--border-strong)] bg-[#081727] px-4 pr-12 text-sm font-semibold outline-none focus:border-[var(--brand)]">{workloads.data?.items.map((item) => <option key={item.workload_id} value={item.workload_id}>{item.name} · {item.workload_id}</option>)}</select><ChevronDown className="pointer-events-none absolute right-4 top-1/2 h-5 w-5 -translate-y-1/2 text-[var(--muted)]" /></div>{selectedWorkload && <div className="mt-4 flex flex-wrap gap-2"><Badge tone="brand">{selectedWorkload.workload_type}</Badge><Badge tone={selectedWorkload.priority === "High" ? "danger" : "warning"}>{selectedWorkload.priority} priority</Badge><Badge tone={selectedWorkload.delay_tolerant ? "success" : "warning"}>{selectedWorkload.delay_tolerant ? "Delay tolerant" : "Delay protected"}</Badge><Badge><Clock3 className="h-3.5 w-3.5" />{selectedWorkload.deadline_minutes ?? "No"} min deadline</Badge></div>}</div><div className="rounded-xl border border-[var(--border)] bg-white/[.025] p-4"><p className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--muted)]">Operating policy</p><p className="mt-2 text-xl font-semibold">{mode} mode</p><p className="mt-2 text-xs leading-5 text-[var(--muted)]">{settings.data?.available_modes.find((item) => item.mode === mode)?.description}</p></div></CardContent></Card>

    {analyze.isError ? <ErrorState message={analyze.error.message} retry={() => analyze.mutate()} /> : analyze.isPending || !analysis ? <LoadingPanel className="h-[34rem]" /> : <>
      {feedback && <div className="flex items-center gap-3 rounded-xl border border-[rgba(53,212,154,.25)] bg-[rgba(53,212,154,.08)] p-4 text-sm text-[#8be9c4]"><Check className="h-4 w-4" />{feedback}</div>}
      <div className="grid gap-6 xl:grid-cols-[.88fr_1.12fr]">
        <Card className="relative overflow-hidden"><div className="absolute right-0 top-0 h-56 w-56 rounded-full bg-[rgba(47,127,211,.1)] blur-3xl" /><CardHeader><div><p className="text-sm font-semibold">Recommendation</p><p className="mt-1 text-xs text-[var(--muted)]">{analysis.recommendation_id}</p></div><RiskBadge risk={analysis.decision.risks.overall_risk} /></CardHeader><CardContent><div className="flex flex-col items-center gap-6 sm:flex-row"><EcoScore score={analysis.decision.ecoscore} rating={analysis.decision.rating} /><div className="flex-1 text-center sm:text-left"><p className="text-xs font-semibold uppercase tracking-[.16em] text-[var(--brand-bright)]">Recommended action</p><h2 className="mt-2 text-3xl font-semibold">{analysis.decision.action}</h2><p className="mt-2 text-lg font-medium text-[var(--success)]">{analysis.selected_gpu.gpu_id}</p><p className="mt-4 text-sm leading-6 text-[var(--muted)]">{analysis.decision.explanation}</p></div></div><div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-4">{[{label:"Deadline",value:analysis.decision.risks.deadline_risk},{label:"Thermal",value:analysis.decision.risks.thermal_risk},{label:"Workload",value:analysis.decision.risks.workload_risk},{label:"Energy waste",value:analysis.decision.risks.energy_waste_risk}].map((risk) => <div key={risk.label} className="rounded-xl bg-white/[.03] p-3"><p className="text-[10px] uppercase tracking-[.12em] text-[var(--muted)]">{risk.label}</p><div className="mt-2"><RiskBadge risk={risk.value} /></div></div>)}</div><div className="mt-5 grid gap-3 sm:grid-cols-2"><div className="rounded-xl border border-[var(--border)] p-4"><p className="text-xs text-[var(--muted)]">Placement safety</p><p className={`mt-1 font-semibold ${analysis.placement.placement_safe ? "text-[var(--success)]" : "text-[var(--danger)]"}`}>{analysis.placement.placement_safe ? "Safe placement found" : "Operator review required"}</p></div><div className="rounded-xl border border-[var(--border)] p-4"><p className="text-xs text-[var(--muted)]">Energy optimization</p><p className={`mt-1 font-semibold ${analysis.decision.optimization_allowed ? "text-[var(--success)]" : "text-[var(--warning)]"}`}>{analysis.decision.optimization_allowed ? "Allowed" : "Blocked by safety"}</p></div></div>{!analysis.decision.optimization_allowed && <div className="mt-5"><WarningCallout>Optimization being blocked does not mean the selected placement is unsafe. It means the workload cannot be delayed or slowed safely.</WarningCallout></div>}<div className="mt-6 grid gap-3 sm:grid-cols-3"><Button variant="success" onClick={() => setConfirmAction("approve")}><UserRoundCheck className="h-4 w-4" />Approve</Button><Button variant="danger" onClick={() => setConfirmAction("reject")}><ThumbsDown className="h-4 w-4" />Reject</Button><Button variant="secondary" onClick={() => setConfirmAction("escalate")}><CircleHelp className="h-4 w-4" />Escalate</Button></div></CardContent></Card>

        <div className="space-y-6"><Card><CardHeader><div><p className="font-semibold">Why this GPU?</p><p className="mt-1 text-xs text-[var(--muted)]">Placement explanation from the existing engine</p></div><ShieldCheck className="h-5 w-5 text-[var(--success)]" /></CardHeader><CardContent><p className="text-sm leading-7 text-[var(--muted)]">{analysis.placement.explanation}</p></CardContent></Card><GpuCard gpu={analysis.selected_gpu} selected score={analysis.decision.ecoscore} /></div>
      </div>

      <Card><CardHeader><div><p className="font-semibold">GPU comparison</p><p className="mt-1 text-xs text-[var(--muted)]">The same workload is scored against every GPU before selection.</p></div><Badge tone="brand"><Cpu className="h-3.5 w-3.5" />{analysis.placement.evaluations.length} candidates</Badge></CardHeader><CardContent><div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">{analysis.placement.evaluations.map((evaluation) => <GpuCard key={evaluation.gpu.gpu_id} gpu={evaluation.gpu} selected={evaluation.gpu.gpu_id === analysis.selected_gpu.gpu_id} score={evaluation.ecoscore} />)}</div><div className="mt-5 overflow-x-auto scrollbar-thin"><table className="w-full min-w-[800px] text-left text-sm"><thead><tr className="border-b border-[var(--border)] text-xs uppercase tracking-[.12em] text-[var(--muted)]"><th className="px-3 py-3">GPU</th><th className="px-3 py-3">EcoScore</th><th className="px-3 py-3">Rating</th><th className="px-3 py-3">Thermal risk</th><th className="px-3 py-3">Power</th><th className="px-3 py-3">Utilization</th><th className="px-3 py-3">Eligible</th></tr></thead><tbody>{analysis.placement.evaluations.map((evaluation) => <tr key={evaluation.gpu.gpu_id} className="border-b border-[var(--border)] last:border-0"><td className="px-3 py-4 font-semibold">{evaluation.gpu.gpu_id}</td><td className="px-3 py-4">{evaluation.ecoscore}/100</td><td className="px-3 py-4">{evaluation.rating}</td><td className="px-3 py-4"><RiskBadge risk={evaluation.thermal_risk} /></td><td className="px-3 py-4">{evaluation.gpu.power_usage} W</td><td className="px-3 py-4">{evaluation.gpu.utilization}%</td><td className="px-3 py-4">{evaluation.thermal_safe ? <Badge tone="success">Thermally safe</Badge> : <Badge tone="danger">Excluded</Badge>}</td></tr>)}</tbody></table></div></CardContent></Card>
    </>}

    <Modal open={confirmAction !== null} onClose={() => setConfirmAction(null)} title={`${confirmAction ? confirmAction[0].toUpperCase() + confirmAction.slice(1) : "Review"} recommendation`} description={confirmAction === "approve" ? "Approval applies the simulated assignment only when the recommendation is Run now and placement is safe." : "The operator action will be written to the API audit log. No physical GPU action occurs."} footer={<><Button variant="ghost" onClick={() => setConfirmAction(null)}>Cancel</Button><Button variant={confirmAction === "approve" ? "success" : confirmAction === "reject" ? "danger" : "secondary"} disabled={operator.isPending} onClick={() => confirmAction && operator.mutate(confirmAction)}>{operator.isPending ? "Recording…" : `Confirm ${confirmAction}`}</Button></>}><label className="text-xs font-semibold uppercase tracking-[.12em] text-[var(--muted)]">Operator note</label><textarea value={note} onChange={(event) => setNote(event.target.value)} placeholder="Optional context for the audit trail" className="mt-2 min-h-24 w-full resize-none rounded-xl border border-[var(--border)] bg-white/[.025] p-3 text-sm outline-none focus:border-[var(--brand)]" />{operator.isError && <div className="mt-3 flex gap-2 text-sm text-[var(--danger)]"><AlertTriangle className="mt-0.5 h-4 w-4" />{operator.error.message}</div>}</Modal>
  </div>;
}
