# MIDAS v0.6 Insight • BTCUSDT

Start with [summary.csv](summary.csv) for all eight experiments. Accuracy, majority baseline, balanced accuracy, simulated net return and maximum drawdown are fractions. Each experiment has a readable JSON report taken directly from the original run directory.

The two stage 0 checks cover 512 samples each. Stages 1 and 2 reuse the same 8,635 Q1 2025 decisions. Compare them side by side without adding the sample counts together.

| Stage 2 sequence | MIDAS accuracy | Trades | Simulated net | Max drawdown |
|---|---:|---:|---:|---:|
| [8](2-8.json) | 50.46% | 30 | −6.07% | −11.77% |
| [32](2-32.json) | 50.31% | 29 | −2.68% | −8.67% |
| [64](2-64.json) | 49.84% | 31 | +2.86% | −6.59% |
| [96](2-96.json) | 50.28% | 39 | −5.32% | −11.14% |

Only 64 finished positive for MIDAS in this sweep. Test on other quarters and seeds before drawing conclusions.

## Archive layout

The archive contains 148 files. The standalone JSON reports and top-level comparison and compute files are exact copies from the ZIP. The CSV is derived from the reports.

Original INSIGHT_RESULTS.zip SHA-256 is `4083ce1cc89dbd9c7adbab489c63ec39ac1d50e412a067312c07465fa081fa60`.

To restore the exact ZIP, download all four .part00 through .part03 files and [restore.py](restore.py) into one folder. Run `python restore.py` there. It checks SHA-256 before writing INSIGHT_RESULTS.zip and refuses to overwrite an existing file.
