from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DECISION_LOG_PATH = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "6_Decision_Log.py"
)

SAMPLE_RECORD = {
    "timestamp": "2026-07-24T14:30:15+00:00",
    "workload_id": "JOB-001",
    "workload_name": "Customer Support LLM",
    "operating_mode": "Balanced",
    "selected_gpu_id": "GPU-3",
    "ecoscore": 90,
    "rating": "Excellent",
    "recommended_action": "Run now",
    "explanation": (
        "The workload can safely run on the selected GPU."
    ),
    "deadline_risk": "Low",
    "thermal_risk": "Low",
    "workload_risk": "Low",
    "energy_waste_risk": "High",
    "overall_risk": "High",
    "placement_safe": True,
    "optimization_allowed": True,
    "assignment_applied": False,
    "post_temperature": 35,
    "post_utilization": 0,
    "post_power_usage": 40,
}

SAMPLE_SUMMARY = {
    "total_decisions": 1,
    "approved_assignments": 0,
    "safe_placements": 1,
    "average_ecoscore": 90.0,
    "action_counts": {
        "Run now": 1,
    },
}


class DecisionLogAppTests(unittest.TestCase):
    """
    Test the persistent Decision Log dashboard page.
    """

    def setUp(self) -> None:
        self.history_patcher = patch(
            (
                "backend.services.decision_history_service."
                "get_dashboard_decision_history"
            ),
            return_value=[
                SAMPLE_RECORD.copy()
            ],
        )

        self.summary_patcher = patch(
            (
                "backend.services.decision_history_service."
                "get_decision_history_summary"
            ),
            return_value=SAMPLE_SUMMARY.copy(),
        )

        self.mock_history = self.history_patcher.start()
        self.mock_summary = self.summary_patcher.start()

        self.addCleanup(
            self.history_patcher.stop
        )

        self.addCleanup(
            self.summary_patcher.stop
        )

        self.app = AppTest.from_file(
            str(DECISION_LOG_PATH),
            default_timeout=10,
        )

        self.app.run(
            timeout=10,
        )

    def test_page_renders_without_exception(self) -> None:
        self.assertEqual(
            len(self.app.exception),
            0,
        )

    def test_page_title_is_visible(self) -> None:
        self.assertGreater(
            len(self.app.title),
            0,
        )

        self.assertEqual(
            self.app.title[0].value,
            "Decision Log",
        )

    def test_history_summary_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Total Decisions",
            "Applied Assignments",
            "Safe Placements",
            "Average EcoScore",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_history_range_selector_is_visible(self) -> None:
        self.assertGreaterEqual(
            len(self.app.selectbox),
            2,
        )

        history_range_selector = self.app.selectbox[0]

        self.assertEqual(
            len(history_range_selector.options),
            4,
        )

    def test_persistent_history_contains_one_record(
        self,
    ) -> None:
        history_tables = [
            dataframe.value
            for dataframe in self.app.dataframe
            if (
                "Workload ID"
                in dataframe.value.columns
            )
        ]

        self.assertEqual(
            len(history_tables),
            1,
        )

        self.assertEqual(
            len(history_tables[0]),
            1,
        )

    def test_selected_decision_details_are_visible(
        self,
    ) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "EcoScore",
            "Selected GPU",
            "Recommended Action",
            "Assignment Applied",
            "Recorded Temperature",
            "Recorded Utilization",
            "Recorded Power Usage",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_csv_download_button_is_visible(self) -> None:
        self.assertEqual(
            len(self.app.download_button),
            1,
        )

        self.assertEqual(
            self.app.download_button[0].label,
            "Download Decision History as CSV",
        )


if __name__ == "__main__":
    unittest.main()