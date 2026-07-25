"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "@/lib/api";
import type { OperatingMode } from "@/types/api";

export function useHealth() {
  return useQuery({ queryKey: ["health"], queryFn: api.health, refetchInterval: 15000 });
}

export function useCluster(live = true) {
  return useQuery({
    queryKey: ["cluster", live],
    queryFn: () => api.cluster(live),
    refetchInterval: live ? 2000 : false,
    staleTime: 1000,
  });
}

export function useTelemetryHistory() {
  return useQuery({
    queryKey: ["telemetry-history"],
    queryFn: () => api.telemetryHistory(45),
    refetchInterval: 2000,
  });
}

export function useWorkloads() {
  return useQuery({ queryKey: ["workloads"], queryFn: api.workloads });
}

export function useSettings() {
  return useQuery({ queryKey: ["settings"], queryFn: api.settings });
}

export function useSetMode() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: (mode: OperatingMode) => api.setMode(mode),
    onSuccess: () => {
      void client.invalidateQueries({ queryKey: ["settings"] });
      void client.invalidateQueries({ queryKey: ["decision-overview"] });
    },
  });
}

export function useDecisionOverview(mode?: OperatingMode) {
  return useQuery({
    queryKey: ["decision-overview", mode],
    queryFn: () => api.decisionOverview(mode),
    staleTime: 5000,
  });
}

export function useHistory() {
  return useQuery({ queryKey: ["history"], queryFn: () => api.history(200) });
}

export function useResetDemo() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: api.resetDemo,
    onSuccess: () => client.invalidateQueries(),
  });
}


export function useProof(carbonIntensity = 475) {
  return useQuery({
    queryKey: ["proof", carbonIntensity],
    queryFn: () => api.proof(carbonIntensity),
  });
}

export function useRunProof() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: (input: { mode?: OperatingMode; carbonIntensity?: number }) =>
      api.runProof(input),
    onSuccess: () => {
      void client.invalidateQueries({ queryKey: ["proof"] });
    },
  });
}

export function useResetProof() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: api.resetProof,
    onSuccess: () => {
      void client.invalidateQueries({ queryKey: ["proof"] });
    },
  });
}
