# Evaluation Plan — Automation Exposure (#123)

## 1. Held-out test
- 80/20 stratified split on `high_risk` for classifier evaluation.
- Composite-index correlation tests use the full panel (no holdout — these are unsupervised aggregates).

## 2. Primary scorecard
| Component | Metric | Target |
|-----------|--------|--------|
| Composite index | Spearman ρ vs synthetic-AIOE | ≥ 0.78 |
| Composite index | Top-decile Jaccard across α ∈ [0.3, 0.5] | ≥ 0.70 |
| Classifier | ROC-AUC | ≥ 0.87 |
| Classifier | PR-AUC | ≥ 0.80 |
| Classifier | Brier | ≤ 0.10 |
| Pathway recommender | High-risk occs with ≥ 5 paths | 100% |

## 3. Calibration
Reliability diagram for the calibrated LightGBM.

## 4. Subgroup analysis
- By occupation family (clerical, production, professional-cognitive, …).
- Spot-check that "clerical" sits high on both Frey-Osborne and LLM exposure.
- Spot-check that "creative" sits low on Frey-Osborne but moderate on LLM.

## 5. Sensitivity
- Sweep α ∈ {0.20, 0.30, 0.40, 0.50, 0.60} and re-compute top-10% membership Jaccard.
- Re-fit classifier with `wage` removed; expect ROC-AUC drop < 5 pts.

## 6. Robustness
- Inject 5% noise on per-task scores; classifier ROC-AUC drop < 3 pts.
- Drop 20% of tasks at random; aggregate index correlation > 0.9 with full-task version.

## 7. Deployment readiness
- [ ] Spearman vs synthetic-AIOE ≥ 0.78
- [ ] Classifier ROC-AUC ≥ 0.87
- [ ] All high-risk occupations have ≥ 5 transition paths
- [ ] API returns composite + breakdown + paths
- [ ] UI banner: research suggestion, not job offer
