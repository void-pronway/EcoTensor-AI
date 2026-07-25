import type {
  ClusterResponse,
  DecisionAnalysis,
  DecisionOverview,
  HealthResponse,
  HistoryResponse,
  ImpactResponse,
  OperatingMode,
  OperatorActionResponse,
  ProofResponse,
  SettingsResponse,
  TelemetryHistoryPoint,
  WorkloadResponse,
} from "@/types/api";

export const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";

export class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
    public details?: unknown,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 10000);
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, {
      ...init,
      headers: {
        "Content-Type": "application/json",
        ...init?.headers,
      },
      signal: controller.signal,
      cache: "no-store",
    });
    const payload = await response.json().catch(() => null);
    if (!response.ok) {
      throw new ApiError(
        payload?.detail ?? `Request failed with status ${response.status}`,
        response.status,
        payload,
      );
    }
    return payload as T;
  } catch (error) {
    if (error instanceof ApiError) throw error;
    if (error instanceof DOMException && error.name === "AbortError") {
      throw new ApiError("The API request timed out.", 408);
    }
    throw new ApiError(
      "Unable to reach the EcoTensor AI API. Confirm that FastAPI is running on port 8000.",
      0,
      error,
    );
  } finally {
    clearTimeout(timeout);
  }
}

export const api = {
  health: () => apiFetch<HealthResponse>("/health"),
  cluster: (update = false) => apiFetch<ClusterResponse>(`/cluster?update=${update}`),
  telemetryHistory: (limit = 30) =>
    apiFetch<{ items: TelemetryHistoryPoint[] }>(`/telemetry/history?limit=${limit}`),
  workloads: () => apiFetch<WorkloadResponse>("/workloads"),
  settings: () => apiFetch<SettingsResponse>("/settings"),
  setMode: (mode: OperatingMode) =>
    apiFetch<SettingsResponse>("/settings/mode", {
      method: "PUT",
      body: JSON.stringify({ mode }),
    }),
  analyze: (workloadId: string, mode?: OperatingMode) =>
    apiFetch<DecisionAnalysis>("/decisions/analyze", {
      method: "POST",
      body: JSON.stringify({ workload_id: workloadId, mode }),
    }),
  decisionOverview: (mode?: OperatingMode) =>
    apiFetch<DecisionOverview>(`/decisions/overview${mode ? `?mode=${mode}` : ""}`),
  operatorAction: (input: {
    workloadId: string;
    action: "approve" | "reject" | "escalate";
    mode?: OperatingMode;
    note?: string;
  }) =>
    apiFetch<OperatorActionResponse>("/decisions/operator-action", {
      method: "POST",
      body: JSON.stringify({
        workload_id: input.workloadId,
        action: input.action,
        mode: input.mode,
        note: input.note ?? "",
      }),
    }),
  impact: (durationMinutes: number, rate: number) =>
    apiFetch<ImpactResponse>(
      `/impact?duration_minutes=${durationMinutes}&electricity_rate_per_kwh=${rate}`,
    ),
  proof: (carbonIntensity = 475) =>
    apiFetch<ProofResponse>(
      `/proof?carbon_intensity_g_per_kwh=${carbonIntensity}`,
    ),
  runProof: (input: { mode?: OperatingMode; carbonIntensity?: number }) =>
    apiFetch<ProofResponse>("/proof/run", {
      method: "POST",
      body: JSON.stringify({
        mode: input.mode,
        carbon_intensity_g_per_kwh: input.carbonIntensity ?? 475,
      }),
    }),
  resetProof: () =>
    apiFetch<ProofResponse & { status: string; message: string }>("/proof/reset", {
      method: "POST",
    }),
  history: (limit = 100) => apiFetch<HistoryResponse>(`/history?limit=${limit}`),
  resetDemo: (clearApiAuditEvents = true) =>
    apiFetch<{ status: string; message: string }>("/demo/reset", {
      method: "POST",
      body: JSON.stringify({ clear_api_audit_events: clearApiAuditEvents }),
    }),
};
