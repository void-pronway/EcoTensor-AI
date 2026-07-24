import unittest

from backend.core.decision_engine import make_decision
from backend.core.ecoscore import calculate_ecoscore
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode
from backend.core.safety_boundary import evaluate_safety_boundary
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


class DecisionEngineTests(unittest.TestCase):
    """
    Test EcoScore, safety boundaries, GPU placement,
    and mode-aware decisions.
    """

    def setUp(self):
        self.idle_gpu = GPUTelemetry(
            gpu_id="GPU-3",
            temperature=35,
            utilization=0,
            power_usage=40,
            idle_time=25,
            workload=None,
        )

        self.flexible_workload = Workload(
            workload_id="JOB-002",
            name="Nightly Data Processing",
            workload_type="Batch",
            priority="Low",
            deadline_minutes=120,
            estimated_duration_minutes=30,
            delay_tolerant=True,
        )

    def test_ecoscore_is_100_for_efficient_gpu(self):
        result = calculate_ecoscore(
            self.idle_gpu,
            self.flexible_workload,
        )

        self.assertEqual(result["score"], 100)
        self.assertEqual(result["rating"], "Excellent")

    def test_safety_boundary_allows_safe_optimization(self):
        result = evaluate_safety_boundary(
            self.idle_gpu,
            self.flexible_workload,
        )

        self.assertTrue(result["optimization_allowed"])
        self.assertEqual(result["blocking_reasons"], [])

    def test_safety_boundary_blocks_urgent_workload(self):
        urgent_workload = Workload(
            workload_id="JOB-004",
            name="Fraud Detection Service",
            workload_type="Real-Time",
            priority="High",
            deadline_minutes=5,
            estimated_duration_minutes=4,
            delay_tolerant=False,
        )

        result = evaluate_safety_boundary(
            self.idle_gpu,
            urgent_workload,
        )

        self.assertFalse(result["optimization_allowed"])
        self.assertGreater(
            len(result["blocking_reasons"]),
            0,
        )

    def test_gpu_placement_selects_idle_gpu(self):
        gpus = [
            GPUTelemetry(
                gpu_id="GPU-1",
                temperature=78,
                utilization=85,
                power_usage=230,
                idle_time=0,
                workload="LLM Inference",
            ),
            GPUTelemetry(
                gpu_id="GPU-2",
                temperature=48,
                utilization=20,
                power_usage=95,
                idle_time=5,
                workload="Batch Processing",
            ),
            self.idle_gpu,
        ]

        result = select_best_gpu(
            gpus,
            self.flexible_workload,
        )

        selected_gpu = result["selected_gpu"]

        self.assertEqual(selected_gpu.gpu_id, "GPU-3")
        self.assertTrue(result["placement_safe"])

    def test_performance_mode_runs_now(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-2",
            temperature=65,
            utilization=55,
            power_usage=150,
            idle_time=0,
            workload="Current Workload",
        )

        result = make_decision(
            gpu,
            self.flexible_workload,
            OperatingMode.PERFORMANCE,
        )

        self.assertEqual(result["action"], "Run now")
        self.assertEqual(result["mode"], "Performance")

    def test_balanced_mode_runs_high_score_workload(self):
        result = make_decision(
            self.idle_gpu,
            self.flexible_workload,
            OperatingMode.BALANCED,
        )

        self.assertEqual(result["action"], "Run now")
        self.assertEqual(result["mode"], "Balanced")

    def test_eco_mode_delays_inefficient_combination(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-2",
            temperature=65,
            utilization=55,
            power_usage=150,
            idle_time=0,
            workload="Current Workload",
        )

        result = make_decision(
            gpu,
            self.flexible_workload,
            OperatingMode.ECO,
        )

        self.assertEqual(result["action"], "Delay workload")
        self.assertEqual(result["mode"], "Eco")

    def test_hot_gpu_requires_workload_move(self):
        hot_gpu = GPUTelemetry(
            gpu_id="GPU-1",
            temperature=82,
            utilization=90,
            power_usage=238,
            idle_time=0,
            workload="Current Workload",
        )

        result = make_decision(
            hot_gpu,
            self.flexible_workload,
            OperatingMode.BALANCED,
        )

        self.assertEqual(result["action"], "Move workload")
        self.assertFalse(result["optimization_allowed"])


if __name__ == "__main__":
    unittest.main()