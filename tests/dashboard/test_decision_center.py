from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DECISION_CENTER_PAGE = (
    PROJECT_ROOT
    / "dashboard"
    / "pages"
    / "3_Decision_Center.py"
)


class DecisionCenterAppTests(unittest.TestCase):
    def setUp(self) -> None:
        """
        Render a fresh Decision Center for every test.

        The backend decision logger is mocked so dashboard tests
        never modify data/decision_log.jsonl.
        """

        self.log_patcher = patch(
            "backend.core.decision_log.log_decision"
        )

        self.mock_log_decision = self.log_patcher.start()

        self.addCleanup(
            self.log_patcher.stop
        )

        self.app = AppTest.from_file(
            str(DECISION_CENTER_PAGE),
            default_timeout=10,
        )

        self.app.run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

    def _exception_messages(self) -> str:
        """
        Return Streamlit exceptions in a readable format.
        """

        return "\n".join(
            str(exception.value)
            for exception in self.app.exception
        )

    def _button(self, label: str):
        """
        Find a rendered Streamlit button by label.
        """

        return next(
            button
            for button in self.app.button
            if button.label == label
        )

    def _metric_values(self) -> dict[str, str]:
        """
        Return the rendered metric labels and values.
        """

        return {
            metric.label: str(metric.value)
            for metric in self.app.metric
        }

    def _info_contains(self, expected_text: str) -> bool:
        """
        Check whether an info message contains the given text.
        """

        return any(
            expected_text in str(message.value)
            for message in self.app.info
        )

    def test_page_renders_without_exception(self) -> None:
        self.assertEqual(
            self.app.title[0].value,
            "Decision Center",
        )

        self.assertEqual(
            len(self.app.exception),
            0,
        )

    def test_normal_rerun_does_not_persist_decision(
        self,
    ) -> None:
        """
        Opening or rerunning the page must not write a decision.
        """

        self.mock_log_decision.assert_not_called()

        self.app.run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

        self.mock_log_decision.assert_not_called()

        self.assertEqual(
            len(
                self.app.session_state[
                    "operator_decision_log"
                ]
            ),
            0,
        )

    def test_operating_mode_uses_session_and_fallback(
        self,
    ) -> None:
        self.app.session_state["operating_mode"] = "Eco"

        self.app.run()

        self.assertTrue(
            self._info_contains(
                "Current operating mode: Eco"
            )
        )

        self.app.session_state["operating_mode"] = (
            "Invalid Mode"
        )

        self.app.run()

        self.assertTrue(
            self._info_contains(
                "Current operating mode: Balanced"
            )
        )

        self.mock_log_decision.assert_not_called()

    def test_workload_and_recommendation_metrics_are_visible(
        self,
    ) -> None:
        metric_values = self._metric_values()

        expected_metrics = {
            "Workload",
            "Priority",
            "Deadline",
            "Current Assignment",
            "Recommended GPU",
            "EcoScore",
            "Rating",
            "Recommended Action",
            "Temperature",
            "Utilization",
            "Power Usage",
            "Idle Time",
        }

        self.assertTrue(
            expected_metrics.issubset(
                metric_values.keys()
            )
        )

        self.assertEqual(
            len(self.app.selectbox),
            1,
        )

        self.assertEqual(
            len(self.app.selectbox[0].options),
            4,
        )

    def test_risk_and_gpu_comparison_tables_are_visible(
        self,
    ) -> None:
        self.assertGreaterEqual(
            len(self.app.dataframe),
            2,
        )

        risk_table = self.app.dataframe[0].value
        gpu_comparison_table = self.app.dataframe[1].value

        self.assertEqual(
            len(risk_table),
            5,
        )

        self.assertIn(
            "Risk Type",
            risk_table.columns,
        )

        self.assertIn(
            "Level",
            risk_table.columns,
        )

        self.assertGreaterEqual(
            len(gpu_comparison_table),
            1,
        )

        expected_gpu_columns = {
            "GPU",
            "Temperature (°C)",
            "Utilization (%)",
            "Power (W)",
            "EcoScore",
            "Rating",
            "Thermally Safe",
        }

        self.assertTrue(
            expected_gpu_columns.issubset(
                gpu_comparison_table.columns
            )
        )

    def test_operator_buttons_are_visible(self) -> None:
        button_labels = {
            button.label
            for button in self.app.button
        }

        expected_buttons = {
            "Reset Decision Demo",
            "Approve Recommendation",
            "Reject Recommendation",
            "Request Further Review",
        }

        self.assertTrue(
            expected_buttons.issubset(
                button_labels
            )
        )

    def test_reject_records_action_without_assignment(
        self,
    ) -> None:
        reject_button = self._button(
            "Reject Recommendation"
        )

        reject_button.click().run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

        self.mock_log_decision.assert_called_once()

        operator_log = self.app.session_state[
            "operator_decision_log"
        ]

        self.assertEqual(
            len(operator_log),
            1,
        )

        latest_record = operator_log[-1]

        self.assertEqual(
            latest_record["Operator Action"],
            "Rejected",
        )

        self.assertEqual(
            latest_record["Final Status"],
            "Rejected by operator",
        )

        self.assertFalse(
            latest_record["Assignment Applied"]
        )

    def test_review_records_action_without_assignment(
        self,
    ) -> None:
        review_button = self._button(
            "Request Further Review"
        )

        review_button.click().run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

        self.mock_log_decision.assert_called_once()

        operator_log = self.app.session_state[
            "operator_decision_log"
        ]

        self.assertEqual(
            len(operator_log),
            1,
        )

        latest_record = operator_log[-1]

        self.assertEqual(
            latest_record["Operator Action"],
            "Further review requested",
        )

        self.assertEqual(
            latest_record["Final Status"],
            "Pending further review",
        )

        self.assertFalse(
            latest_record["Assignment Applied"]
        )

    def test_approve_applies_safe_run_now_assignment(
        self,
    ) -> None:
        approve_button = self._button(
            "Approve Recommendation"
        )

        self.assertFalse(
            bool(approve_button.disabled),
            "The default demonstration recommendation "
            "should be safe to approve.",
        )

        approve_button.click().run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

        self.mock_log_decision.assert_called_once()

        operator_log = self.app.session_state[
            "operator_decision_log"
        ]

        self.assertEqual(
            len(operator_log),
            1,
        )

        latest_record = operator_log[-1]

        self.assertEqual(
            latest_record["Operator Action"],
            "Approved",
        )

        self.assertEqual(
            latest_record["Final Status"],
            "Approved and applied",
        )

        self.assertTrue(
            latest_record["Assignment Applied"]
        )

        metric_values = self._metric_values()

        self.assertNotEqual(
            metric_values["Current Assignment"],
            "Not assigned",
        )

        approve_button_after_assignment = self._button(
            "Approve Recommendation"
        )

        self.assertTrue(
            bool(
                approve_button_after_assignment.disabled
            )
        )

    def test_reset_clears_history_without_extra_log(
        self,
    ) -> None:
        self._button(
            "Reject Recommendation"
        ).click().run()

        self.assertEqual(
            len(
                self.app.session_state[
                    "operator_decision_log"
                ]
            ),
            1,
        )

        self.assertEqual(
            self.mock_log_decision.call_count,
            1,
        )

        self._button(
            "Reset Decision Demo"
        ).click().run()

        self.assertEqual(
            len(self.app.exception),
            0,
            self._exception_messages(),
        )

        self.assertEqual(
            self.app.session_state[
                "operator_decision_log"
            ],
            [],
        )

        # Resetting must not create another backend log.
        self.assertEqual(
            self.mock_log_decision.call_count,
            1,
        )

        self.assertTrue(
            self._info_contains(
                "demonstration state was reset"
            )
        )


if __name__ == "__main__":
    unittest.main()