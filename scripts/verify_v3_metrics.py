"""Recompute V3 AUROC / AUPRC from the saved per-image predictions and compare with the stored result file.
Run from the repository root:  python scripts/verify_v3_metrics.py
"""
import json, glob, os
import pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score

R = "results/v3"
stored = json.load(open(f"{R}/01_ALL_RESULTS_JSON.json"))["outputs/reports/multi_source_model_metrics.json"]
bad = n = 0
for f in sorted(glob.glob(f"{R}/experiment_artifacts/outputs/predictions/*_seed*_*.csv")):
    name = os.path.basename(f)[:-4]
    run, _, subset = name.partition("_seed")
    seed, _, subset = subset.partition("_")
    key = f"{run}_seed{seed}"
    if key not in stored or subset not in stored[key]["sets"]:
        continue
    d = pd.read_csv(f)
    au, ap = roc_auc_score(d["label"], d["probability"]), average_precision_score(d["label"], d["probability"])
    s = stored[key]["sets"][subset]
    ok = abs(au - s["auroc"]) < 1e-6 and abs(ap - s["auprc"]) < 1e-6
    n += 1; bad += (not ok)
    print(("OK  " if ok else "DIFF"), key, subset, f"AUROC {au:.4f}", f"AUPRC {ap:.4f}")
print(f"checked {n} prediction files, {bad} differences")
