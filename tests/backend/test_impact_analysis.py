import unittest

from backend.core.impact_analysis import calculate_impact
from backend.models.gpu_telemetry import GPUTelemetry
from backend.services.impact_service import get_dashboard_impact


class ImpactAnalysisTests(unittest.TestCase):
    """Test impact calculations and Bangladesh localization."""

    def setUp(self):
        self.baseline_gpu = GPUTelemetry(
            gpu_id="GPU-1",
            temperature=75,
            utilization=85,
            power_usage=230,
            idle_time=0,
            workload="Nightly Data Processing",
        )

        self.optimized_gpu = GPUTelemetry(
            gpu_id="GPU-3",
            temperature=50,
            utilization=30,
            power_usage=106,
            idle_time=0,
            workload="Nightly Data Processing",
        )

    def test_power_reduction(self):
        result = calculate_impact(
            self.baseline_gpu,
            self.optimized_gpu,
            duration_minutes=60,
            electricity_rate_per_kwh=12.0,
        )

        self.assertEqual(
            result["power_reduction_watts"],
            124,
        )

        self.assertAlmostEqual(
            result["power_reduction_percent"],
            53.91,
            places=2,
        )

    def test_energy_saved(self):
        result = calculate_impact(
            self.baseline_gpu,
            self.optimized_gpu,
            duration_minutes=60,
            electricity_rate_per_kwh=12.0,
        )

        self.assertAlmostEqual(
            result["energy_saved_kwh"],
            0.124,
            places=3,
        )

    def test_cost_saved_in_bdt(self):
        result = calculate_impact(
            self.baseline_gpu,
            self.optimized_gpu,
            duration_minutes=60,
            electricity_rate_per_kwh=12.0,
        )

        self.assertAlmostEqual(
            result["cost_saved"],
            1.488,
            places=3,
        )

    def test_temperature_and_utilization_change(self):
        result = calculate_impact(
            self.baseline_gpu,
            self.optimized_gpu,
            duration_minutes=60,
            electricity_rate_per_kwh=12.0,
        )

        self.assertEqual(
            result["temperature_improvement_celsius"],
            25,
        )

        self.assertEqual(
            result["utilization_change_points"],
            -55,
        )

    def test_invalid_impact_inputs(self):
        with self.assertRaises(ValueError):
            calculate_impact(
                self.baseline_gpu,
                self.optimized_gpu,
                duration_minutes=0,
                electricity_rate_per_kwh=12.0,
            )

        with self.assertRaises(ValueError):
            calculate_impact(
                self.baseline_gpu,
                self.optimized_gpu,
                duration_minutes=60,
                electricity_rate_per_kwh=-1,
            )

    def test_dashboard_service_uses_bd_units(self):
        result = get_dashboard_impact()

        self.assertEqual(result["currency"], "BDT")
        self.assertEqual(result["currency_symbol"], "৳")
        self.assertEqual(
            result["electricity_rate_per_kwh"],
            12.0,
        )

        self.assertAlmostEqual(
            result["impact"]["cost_saved"],
            1.488,
            places=3,
        )


if __name__ == "__main__":
    unittest.main()