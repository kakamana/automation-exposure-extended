"""Feature engineering for the composite-exposure index and classifier."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def composite_exposure(
    panel: pd.DataFrame,
    alpha: float = 0.40,
    employment_weighted: bool = True,
) -> pd.DataFrame:
    """Per-occupation composite exposure index.

    E_o = alpha * mean(fo_automation_prob) + (1 - alpha) * mean(llm_exposure_score)
    where the means are employment-share weighted within-occupation (uniform on
    synthetic data because employment_count is constant per occupation).
    """
    if employment_weighted:
        weights = panel["employment_count"].astype(float)
        panel = panel.assign(_w=weights / weights.groupby(panel["occupation"]).transform("sum"))
        panel = panel.assign(
            _wfo=panel["fo_automation_prob"] * panel["_w"],
            _wllm=panel["llm_exposure_score"] * panel["_w"],
        )
        agg = panel.groupby("occupation").agg(
            fo_mean=("_wfo", "sum"),
            llm_mean=("_wllm", "sum"),
            fo_std=("fo_automation_prob", "std"),
            llm_std=("llm_exposure_score", "std"),
            employment_count=("employment_count", "first"),
            wage=("wage", "first"),
        ).reset_index()
    else:
        agg = panel.groupby("occupation").agg(
            fo_mean=("fo_automation_prob", "mean"),
            llm_mean=("llm_exposure_score", "mean"),
            fo_std=("fo_automation_prob", "std"),
            llm_std=("llm_exposure_score", "std"),
            employment_count=("employment_count", "first"),
            wage=("wage", "first"),
        ).reset_index()

    agg["composite"] = alpha * agg["fo_mean"] + (1 - alpha) * agg["llm_mean"]
    agg["alpha_used"] = alpha
    return agg


def merge_skills(occ_features: pd.DataFrame, skill_matrix: pd.DataFrame) -> pd.DataFrame:
    skill_cols = [c for c in skill_matrix.columns if c != "occupation"]
    out = occ_features.merge(skill_matrix, on="occupation", how="left")
    out["skill_mean"] = out[skill_cols].mean(axis=1)
    out["skill_std"] = out[skill_cols].std(axis=1)
    out["skill_max"] = out[skill_cols].max(axis=1)
    return out


CLASSIFIER_FEATURES = [
    "fo_mean", "fo_std", "llm_mean", "llm_std",
    "employment_count", "wage",
    "skill_mean", "skill_std", "skill_max",
]


def build_feature_pipeline() -> Pipeline:
    pre = ColumnTransformer(
        transformers=[("num", Pipeline([("scaler", StandardScaler())]), CLASSIFIER_FEATURES)]
    )
    return Pipeline(steps=[("pre", pre)])
