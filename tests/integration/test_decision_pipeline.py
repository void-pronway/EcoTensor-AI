import unittest
from unittest.mock import patch

from backend.core.decision_pipeline import (
    run_decision_pipeline,
    run_queue_pipeline,
)
from backend.core.operating_modes import OperatingMode
from backend.models.decision_output import DecisionOutput


class DecisionPipelineIntegrationTests(unittest.TestCase):
    """
    Test the complete EcoTensor AI decision pipeline.
    """

    def setUp(self):
        """
        Prevent tests from writing records to the real decision log.
        """

        log_patcher = patch(
            "backend.core.decision_pipeline.log_decision"
        )

        self.mock_log_decision = log_patcher.start()
        self.addCleanup(log_patcher.stop)

    def test_single_pipeline_returns_decision_output(self):
        output = run_decision_pipeline(
            OperatingMode.BALANCED,
        )

        self.assertIsInstance(
            output,
            DecisionOutput,
        )

        self.assertGreaterEqual(output.ecoscore, 0)
        self.assertLessEqual(output.ecoscore, 100)
        self.assertTrue(output.explanation)

    def test_queue_pipeline_processes_all_workloads(self):
        outputs = run_queue_pipeline(
            OperatingMode.BALANCED,
        )

        self.assertEqual(len(outputs), 4)

        workload_ids = [
            output.workload_id
            for output in outputs
        ]

        self.assertEqual(
            workload_ids,
            [
                "JOB-001",
                "JOB-002",
                "JOB-003",
                "JOB-004",
            ],
        )

    def test_every_result_is_structured_output(self):
        outputs = run_queue_pipeline(
            OperatingMode.BALANCED,
        )

        for output in outputs:
            self.assertIsInstance(
                output,
                DecisionOutput,
            )

            self.assertTrue(output.selected_gpu_id)
            self.assertTrue(output.recommended_action)
            self.assertTrue(output.explanation)

    def test_stateful_placement_uses_multiple_gpus(self):
        outputs = run_queue_pipeline(
            OperatingMode.BALANCED,
        )

        selected_gpu_ids = {
            output.selected_gpu_id
            for output in outputs
        }

        self.assertGreaterEqual(
            len(selected_gpu_ids),
            2,
        )

        for output in outputs:
            if output.assignment_applied:
                self.assertGreater(
                    output.post_utilization,
                    0,
                )

    def test_urgent_workloads_run_immediately(self):
        outputs = run_queue_pipeline(
            OperatingMode.BALANCED,
        )

        outputs_by_id = {
            output.workload_id: output
            for output in outputs
        }

        self.assertEqual(
            outputs_by_id["JOB-001"].recommended_action,
            "Run now",
        )

        self.assertEqual(
            outputs_by_id["JOB-004"].recommended_action,
            "Run now",
        )

    def test_every_queue_decision_is_logged(self):
        outputs = run_queue_pipeline(
            OperatingMode.BALANCED,
        )

        self.assertEqual(
            self.mock_log_decision.call_count,
            len(outputs),
        )

        for logged_call in (
            self.mock_log_decision.call_args_list
        ):
            logged_output = logged_call.args[0]

            self.assertIsInstance(
                logged_output,
                DecisionOutput,
            )


if __name__ == "__main__":
    unittest.main()