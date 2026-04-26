# Methodology — Automation Exposure (Frey-Osborne + LLM-era)

This project stacks two waves of automation-exposure literature into one composite index per occupation, then trains a per-occupation classifier and a transition-pathway recommender.

References:
- **Frey & Osborne (2017)**, *The Future of Employment: How Susceptible are Jobs to Computerisation?*, Technological Forecasting and Social Change, 114: 254-280.
- **Felten, Raj & Seamans (2023)**, *Occupational Heterogeneity in Exposure to Generative AI*, SSRN.
- **Eloundou, Manning, Mishkin & Rock (2023)**, *GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models*, arXiv:2303.10130.

---

## 1. EDA plan
- Per-task distribution of `fo_automation_prob` and `llm_exposure_score`.
- Per-occupation aggregate (employment-weighted mean) of each score.
- Joint scatter: classical vs LLM-era exposure — expect *some* overlap (e.g., clerical), *some* divergence (e.g., creative roles low on Frey-Osborne but high on LLM).

## 2. Composite exposure index

For occupation $o$ with task set $T(o)$ and per-task employment shares $w_{ot}$:

$$
E_o = \alpha \cdot \sum_{t \in T(o)} w_{ot} \cdot \text{fo}_t + (1 - \alpha) \cdot \sum_{t \in T(o)} w_{ot} \cdot \text{llm}_t
$$

Default $\alpha = 0.40$ (LLM-era weight 0.60) — chosen so that the resulting index correlates ≥ 0.75 with Felten 2023 AIOE on the calibrated synthetic panel. The weight is exposed in the API for sensitivity analysis.

## 3. Per-occupation classifier

Binary target: `high_risk = (E_o > 0.6)`.

Features per occupation:
- Mean and std of per-task `fo_automation_prob`
- Mean and std of per-task `llm_exposure_score`
- Total `employment_count`
- Mean `wage`
- Skill-vector summaries (mean, std, max)

Model: **LightGBM gradient boosting**, isotonic-calibrated. `tree_method = "hist"`, `n_estimators = 500`, `max_depth = 4`, `learning_rate = 0.05`.

We train/test split 80/20 stratified on `high_risk`; report ROC-AUC, PR-AUC, Brier.

## 4. Transition-pathway recommender

For each high-risk occupation $o$ with skill vector $s_o$, find the $k=5$ lower-risk occupations $o'$ with highest cosine similarity $\frac{\langle s_o, s_{o'} \rangle}{\|s_o\|\,\|s_{o'}\|}$. Surface those as pathways.

The skill vector is a 16-dim per-occupation summary (means of standardized skill-cluster scores) — kept simple enough to be auditable.

## 5. Cross-validation
- 5-fold CV on the classifier; report CV mean ± std for ROC-AUC.
- Sensitivity: vary $\alpha$ on $\{0.20, 0.30, 0.40, 0.50, 0.60\}$ and re-rank — top-decile membership Jaccard ≥ 0.7 across $\alpha$ in the recommended range $[0.30, 0.50]$.

## 6. Caveats
- Synthetic, calibrated; do not quote individual occupation scores.
- Frey-Osborne is itself a debated estimate; see Arntz, Gregory & Zierahn (2016) for OECD critique.
- LLM-era scores will shift as models evolve.

## 7. References (full)
- Frey & Osborne (2017), *The Future of Employment*, Tech. Forecasting & Soc. Change 114: 254-280.
- Felten, Raj & Seamans (2023), *Occupational Heterogeneity in Exposure to Generative AI*, SSRN.
- Eloundou, Manning, Mishkin & Rock (2023), *GPTs are GPTs*, arXiv:2303.10130.
- Arntz, Gregory & Zierahn (2016), *The Risk of Automation for Jobs in OECD Countries*, OECD Social, Employment and Migration Working Papers.
- Acemoglu & Restrepo (2018), *The Race Between Man and Machine*, AER 108(6).
