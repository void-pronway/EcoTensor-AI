from fastapi import APIRouter, Query

from backend.api.state import app_state


router = APIRouter(tags=["impact"])


@router.get("/impact")
def get_impact(
    duration_minutes: int = Query(default=60, ge=1, le=10080),
    electricity_rate_per_kwh: float = Query(default=12.0, ge=0),
) -> dict[str, object]:
    return app_state.get_impact(duration_minutes, electricity_rate_per_kwh)
