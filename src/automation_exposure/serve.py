"""Inference helpers for the exposure API."""
from __future__ import annotations

from functools import lru_cache

from . import models


@lru_cache(maxsize=1)
def _bundle() -> dict:
    try:
        return models.load_bundle()
    except FileNotFoundError:
        from . import data
        panel, skill = data.write_processed()
        b = models.build_bundle(panel, skill)
        models.save_bundle(b)
        return models.load_bundle()


def predict_exposure(occupation: str) -> dict:
    b = _bundle()
    occ_full = b["occ_features"]
    row = occ_full[occ_full["occupation"] == occupation]
    if row.empty:
        return {"error": f"unknown occupation '{occupation}'"}
    r = row.iloc[0]
    paths = models.transition_pathways(occ_full, b["skill_matrix"], occupation, k=5)
    return {
        "occupation": occupation,
        "automation_score": float(r["fo_mean"]),
        "llm_exposure": float(r["llm_mean"]),
        "composite": float(r["composite"]),
        "total_risk": float(r["risk_proba"]),
        "high_risk": bool(int(r["risk_label"]) == 1),
        "alpha_used": float(b["alpha"]),
        "transition_paths": paths,
    }
