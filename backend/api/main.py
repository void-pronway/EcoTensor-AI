from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.api.routers import (
    decisions,
    health,
    history,
    impact,
    proof,
    settings,
    telemetry,
    workloads,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="EcoTensor AI API",
    version="1.1.0",
    description=(
        "A thin browser-facing adapter over the existing EcoTensor AI "
        "simulation, risk, placement, decision, proof, impact, and history services."
    ),
    lifespan=lifespan,
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "ECOTENSOR_ALLOWED_ORIGINS",
        "http://localhost:3000,http://127.0.0.1:3000",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.get("/", tags=["meta"])
def api_root() -> dict[str, object]:
    return {
        "name": "EcoTensor AI API",
        "status": "ok",
        "docs": "/docs",
        "simulation_mode": True,
    }


app.include_router(health.router, prefix="/api")
app.include_router(telemetry.router, prefix="/api")
app.include_router(workloads.router, prefix="/api")
app.include_router(decisions.router, prefix="/api")
app.include_router(impact.router, prefix="/api")
app.include_router(proof.router, prefix="/api")
app.include_router(history.router, prefix="/api")
app.include_router(settings.router, prefix="/api")
