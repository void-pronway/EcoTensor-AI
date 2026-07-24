from fastapi import APIRouter

from backend.api.state import app_state, utc_now


router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, object]:
    return {
        "status": "healthy",
        "service": "EcoTensor AI API",
        "timestamp": utc_now(),
        "uptime_seconds": app_state.uptime_seconds,
        "operating_mode": app_state.mode.value,
        "simulation_mode": True,
        "real_gpu_control": False,
    }
