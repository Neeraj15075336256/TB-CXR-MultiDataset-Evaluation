# TB-CXR-MultiDataset-Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25609804.svg)](https://doi.org/10.5281/zenodo.25609804)

Code and results for **"A Multi-Dataset Comparative Evaluation of Deep Learning Architectures for Tuberculosis-Labelled Chest X-ray Classification"** (Choudhary N., Kulkarni S.A.; Department of Computer Engineering and Technology, Dr. Vishwanath Karad MIT-World Peace University, Pune, India). Corresponding author: neeraj.choudhary@mitwpu.edu.in. ORCID: https://orcid.org/0009-0008-9470-0281

Labels are **dataset-defined** (TB-labelled / non-TB-labelled). This study did not independently verify microbiological confirmation of tuberculosis. This is research code, not a clinical tool.

## Experiments

| | V3 | V4 |
|---|---|---|
| Training data | Shenzhen subset, 158 images | Pooled TBX11K + DA + DB, 5,258 images |
| Test data | Shenzhen test (51), Montgomery (119, repeated exploratory) | TBX11K held-out (1,280), DA (52), DB (50) |
| Models | MobileNetV3-Small, EfficientNet-B0, DenseNet121, CNN-transformer hybrid | same four (different heads; the V3 and V4 hybrids differ) |
| Seeds | 17, 42, 2026 | 42 |
| Threshold | Youden J on validation | fixed 0.5 |

## Repository layout

```
notebooks/   V3_experiment_single_cell.ipynb, V3_V4_full_pipeline_kaggle.ipynb (V3, failed first V4 attempt, final V4, Phase 4 reporting)
results/     v3/, v4/, phase4_superseded/  (see results/README.md)
paper_figures/  scripts and data used to draw the manuscript figures
scripts/     verify_v3_metrics.py, collect_v4_outputs.py
DATA_ACCESS.md, requirements.txt, CITATION.cff, LICENSE
```

## Reproducing

1. Obtain the datasets as described in `DATA_ACCESS.md`; no images are included here.
2. Run the notebooks on Kaggle (GPU). In `V3_V4_full_pipeline_kaggle.ipynb` the final V4 run is **cell 20** (cell 14 is a first V4 attempt that failed because the TBX11K path was wrong and produced no results).
3. Check the stored V3 results against the saved predictions: `python scripts/verify_v3_metrics.py`.
4. Copy the V4 outputs into the repository: `python scripts/collect_v4_outputs.py /kaggle/working/<V4 run folder>`.

Software: Python 3.13.16, PyTorch 2.11.0+cu130, torchvision 0.26.0+cu130 and a Tesla T4 were printed by the V3 cells of the notebook; V4 printed only the device. Other package versions were not recorded.

## Known limitations (see the paper for details)

- V3 used 259 Shenzhen and 119 Montgomery images, subsets of the published collections; the reason is not documented in the exports.
- Montgomery was used repeatedly in exploratory work and is not a pristine hold-out.
- DA and DB labels and train/test membership come from file-name tokens that are not verified against source documentation; the DB copy was incomplete (122 of 150 files).
- Splits are random at image level; patient identifiers were unavailable, and intervals are not patient-clustered.
- V4 test subsets share sources with training data and are not independent external cohorts.
- The V4 TBX11K held-out set is not the official TBX11K test set.
- V4 per-image predictions and the V4 split manifest were not part of the files archived when this repository was prepared; add them with `scripts/collect_v4_outputs.py`.
- Model checkpoints are not in the repository (large files); they can be attached to the release.

## Dataset references

- **TBX11K:** Liu, Y., Wu, Y.-H., Zhang, S.-C., Liu, L., Wu, M., & Cheng, M.-M. (2024). Revisiting Computer-Aided Tuberculosis Diagnosis. *IEEE TPAMI*, 46(4), 2316–2332. https://doi.org/10.1109/TPAMI.2023.3330825
- **TBX11K (conference version):** Liu, Y., Wu, Y.-H., Ban, Y., Wang, H., & Cheng, M.-M. (2020). Rethinking Computer-aided Tuberculosis Diagnosis. *CVPR*, 2646–2655.
- **DA and DB:** Chauhan, A., Chauhan, D., & Rout, C. (2014). Role of Gist and PHOG Features in Computer-Aided Diagnosis of Tuberculosis without Segmentation. *PLOS ONE*, 9(11), e112980. https://doi.org/10.1371/journal.pone.0112980

Terms of use for all datasets are in `DATA_ACCESS.md`.

## Citation

If you use this repository in your research, please cite:

Choudhary, N. (2026). TB-CXR Multi-Dataset Evaluation (Version 1.0.0).
Zenodo. https://doi.org/10.5281/zenodo.25609804

Machine-readable citation metadata is in `CITATION.cff`.

## License

Code and result files: MIT (see `LICENSE`). Datasets are not included and keep their own terms.
