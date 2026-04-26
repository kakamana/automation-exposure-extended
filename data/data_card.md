# Data Card — Automation Exposure Panel (#123)

## Composition

| Layer | Built by | Rows × cols | Purpose |
|-------|----------|-------------|---------|
| Occupation × task panel | `src/automation_exposure/data.py::make_panel` | ≥ 30,000 × 6 | Calibration substrate |
| Per-occupation skill vectors | same | 200 × 16 | Pathway-recommender input |

## Schema

| Column | Type | Description |
|--------|------|-------------|
| `occupation` | str | One of 200 SOC-style names |
| `task` | str | One of ~150 task strings (e.g. "process invoices", "draft contracts") |
| `fo_automation_prob` | float ∈ [0, 1] | Frey-Osborne-style classical-automation probability |
| `llm_exposure_score` | float ∈ [0, 1] | Felten/Eloundou-style LLM-era exposure |
| `employment_count` | int | Approximate employment of the occupation (proxy weight) |
| `wage` | float | Approximate annual wage (USD) |

Plus a separate `skill_matrix.parquet` with `occupation` and 16 standardized skill-cluster scores.

## Calibration anchors
- Frey & Osborne (2017) per-occupation `fo_automation_prob` aggregate distribution.
- Felten et al. (2023) AIOE distribution.
- Eloundou et al. (2023) task-share-affected distribution.

## Limitations
- Synthetic; do not cite individual occupation scores in policy docs.
- LLM exposure shifts fast; recalibrate quarterly.

## PII
None.

## Reproducing
```bash
python -m automation_exposure.data
```
Deterministic. Seeds documented in `src/automation_exposure/data.py`.

## Licensing
- Synthetic data — MIT (this repo).
- Methodology cites Frey-Osborne 2017, Felten 2023, Eloundou 2023.
