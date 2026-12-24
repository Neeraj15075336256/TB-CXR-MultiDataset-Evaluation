# Data access

No chest X-ray images, patient data or model checkpoints are stored in this repository. Download each dataset from its original source and follow its terms of use.

| Dataset | Used in | Source | Terms of use |
|---|---|---|---|
| TBX11K | V3 (audit only), V4 | https://github.com/yun-liu/Tuberculosis (official lists, annotations and download link) | Check the repository README and the paper (Liu et al., IEEE TPAMI 2024) |
| Shenzhen | V3 | U.S. National Library of Medicine: https://lhncbc.nlm.nih.gov/LHC-publications/pubs/TuberculosisChestXrayDatasets.html | Cite the dataset paper (Jaeger et al., 2014); a secondary source says redistribution outside the research group is not allowed. Verify at the NLM page |
| Montgomery | V3 | Same NLM page | Same as Shenzhen |
| DA, DB | V3 (audit only), V4 | https://sourceforge.net/projects/tbxpredict/files/data/ (Kaggle redistribution: https://www.kaggle.com/datasets/vbookshelf/da-and-db-tb-chest-x-ray-datasets) | **TODO (authors): original publication and licence; confirm that file-name prefix p = TB-labelled and n = non-TB-labelled** |

Local layout expected by the notebooks (edit the path constants at the top of the notebook if different):

```
data/TBX11K/            official imgs/, lists/, annotations/
data/DA_DB/da/  data/DA_DB/db/
data/Shenzhen/CXR_png/  data/Montgomery/CXR_png/
```

Known data facts used in the paper: the TBX11K test folder (3,302 files in our copy, no public labels) and the `imgs/extra` folder (576 images from other collections) were not used for evaluation; the DB copy had 122 of 150 expected files; DA and DB labels come from file-name tokens.
