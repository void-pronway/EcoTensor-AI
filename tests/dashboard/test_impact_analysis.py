from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

IMPACT_ANALYSIS_PATH = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "5_Impact_Analysis.py"
)


class ImpactAnalysisAppTests(unittest.TestCase):
    """
    Test the Impact Analysis dashboard page.
    """

    def setUp(self) -> None:
        self.app = AppTest.from_file(
            str(IMPACT_ANALYSIS_PATH),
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
            "Impact Analysis",
        )

    def test_workload_summary_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Total Workloads",
            "High-Risk Workloads",
            "Delay-Tolerant Workloads",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_operational_impact_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Power Reduction",
            "Energy Saved",
            "Estimated Cost Saved",
            "Temperature Improvement",
            "Utilization Change",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_simulation_inputs_have_default_values(self) -> None:
        self.assertEqual(
            len(self.app.number_input),
            2,
        )

        self.assertEqual(
            self.app.number_input[0].value,
            60,
        )

        self.assertEqual(
            float(self.app.number_input[1].value),
            12.0,
        )

    def test_workload_table_contains_four_rows(self) -> None:
        self.assertGreaterEqual(
            len(self.app.dataframe),
            1,
        )

        workload_table = self.app.dataframe[0].value

        self.assertEqual(
            len(workload_table),
            4,
        )

    def test_csv_download_button_is_visible(self) -> None:
        self.assertEqual(
            len(self.app.download_button),
            1,
        )

        self.assertEqual(
            self.app.download_button[0].label,
            "Download Impact Report as CSV",
        )


if __name__ == "__main__":
    unittest.main()