"use client";

import {
  Activity,
  CheckCircle2,
  FlaskConical,
  Gauge,
  Leaf,
  Play,
  RefreshCw,
  Scale,
} from "lucide-react";
import { useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader } from "@/components/ui/card";
import { MetricCard } from "@/components/ui/metric-card";
import { PageHeader } from "@/components/ui/page-header";
import { EmptyState, ErrorState, LoadingCards, LoadingPanel, WarningCallout } from "@/components/ui/state";
import { formatDateTime, formatNumber } from "@/lib/format";
import { useProof, useResetProof, useRunProof, useSettings } from "@/lib/queries";

export function ProofPage() {
  const [carbonIntensity, setCarbonIntensity] = useState(475);
  const proof = useProof(carbonIntensity);
  const settings = useSettings();
  const runProof = useRunProof();
  const resetProof = useResetProof();

  const executeProof = () => {
    runProof.mutate({
      mode: settings.data?.mode,
      carbonIntensity,
    });
  };

  const result = proof.data;
  const summary = result?.summary;
  const busy = runProof.isPending || resetProof.isPending;

  if (proof.isError) {
    return (
      <div className="space-y-6">
        <PageHeader
          eyebrow="Evidence layer"
          title="EcoScore Proof and Baseline Compare"
          description="Verify predicted energy and carbon against simulated post-run results, then compare each decision with an energy-blind scheduler."
        />
        <ErrorState message={proof.error.message} retry={() => proof.refetch()} />
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <PageHeader
        eyebrow="Evidence layer"
        title="EcoScore Proof and Baseline Compare"
        description="Turn EcoTensor estimates into repeatable simulated evidence for several jobs. Every result keeps positive, neutral, and negative evidence visible."
        actions={
          <>
            <Button variant="secondary" disabled={busy || !result?.items.length} onClick={() => resetProof.mutate()}>
              <RefreshCw className="h-4 w-4" /> Clear proof log
            </Button>
            <Button disabled={busy} onClick={executeProof}>
              <Play className="h-4 w-4" /> {runProof.isPending ? "Running comparison..." : "Run proof simulation"}
            </Button>
          </>
        }
      />

      <Card>
        <CardContent className="grid gap-5 p-5 lg:grid-cols-[1fr_1fr_1.2fr]">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--muted)]">EcoTensor policy</p>
            <div className="mt-3 flex items-center gap-3">
              <Badge tone="brand">{settings.data?.mode ?? "Balanced"}</Badge>
              <span className="text-sm text-[var(--muted)]">Decision engine + EcoScore placement</span>
            </div>
          </div>
          <div>
            <p className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--muted)]">Baseline policy</p>
            <div className="mt-3 flex items-center gap-3">
              <Badge tone="warning">Round robin</Badge>
              <span className="text-sm text-[var(--muted)]">Ignores power, carbon, heat, and EcoScore</span>
            </div>
          </div>
          <label>
            <span className="text-xs font-semibold uppercase tracking-[.14em] text-[var(--muted)]">Carbon intensity assumption</span>
            <div className="mt-3 flex items-center gap-3">
              <input
                type="number"
                min="0"
                max="2000"
                step="5"
                value={carbonIntensity}
                onChange={(event) => setCarbonIntensity(Number(event.target.value))}
                className="h-11 w-36 rounded-xl border border-[var(--border)] bg-white/[.025] px-3 outline-none focus:border-[var(--brand)]"
              />
              <span className="text-sm text-[var(--muted)]">gCO₂e / kWh</span>
            </div>
          </label>
        </CardContent>
      </Card>

      {!summary ? (
        <LoadingCards />
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          <MetricCard
            label="Jobs verified"
            value={`${summary.verified_jobs}/${summary.total_jobs}`}
            helper={`${formatNumber(summary.verification_rate_percent, 0)}% showed measured saving`}
            icon={CheckCircle2}
            accent="success"
          />
          <MetricCard
            label="Measured energy saved"
            value={formatNumber(summary.total_actual_energy_saved_kwh, 4)}
            suffix="kWh"
            helper={`${formatNumber(summary.actual_energy_saving_percent, 1)}% below baseline`}
            icon={Leaf}
            accent="success"
          />
          <MetricCard
            label="Measured carbon saved"
            value={formatNumber(summary.total_actual_carbon_saved_kg * 1000, 2)}
            suffix="gCO₂e"
            helper={`${formatNumber(summary.carbon_intensity_g_per_kwh, 0)} gCO₂e/kWh assumption`}
            icon={FlaskConical}
            accent="cyan"
          />
          <MetricCard
            label="Prediction accuracy"
            value={formatNumber(summary.average_prediction_accuracy_percent, 1)}
            suffix="%"
            helper="Average optimized-run energy accuracy"
            icon={Gauge}
            accent="brand"
          />
        </div>
      )}

      {!result ? (
        <LoadingPanel className="h-[28rem]" />
      ) : result.items.length === 0 ? (
        <EmptyState
          title="No proof run yet"
          description="Run the simulation to create estimate-versus-actual records and a baseline comparison for every sample job."
        />
      ) : (
        <>
          <div className="grid gap-6 xl:grid-cols-[1fr_.85fr]">
            <Card>
              <CardHeader>
                <div>
                  <p className="font-semibold">Run-level baseline comparison</p>
                  <p className="mt-1 text-xs text-[var(--muted)]">Same jobs and starting telemetry; only the scheduling policy changes.</p>
                </div>
                <Badge tone="success">{summary?.verification_rate_percent}% verified</Badge>
              </CardHeader>
              <CardContent>
                <EnergyComparison
                  baseline={summary?.total_baseline_actual_energy_kwh ?? 0}
                  optimized={summary?.total_optimized_actual_energy_kwh ?? 0}
                />
                <div className="mt-5 grid gap-3 sm:grid-cols-2">
                  <div className="rounded-xl border border-[rgba(242,184,75,.2)] bg-[rgba(242,184,75,.055)] p-4">
                    <div className="flex items-center justify-between">
                      <p className="font-semibold">Energy-blind baseline</p>
                      <Scale className="h-4 w-4 text-[var(--warning)]" />
                    </div>
                    <p className="metric-number mt-3 text-3xl font-semibold">{formatNumber(summary?.total_baseline_actual_energy_kwh ?? 0, 4)} <span className="text-sm font-normal text-[var(--muted)]">kWh</span></p>
                  </div>
                  <div className="rounded-xl border border-[rgba(53,212,154,.2)] bg-[rgba(53,212,154,.055)] p-4">
                    <div className="flex items-center justify-between">
                      <p className="font-semibold">EcoTensor measured</p>
                      <Leaf className="h-4 w-4 text-[var(--success)]" />
                    </div>
                    <p className="metric-number mt-3 text-3xl font-semibold">{formatNumber(summary?.total_optimized_actual_energy_kwh ?? 0, 4)} <span className="text-sm font-normal text-[var(--muted)]">kWh</span></p>
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <div>
                  <p className="font-semibold">Proof run details</p>
                  <p className="mt-1 text-xs text-[var(--muted)]">Reproducible synthetic job execution</p>
                </div>
                <Activity className="h-5 w-5 text-[var(--brand-bright)]" />
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="rounded-xl bg-white/[.03] p-4">
                  <p className="text-xs uppercase tracking-[.12em] text-[var(--muted)]">Run ID</p>
                  <p className="mt-2 font-mono text-sm">{result.run_id}</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <div className="rounded-xl bg-white/[.03] p-4">
                    <p className="text-xs text-[var(--muted)]">Jobs tested</p>
                    <p className="metric-number mt-2 text-2xl font-semibold">{summary?.total_jobs}</p>
                  </div>
                  <div className="rounded-xl bg-white/[.03] p-4">
                    <p className="text-xs text-[var(--muted)]">Not verified</p>
                    <p className="metric-number mt-2 text-2xl font-semibold">{summary?.not_verified_jobs}</p>
                  </div>
                </div>
                <div className="rounded-xl bg-white/[.03] p-4">
                  <p className="text-xs text-[var(--muted)]">Completed</p>
                  <p className="mt-2 text-sm font-semibold">{result.created_at ? formatDateTime(result.created_at) : "—"}</p>
                </div>
                <WarningCallout>“Actual” means computed after a deterministic simulated job run. It is valid hackathon proof with synthetic GPU data, not a physical power-meter claim.</WarningCallout>
              </CardContent>
            </Card>
          </div>

          <Card>
            <CardHeader>
              <div>
                <p className="font-semibold">Proof log</p>
                <p className="mt-1 text-xs text-[var(--muted)]">Estimate vs. actual, baseline comparison, and one plain-language reason per decision.</p>
              </div>
              <Badge tone="brand">{result.items.length} records</Badge>
            </CardHeader>
            <CardContent className="overflow-x-auto p-0 pt-5 scrollbar-thin">
              <table className="min-w-[1120px] w-full border-collapse text-left text-sm">
                <thead>
                  <tr className="border-y border-[var(--border)] bg-white/[.025] text-[10px] uppercase tracking-[.12em] text-[var(--muted)]">
                    <th className="px-5 py-3">Job</th>
                    <th className="px-4 py-3">Placement</th>
                    <th className="px-4 py-3">Eco estimate → actual</th>
                    <th className="px-4 py-3">Baseline actual</th>
                    <th className="px-4 py-3">Measured saving</th>
                    <th className="px-4 py-3">Accuracy</th>
                    <th className="px-5 py-3">Proof</th>
                  </tr>
                </thead>
                <tbody>
                  {result.items.map((record) => {
                    const verified = record.verification.status === "Verified";
                    return (
                      <tr key={record.proof_id} className="border-b border-[var(--border)] align-top hover:bg-white/[.018]">
                        <td className="px-5 py-4">
                          <p className="font-semibold">{record.workload.name}</p>
                          <p className="mt-1 font-mono text-xs text-[var(--muted)]">{record.workload.workload_id}</p>
                          <p className="mt-2 text-xs text-[var(--muted)]">{record.workload.estimated_duration_minutes} min · EcoScore {record.decision.ecoscore}</p>
                        </td>
                        <td className="px-4 py-4">
                          <p><span className="text-[var(--muted)]">Eco:</span> <span className="font-semibold text-[var(--success)]">{record.optimized.gpu_id}</span></p>
                          <p className="mt-2"><span className="text-[var(--muted)]">Baseline:</span> <span className="font-semibold">{record.baseline.gpu_id}</span></p>
                        </td>
                        <td className="px-4 py-4 font-mono text-xs">
                          <p>{formatNumber(record.optimized.prediction.energy_kwh, 5)} kWh</p>
                          <p className="mt-2 text-[var(--brand-bright)]">→ {formatNumber(record.optimized.actual.energy_kwh, 5)} kWh</p>
                        </td>
                        <td className="px-4 py-4 font-mono text-xs">
                          <p>{formatNumber(record.baseline.actual.energy_kwh, 5)} kWh</p>
                          <p className="mt-2 text-[var(--muted)]">{formatNumber(record.baseline.actual.average_power_watts, 0)} W avg</p>
                        </td>
                        <td className="px-4 py-4">
                          <p className={verified ? "font-semibold text-[var(--success)]" : "font-semibold text-[var(--muted)]"}>{formatNumber(record.comparison.actual_energy_saved_kwh, 5)} kWh</p>
                          <p className="mt-2 text-xs text-[var(--muted)]">{formatNumber(record.comparison.actual_carbon_saved_kg * 1000, 2)} gCO₂e</p>
                        </td>
                        <td className="px-4 py-4">
                          <p className="font-semibold">{formatNumber(record.verification.prediction_accuracy_percent, 1)}%</p>
                          <p className="mt-2 text-xs text-[var(--muted)]">{record.verification.optimized_energy_error_percent >= 0 ? "+" : ""}{formatNumber(record.verification.optimized_energy_error_percent, 1)}% error</p>
                        </td>
                        <td className="px-5 py-4">
                          <Badge tone={verified ? "success" : "neutral"}>{record.verification.status}</Badge>
                          <p className="mt-3 max-w-xs text-xs leading-5 text-[var(--muted)]">{record.verification.reason}</p>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </CardContent>
          </Card>
        </>
      )}
    </div>
  );
}

function EnergyComparison({ baseline, optimized }: { baseline: number; optimized: number }) {
  const maximum = Math.max(baseline, optimized, 0.000001);
  const rows = [
    { label: "Baseline", value: baseline, className: "bg-[var(--warning)]" },
    { label: "EcoTensor", value: optimized, className: "bg-[var(--success)]" },
  ];

  return (
    <div className="space-y-5">
      {rows.map((row) => (
        <div key={row.label}>
          <div className="mb-2 flex items-center justify-between text-sm">
            <span className="font-semibold">{row.label}</span>
            <span className="font-mono text-xs text-[var(--muted)]">{formatNumber(row.value, 5)} kWh</span>
          </div>
          <div className="h-3 overflow-hidden rounded-full bg-white/[.05]">
            <div className={`h-full rounded-full ${row.className}`} style={{ width: `${Math.max(2, (row.value / maximum) * 100)}%` }} />
          </div>
        </div>
      ))}
    </div>
  );
}
