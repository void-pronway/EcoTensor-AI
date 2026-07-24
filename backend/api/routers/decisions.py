from fastapi import APIRouter

from backend.api.schemas import AnalyzeDecisionRequest, OperatorActionRequest
from backend.api.state import app_state


router = APIRouter(tags=["decisions"])


@router.post("/decisions/analyze")
def analyze_decision(request: AnalyzeDecisionRequest) -> dict[str, object]:
    return app_state.analyze(request.workload_id, request.mode)


@router.get("/decisions/overview")
def decision_overview(mode: str | None = None) -> dict[str, object]:
    return app_state.analyze_all(mode)


@router.post("/decisions/operator-action")
def submit_operator_action(request: OperatorActionRequest) -> dict[str, object]:
    return app_state.operator_action(
        workload_id=request.workload_id,
        action=request.action,
        mode_name=request.mode,
        note=request.note,
    )
