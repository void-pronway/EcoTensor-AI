export type RiskLevel = "Low" | "Medium" | "High" | "Critical";
export type OperatingMode = "Performance" | "Balanced" | "Eco";

export interface GpuTelemetry {
  gpu_id: string;
  temperature: number;
  utilization: number;
  power_usage: number;
  idle_time: number;
  workload: string | null;
}

export interface ClusterSummary {
  total_gpus: number;
  active_gpus: number;
  idle_gpus: number;
  average_temperature: number;
  average_utilization: number;
  total_power_usage: number;
  hottest_gpu_id: string;
  hottest_gpu_temperature: number;
  thermal_headroom_celsius: number;
  cluster_health: string;
}

export interface ClusterResponse {
  timestamp: string;
  telemetry: GpuTelemetry[];
  summary: ClusterSummary;
  simulation: {
    enabled: boolean;
    source: string;
    recommended_refresh_seconds: number;
  };
}

export interface TelemetryHistoryPoint {
  timestamp: string;
  average_temperature: number;
  average_utilization: number;
  total_power_usage: number;
  active_gpus: number;
  idle_gpus: number;
}

export interface Workload {
  workload_id: string;
  name: string;
  workload_type: string;
  priority: string;
  deadline_minutes: number | null;
  estimated_duration_minutes: number;
  delay_tolerant: boolean;
  assigned_gpu_id: string | null;
}

export interface WorkloadResponse {
  items: Workload[];
  summary: {
    total_workloads: number;
    high_priority_workloads: number;
    delay_tolerant_workloads: number;
    urgent_workloads: number;
    assigned_workloads: number;
  };
}

export interface ModeConfig {
  mode: OperatingMode;
  performance_weight: number;
  efficiency_weight: number;
  thermal_weight: number;
  allow_delay: boolean;
  description: string;
}

export interface SettingsResponse {
  mode: OperatingMode;
  available_modes: ModeConfig[];
  simulation: {
    enabled: boolean;
    telemetry_refresh_seconds: number;
    persistence: string;
    real_gpu_control: boolean;
  };
}

export interface GpuEvaluation {
  gpu: GpuTelemetry;
  ecoscore: number;
  rating: string;
  deadline_risk: RiskLevel;
  thermal_risk: RiskLevel;
  workload_risk: RiskLevel;
  energy_waste_risk: RiskLevel;
  thermal_safe: boolean;
}

export interface DecisionAnalysis {
  recommendation_id: string;
  generated_at: string;
  workload: Workload;
  selected_gpu: GpuTelemetry;
  placement: {
    ecoscore: number;
    rating: string;
    placement_safe: boolean;
    explanation: string;
    selected_risks: Record<string, RiskLevel>;
    evaluations: GpuEvaluation[];
  };
  decision: {
    mode: OperatingMode;
    action: string;
    explanation: string;
    ecoscore: number;
    rating: string;
    optimization_allowed: boolean;
    risks: {
      deadline_risk: RiskLevel;
      thermal_risk: RiskLevel;
      workload_risk: RiskLevel;
      energy_waste_risk: RiskLevel;
      overall_risk: RiskLevel;
    };
    mode_config: ModeConfig;
  };
}

export interface DecisionOverview {
  mode: OperatingMode;
  generated_at: string;
  items: DecisionAnalysis[];
}

export interface OperatorActionResponse {
  status: string;
  event: AuditItem;
  decision: Record<string, unknown>;
  persisted_decision: Record<string, unknown> | null;
  cluster: ClusterResponse;
}

export interface ImpactResponse {
  baseline_gpu: GpuTelemetry;
  optimized_gpu: GpuTelemetry;
  impact: {
    duration_minutes: number;
    power_reduction_watts: number;
    power_reduction_percent: number;
    baseline_energy_kwh: number;
    optimized_energy_kwh: number;
    energy_saved_kwh: number;
    cost_saved: number;
    temperature_improvement_celsius: number;
    utilization_change_points: number;
  };
  electricity_rate_per_kwh: number;
  currency: string;
  currency_symbol: string;
}

export interface AuditItem {
  event_type: string;
  timestamp: string;
  event_id?: string;
  operator_action?: "approve" | "reject" | "escalate";
  operator_note?: string;
  recommendation_id?: string;
  workload_id?: string;
  workload_name?: string;
  selected_gpu_id?: string;
  operating_mode?: string;
  recommended_action?: string;
  assignment_applied?: boolean;
  placement_safe?: boolean;
  ecoscore?: number;
  overall_risk?: string;
  explanation?: string;
}

export interface HistoryResponse {
  items: AuditItem[];
  decision_records: AuditItem[];
  operator_events: AuditItem[];
  summary: {
    total_decisions: number;
    approved_assignments: number;
    safe_placements: number;
    average_ecoscore: number;
    action_counts: Record<string, number>;
    operator_actions: number;
    approvals: number;
    rejections: number;
    escalations: number;
  };
}

export interface HealthResponse {
  status: string;
  service: string;
  timestamp: string;
  uptime_seconds: number;
  operating_mode: OperatingMode;
  simulation_mode: boolean;
  real_gpu_control: boolean;
}

export interface ProofRunMetrics {
  average_power_watts: number;
  duration_minutes: number;
  energy_kwh: number;
  carbon_kg: number;
  post_temperature_celsius?: number;
  post_utilization_percent?: number;
}

export interface ProofRecord {
  proof_id: string;
  run_id: string;
  created_at: string;
  workload: Workload;
  operating_mode: OperatingMode;
  decision: {
    action: string;
    ecoscore: number;
    rating: string;
    explanation: string;
    placement_safe: boolean;
  };
  optimized: {
    gpu_id: string;
    prediction: ProofRunMetrics;
    actual: ProofRunMetrics;
  };
  baseline: {
    policy: string;
    gpu_id: string;
    prediction: ProofRunMetrics;
    actual: ProofRunMetrics;
  };
  comparison: {
    predicted_energy_saved_kwh: number;
    predicted_carbon_saved_kg: number;
    actual_energy_saved_kwh: number;
    actual_carbon_saved_kg: number;
    actual_energy_saved_percent: number;
  };
  verification: {
    status: "Verified" | "Not verified";
    prediction_accuracy_percent: number;
    optimized_energy_error_kwh: number;
    optimized_energy_error_percent: number;
    saving_error_kwh: number;
    reason: string;
  };
  simulation: {
    synthetic_gpu_data: boolean;
    carbon_intensity_g_per_kwh: number;
    measurement_note: string;
  };
}

export interface ProofSummary {
  total_jobs: number;
  verified_jobs: number;
  not_verified_jobs: number;
  verification_rate_percent: number;
  total_predicted_energy_saved_kwh: number;
  total_actual_energy_saved_kwh: number;
  total_actual_carbon_saved_kg: number;
  total_baseline_actual_energy_kwh: number;
  total_optimized_actual_energy_kwh: number;
  actual_energy_saving_percent: number;
  average_prediction_accuracy_percent: number;
  carbon_intensity_g_per_kwh: number;
  baseline_policy: string;
  measurement_scope: string;
}

export interface ProofResponse {
  run_id: string | null;
  created_at: string | null;
  mode: OperatingMode;
  summary: ProofSummary;
  items: ProofRecord[];
}
