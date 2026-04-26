"""FastAPI for Automation Exposure (Frey-Osborne + LLM-era).

Endpoints:
    GET  /health
    POST /exposure   - per-occupation composite exposure + transition paths
"""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Automation Exposure — Frey-Osborne + LLM-era", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DISCLAIMER = (
    "Composite exposure index built from synthetic, calibrated data anchored to "
    "Frey-Osborne (2017), Felten et al. (2023) and Eloundou et al. (2023). "
    "Transition pathways are research suggestions — not job offers."
)


class OccupationRequest(BaseModel):
    occupation: str = Field(..., description="Occupation name as listed in OCCUPATIONS")


class TransitionPath(BaseModel):
    occupation: str
    skill_similarity: float
    composite: float


class ExposureResponse(BaseModel):
    occupation: str
    automation_score: float
    llm_exposure: float
    composite: float
    total_risk: float
    high_risk: bool
    alpha_used: float
    transition_paths: list[TransitionPath]
    disclaimer: str = DISCLAIMER


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/exposure", response_model=ExposureResponse)
def exposure(req: OccupationRequest) -> ExposureResponse:
    try:
        from src.automation_exposure.serve import predict_exposure
    except Exception:
        from automation_exposure.serve import predict_exposure
    try:
        result = predict_exposure(req.occupation)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc))
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return ExposureResponse(**result)
