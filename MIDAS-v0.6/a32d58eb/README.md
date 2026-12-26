# MIDAS v0.6 Insight • BTCUSDT quarterly validation

[Summary CSV](summary.csv) covers all 11 jobs and six model outputs per job. Rates and returns are fractions. The 512-row checks and the other Q1 experiments overlap the quarterly evaluation. Only the four 2-64 reports below belong in the annual comparison.

## Sequence 64, seed 42, 2025

| Report | Decisions | MIDAS accuracy | Always WAIT | Top BUY or SELL | Accepted BUY or SELL | Trades | Net return | No cutoff net |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Q1](2-64-Q1.json) | 8,635 | 49.84% | 47.23% | 3,270 | 70 | 31 | +2.86% | −83.53% |
| [Q2](2-64-Q2.json) | 8,731 | 56.12% | 55.45% | 1,137 | 0 | 0 | 0% | −11.91% |
| [Q3](2-64-Q3.json) | 8,827 | 64.46% | 64.63% | 392 | 0 | 0 | 0% | −24.43% |
| [Q4](2-64-Q4.json) | 8,826 | 52.56% | 51.02% | 1,795 | 0 | 0 | 0% | −58.99% |

Across 35,019 decisions, accuracy was 55.78% versus 54.62% for always WAIT. All 70 accepted directional signals were BUY in Q1. Simulated returns were +2.86% after costs, −0.67% excluding the best trade and −3.93% at double costs. Compounding the four reported unfiltered returns gives −95.51%. The reports show no evidence of sustained trading performance across quarters.

## Next diagnostic

Use the saved predictions to compare BUY and SELL score distributions, calibration and realized returns by confidence bucket and quarter. Separate confident WAIT, below-cutoff abstentions and trade execution constraints. Compare gross and cost-adjusted returns at similar trade counts. Check whether directional probabilities were compressed by calibration where raw scores are available.

Keep the current model as a control. Compare class weighting and a two-step target (move beyond costs, then direction) separately across fixed seeds. Fit calibration and choose cutoffs on chronological validation data only. Treat 2025 as development data and keep 2026 sealed.

## Files

All 11 standalone experiment reports, comparison.json and compute.json are exact copies from the export. The six parts together contain all 202 original archive entries. Download the parts and [restore.py](restore.py) to one folder and run `python restore.py`. The script verifies the original SHA-256 before writing INSIGHT_RESULTS.zip and refuses to overwrite an existing file. The [checksums](SHA256SUMS) cover individual parts and review files.

Original upload `INSIGHT_RESULTS (1).zip` SHA-256 `a32d58eb14c9fe5ab7f1333ce0feb982d8b66923d9e060ec0dbb4ad21d48beff`.
