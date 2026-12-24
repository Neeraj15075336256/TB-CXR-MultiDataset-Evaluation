# Data access

No original chest X-ray images, patient-level data, or model checkpoints are stored in this repository. Users must download each dataset from its original source and comply with the applicable terms of use.

This repository contains research code, documentation, and derived experimental results. It does not redistribute the original image collections or patient-level data.

## Dataset sources and terms of use

| Dataset | Used in | Original source | Publication and terms of use |
|---|---|---|---|
| TBX11K | V3 (audit only), V4 | [Official TBX11K repository](https://github.com/yun-liu/Tuberculosis) | Cite Liu et al. (2024) and Liu et al. (2020), listed below. Check the original repository and associated publications for dataset access and use conditions. |
| Shenzhen | V3 | [U.S. National Library of Medicine – Tuberculosis Chest X-ray Datasets](https://lhncbc.nlm.nih.gov/LHC-publications/pubs/TuberculosisChestXrayDatasets.html) | Cite Jaeger et al. (2014). Check the NLM source and dataset documentation for applicable access and redistribution restrictions. |
| Montgomery | V3 | [U.S. National Library of Medicine – Tuberculosis Chest X-ray Datasets](https://lhncbc.nlm.nih.gov/LHC-publications/pubs/TuberculosisChestXrayDatasets.html) | Cite Jaeger et al. (2014). Check the NLM source and dataset documentation for applicable access and redistribution restrictions. |
| DA and DB | V3 (audit only), V4 | [TB-Xpredict SourceForge dataset files](https://sourceforge.net/projects/tbxpredict/files/data/) | Cite Chauhan et al. (2014). The original paper describes the datasets as freely available through TB-Xpredict. A separate explicit licence for the image files has not been independently established. |

## TBX11K: publications

- Liu, Y., Wu, Y.-H., Zhang, S.-C., Liu, L., Wu, M., & Cheng, M.-M. (2024). *Revisiting Computer-Aided Tuberculosis Diagnosis.* IEEE Transactions on Pattern Analysis and Machine Intelligence, 46(4), 2316–2332. https://doi.org/10.1109/TPAMI.2023.3330825
- Liu, Y., Wu, Y.-H., Ban, Y., Wang, H., & Cheng, M.-M. (2020). *Rethinking Computer-aided Tuberculosis Diagnosis.* IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2646–2655.

## DA and DB: original publication and provenance

The DA (Dataset A) and DB (Dataset B) chest X-ray collections are described in the following publication:

Chauhan, A., Chauhan, D., & Rout, C. (2014). *Role of Gist and PHOG Features in Computer-Aided Diagnosis of Tuberculosis without Segmentation.* PLOS ONE, 9(11), e112980.

https://doi.org/10.1371/journal.pone.0112980

The original study describes:

- DA as an 8-bit digital chest X-ray dataset.
- DB as a 14-bit digital chest X-ray dataset.
- Images acquired using different radiographic systems.
- TB and non-TB selections based on the consensus review of two experienced chest radiologists.

The original publication reports:

- DA: 156 images (104 training and 52 test images).
- DB: 150 images (100 training and 50 test images).

Dataset download:

https://sourceforge.net/projects/tbxpredict/files/data/

A secondary redistribution is also available at:

https://www.kaggle.com/datasets/vbookshelf/da-and-db-tb-chest-x-ray-datasets

The SourceForge TB-Xpredict project is the original dataset distribution referenced by the publication. The Kaggle copy is a redistribution and should not be treated as the original source.

## DA and DB label convention

The experimental pipeline uses filename prefixes to identify labels:

- `p`: TB-labelled.
- `n`: non-TB-labelled.

This is the convention used by the project implementation. Users should verify it against the label information and directory structure supplied with their downloaded dataset before reproducing the experiments.

The original publication describes radiologist-consensus labels but does not, by itself, establish this filename-prefix convention.

These are radiological TB/non-TB labels. They should not be interpreted as microbiologically confirmed active tuberculosis.

## Licence and redistribution policy

The original Chauhan et al. (2014) article is published under the Creative Commons Attribution licence. This licence applies to the article and does not automatically establish the licensing terms of the separately distributed DA and DB image files.

The original paper describes the DA and DB datasets as freely available through TB-Xpredict. However, a separate, explicit image-dataset licence has not been independently established from the SourceForge file listing.

Accordingly:

- This repository does not redistribute DA or DB chest X-ray images.
- Users must obtain the images from the original source and review the applicable terms.
- Users should cite Chauhan et al. (2014) when using DA or DB.
- The same principle applies to all other datasets: users are responsible for complying with the terms of their respective original sources.

## Local dataset layout

The layout below is a reference arrangement. Update the dataset path constants in the notebooks to match the location of your copies (for example, the input folders on Kaggle).

```text
data/
├── TBX11K/
│   ├── imgs/
│   ├── lists/
│   └── annotations/
├── DA_DB/
│   ├── da/
│   └── db/
├── Shenzhen/
│   └── CXR_png/
└── Montgomery/
    └── CXR_png/
```

## Known dataset facts and limitations

The following facts describe the dataset copies and experimental subsets used in this study:

- **TBX11K:** The official test folder contained 3,302 files in the local copy. Official test labels were not publicly available in the version used for this study. This folder was not used for evaluation. The `imgs/extra` folder contained 576 images from other collections and was excluded.
- **TBX11K V4 evaluation:** The V4 evaluation subset was derived from the official TBX11K training data. It is not the official TBX11K test set and should not be described as evaluation on the official test set.
- **DA:** The original publication reports 156 images: 104 training and 52 test images. The local copy used in this study contained 156 images.
- **DB:** The original publication reports 150 images: 100 training and 50 test images. The local copy used in this study contained 122 images (72 training and 50 test images), making it incomplete by 28 images.
- **DA and DB labels:** The experiment used filename tokens to assign TB and non-TB labels. The filename convention should be checked against the accompanying dataset documentation.
- **Interpretation:** DB results are exploratory because the local copy is incomplete. Labels are dataset-defined, and this study did not independently verify microbiological confirmation of tuberculosis.

Additional experimental limitations:

- DA and DB are source-specific datasets and should not automatically be considered fully independent external validation cohorts.
- Patient-level independence has not been established for all datasets.
- Confidence intervals calculated at image level should not be interpreted as accounting for patient-level clustering.
- Mean AUROC rankings are descriptive and do not, by themselves, establish statistically significant model superiority.

Users attempting to reproduce the experiments should document the exact dataset copies, file counts, label mapping, and original train/test membership used.
