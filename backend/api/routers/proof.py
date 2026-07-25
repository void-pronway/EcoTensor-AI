from fastapi import APIRouter, Query

from backend.api.schemas import RunProofRequest
from backend.api.state import app_state


router = APIRouter(tags=["proof"])


@router.get("/proof")
def get_proof(
    carbon_intensity_g_per_kwh: float = Query(default=475.0, ge=0, le=2000),
) -> dict[str, object]:
    return app_state.get_proof(carbon_intensity_g_per_kwh)


@router.post("/proof/run")
def run_proof(request: RunProofRequest) -> dict[str, object]:
    return app_state.run_proof(
        mode_name=request.mode,
        carbon_intensity_g_per_kwh=request.carbon_intensity_g_per_kwh,
    )


@router.post("/proof/reset")
def reset_proof() -> dict[str, object]:
    return app_state.reset_proof()
