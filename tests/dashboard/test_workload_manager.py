from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

WORKLOAD_MANAGER_PATH = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "2_Workload_Manager.py"
)


class WorkloadManagerAppTests(unittest.TestCase):
    """
    Test the Workload Manager dashboard page.
    """

    def setUp(self) -> None:
        self.app = AppTest.from_file(
            str(WORKLOAD_MANAGER_PATH),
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
            "Workload Manager",
        )

    def test_workload_summary_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Total Workloads",
            "Queued Workloads",
            "High-Risk Workloads",
            "Delay-Tolerant",
            "High Priority",
            "Urgent Workloads",
            "Assigned Workloads",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_workload_selector_contains_four_workloads(self) -> None:
        self.assertGreaterEqual(
            len(self.app.selectbox),
            1,
        )

        workload_selector = self.app.selectbox[0]

        self.assertEqual(
            len(workload_selector.options),
            4,
        )

    def test_workload_queue_table_contains_four_rows(self) -> None:
        self.assertGreaterEqual(
            len(self.app.dataframe),
            1,
        )

        workload_table = self.app.dataframe[0].value

        self.assertEqual(
            len(workload_table),
            4,
        )


if __name__ == "__main__":
    unittest.main()