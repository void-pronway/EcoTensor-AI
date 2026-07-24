import unittest
from unittest.mock import patch

from backend.core.operating_modes import OperatingMode
from backend.services.decision_history_service import (
    get_dashboard_decision_history,
    get_decision_history_summary,
)
from backend.services.decision_service import (
    get_dashboard_decisions,
    parse_operating_mode,
)
from backend.services.impact_service import get_dashboard_impact
from backend.services.telemetry_service import (
    get_cluster_summary,
    get_dashboard_telemetry,
)
from backend.services.workload_service import (
    get_dashboard_workloads,
    get_workload_summary,
)


class DashboardServiceTests(unittest.TestCase):

    def test_parse_valid_operating_mode(self):
        mode = parse_operating_mode(" balanced ")

        self.assertEqual(
            mode,
            OperatingMode.BALANCED,
        )

    def test_parse_invalid_operating_mode(self):
        with self.assertRaises(ValueError):
            parse_operating_mode("Invalid Mode")

    def test_decision_service_returns_four_decisions(self):
        decisions = get_dashboard_decisions(
            mode_name="Balanced",
            log_results=False,
        )

        self.assertEqual(len(decisions), 4)

        for decision in decisions:
            self.assertIn("workload_id", decision)
            self.assertIn("selected_gpu_id", decision)
            self.assertIn("ecoscore", decision)
            self.assertIn("recommended_action", decision)
            self.assertIn("explanation", decision)

    def test_telemetry_service_returns_cluster_snapshot(self):
        telemetry = get_dashboard_telemetry(
            update_cycles=0,
        )

        summary = get_cluster_summary(telemetry)

        self.assertEqual(len(telemetry), 4)
        self.assertEqual(summary["total_gpus"], 4)
        self.assertEqual(summary["active_gpus"], 3)
        self.assertEqual(summary["idle_gpus"], 1)

        self.assertEqual(
            summary["average_temperature"],
            56.0,
        )

        self.assertEqual(
            summary["average_utilization"],
            43.75,
        )

        self.assertEqual(
            summary["total_power_usage"],
            555.0,
        )

    def test_telemetry_service_continues_existing_snapshot(
        self,
    ):
        """
        Continue from existing telemetry without recreating
        the original sample cluster.
        """

        current_telemetry = get_dashboard_telemetry(
            update_cycles=0,
        )

        original_temperature = float(
            current_telemetry[0]["temperature"]
        )

        def advance_temperature(gpu):
            gpu.temperature += 1

        with patch(
            "backend.services.telemetry_service."
            "create_sample_gpus"
        ) as mock_create_sample_gpus:
            with patch(
                "backend.services.telemetry_service."
                "update_gpu_telemetry",
                side_effect=advance_temperature,
            ) as mock_update_gpu_telemetry:
                updated_telemetry = get_dashboard_telemetry(
                    update_cycles=1,
                    current_telemetry=current_telemetry,
                )

        mock_create_sample_gpus.assert_not_called()

        self.assertEqual(
            mock_update_gpu_telemetry.call_count,
            len(current_telemetry),
        )

        self.assertEqual(
            float(updated_telemetry[0]["temperature"]),
            original_temperature + 1,
        )

        # The supplied dictionary snapshot must remain unchanged.
        self.assertEqual(
            float(current_telemetry[0]["temperature"]),
            original_temperature,
        )

    def test_telemetry_service_rejects_negative_cycles(self):
        with self.assertRaises(ValueError):
            get_dashboard_telemetry(
                update_cycles=-1,
            )

    def test_workload_service_returns_queue_summary(self):
        workloads = get_dashboard_workloads()
        summary = get_workload_summary(workloads)

        self.assertEqual(len(workloads), 4)
        self.assertEqual(
            summary["total_workloads"],
            4,
        )
        self.assertEqual(
            summary["high_priority_workloads"],
            2,
        )
        self.assertEqual(
            summary["delay_tolerant_workloads"],
            2,
        )
        self.assertEqual(
            summary["urgent_workloads"],
            2,
        )
        self.assertEqual(
            summary["assigned_workloads"],
            0,
        )

    @patch(
        "backend.services.decision_history_service."
        "read_decision_log"
    )
    def test_decision_history_limit_and_order(
        self,
        mock_read_decision_log,
    ):
        mock_read_decision_log.return_value = [
            {
                "timestamp": "2026-07-23T10:00:00+00:00",
                "workload_id": "JOB-001",
            },
            {
                "timestamp": "2026-07-23T11:00:00+00:00",
                "workload_id": "JOB-002",
            },
            {
                "timestamp": "2026-07-23T12:00:00+00:00",
                "workload_id": "JOB-003",
            },
        ]

        history = get_dashboard_decision_history(
            limit=2,
            newest_first=True,
        )

        self.assertEqual(len(history), 2)
        self.assertEqual(
            history[0]["workload_id"],
            "JOB-003",
        )
        self.assertEqual(
            history[1]["workload_id"],
            "JOB-002",
        )

    def test_decision_history_summary(self):
        records = [
            {
                "ecoscore": 90,
                "assignment_applied": True,
                "placement_safe": True,
                "recommended_action": "Run now",
            },
            {
                "ecoscore": 70,
                "assignment_applied": False,
                "placement_safe": True,
                "recommended_action": "Delay workload",
            },
        ]

        summary = get_decision_history_summary(records)

        self.assertEqual(
            summary["total_decisions"],
            2,
        )
        self.assertEqual(
            summary["approved_assignments"],
            1,
        )
        self.assertEqual(
            summary["safe_placements"],
            2,
        )
        self.assertEqual(
            summary["average_ecoscore"],
            80.0,
        )
        self.assertEqual(
            summary["action_counts"],
            {
                "Run now": 1,
                "Delay workload": 1,
            },
        )

    def test_decision_history_rejects_negative_limit(self):
        with self.assertRaises(ValueError):
            get_dashboard_decision_history(
                limit=-1,
            )

    def test_impact_service_returns_bd_units(self):
        result = get_dashboard_impact()

        self.assertEqual(
            result["currency"],
            "BDT",
        )
        self.assertEqual(
            result["currency_symbol"],
            "৳",
        )
        self.assertEqual(
            result["electricity_rate_per_kwh"],
            12.0,
        )

        self.assertIn("baseline_gpu", result)
        self.assertIn("optimized_gpu", result)
        self.assertIn("impact", result)


if __name__ == "__main__":
    unittest.main()