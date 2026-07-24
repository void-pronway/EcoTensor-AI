from fastapi import APIRouter

from backend.api.state import app_state


router = APIRouter(tags=["workloads"])


@router.get("/workloads")
def list_workloads() -> dict[str, object]:
    return app_state.get_workloads()


@router.get("/workloads/{workload_id}")
def get_workload(workload_id: str) -> dict[str, object]:
    return app_state.get_workload(workload_id)
