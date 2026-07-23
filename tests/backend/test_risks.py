import unittest

from backend.core.deadline_risk import calculate_deadline_risk
from backend.core.energy_waste_risk import (
    calculate_energy_waste_risk,
)
from backend.core.risk_assessment import assess_risks
from backend.core.thermal_risk import calculate_thermal_risk
from backend.core.workload_risk import calculate_workload_risk
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


class RiskCalculationTests(unittest.TestCase):
    """
    Test EcoTensor AI risk-calculation rules.
    """

    def test_deadline_risk_is_high(self):
        workload = Workload(
            workload_id="JOB-001",
            name="Customer Support LLM",
            workload_type="Inference",
            priority="High",
            deadline_minutes=10,
            estimated_duration_minutes=8,
            delay_tolerant=False,
        )

        result = calculate_deadline_risk(workload)

        self.assertEqual(result, "High")

    def test_deadline_risk_is_critical(self):
        workload = Workload(
            workload_id="JOB-005",
            name="Urgent Service",
            workload_type="Real-Time",
            priority="High",
            deadline_minutes=5,
            estimated_duration_minutes=5,
            delay_tolerant=False,
        )

        result = calculate_deadline_risk(workload)

        self.assertEqual(result, "Critical")

    def test_thermal_risk_is_high(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-1",
            temperature=82,
            utilization=90,
            power_usage=238,
            idle_time=0,
            workload="LLM Inference",
        )

        result = calculate_thermal_risk(gpu)

        self.assertEqual(result, "High")

    def test_thermal_risk_is_critical(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-1",
            temperature=86,
            utilization=95,
            power_usage=250,
            idle_time=0,
            workload="Model Training",
        )

        result = calculate_thermal_risk(gpu)

        self.assertEqual(result, "Critical")

    def test_workload_risk_is_critical(self):
        workload = Workload(
            workload_id="JOB-004",
            name="Fraud Detection Service",
            workload_type="Real-Time",
            priority="High",
            deadline_minutes=5,
            estimated_duration_minutes=4,
            delay_tolerant=False,
        )

        result = calculate_workload_risk(workload)

        self.assertEqual(result, "Critical")

    def test_workload_risk_is_low(self):
        workload = Workload(
            workload_id="JOB-002",
            name="Nightly Data Processing",
            workload_type="Batch",
            priority="Low",
            deadline_minutes=120,
            estimated_duration_minutes=30,
            delay_tolerant=True,
        )

        result = calculate_workload_risk(workload)

        self.assertEqual(result, "Low")

    def test_energy_waste_risk_is_high(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-3",
            temperature=30,
            utilization=0,
            power_usage=40,
            idle_time=25,
            workload=None,
        )

        result = calculate_energy_waste_risk(gpu)

        self.assertEqual(result, "High")

    def test_energy_waste_risk_is_critical(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-5",
            temperature=45,
            utilization=5,
            power_usage=200,
            idle_time=0,
            workload="Background Task",
        )

        result = calculate_energy_waste_risk(gpu)

        self.assertEqual(result, "Critical")

    def test_combined_overall_risk_is_critical(self):
        gpu = GPUTelemetry(
            gpu_id="GPU-1",
            temperature=82,
            utilization=90,
            power_usage=238,
            idle_time=0,
            workload="Fraud Detection Service",
        )

        workload = Workload(
            workload_id="JOB-004",
            name="Fraud Detection Service",
            workload_type="Real-Time",
            priority="High",
            deadline_minutes=5,
            estimated_duration_minutes=4,
            delay_tolerant=False,
        )

        result = assess_risks(gpu, workload)

        self.assertEqual(result["overall_risk"], "Critical")


if __name__ == "__main__":
    unittest.main()