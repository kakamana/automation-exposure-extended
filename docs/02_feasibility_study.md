# Feasibility Study — Automation Exposure (#123)

## 1. Data feasibility

### Synthetic, calibrated occupation × task panel
- **Source**: `src/automation_exposure/data.py::make_panel`. ≥ 30,000 rows = 200 occupations × ~150 tasks.
- **Schema**: `occupation, task, fo_automation_prob, llm_exposure_score, employment_count, wage`.
- **Calibration anchors**:
  - Frey & Osborne (2017) — "47% of US employment at risk" headline; per-occupation `fo_automation_prob` distribution mean ≈ 0.40 with bimodal shape.
  - Felten, Raj & Seamans (2023) — `AIOE` per-occupation; `llm_exposure_score` calibrated to AIOE mean ≈ 0.35.
  - Eloundou, Manning, Mishkin, Rock (2023) — task-level GPT exposure; mean task-share-affected ≈ 30%.

### Why synthetic
- Reproducibility across machines; no per-task download.
- Allows clean composite-weight experimentation.
- Marginal-anchor approach makes the calibration transparent.

## 2. Technical feasibility
- Composite index = weighted sum of per-task `fo_automation_prob` and `llm_exposure_score`, employment-weighted aggregation per occupation.
- Classifier: gradient-boosted trees (LightGBM) on per-occupation aggregate features.
- Transition recommender: nearest-neighbour over per-occupation skill vectors (cosine).
- Compute: CPU; LightGBM trains on 200 occupation rows in seconds.

## 3. Economic feasibility
| Line item | Monthly cost |
|-----------|--------------|
| 1× small container | ~$8 |
| Storage | ~$1 |
| **Total** | **~$9 / mo** |

**Value:** strategy decks + L&D budgets routinely cite Frey-Osborne; an updated, LLM-aware index is worth the seven-day build.

## 4. Operational feasibility
- Quarterly recalibration trigger (LLM literature moves fast).
- Versioned bundle artifact.
- CI assertion: composite-weight sum = 1.

## 5. Ethical / legal feasibility
- **Synthetic data** — no individual labor records.
- **"Exposure" framing** — not "probability of being automated"; the literature's strongest critique is the latter framing.
- **Pathways are research suggestions** — never job offers; UI banner.

## 6. Recommendation
**Go.** Reproducible, lightweight, anchored to three well-cited papers, with explicit framing safeguards.
