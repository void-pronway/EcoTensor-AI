from copy import deepcopy
from pathlib import Path
import unittest
from unittest.mock import patch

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
    def test_telemetry_snapshot_is_reused_on_rerun(
        self,
    ) -> None:
        """
        Confirm that the page passes its saved telemetry snapshot
        back to the backend service during the next rerun.
        """

        state_key = "cluster_overview_telemetry"

        first_snapshot = deepcopy(
            self.app.session_state[state_key]
        )

        self.assertEqual(
            len(first_snapshot),
            4,
        )

        next_snapshot = deepcopy(
            first_snapshot
        )

        next_snapshot[0]["temperature"] = (
            float(next_snapshot[0]["temperature"]) + 1
        )

        with patch(
            "backend.services.telemetry_service."
            "get_dashboard_telemetry",
            return_value=next_snapshot,
        ) as mock_get_dashboard_telemetry:
            self.app.run(
                timeout=10,
            )

        self.assertEqual(
            len(self.app.exception),
            0,
        )

        mock_get_dashboard_telemetry.assert_called_once_with(
            update_cycles=1,
            current_telemetry=first_snapshot,
        )

        saved_snapshot = self.app.session_state[
            state_key
        ]

        self.assertEqual(
            saved_snapshot,
            next_snapshot,
        )

        self.assertEqual(
            float(saved_snapshot[0]["temperature"]),
            float(first_snapshot[0]["temperature"]) + 1,
        )        


if __name__ == "__main__":
    unittest.main()