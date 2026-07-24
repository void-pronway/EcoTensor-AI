from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

SETTINGS_PATH = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "4_Settings.py"
)


class SettingsAppTests(unittest.TestCase):
    """
    Test the Settings dashboard page and operating-mode state.
    """

    def setUp(self) -> None:
        self.app = AppTest.from_file(
            str(SETTINGS_PATH),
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
            "Settings",
        )

    def test_operating_mode_selector_contains_all_modes(
        self,
    ) -> None:
        self.assertEqual(
            len(self.app.selectbox),
            1,
        )

        mode_selector = self.app.selectbox[0]

        self.assertEqual(
            list(mode_selector.options),
            [
                "Performance",
                "Balanced",
                "Eco",
            ],
        )

    def test_balanced_mode_is_selected_by_default(
        self,
    ) -> None:
        mode_selector = self.app.selectbox[0]

        self.assertEqual(
            mode_selector.value,
            "Balanced",
        )

        self.assertEqual(
            self.app.session_state["operating_mode"],
            "Balanced",
        )

    def test_priority_metrics_are_visible(self) -> None:
        metric_labels = [
            metric.label
            for metric in self.app.metric
        ]

        expected_labels = [
            "Performance Weight",
            "Efficiency Weight",
            "Thermal Weight",
        ]

        for label in expected_labels:
            self.assertIn(
                label,
                metric_labels,
            )

    def test_performance_mode_is_saved_in_session_state(
        self,
    ) -> None:
        self.app.selectbox[0].select(
            "Performance"
        )

        self.app.run(
            timeout=10,
        )

        self.assertEqual(
            len(self.app.exception),
            0,
        )

        self.assertEqual(
            self.app.selectbox[0].value,
            "Performance",
        )

        self.assertEqual(
            self.app.session_state["operating_mode"],
            "Performance",
        )

        success_messages = [
            str(message.value)
            for message in self.app.success
        ]

        self.assertIn(
            "Selected operating mode: Performance",
            success_messages,
        )

    def test_eco_mode_is_saved_in_session_state(
        self,
    ) -> None:
        self.app.selectbox[0].select(
            "Eco"
        )

        self.app.run(
            timeout=10,
        )

        self.assertEqual(
            len(self.app.exception),
            0,
        )

        self.assertEqual(
            self.app.selectbox[0].value,
            "Eco",
        )

        self.assertEqual(
            self.app.session_state["operating_mode"],
            "Eco",
        )

        success_messages = [
            str(message.value)
            for message in self.app.success
        ]

        self.assertIn(
            "Selected operating mode: Eco",
            success_messages,
        )

    def test_mode_comparison_table_contains_three_rows(
        self,
    ) -> None:
        self.assertGreaterEqual(
            len(self.app.dataframe),
            1,
        )

        comparison_table = self.app.dataframe[0].value

        self.assertEqual(
            len(comparison_table),
            3,
        )

        self.assertEqual(
            list(comparison_table["Mode"]),
            [
                "Performance",
                "Balanced",
                "Eco",
            ],
        )


if __name__ == "__main__":
    unittest.main()