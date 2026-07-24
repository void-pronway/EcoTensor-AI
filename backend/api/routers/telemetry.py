from fastapi import APIRouter, Query

from backend.api.state import app_state


router = APIRouter(tags=["telemetry"])


@router.get("/cluster")
def get_cluster(
    update: bool = Query(default=False, description="Advance the simulator by one cycle."),
) -> dict[str, object]:
    return app_state.get_cluster(update=update)


@router.get("/telemetry")
def get_telemetry(
    update: bool = Query(default=False, description="Advance the simulator by one cycle."),
) -> dict[str, object]:
    cluster = app_state.get_cluster(update=update)
    return {
        "timestamp": cluster["timestamp"],
        "items": cluster["telemetry"],
        "simulation": cluster["simulation"],
    }


@router.get("/telemetry/history")
def get_telemetry_history(
    limit: int = Query(default=30, ge=1, le=120),
) -> dict[str, object]:
    return {"items": app_state.get_telemetry_history(limit=limit)}
