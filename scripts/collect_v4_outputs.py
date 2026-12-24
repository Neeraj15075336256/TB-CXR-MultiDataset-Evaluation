"""Copy the V4 run outputs (split manifest, audit, per-image predictions, histories) into this repository.
Run in the Kaggle notebook session that produced V4, from the repository root:
    python scripts/collect_v4_outputs.py /kaggle/working/TB_CXR_V4_20261219_144417
Model checkpoints (*_best.pt) are NOT copied; attach them to the GitHub / Zenodo release instead.
"""
import sys, glob, os, shutil
src = sys.argv[1]
dst = "results/v4_run_outputs"
os.makedirs(dst, exist_ok=True)
patterns = ["V4_*.json", "V4_*.csv", "*_results.json", "*_training_history.csv", "*_predictions.csv"]
n = 0
for p in patterns:
    for f in glob.glob(os.path.join(src, "**", p), recursive=True):
        shutil.copy(f, dst); n += 1
print(f"copied {n} files to {dst}")
