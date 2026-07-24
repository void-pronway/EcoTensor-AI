from fastapi import APIRouter

from backend.api.schemas import ModeUpdateRequest, ResetDemoRequest
from backend.api.state import app_state


router = APIRouter(tags=["settings"])


@router.get("/settings")
def get_settings() -> dict[str, object]:
    return app_state.get_settings()


@router.put("/settings/mode")
def update_mode(request: ModeUpdateRequest) -> dict[str, object]:
    return app_state.set_mode(request.mode)


@router.post("/demo/reset")
def reset_demo(request: ResetDemoRequest) -> dict[str, object]:
    return app_state.reset_demo(request.clear_api_audit_events)
