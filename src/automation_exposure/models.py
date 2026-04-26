"""Composite index, per-occupation classifier, and pathway recommender."""
from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import Pipeline

from .features import (
    CLASSIFIER_FEATURES,
    build_feature_pipeline,
    composite_exposure,
    merge_skills,
)

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

HIGH_RISK_THRESHOLD = 0.6


def label_high_risk(occ_features: pd.DataFrame, threshold: float = HIGH_RISK_THRESHOLD) -> pd.Series:
    return (occ_features["composite"] > threshold).astype(int)


def train_exposure_classifier(occ_features: pd.DataFrame) -> Pipeline:
    """Calibrated LightGBM classifier; falls back to GradientBoosting if lightgbm missing."""
    y = label_high_risk(occ_features)
    try:
        from lightgbm import LGBMClassifier
        base = LGBMClassifier(
            n_estimators=400, max_depth=4, learning_rate=0.05,
            subsample=0.85, colsample_bytree=0.85, reg_lambda=1.0,
            random_state=42,
        )
    except Exception:
        from sklearn.ensemble import GradientBoostingClassifier
        base = GradientBoostingClassifier(
            n_estimators=400, max_depth=3, learning_rate=0.05, random_state=42,
        )
    pipe = Pipeline(
        steps=[
            ("preproc", build_feature_pipeline()),
            ("clf", CalibratedClassifierCV(estimator=base, method="isotonic", cv=5)),
        ]
    )
    pipe.fit(occ_features, y)
    return pipe


def transition_pathways(
    occ_features: pd.DataFrame,
    skill_matrix: pd.DataFrame,
    target_occ: str,
    k: int = 5,
) -> list[dict]:
    """Top-k lower-risk occupations by cosine skill-similarity to `target_occ`."""
    skill_cols = [c for c in skill_matrix.columns if c != "occupation"]
    src = skill_matrix[skill_matrix["occupation"] == target_occ]
    if src.empty:
        return []
    src_vec = src[skill_cols].to_numpy().reshape(-1)
    src_norm = float(np.linalg.norm(src_vec)) or 1.0
    src_score = float(occ_features.loc[occ_features["occupation"] == target_occ, "composite"].iloc[0])

    # Lower-risk universe (composite < src_score)
    lower = occ_features[occ_features["composite"] < src_score]
    if lower.empty:
        return []
    lower_skills = skill_matrix[skill_matrix["occupation"].isin(lower["occupation"])]
    sims: list[tuple[str, float, float]] = []
    for _, row in lower_skills.iterrows():
        v = row[skill_cols].to_numpy()
        n = float(np.linalg.norm(v)) or 1.0
        cos = float(np.dot(src_vec, v) / (src_norm * n))
        comp = float(lower.loc[lower["occupation"] == row["occupation"], "composite"].iloc[0])
        sims.append((row["occupation"], cos, comp))
    sims.sort(key=lambda x: (-x[1], x[2]))
    return [
        {"occupation": occ, "skill_similarity": round(sim, 3), "composite": round(comp, 3)}
        for occ, sim, comp in sims[:k]
    ]


def build_bundle(
    panel: pd.DataFrame,
    skill_matrix: pd.DataFrame,
    alpha: float = 0.40,
) -> dict:
    occ = composite_exposure(panel, alpha=alpha)
    occ_full = merge_skills(occ, skill_matrix)
    clf = train_exposure_classifier(occ_full)
    occ_full["risk_proba"] = clf.predict_proba(occ_full)[:, 1]
    occ_full["risk_label"] = (occ_full["risk_proba"] > 0.5).astype(int)

    return {
        "occ_features": occ_full,
        "classifier": clf,
        "alpha": alpha,
        "skill_matrix": skill_matrix,
    }


def save_bundle(bundle: dict, name: str = "exposure_bundle.pkl") -> Path:
    path = MODEL_DIR / name
    joblib.dump(bundle, path)
    return path


def load_bundle(name: str = "exposure_bundle.pkl") -> dict:
    return joblib.load(MODEL_DIR / name)
