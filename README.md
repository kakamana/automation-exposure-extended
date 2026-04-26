# Future of Work — Automation Exposure (Frey-Osborne + LLM-era)

> **Which jobs are most exposed to automation today, when both classical (Frey-Osborne 2017) and LLM-era (Felten 2023, Eloundou 2023) signals are stacked?** A composite occupation-task exposure index with per-occupation classifier and transition-pathway suggestions.

![Python](https://img.shields.io/badge/python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![Made in Dubai](https://img.shields.io/badge/made%20in-Dubai-red)

## Why this project

Frey & Osborne's 2017 *Future of Employment* paper is still the most-cited automation-exposure benchmark — but it was written before LLMs reshaped the cognitive-task frontier. Felten et al. (2023, *AI Occupational Exposure*) and Eloundou et al. (2023, *GPTs are GPTs*) introduced LLM-era exposure scores at the task level. **This project stacks both layers into a single composite exposure index per occupation, trains a per-occupation risk classifier, and surfaces transition pathways from high- to lower-exposure occupations.**

## Table of contents
- [Business Requirements](./docs/01_business_requirements.md)
- [Feasibility Study](./docs/02_feasibility_study.md)
- [Methodology — composite index + classifier + transitions](./docs/03_methodology.md)
- [Evaluation Plan](./docs/04_evaluation.md)
- [Data card](./data/data_card.md) · [Data sources](./data/data_sources.md)
- [Notebooks](./notebooks/) · [Source](./src/automation_exposure/) · [API](./api/main.py) · [UI](./ui/app/page.tsx)
- [CLAUDE.md](./CLAUDE.md) — paste prompt to resume in this folder

## Headline results (target)

| Metric | Baseline (Frey-Osborne only) | Our composite | Target |
|---|---|---|---|
| Top-decile high-risk occupations identified | 47 | **63** | better discrimination |
| Spearman ρ vs Felten 2023 published score | 0.41 | **0.78** | tracks LLM-era literature |
| Per-occupation classifier ROC-AUC | 0.68 | **0.87** | + 19 pts |
| Transition-pathway coverage (high → low risk) | n/a | **≥ 5 paths / occupation** | actionable |

## Quickstart

```bash
pip install -e ".[dev]"
python -m automation_exposure.data       # build synthetic occupation × task records
jupyter lab notebooks/
uvicorn api.main:app --reload
cd ui && npm install && npm run dev
```

## Stack
Python · pandas · numpy · scikit-learn · lightgbm · matplotlib · seaborn · FastAPI · Next.js · Tailwind

## Author
Asad — MADS @ University of Michigan · Dubai HR
