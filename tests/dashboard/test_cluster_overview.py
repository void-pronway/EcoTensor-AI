from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CLUSTER_OVERVIEW_PATH = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "1_Cluster_Overview.py"
)


class ClusterOverviewAppTests(unittest.TestCase):
    """
    Test the Cluster Overview dashboard page.
    """

    def setUp(self) -> None:
        self.app = AppTest.from_file(
            str(CLUSTER_OVERVIEW_PATH),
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
            "Cluster Overview",
        )

    def test_cluster_summary_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Total GPUs",
            "Average Temperature",
            "Average Utilization",
            "Total Power Usage",
            "Active GPUs",
            "Idle GPUs",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_all_gpu_cards_are_visible(self) -> None:
        markdown_values = [
            str(markdown.value)
            for markdown in self.app.markdown
        ]

        for gpu_id in [
            "GPU-1",
            "GPU-2",
            "GPU-3",
            "GPU-4",
        ]:
            self.assertTrue(
                any(
                    gpu_id in value
                    for value in markdown_values
                ),
                msg=f"{gpu_id} card was not displayed.",
            )

    def test_telemetry_table_is_visible(self) -> None:
        self.assertGreaterEqual(
            len(self.app.dataframe),
            1,
        )


if __name__ == "__main__":
    unittest.main()