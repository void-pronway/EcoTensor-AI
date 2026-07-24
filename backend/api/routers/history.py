from fastapi import APIRouter, Query

from backend.api.state import app_state


router = APIRouter(tags=["history"])


@router.get("/history")
def get_history(
    limit: int = Query(default=100, ge=1, le=1000),
) -> dict[str, object]:
    return app_state.get_history(limit=limit)
