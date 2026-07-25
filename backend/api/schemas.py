from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


OperatingModeName = Literal["Performance", "Balanced", "Eco"]
OperatorActionName = Literal["approve", "reject", "escalate"]


class AnalyzeDecisionRequest(BaseModel):
    workload_id: str = Field(min_length=1)
    mode: OperatingModeName | None = None


class OperatorActionRequest(BaseModel):
    workload_id: str = Field(min_length=1)
    action: OperatorActionName
    mode: OperatingModeName | None = None
    note: str = Field(default="", max_length=500)


class ModeUpdateRequest(BaseModel):
    mode: OperatingModeName


class ResetDemoRequest(BaseModel):
    clear_api_audit_events: bool = True


class RunProofRequest(BaseModel):
    mode: OperatingModeName | None = None
    carbon_intensity_g_per_kwh: float = Field(default=475.0, ge=0, le=2000)
