# Model Card — Automation Exposure Bundle (#123)

## Intended use
Per-occupation automation-exposure index combining Frey-Osborne classical-automation probability with LLM-era exposure (Felten / Eloundou). Decision-support for L&D and workforce-planning teams; not for individual hiring decisions.

## Training data
Synthetic occupation × task panel (≥ 30,000 rows) calibrated to published distributions. See `data/data_card.md`.

## Model family
- Composite exposure index (linear weighted aggregate)
- LightGBM (or GradientBoosting fallback) classifier with isotonic calibration
- Cosine-similarity skill-vector pathway recommender

## Metrics (held-out, to be filled)
| Metric | Target |
|--------|--------|
| Spearman ρ vs synthetic-AIOE | ≥ 0.78 |
| Classifier ROC-AUC | ≥ 0.87 |
| Pathway coverage | 100% high-risk occs ≥ 5 paths |
| API p95 latency | < 250 ms |

## Limitations
- Synthetic data; do not cite occupation scores in policy documents.
- LLM-era literature shifts fast — recalibrate quarterly.
- Skill vectors are 16-dim summaries; not a full O*NET join.

## Ethical considerations
- "Exposure" framing, not "automation likelihood" — the latter is contested.
- Pathways are research suggestions — UI banner reinforces this.
- Disclaimer in every API response.

## Retraining
Quarterly recalibration; rebuild bundle on alpha-weight changes or new anchor papers.

## Ownership
- On-call DS: Asad
- Runbook: `mlops/runbook.md`
