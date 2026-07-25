# EcoScore Proof and Baseline Compare

## Purpose

This module sits above the existing EcoTensor decision engine. It does not replace EcoScore, risk analysis, safety boundaries, or GPU placement. It calls the existing placement and decision functions, then creates a reproducible A/B simulation for the same workload and starting GPU telemetry.

## A/B policies

- **EcoTensor policy:** existing `select_best_gpu()` plus `make_decision()`.
- **Baseline policy:** fixed round-robin placement. It deliberately ignores power, temperature, carbon, risk, and EcoScore.

Each job starts from the same telemetry snapshot in both paths, so the comparison changes only the scheduler.

## Estimate versus actual

At decision time, the module stores predicted average power, duration, energy, and carbon. After the simulated job completes, it computes actual average power and duration with small deterministic runtime variation and integrates them into actual energy and carbon.

The deterministic variation makes repeated hackathon demonstrations reproducible. These are simulated measurements, not physical power-meter readings.

## Proof log

Every job record stores:

- workload and decision identity
- optimized GPU and baseline GPU
- predicted and actual energy/carbon for both policies
- measured energy and carbon saving
- prediction error and accuracy
- verification status
- one plain-language reason

Positive, zero, and negative findings remain visible. A result is marked **Verified** only when the simulated actual EcoTensor energy is lower than the simulated baseline energy.

## API

- `GET /api/proof`
- `POST /api/proof/run`
- `POST /api/proof/reset`

## Dashboard

The Next.js page is available at `/console/proof`. It shows run controls, summary metrics, a run-level energy comparison, and the complete proof log.

## Demo assumptions

- Synthetic GPU telemetry only
- Configurable carbon intensity; default `475 gCO2e/kWh`
- Energy-blind round-robin baseline
- In-memory state plus JSONL proof log
- Render free storage remains ephemeral
