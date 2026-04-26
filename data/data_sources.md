# Data Sources — Automation Exposure (#123)

## Primary

| # | Source | URL | Use | License |
|---|--------|-----|-----|---------|
| 1 | Frey & Osborne (2017) | https://doi.org/10.1016/j.techfore.2016.08.019 | Calibration anchor for classical exposure | Elsevier (paper) |
| 2 | Felten, Raj & Seamans (2023) | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4414065 | Calibration anchor for LLM-era exposure | SSRN preprint |
| 3 | Eloundou, Manning, Mishkin & Rock (2023) | https://arxiv.org/abs/2303.10130 | Task-level GPT exposure anchor | arXiv preprint |
| 4 | Synthetic occupation × task panel | `src/automation_exposure/data.py` | Reproducible analysis substrate | MIT |

## Secondary / reference

| Source | URL | Use |
|--------|-----|-----|
| Arntz, Gregory & Zierahn (2016) OECD | https://doi.org/10.1787/5jlz9h56dvq7-en | Critique of Frey-Osborne approach |
| O*NET 28.1 | https://www.onetcenter.org/database.html | Occupation list cross-check |
| Brynjolfsson, Mitchell, Rock (2018) | – | Suitable for ML scores at task level |

## Synthetic generator
`src/automation_exposure/data.py::make_panel(seed=42)` builds the panel from scratch. No download needed.

## Attribution
Cite Frey-Osborne (2017), Felten (2023), Eloundou (2023) when publishing.
