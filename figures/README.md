# Figures

## Description

This directory contains instructions for reproducing the figures in the paper.

> **Note**: Due to copyright considerations during the review process, the final publication-quality figures are not included here. Instead, we provide the source data and plotting scripts needed to reproduce them.

## Figure List

| Figure | Description | Data Source | Tool |
|--------|-------------|-------------|------|
| Fig. 1 | PRISMA flow diagram | Manual count | Draw.io / Lucidchart |
| Fig. 2 | RIME algorithm flowchart | Algorithm description | Draw.io / TikZ |
| Fig. 3 | Publication trend by year | `data/literature_mapping_matrix.csv` | Python (matplotlib) |
| Fig. 4 | Enhancement strategy taxonomy | `data/literature_mapping_matrix.csv` | Python (matplotlib) |
| Fig. 5 | Application domain distribution | `data/literature_mapping_matrix.csv` | Python (matplotlib) |
| Fig. 6 | Algorithm comparison frequency | `data/literature_mapping_matrix.csv` | Python (matplotlib) |
| Fig. 7 | Section-literature mapping heatmap | `data/literature_mapping_matrix.csv` | Python (seaborn) |

## Reproducing Figures

Figures 3–7 can be reproduced using the data in `data/literature_mapping_matrix.csv` with standard Python plotting libraries:

```bash
pip install pandas matplotlib seaborn openpyxl
```

Plotting scripts will be added after the review process.

## Software Versions

- Python 3.10+
- matplotlib 3.7+
- seaborn 0.12+
- pandas 2.0+
