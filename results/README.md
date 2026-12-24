# Results index

| Folder | Contents | Used for |
|---|---|---|
| `v3/` | Complete V3 export: master report, all results (`01_ALL_RESULTS_JSON.json`), data audit, per-image predictions (`experiment_artifacts/outputs/predictions`), manifests, figures (Grad-CAM) and tables | Manuscript Tables 5-7, Figs 3-4, 7 |
| `v4/` | V4 test metrics with confidence intervals (`SOURCE_V4_TEST_METRICS_UNMODIFIED.csv` is the unmodified source file), ranking tables, validation results, summary figures | Manuscript Tables 8-9, Figs 5-6 |
| `phase4_superseded/` | Earlier combined "Phase 4" tables and plots. **Do not use for the paper**: they were built from many duplicated prediction files, show one arbitrary run per model, and contain an `UNKNOWN_MODEL` entry | Kept only for transparency |

Authoritative sources: V3 = `v3/01_ALL_RESULTS_JSON.json` (per run, per seed); V4 = `v4/SOURCE_V4_TEST_METRICS_UNMODIFIED.csv`.
V4 per-image predictions and the V4 split manifest are produced by the Kaggle notebook (`V4_SPLIT_MANIFEST.csv`, `*_predictions.csv`) and can be copied here with `scripts/collect_v4_outputs.py`.
