import unittest

from backend.core.operating_modes import OperatingMode
from backend.core.proof_engine import (
    run_proof_simulation,
    select_round_robin_baseline_gpu,
)
from backend.simulator.simulator import create_sample_gpus
from backend.simulator.workload_queue import create_sample_workload_queue


class ProofEngineTests(unittest.TestCase):
    def test_round_robin_baseline_ignores_energy(self):
        gpus = create_sample_gpus()
        self.assertEqual(
            select_round_robin_baseline_gpu(gpus, 0).gpu_id,
            "GPU-1",
        )
        self.assertEqual(
            select_round_robin_baseline_gpu(gpus, 4).gpu_id,
            "GPU-1",
        )

    def test_proof_run_contains_estimate_actual_and_baseline(self):
        result = run_proof_simulation(
            workloads=create_sample_workload_queue(),
            gpus=create_sample_gpus(),
            mode=OperatingMode.BALANCED,
        )

        self.assertEqual(result["summary"]["total_jobs"], 4)
        self.assertEqual(len(result["items"]), 4)
        record = result["items"][0]
        self.assertIn("prediction", record["optimized"])
        self.assertIn("actual", record["optimized"])
        self.assertIn("prediction", record["baseline"])
        self.assertIn("actual", record["baseline"])
        self.assertIn("actual_energy_saved_kwh", record["comparison"])
        self.assertTrue(record["verification"]["reason"].endswith("."))

    def test_same_gpu_produces_honest_no_saving_record(self):
        result = run_proof_simulation(
            workloads=create_sample_workload_queue(),
            gpus=create_sample_gpus(),
            mode=OperatingMode.BALANCED,
        )
        third_record = result["items"][2]
        self.assertEqual(
            third_record["optimized"]["gpu_id"],
            third_record["baseline"]["gpu_id"],
        )
        self.assertEqual(
            third_record["comparison"]["actual_energy_saved_kwh"],
            0.0,
        )
        self.assertEqual(
            third_record["verification"]["status"],
            "Not verified",
        )

    def test_proof_run_is_deterministic_except_ids_and_timestamps(self):
        first = run_proof_simulation(
            workloads=create_sample_workload_queue(),
            gpus=create_sample_gpus(),
        )
        second = run_proof_simulation(
            workloads=create_sample_workload_queue(),
            gpus=create_sample_gpus(),
        )

        first_values = [
            item["comparison"]["actual_energy_saved_kwh"]
            for item in first["items"]
        ]
        second_values = [
            item["comparison"]["actual_energy_saved_kwh"]
            for item in second["items"]
        ]
        self.assertEqual(first_values, second_values)

    def test_invalid_carbon_intensity_is_rejected(self):
        with self.assertRaises(ValueError):
            run_proof_simulation(
                workloads=create_sample_workload_queue(),
                gpus=create_sample_gpus(),
                carbon_intensity_g_per_kwh=-1,
            )


if __name__ == "__main__":
    unittest.main()
