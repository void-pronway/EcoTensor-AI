<div align="center">

# 🌍 EcoTensor AI

### Transparent GPU decision intelligence for lower cost, safer thermals, and deadline-safe AI

**EcoTensor AI transforms GPU telemetry, workload urgency, thermal conditions, and operating policies into explainable infrastructure recommendations.**

<br />

[![Status](https://img.shields.io/badge/Status-Functional%20Prototype-2563eb?style=for-the-badge)](#-project-status)
[![Python](https://img.shields.io/badge/Python-3.12-3776ab?style=for-the-badge&logo=python&logoColor=white)](#-technology-stack)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.60.0-ff4b4b?style=for-the-badge&logo=streamlit&logoColor=white)](#-technology-stack)
[![Tests](https://img.shields.io/badge/Tests-83%20Passing-22c55e?style=for-the-badge)](#-testing)
[![Decision Engine](https://img.shields.io/badge/Engine-Explainable%20Rule--Based-7c3aed?style=for-the-badge)](#-decision-intelligence)
[![License](https://img.shields.io/badge/License-Pending-lightgrey?style=for-the-badge)](#-license)

<br />

[![GitHub stars](https://img.shields.io/github/stars/void-pronway/EcoTensor-AI?style=flat-square&logo=github)](https://github.com/void-pronway/EcoTensor-AI)
[![Last commit](https://img.shields.io/github/last-commit/void-pronway/EcoTensor-AI?style=flat-square&logo=github)](https://github.com/void-pronway/EcoTensor-AI/commits)
[![Issues](https://img.shields.io/github/issues/void-pronway/EcoTensor-AI?style=flat-square&logo=github)](https://github.com/void-pronway/EcoTensor-AI/issues)

<br />

[Repository](https://github.com/void-pronway/EcoTensor-AI) ·
[Quick Start](#-quick-start) ·
[Architecture](#-system-architecture) ·
[Demo Scenario](#-novacart-flash-sale-demo) ·
[Roadmap](#-roadmap)

<br />

![EcoTensor AI Banner](data/images/EcoTensor%20AI%20logov2.png)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Team](#-team)
- [Project Status](#-project-status)
- [Problem Statement](#-problem-statement)
- [Solution](#-solution)
- [Key Features](#-key-features)
- [Quick Start](#-quick-start)
- [System Architecture](#-system-architecture)
- [Sense → Score → Decide → Explain](#-sense--score--decide--explain)
- [Decision Intelligence](#-decision-intelligence)
- [NovaCart Flash-Sale Demo](#-novacart-flash-sale-demo)
- [Dashboard Modules](#-dashboard-modules)
- [Screenshots](#-screenshots)
- [Performance Metrics](#-performance-metrics)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Environment Configuration](#-environment-configuration)
- [Service API Documentation](#-service-api-documentation)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Current Limitations](#-current-limitations)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [Team](#-team)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)

---

# 🚀 Overview

EcoTensor AI is a sustainable GPU infrastructure decision-intelligence platform.

It analyzes synthetic GPU telemetry and workload metadata to help infrastructure operators make safer and more cost-efficient decisions without sacrificing urgent workload performance.

The platform evaluates:

- GPU temperature
- GPU utilization
- Power consumption
- Idle duration
- Current workload state
- Workload type and priority
- Deadline slack
- Estimated execution duration
- Delay tolerance
- Operating policy
- Thermal, workload, deadline, and energy-waste risks

EcoTensor AI then recommends whether a workload should:

- Run immediately
- Move to a safer GPU
- Be delayed when operationally safe
- Remain on its current placement
- Be escalated for human review

Every recommendation includes an EcoScore, selected GPU, risk assessment, safety result, action, and human-readable explanation.

> **Sense → Score → Decide → Explain**

## Primary objectives

1. Reduce avoidable GPU energy consumption
2. Lower electricity and cooling-related operating cost
3. Protect workload deadlines and service reliability
4. Reduce thermal hotspots
5. Improve GPU resource allocation
6. Build a foundation for future carbon-aware scheduling

## Target users

- AI data-center operators
- GPU cloud providers
- Machine-learning infrastructure teams
- AI platform engineering teams
- Research laboratories
- University GPU clusters
- ML-as-a-Service providers
- Sustainability-focused infrastructure teams

---

# 👥 Team

![Team Neural Nomads](data/images/Team%20photo(Nueral%20Nomads).png)

<p align="center">
  <strong>Team Neural Nomads</strong>
</p>

## Team Neural Nomads

| Member                    | Role                               | Primary contribution                                                                        |
| ------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------- |
| **Pronway Prosoon Mitra** | System Builder and Logic Architect | Core decision engine, EcoScore, risk analysis, placement, simulator, services, and tests    |
| **Mashfiqur Rahman**      | AI Builder and Pitcher             | Dashboard integration, impact analytics, frontend development, tests and presentation |
| **Pritam Sarkar**         | Designer and Product Builder       | Product design, user experience, documentation, and visual direction               |

## Mentor 

| Name                  | Role           |
| --------------------- | -------------- |
| **Syed Eftasum Alam** | Project Mentor |

**Department of Computer Science and Engineering**  
**Daffodil International University**

---

# 📌 Project Status

> [!IMPORTANT]
> EcoTensor AI is currently a functional simulation and dashboard prototype. It does not control physical GPUs or production workloads.

## Implemented

- Multi-page Streamlit dashboard
- Synthetic GPU telemetry simulator
- Simulated workload queue
- Multi-factor EcoScore calculation
- Deadline-risk analysis
- Thermal-risk analysis
- Workload-risk analysis
- Energy-waste-risk analysis
- Safety-boundary enforcement
- Multi-GPU placement comparison
- Performance, Balanced, and Eco operating modes
- Explainable recommendation generation
- Human approval, rejection, and escalation
- Simulated workload assignment
- Before-versus-after impact analysis
- Persistent JSONL decision history
- CSV exports
- Backend and integration tests

## Planned

- NVIDIA NVML and DCGM telemetry
- Prometheus integration
- Workload-duration prediction
- Live carbon-intensity data
- Carbon-aware temporal scheduling
- Kubernetes and Slurm integration
- REST API
- Database-backed persistence
- Authentication and role-based access
- Production cloud deployment

---

# ❗ Problem Statement

Modern AI workloads depend on high-performance GPUs that consume substantial electricity and generate significant heat.

The challenge is not only the amount of energy used during useful computation. GPU clusters can also waste resources through poor placement, low utilization, execution-idle periods, unnecessary power draw, and repeated use of thermally stressed devices.

## High GPU energy consumption

GPU workloads perform highly parallel computation at high power. Allocated GPUs may also remain active during low-utilization periods, increasing electricity consumption without producing proportional useful work.

## Thermal hotspots

Repeatedly placing workloads on already warm GPUs can increase thermal pressure, trigger throttling, increase cooling demand, and reduce hardware stability.

## Inefficient workload placement

Traditional placement decisions may focus only on GPU availability. They may ignore:

- Temperature
- Power draw
- Existing utilization
- Deadline urgency
- Workload priority
- Delay tolerance
- Idle-resource opportunities

## Rising operational cost

Unnecessary energy consumption directly increases electricity expenditure. Additional heat also increases the burden on cooling infrastructure.

## Performance-versus-efficiency trade-off

Aggressive energy-saving actions can create unacceptable latency or deadline violations. A safe optimization system must preserve urgent and real-time workloads.

## Limited decision transparency

Monitoring tools can show telemetry, but operators still need to determine:

- What action should be taken?
- Which GPU is the safest placement?
- Why is the recommendation appropriate?
- Will the action affect the workload deadline?
- What impact could the decision have?

---

# 💡 Solution

EcoTensor AI provides an explainable decision layer between raw infrastructure telemetry and operator action.

The platform:

1. Collects or simulates GPU telemetry.
2. Reads workload requirements and deadline information.
3. Calculates operational risk across four dimensions.
4. Computes an EcoScore for every GPU-workload combination.
5. Excludes thermally unsafe placements when safe alternatives exist.
6. Selects the strongest eligible GPU.
7. Applies the selected operating mode.
8. Generates an explainable recommendation.
9. Waits for operator approval, rejection, or escalation.
10. Records the decision and estimated impact.

Its core safety principle is:

> **Energy optimization is allowed only when deadline, workload, and thermal risks remain within acceptable boundaries.**

EcoTensor AI treats sustainability as an optimization objective—not as a replacement for performance, reliability, or deadline safety.

---

# ⭐ Key Features

## Feature readiness

| Capability                   | Status | Description                                                                                  |
| ---------------------------- | :----: | -------------------------------------------------------------------------------------------- |
| Simulated GPU monitoring     |   ✅   | Displays temperature, utilization, power, workload, and idle-time telemetry                  |
| Cluster summaries            |   ✅   | Calculates active GPUs, idle GPUs, average temperature, average utilization, and total power |
| Thermal intelligence         |   ✅   | Classifies GPU thermal risk as Low, Medium, High, or Critical                                |
| Energy-waste detection       |   ✅   | Detects idle, low-utilization, and high-power GPU states                                     |
| Workload-aware analysis      |   ✅   | Evaluates workload type, priority, deadline, duration, and delay tolerance                   |
| Smart GPU allocation         |   ✅   | Compares all GPUs and selects the highest-scoring thermally safe placement                   |
| EcoScore                     |   ✅   | Produces an explainable GPU-workload suitability score from 0 to 100                         |
| Deadline-Safe Sustainability |   ✅   | Blocks optional energy-saving actions when deadline or workload risk is unsafe               |
| Operating modes              |   ✅   | Supports Performance, Balanced, and Eco policies                                             |
| Explainable recommendations  |   ✅   | Returns action, reason, risk, score, rating, and selected GPU                                |
| Human-in-the-loop control    |   ✅   | Allows approval, rejection, and further-review escalation                                    |
| Simulated assignment         |   ✅   | Updates GPU and workload state after operator approval                                       |
| Impact analytics             |   ✅   | Estimates power, energy, cost, temperature, and utilization differences                      |
| Decision history             |   ✅   | Stores structured recommendation records in JSON Lines format                                |
| CSV export                   |   ✅   | Exports impact reports and decision-history tables                                           |
| Workload prediction          |   🧭   | Planned; current execution duration is provided as workload input                            |
| Live carbon optimization     |   🧭   | Planned; current prototype does not consume grid carbon-intensity data                       |
| Physical GPU control         |   🧭   | Planned; no real infrastructure action is performed                                          |

---

## EcoScore

EcoScore is a transparent score between `0` and `100` representing the suitability of a GPU-workload combination.

| Component                 | Maximum contribution |
| ------------------------- | -------------------: |
| Thermal condition         |                   30 |
| Available GPU capacity    |                   25 |
| Power efficiency          |                   20 |
| Idle-resource opportunity |                   10 |
| Deadline safety           |                   10 |
| Workload safety           |                    5 |
| **Total**                 |              **100** |

### EcoScore ratings

|    Score | Rating    |
| -------: | --------- |
| `80–100` | Excellent |
|  `60–79` | Good      |
|  `40–59` | Moderate  |
|   `0–39` | Poor      |

## Risk dimensions

| Risk dimension    | Evaluated inputs                                                     |
| ----------------- | -------------------------------------------------------------------- |
| Deadline risk     | Deadline remaining, expected duration, priority, and delay tolerance |
| Thermal risk      | GPU temperature                                                      |
| Workload risk     | Workload type, priority, and delay tolerance                         |
| Energy-waste risk | Utilization, power draw, idle duration, and workload presence        |

The overall risk is the highest active risk level.

## Operating modes

| Mode            | Performance | Efficiency | Thermal | Delay policy                |
| --------------- | ----------: | ---------: | ------: | --------------------------- |
| **Performance** |         60% |        20% |     20% | Optional delay disabled     |
| **Balanced**    |         40% |        35% |     25% | Safe delay allowed          |
| **Eco**         |         20% |        55% |     25% | Higher efficiency threshold |

Safety rules override every operating mode.

---

# ⚡ Quick Start

## Prerequisites

- Git
- Python 3.12
- `pip`

## Clone the repository

```bash
git clone https://github.com/void-pronway/EcoTensor-AI.git
cd EcoTensor-AI
```

## Create a virtual environment

### Windows

```powershell
py -3.12 -m venv .venv
```

### macOS or Linux

```bash
python3.12 -m venv .venv
```

## Activate the environment

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

### macOS or Linux

```bash
source .venv/bin/activate
```

## Verify the Python version

```bash
python --version
```

Expected:

```text
Python 3.12.x
```

## Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Start the dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open:

```text
http://localhost:8501
```

## Run the telemetry simulator

```bash
python -m backend.simulator.simulator
```

The command-line simulator updates synthetic GPU telemetry every two seconds.

## Run the test suite

```bash
python -m unittest discover -s tests -t . -p "test_*.py" -v
```

Expected result:

```text
Ran 83 tests

OK
```

---

# 🏗 System Architecture

EcoTensor AI currently runs as a modular Python application.

Streamlit provides the user interface, while backend modules implement telemetry simulation, typed data models, risk analysis, EcoScore calculation, GPU placement, operating policies, decision generation, impact analysis, and decision logging.

```mermaid
flowchart LR
    OPERATOR[Infrastructure Operator]

    subgraph DASHBOARD[Streamlit Dashboard]
        HOME[Application Home]
        CLUSTER[Cluster Overview]
        WORKLOADS[Workload Manager]
        DECISION[Decision Center]
        SETTINGS[Operating Modes]
        ANALYTICS[Impact Analysis]
        HISTORY[Decision Log]
        SESSION[(Session State)]
    end

    subgraph SERVICES[Backend Service Layer]
        TELEMETRY_SERVICE[Telemetry Service]
        WORKLOAD_SERVICE[Workload Service]
        DECISION_SERVICE[Decision Service]
        IMPACT_SERVICE[Impact Service]
        HISTORY_SERVICE[History Service]
    end

    subgraph ENGINE[EcoTensor Decision Engine]
        RISK[Risk Assessment]
        SCORE[EcoScore]
        SAFETY[Safety Boundary]
        PLACEMENT[GPU Placement]
        POLICY[Operating Policy]
        EXPLAIN[Explanation Generator]
    end

    SIMULATOR[Synthetic GPU and Workload Simulator]
    MODELS[GPU and Workload Models]
    IMPACT[Impact Calculator]
    LOGGING[Decision Logger]
    JSONL[(decision_log.jsonl)]

    OPERATOR --> DASHBOARD

    CLUSTER --> TELEMETRY_SERVICE
    WORKLOADS --> WORKLOAD_SERVICE
    DECISION --> DECISION_SERVICE
    ANALYTICS --> IMPACT_SERVICE
    HISTORY --> HISTORY_SERVICE
    SETTINGS <--> SESSION
    DECISION <--> SESSION

    SIMULATOR --> MODELS
    TELEMETRY_SERVICE --> MODELS
    WORKLOAD_SERVICE --> MODELS
    MODELS --> RISK
    MODELS --> SCORE

    RISK --> SAFETY
    SCORE --> PLACEMENT
    SAFETY --> PLACEMENT
    PLACEMENT --> POLICY
    POLICY --> EXPLAIN
    EXPLAIN --> DECISION

    IMPACT_SERVICE --> IMPACT
    IMPACT --> ANALYTICS

    DECISION --> LOGGING
    LOGGING --> JSONL
    JSONL --> HISTORY_SERVICE
```

## Architectural responsibilities

| Layer             | Responsibility                                                                |
| ----------------- | ----------------------------------------------------------------------------- |
| Dashboard         | Visualization, operator interaction, settings, approval controls, and exports |
| Services          | Converts backend objects into dashboard-ready data                            |
| Models            | Defines typed GPU, workload, and decision structures                          |
| Simulator         | Generates synthetic GPU telemetry and workload queues                         |
| Risk engine       | Evaluates deadline, thermal, workload, and energy-waste risk                  |
| EcoScore engine   | Scores the suitability of each GPU-workload combination                       |
| Placement engine  | Selects the strongest thermally safe GPU                                      |
| Policy engine     | Applies Performance, Balanced, or Eco behavior                                |
| Safety boundary   | Blocks unsafe energy-saving actions                                           |
| Explanation layer | Produces human-readable decision reasoning                                    |
| Impact engine     | Estimates operational differences                                             |
| Logging layer     | Persists decision records to JSONL                                            |

---

# 🔄 Sense → Score → Decide → Explain

## 1. Sense

EcoTensor AI reads the current infrastructure and workload state.

### GPU inputs

- GPU identifier
- Temperature
- Utilization
- Power usage
- Idle time
- Current workload

### Workload inputs

- Workload identifier
- Workload name
- Workload type
- Priority
- Deadline remaining
- Estimated duration
- Delay tolerance
- Current assignment

### Policy input

- Performance Mode
- Balanced Mode
- Eco Mode

---

## 2. Score

The platform evaluates every GPU-workload combination.

It calculates:

- Deadline risk
- Thermal risk
- Workload risk
- Energy-waste risk
- Overall risk
- EcoScore
- EcoScore rating
- Thermal placement safety

A high EcoScore represents a safer and more energy-efficient combination.

---

## 3. Decide

The placement engine first evaluates all available GPUs.

Thermally safe GPUs are prioritized. The engine then selects the candidate with:

1. Highest EcoScore
2. Lower temperature when scores are tied
3. Lower power usage when temperature is also tied

The decision engine can recommend:

| Recommendation           | Meaning                                                        |
| ------------------------ | -------------------------------------------------------------- |
| `Run now`                | Execute immediately on the selected GPU                        |
| `Move workload`          | Move work away from a thermally unsafe GPU                     |
| `Delay workload`         | Delay a flexible job when the current placement is inefficient |
| `Keep current placement` | No safer or more efficient action is currently available       |

---

## 4. Explain

Every recommendation includes:

- Recommended GPU
- Recommended action
- EcoScore
- EcoScore rating
- Deadline risk
- Thermal risk
- Workload risk
- Energy-waste risk
- Overall risk
- Placement-safety result
- Optimization-allowed result
- Human-readable explanation

---

## Human review and audit

After the core workflow, the operator can:

1. Approve the recommendation
2. Reject the recommendation
3. Request further review
4. Add an operator note
5. Apply a simulated assignment
6. Store the decision in persistent history

```mermaid
flowchart TD
    SENSE[Sense<br/>Telemetry + Workload + Policy]
    SCORE[Score<br/>EcoScore + Risk Assessment]
    SAFE{Safety Boundary}
    DECIDE[Decide<br/>Select GPU + Action]
    EXPLAIN[Explain<br/>Reason + Risk + Impact]
    REVIEW{Operator Review}
    APPROVE[Approve]
    REJECT[Reject]
    ESCALATE[Request Further Review]
    APPLY[Apply Simulated Assignment]
    LOG[Persist Decision Record]
    IMPACT[Estimate Before vs After Impact]

    SENSE --> SCORE
    SCORE --> SAFE
    SAFE -->|Safe| DECIDE
    SAFE -->|Unsafe optimization| DECIDE
    DECIDE --> EXPLAIN
    EXPLAIN --> REVIEW

    REVIEW -->|Approve| APPROVE
    REVIEW -->|Reject| REJECT
    REVIEW -->|Escalate| ESCALATE

    APPROVE --> APPLY
    APPLY --> LOG
    REJECT --> LOG
    ESCALATE --> LOG
    LOG --> IMPACT
```

---

# 🤖 Decision Intelligence

EcoTensor AI currently uses transparent, deterministic, rule-based decision intelligence.

It does **not** currently use:

- A trained neural network
- Reinforcement learning
- A large language model
- Historical workload prediction
- Live carbon forecasting

This design makes every decision inspectable and testable.

## Deadline safety

Deadline risk is determined from workload slack:

```text
Slack Time
= Deadline Remaining
- Estimated Execution Duration
```

The system increases risk when:

- The workload cannot finish before the deadline
- Very little deadline slack remains
- A high-priority, non-delay-tolerant workload is approaching its deadline

## Thermal safety

|   Temperature | Risk     |
| ------------: | -------- |
|    Below 60°C | Low      |
|       60–74°C | Medium   |
|       75–84°C | High     |
| 85°C or above | Critical |

High and Critical thermal-risk GPUs are excluded when a safe alternative exists.

## Workload safety

Real-time, high-priority, non-delay-tolerant workloads receive Critical workload risk.

This prevents optional energy-saving delays from affecting urgent services.

## Energy-waste detection

The engine detects potentially wasteful states such as:

- No workload with long idle duration
- Very low utilization with high power consumption
- Low utilization combined with elevated power
- Idle or lightly used GPU capacity

## Safety-boundary behavior

Energy-saving optimization is blocked when any of the following is High or Critical:

- Deadline risk
- Thermal risk
- Workload risk

Energy-waste risk can indicate an optimization opportunity, but it does not override deadline or thermal safety.

---

# 🛒 NovaCart Flash-Sale Demo

The NovaCart scenario demonstrates how EcoTensor AI can protect a time-sensitive flash-sale inference workload while avoiding an already busy and thermally stressed GPU.

> [!NOTE]
> NovaCart is an illustrative hackathon scenario evaluated using the current deterministic decision engine and dashboard demonstration snapshot.

## Scenario

NovaCart is preparing for a flash sale. A real-time inference service must process customer requests with a strict five-minute deadline.

### Incoming workload

```python
Workload(
    workload_id="NOVA-001",
    name="NovaCart Flash-Sale Inference",
    workload_type="Real-Time",
    priority="High",
    deadline_minutes=5,
    estimated_duration_minutes=4,
    delay_tolerant=False,
)
```

## Initial cluster state

| GPU   | Temperature | Utilization | Power | Current workload |
| ----- | ----------: | ----------: | ----: | ---------------- |
| GPU-1 |        78°C |         85% | 230 W | LLM Inference    |
| GPU-2 |        48°C |         20% |  95 W | Batch Processing |
| GPU-3 |        35°C |          0% |  40 W | Idle             |
| GPU-4 |        65°C |         70% | 190 W | Model Training   |

## Initial inefficient approach

A naive strategy could send the request to GPU-1 because it is already processing inference traffic.

However, GPU-1 is:

- Already 85% utilized
- Drawing 230 W
- Operating at 78°C
- Classified as High thermal risk
- Running an existing workload

## EcoTensor AI analysis

The engine compares the workload against every GPU.

| GPU   | EcoScore | Rating    | Thermal risk | Thermally safe |
| ----- | -------: | --------- | ------------ | :------------: |
| GPU-1 |       17 | Poor      | High         |       No       |
| GPU-2 |       78 | Good      | Low          |      Yes       |
| GPU-3 |       88 | Excellent | Low          |      Yes       |
| GPU-4 |       43 | Moderate  | Medium       |      Yes       |

## Recommendation

| Decision property                  | Result        |
| ---------------------------------- | ------------- |
| Selected GPU                       | **GPU-3**     |
| EcoScore                           | **88/100**    |
| Rating                             | **Excellent** |
| Deadline risk                      | High          |
| Workload risk                      | Critical      |
| Thermal risk                       | Low           |
| Energy-waste risk                  | High          |
| Overall risk                       | Critical      |
| Placement safe                     | Yes           |
| Energy-saving optimization allowed | No            |
| Recommended action                 | **Run now**   |

The result `optimization_allowed = false` means that delaying or slowing the workload is unsafe. It does not mean that the selected GPU placement is unsafe.

### Explanation

> Run NovaCart Flash-Sale Inference immediately because deadline or workload risk is unsafe. The safety boundary overrides Balanced Mode.

## Simulated post-assignment state

| Metric      |        GPU-3 after assignment |
| ----------- | ----------------------------: |
| Temperature |                          47°C |
| Utilization |                           25% |
| Power usage |                          95 W |
| Idle time   |                     0 minutes |
| Workload    | NovaCart Flash-Sale Inference |

## Demo flow

1. Open **Cluster Overview**.
2. Inspect GPU temperature, power, utilization, and thermal risk.
3. Open **Workload Manager**.
4. Select the NovaCart flash-sale workload.
5. Open **Decision Center**.
6. Review GPU comparisons and EcoScore.
7. Inspect the safety-boundary explanation.
8. Approve the recommendation.
9. Apply the simulated workload assignment.
10. Open **Decision Log** to inspect the recorded result.
11. Open **Impact Analysis** to compare baseline and optimized operation.

---

# 🖥 Dashboard Modules

## Cluster Overview

The Cluster Overview page provides:

- Total GPU count
- Active and idle GPU count
- Average temperature
- Average utilization
- Total power usage
- GPU-level telemetry cards
- Thermal-risk indicators
- Full telemetry table

The current dashboard requests a fresh simulated snapshot when Streamlit reruns.

## Thermal Intelligence

Thermal intelligence is integrated into the Cluster Overview and Decision Center.

It includes:

- Per-GPU thermal-risk classification
- High and Critical temperature warnings
- Thermally safe placement filtering
- Selected-GPU thermal context
- Workload-movement recommendations for unsafe GPUs

A dedicated spatial rack-level heatmap is planned.

## Workload Manager

The Workload Manager displays:

- Workload name and identifier
- Workload type
- Priority
- Deadline
- Estimated duration
- Deadline slack
- Delay tolerance
- Current assignment
- Deadline-risk classification
- Queue summary

## Optimization Recommendation

The Decision Center displays:

- Selected workload
- Recommended GPU
- EcoScore and rating
- Recommended action
- Placement-safety result
- Selected GPU telemetry
- Full risk assessment
- Comparison of all GPU candidates
- Human-readable explanation

It also supports:

- Approval
- Rejection
- Further-review escalation
- Operator notes
- Simulated assignment
- Session-level operator history

## Simulation Mode

The simulator provides:

- Four synthetic GPUs
- Randomized utilization changes
- Power updates derived from utilization
- Temperature movement toward a simulated thermal target
- Idle-time progression
- A two-second command-line refresh interval

Run it with:

```bash
python -m backend.simulator.simulator
```

## Settings

The Settings page controls:

- Performance Mode
- Balanced Mode
- Eco Mode
- Performance priority
- Efficiency priority
- Thermal priority
- Delay policy

The selected mode is stored in Streamlit Session State and used by the Decision Center.

## Analytics

The Impact Analysis page provides:

- Workload-risk summary
- Configurable simulation duration
- Configurable electricity rate
- Baseline-versus-optimized comparison
- Power reduction
- Energy saved
- Estimated cost saved
- Temperature improvement
- Utilization change
- Visual bar charts
- CSV export

## Decision Log

The Decision Log page provides:

- Persistent JSONL history
- Total decision count
- Applied assignment count
- Safe placement count
- Average EcoScore
- Recommendation-action summary
- Detailed decision inspection
- Asia/Dhaka timestamp presentation
- CSV export

---

# 📷 Screenshots

> Add final screenshots under `docs/images/` before publishing a release.

<table>
<tr>
<td width="50%">

### Cluster Overview

![Cluster Overview](docs/images/cluster-overview.png)

Cluster summaries, GPU cards, utilization, power, workload status, and thermal risk.

</td>
<td width="50%">

### Thermal Intelligence

![Thermal Intelligence](docs/images/thermal-intelligence.png)

GPU-level temperature analysis, thermal-risk labels, and safety warnings.

</td>
</tr>

<tr>
<td width="50%">

### Optimization Recommendation

![Optimization Recommendation](docs/images/optimization-recommendation.png)

Selected GPU, EcoScore, recommendation, explanation, and risk assessment.

</td>
<td width="50%">

### Simulation Mode

![Simulation Mode](docs/images/simulation-mode.png)

Synthetic GPU telemetry updating through the command-line simulator.

</td>
</tr>

<tr>
<td width="50%">

### Impact Analytics

![Impact Analytics](docs/images/impact-analytics.png)

Baseline and optimized power, energy, temperature, utilization, and cost estimates.

</td>
<td width="50%">

### Decision History

![Decision History](docs/images/decision-history.png)

Persistent recommendation history, EcoScores, risk results, and assignment status.

</td>
</tr>
</table>

---

# 📊 Performance Metrics

## Prototype validation

| Metric                | Current result |
| --------------------- | -------------: |
| Automated tests       | **39 passing** |
| Simulated GPUs        |              4 |
| Sample workloads      |              4 |
| Operating modes       |              3 |
| Risk dimensions       |              4 |
| Main dashboard pages  |              6 |
| EcoScore range        |          0–100 |
| Persistent log format |     JSON Lines |
| Export format         |            CSV |

## Built-in impact scenario

The Impact Analysis service includes a configurable demonstration scenario.

### Baseline

| Metric      | Value |
| ----------- | ----: |
| GPU         | GPU-1 |
| Power       | 230 W |
| Temperature |  75°C |
| Utilization |   85% |

### Optimized

| Metric      | Value |
| ----------- | ----: |
| GPU         | GPU-3 |
| Power       | 106 W |
| Temperature |  50°C |
| Utilization |   30% |

### One-hour estimate at ৳12/kWh

| Metric                  |      Estimated result |
| ----------------------- | --------------------: |
| Power reduction         |                 124 W |
| Power reduction         |                53.91% |
| Energy saved            |             0.124 kWh |
| Estimated cost saved    |                ৳1.488 |
| Temperature improvement |                  25°C |
| Utilization change      | -55 percentage points |

> [!CAUTION]
> These results are deterministic simulation estimates based on predefined GPU states. They are not measurements from a physical data center and must not be interpreted as verified production savings.

## Impact formulas

```text
Power Reduction
= Baseline Power
- Optimized Power
```

```text
Energy Saved
= Power Reduction
× Duration
```

```text
Estimated Cost Saved
= Energy Saved
× Electricity Rate
```

Future carbon-aware calculation:

```text
Estimated Operational Carbon
= Energy Consumption
× Grid Carbon Intensity
```

Live carbon-intensity data and carbon calculations are not implemented in the current version.

---

# 🛠 Technology Stack

| Area              | Technology                    | Purpose                                                 |
| ----------------- | ----------------------------- | ------------------------------------------------------- |
| User interface    | Streamlit 1.60.0              | Multi-page dashboard and operator controls              |
| Backend           | Python 3.12                   | Decision logic, services, simulation, and models        |
| Data models       | Python dataclasses            | Typed GPU, workload, and decision structures            |
| Data presentation | Pandas                        | Tables, charts, and CSV exports                         |
| AI decision layer | Explainable rule-based engine | EcoScore, risk analysis, placement, and recommendations |
| Simulation        | Python `random` and `time`    | Synthetic GPU telemetry                                 |
| Persistence       | JSON Lines                    | Decision-history storage                                |
| Session state     | Streamlit Session State       | Current mode, assignments, notes, and operator actions  |
| Time handling     | `datetime` and `zoneinfo`     | UTC storage and Asia/Dhaka display                      |
| Testing           | Python `unittest`             | Unit and integration testing                            |
| Version control   | Git and GitHub                | Collaboration and source management                     |
| Database          | Not implemented               | JSONL is used for current persistent history            |
| HTTP API          | Not implemented               | Dashboard imports Python services directly              |
| Cloud deployment  | Not configured                | Production deployment is roadmap work                   |

---

# 📂 Project Structure

```text
EcoTensor-AI/
├── backend/
│   ├── core/
│   │   ├── deadline_risk.py
│   │   ├── decision_engine.py
│   │   ├── decision_log.py
│   │   ├── decision_pipeline.py
│   │   ├── ecoscore.py
│   │   ├── energy_waste_risk.py
│   │   ├── gpu_placement.py
│   │   ├── impact_analysis.py
│   │   ├── operating_modes.py
│   │   ├── risk_assessment.py
│   │   ├── safety_boundary.py
│   │   ├── thermal_risk.py
│   │   └── workload_risk.py
│   │
│   ├── models/
│   │   ├── decision_output.py
│   │   ├── gpu_telemetry.py
│   │   └── workload.py
│   │
│   ├── services/
│   │   ├── decision_history_service.py
│   │   ├── decision_service.py
│   │   ├── impact_service.py
│   │   ├── telemetry_service.py
│   │   └── workload_service.py
│   │
│   ├── simulator/
│   │   ├── simulator.py
│   │   └── workload_queue.py
│   │
│   └── utils/
│
├── dashboard/
│   ├── app.py
│   ├── assets/
│   ├── components/
│   │   └── demo_data.py
│   └── pages/
│       ├── 1_Cluster_Overview.py
│       ├── 2_Workload_Manager.py
│       ├── 3_Decision_Center.py
│       ├── 4_Settings.py
│       ├── 5_Impact_Analysis.py
│       └── 6_Decision_Log.py
│
├── data/
│   └── decision_log.jsonl
│
├── docs/
│
├── tests/
│   ├── backend/
│   │   ├── test_decision_engine.py
│   │   ├── test_impact_analysis.py
│   │   ├── test_risks.py
│   │   └── test_services.py
│   │
│   └── integration/
│       └── test_decision_pipeline.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Directory responsibilities

| Directory            | Responsibility                                                       |
| -------------------- | -------------------------------------------------------------------- |
| `backend/core/`      | EcoScore, risk, safety, placement, policy, logging, and impact logic |
| `backend/models/`    | Shared data structures                                               |
| `backend/services/`  | Dashboard-facing service interfaces                                  |
| `backend/simulator/` | Synthetic GPUs and workload queues                                   |
| `dashboard/`         | Streamlit user interface                                             |
| `data/`              | Persistent runtime decision records                                  |
| `docs/`              | Documentation and screenshot assets                                  |
| `tests/backend/`     | Backend unit tests                                                   |
| `tests/integration/` | Complete decision-pipeline tests                                     |

---

# ⚙ Installation and Setup

## 1. Clone the repository

```bash
git clone https://github.com/void-pronway/EcoTensor-AI.git
cd EcoTensor-AI
```

## 2. Create a virtual environment

```bash
python -m venv .venv
```

## 3. Activate the virtual environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

### macOS or Linux

```bash
source .venv/bin/activate
```

## 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The repository currently pins:

```text
streamlit==1.60.0
```

Streamlit installs its required transitive dependencies, including Pandas.

## 5. Start the application

```bash
streamlit run dashboard/app.py
```

## 6. Open the dashboard

```text
http://localhost:8501
```

## 7. Stop the server

Press:

```text
Ctrl + C
```

## Optional backend commands

Run the complete decision pipeline:

```bash
python -m backend.core.decision_pipeline
```

Run the telemetry simulator:

```bash
python -m backend.simulator.simulator
```

Run the impact calculator:

```bash
python -m backend.core.impact_analysis
```

---

# 🔑 Environment Configuration

The current prototype does not require a `.env` file or environment variables.

Configuration is managed through:

- Backend constants
- Streamlit Session State
- Dashboard controls
- Operating-mode settings
- Impact Analysis inputs

## Runtime configuration

| Configuration      | Location                  | Default    |
| ------------------ | ------------------------- | ---------- |
| Operating mode     | Settings page             | Balanced   |
| Impact duration    | Impact Analysis page      | 60 minutes |
| Electricity rate   | Impact Analysis page      | ৳12/kWh    |
| Currency           | Impact service            | BDT        |
| Persistent history | `data/decision_log.jsonl` | Local file |
| Dashboard port     | Streamlit                 | 8501       |

## State persistence

| Data                        | Storage behavior           |
| --------------------------- | -------------------------- |
| Operating mode              | Current Streamlit session  |
| Simulated GPU assignments   | Current Streamlit session  |
| Operator notes              | Current Streamlit session  |
| Operator-action log         | Current Streamlit session  |
| Structured decision history | Persistent JSONL file      |
| Impact report               | Generated on demand        |
| CSV exports                 | Downloaded by the operator |

> [!WARNING]
> Streamlit Session State is cleared when the user session ends. Persistent structured decisions remain in `data/decision_log.jsonl`.

---

# 🌐 Service API Documentation

## Current API model

EcoTensor AI does not currently expose an HTTP or REST API.

The Streamlit dashboard imports Python service functions directly from `backend/services/`.

## Telemetry service

| Function                    | Parameters               | Returns                    | Purpose                                |
| --------------------------- | ------------------------ | -------------------------- | -------------------------------------- |
| `get_dashboard_telemetry()` | `update_cycles: int = 1` | List of GPU dictionaries   | Creates a simulated telemetry snapshot |
| `get_cluster_summary()`     | Telemetry list           | Cluster summary dictionary | Calculates fleet-level metrics         |

## Workload service

| Function                    | Parameters    | Returns                       | Purpose                               |
| --------------------------- | ------------- | ----------------------------- | ------------------------------------- |
| `get_dashboard_workloads()` | None          | List of workload dictionaries | Returns the sample workload queue     |
| `get_workload_summary()`    | Workload list | Workload summary dictionary   | Calculates queue and priority metrics |

## Decision service

| Function                    | Parameters                 | Returns               | Purpose                            |
| --------------------------- | -------------------------- | --------------------- | ---------------------------------- |
| `parse_operating_mode()`    | Mode name                  | `OperatingMode`       | Validates and converts a mode name |
| `get_dashboard_decisions()` | Mode name and logging flag | Decision dictionaries | Processes all sample workloads     |

## Impact service

| Function                 | Parameters                           | Returns           | Purpose                                    |
| ------------------------ | ------------------------------------ | ----------------- | ------------------------------------------ |
| `get_dashboard_impact()` | Duration, electricity rate, currency | Impact dictionary | Returns baseline and optimized impact data |

## History service

| Function                           | Parameters       | Returns            | Purpose                        |
| ---------------------------------- | ---------------- | ------------------ | ------------------------------ |
| `get_dashboard_decision_history()` | Limit and order  | Decision records   | Reads persistent JSONL history |
| `get_decision_history_summary()`   | Decision records | Summary dictionary | Calculates audit metrics       |

## Example usage

```python
from backend.services.decision_service import get_dashboard_decisions

decisions = get_dashboard_decisions(
    mode_name="Balanced",
    log_results=False,
)

for decision in decisions:
    print(
        decision["workload_name"],
        decision["selected_gpu_id"],
        decision["ecoscore"],
        decision["recommended_action"],
    )
```

## Example decision response

```json
{
  "workload_id": "JOB-001",
  "workload_name": "Customer Support LLM",
  "selected_gpu_id": "GPU-3",
  "operating_mode": "Balanced",
  "ecoscore": 88,
  "rating": "Excellent",
  "recommended_action": "Run now",
  "deadline_risk": "High",
  "thermal_risk": "Low",
  "workload_risk": "High",
  "energy_waste_risk": "High",
  "overall_risk": "High",
  "placement_safe": true,
  "optimization_allowed": false,
  "assignment_applied": true
}
```

## Future API direction

A production version can expose the existing service layer through FastAPI for:

- Telemetry ingestion
- Workload submission
- Recommendation analysis
- Operator approval
- Execution confirmation
- Decision-history retrieval
- Impact estimation
- Settings management

These HTTP endpoints are not implemented in the current repository.

---

# 🧪 Testing

EcoTensor AI uses Python's built-in `unittest` framework.

## Run all tests

```bash
python -m unittest discover -s tests -t . -p "test_*.py" -v
```

## Current result

```text
Ran 39 tests

OK
```

## Test coverage areas

- EcoScore calculation
- Deadline-risk calculation
- Thermal-risk calculation
- Workload-risk calculation
- Energy-waste-risk calculation
- Safety-boundary enforcement
- GPU placement
- Performance Mode behavior
- Balanced Mode behavior
- Eco Mode behavior
- Urgent workload protection
- Stateful queue processing
- Decision logging
- Telemetry services
- Workload services
- Impact calculations
- Decision-history summaries

## Test structure

```text
tests/
├── backend/
│   ├── test_decision_engine.py
│   ├── test_impact_analysis.py
│   ├── test_risks.py
│   └── test_services.py
└── integration/
    └── test_decision_pipeline.py
```

## Run one test module

```bash
python -m unittest tests.backend.test_decision_engine -v
```

---

# 🚀 Deployment

## Current deployment model

EcoTensor AI is designed to run as a local Streamlit application.

```bash
streamlit run dashboard/app.py
```

For a Python-compatible server:

```bash
streamlit run dashboard/app.py \
  --server.address 0.0.0.0 \
  --server.port 8501
```

## Production requirements

Before production deployment, the project should add:

- Docker configuration
- Health checks
- Database persistence
- Authentication
- Role-based authorization
- Secret management
- HTTPS
- Reverse proxy configuration
- Structured logging
- Metrics and tracing
- Backup and retention policies
- Multi-user state isolation
- Automated CI/CD

No Dockerfile, Kubernetes manifest, or cloud deployment configuration is currently included.

---

# ⚠ Current Limitations

- GPU telemetry is synthetic.
- The Cluster Overview refreshes when Streamlit reruns; it is not continuous browser-side streaming.
- The command-line simulator updates every two seconds.
- No physical GPU is controlled.
- No production workload is migrated.
- No NVIDIA DCGM, NVML, or Prometheus integration exists.
- No Kubernetes or Slurm integration exists.
- Workload duration is supplied rather than predicted.
- No trained machine-learning model is used.
- No reinforcement-learning policy is used.
- Carbon intensity is not collected.
- Carbon emissions are not currently calculated.
- Impact estimates compare predefined simulated GPU states.
- Results are not cluster-wide production measurements.
- Operator notes are session-based.
- There is no database.
- There is no HTTP API.
- There is no authentication or authorization.
- No production deployment configuration is included.
- No license file is currently present.

---

# 🗺 Roadmap

## Phase 1 — Prototype hardening

- Timed dashboard refresh
- Dedicated thermal heatmap
- Configurable cluster size
- Additional workload scenarios
- Stronger persistent operator audit records
- Centralized configuration
- Streamlit interface tests
- Continuous integration

## Phase 2 — Real telemetry

- NVIDIA NVML integration
- NVIDIA DCGM integration
- Prometheus ingestion
- Real GPU power measurements
- Real temperature histories
- Multi-node cluster modeling
- Heterogeneous GPU profiles

## Phase 3 — Predictive intelligence

- Workload-duration prediction
- Queue-delay prediction
- Thermal forecasting
- Anomaly detection
- Adaptive EcoScore thresholds
- Historical decision learning
- Workload performance profiles

## Phase 4 — Carbon-aware optimization

- Live regional carbon-intensity APIs
- Carbon-impact calculation
- Time-varying electricity prices
- Carbon-aware workload deferral
- Low-carbon execution windows
- Carbon-budget policies
- Safe temporal workload shifting
- Regional workload placement

## Phase 5 — Infrastructure integration

- Kubernetes GPU discovery
- Kubernetes scheduling adapter
- Slurm integration
- Ray integration
- NVIDIA MIG awareness
- Cloud GPU provider integrations
- Approved execution workflows

## Phase 6 — Production platform

- FastAPI service
- PostgreSQL persistence
- JWT or managed identity
- Organization-level tenancy
- Viewer, Operator, and Administrator roles
- Docker deployment
- Kubernetes operator
- Observability
- Audit retention
- Automated backups
- CI/CD pipelines

---

# 🤝 Contributing

Contributions should preserve EcoTensor AI's core principles:

- Deadline-safe sustainability
- Explainable decision logic
- Human operator control
- Clear simulation boundaries
- Separation between recommendation and action
- No unverified production-savings claims

## Development workflow

```bash
git checkout develop
git pull origin develop
git checkout -b feature/<feature-name>
```

## Run tests

```bash
python -m unittest discover -s tests -t . -p "test_*.py" -v
```

## Commit changes

```bash
git status
git add .
git commit -m "Add concise description of the change"
```

## Push the branch

```bash
git push -u origin feature/<feature-name>
```

Open pull requests against `develop`.

## Contribution guidelines

- Keep decision logic inside `backend/core/`.
- Keep shared data structures inside `backend/models/`.
- Keep dashboard-facing transformations inside `backend/services/`.
- Keep UI code inside `dashboard/`.
- Add tests for decision-rule changes.
- Do not duplicate EcoScore logic in dashboard files.
- Do not commit virtual environments, cache files, or secrets.
- Clearly label planned features.
- Do not present simulation estimates as production measurements.

# 🙏 Acknowledgements

EcoTensor AI is built with:

- Python
- Streamlit
- Pandas
- Python dataclasses
- Python `unittest`
- Git
- GitHub

The project's technical direction is informed by research on:

- GPU cluster scheduling
- Low GPU utilization
- Execution-idle energy waste
- Thermal-aware workload placement
- Energy-efficient deep-learning execution
- Deadline-aware scheduling
- GPU resource fragmentation
- Carbon-aware computing
- Explainable infrastructure decision support

EcoTensor AI combines these concerns into a transparent, cost-aware, thermal-safe, and human-controlled GPU infrastructure prototype.

---

<div align="center">

## EcoTensor AI

### Sense → Score → Decide → Explain

**Lower waste. Safer thermals. Protected deadlines. Transparent decisions.**

Built by **Team Neural Nomads**

</div>
