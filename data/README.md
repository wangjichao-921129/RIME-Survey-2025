# Data Description

## Literature Mapping Matrix

This directory contains the systematic literature mapping matrix for the RIME optimization algorithm survey.

### Files

| File | Format | Description |
|------|--------|-------------|
| `literature_mapping_matrix.csv` | CSV (UTF-8 BOM) | Main mapping matrix, 164 publications × 16 dimensions |
| `literature_mapping_matrix.xlsx` | Excel (.xlsx) | Same data in Excel format with formatted headers |

### Column Definitions

| Column | Type | Description |
|--------|------|-------------|
| `ID` | Integer | Sequential identifier |
| `Year` | Integer | Publication year |
| `First_Author` | String | First author's last name |
| `Title` | String | Full paper title |
| `Variant_Name` | String | RIME variant abbreviation (e.g., SRIME, ACGRIME, TERIME) |
| `Enhancement_Category` | Categorical | Primary enhancement strategy type |
| `Sub_Category` | String | Specific technique detail |
| `Application_Domain` | Categorical | Primary application area |
| `Application_Detail` | String | Specific application description |
| `Benchmark_Suite` | String | Test benchmark functions used |
| `Dimensions_Tested` | String | Problem dimensions tested (e.g., 30D, 50D, 100D) |
| `Compared_Algorithms` | String | Algorithms used for comparison (pipe-separated) |
| `Best_Performance` | String | Key performance result |
| `Key_Innovation` | String | Core contribution in one sentence (Chinese) |
| `Publication_Venue` | String | Journal or conference name |
| `DOI` | String | Digital Object Identifier |

### Categorical Value Definitions

**Enhancement_Category** (6 types):
- `Exploration Enhancement` — Improving global search ability
- `Exploitation Enhancement` — Improving local search ability
- `Balance Mechanism` — Exploration-exploitation balance strategies
- `Hybrid Algorithm` — Combining RIME with other algorithms
- `Parameter Adaptation` — Adaptive parameter control
- `Multi-Objective Extension` — Multi-objective and distributed extensions

**Application_Domain** (7 types):
- `Power & Energy` — Photovoltaic, fuel cell, power system optimization
- `Mechanical Engineering` — Structural design, engineering benchmarks
- `Image Processing` — Medical/industrial image segmentation
- `Feature Selection` — Feature selection and data mining
- `Wireless & IoT` — Wireless network and communication optimization
- `Scheduling & Planning` — Path planning, task scheduling, UAV planning
- `Other Engineering` — Other engineering applications

### Data Source

Literature was collected through systematic search of:
- **Web of Science** (Core Collection)
- **Scopus**
- **IEEE Xplore**
- **Google Scholar**

Search period: January 2023 – January 2026

### Usage Notes

- All data is provided for academic research purposes
- Please cite the original papers when referencing individual publications
- The mapping matrix was validated by cross-referencing multiple databases
