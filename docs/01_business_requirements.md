# Business Requirements — Automation Exposure (#123)

## 1. Problem Statement
Workforce strategists at large UAE employers and ministries need a current, defensible view of which occupations are most exposed to automation when **both** classical (mechanical / robotic / RPA) and **LLM-era** (cognitive-task) signals are stacked. The two literatures rarely overlap in a single index — Frey-Osborne (2017) anchored the classical view; Felten et al. (2023) and Eloundou et al. (2023) introduced LLM-task-exposure scores. This project produces a single composite index per occupation, a per-occupation classifier with calibrated confidence, and a transition-pathway recommender that maps a high-exposure occupation to the closest lower-exposure neighbours.

## 2. Stakeholders
| Role | Interest | Success criterion |
|------|----------|-------------------|
| Workforce-planning lead | Risk-rank occupations | Composite index per occupation with confidence band |
| L&D / training lead | Plan reskilling pathways | Top-5 transition targets per high-exposure occupation |
| Strategy | Brief leadership | One headline number, defensible via sources |
| Academic referee | Methodology audit | Composite-weights documented; correlations vs published scores |

## 3. Business Objectives
1. Composite exposure index per occupation that **correlates ≥ 0.75** with Felten-2023 published task-exposure aggregates.
2. Per-occupation classifier: `high_risk` (composite > 0.6) vs `low_risk` (composite ≤ 0.6); ROC-AUC ≥ 0.85.
3. Transition pathways: each high-risk occupation gets ≥ 5 lower-risk neighbours ranked by skill-overlap.
4. UI lets a user pick an occupation and see exposure breakdown + pathway recommendations.

## 4. KPIs
| KPI | Definition | Target | Baseline |
|-----|-----------|--------|----------|
| Spearman ρ vs Felten 2023 | Rank correlation | ≥ 0.78 | 0.41 |
| Classifier ROC-AUC | High vs low composite class | ≥ 0.87 | 0.68 |
| Top-decile high-risk count | Occupations identified in top 10% | ≥ 60 | 47 |
| Pathway coverage | High-risk occs with ≥ 5 transition targets | 100% | – |

## 5. Scope
**In scope:** synthetic occupation × task panel; composite index; classifier; pathway recommender; API + UI.
**Out of scope:** wage / employment-volume forecasts; geography-specific labor demand; sector-specific deep-dives.

## 6. Constraints & Assumptions
- **Data**: synthetic, calibrated to published Frey-Osborne / Felten / Eloundou aggregate distributions. The original Felten / Eloundou per-task scores are CC-licensed but heavy; we calibrate marginals only.
- **Compute**: CPU-only.
- **Latency**: API p95 < 250 ms.

## 7. Risks
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Composite weights contested | High | Medium | Document in methodology §3; expose weights in API |
| Frey-Osborne sticks to "47% of jobs at risk" headline | High | Medium | Reframe to "exposure" not "automation likelihood" |
| Transition pathways imply guaranteed jobs | Medium | High | UI banner: pathways are research suggestions, not job offers |
| LLM-era scores will shift fast | High | High | Versioned bundle; quarterly recalibration trigger |

## 8. Timeline
- **Week 1** — Data generator + EDA
- **Week 2** — Composite index + classifier
- **Week 3** — Transition recommender
- **Week 4** — API + UI + model card
- **Week 5** — Content + ship
