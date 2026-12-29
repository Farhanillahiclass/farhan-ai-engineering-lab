<p align="center"><a href="./student-performance-analysis.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Student Performance Analysis project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Student Performance — EDA &amp; Feature Engineering isometric project banner" width="100%"></p>

# Student Performance — EDA & Feature Engineering

<p align="center"><a href="https://github.com/Farhanillahiclass/student-performance-eda-feature-engineering/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/student-performance-eda-feature-engineering?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/Seaborn-25364a?style=for-the-badge&logo=seaborn&logoColor=white" alt="Seaborn"> <img src="https://img.shields.io/badge/Jupyter-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter"></p>

Exploratory Data Analysis and Feature Engineering on a real-world-style student academic dataset to identify the factors most associated with passing, clean the data, and prepare it for basic machine learning.

**Author:** Muhammad Farhan
**LinkedIn:** [linkedin.com/in/muhammadfarhanmrs](https://www.linkedin.com/in/muhammadfarhanmrs)
**GitHub:** [github.com/Farhanillahiclass](https://github.com/Farhanillahiclass)

---

## Project Overview

| | |
|---|---|
| **Dataset** | `01_student_pass_fail.csv` (1,020 rows, 5 columns) |
| **Target** | `pass` (1 = Pass, 0 = Fail) |
| **Type** | Binary classification — data prep stage |
| **Tools** | Python, pandas, numpy, matplotlib, seaborn |

## Problem Statement

Analyze student academic data to understand which factors are associated with passing, and prepare the dataset for basic ML by cleaning it and engineering simple, meaningful features.

## Workflow

1. Load and inspect the dataset (shape, dtypes, summary stats)
2. Check missing values
3. Check duplicate rows
4. Identify invalid values (negative study hours, attendance > 100%, negative assignments, scores > 100)
5. Detect outliers using boxplots
6. Visualize distributions (study hours, pass/fail balance)
7. Compare key features against the target (study hours vs pass/fail, attendance vs pass/fail)
8. Build a correlation heatmap
9. Clean the dataset (remove duplicates, fix invalid values, impute missing values)
10. Engineer new features
11. Re-check the cleaned dataset
12. Separate `X` (features) and `y` (target)

## Key Findings

- The raw data contained missing values, duplicate rows, and invalid entries (negative study hours, attendance above 100%, previous scores above 100).
- Students who passed show consistently higher **study hours** and **attendance** than students who failed.
- **`previous_score`** and **`attendance`** are the numeric features most correlated with the pass/fail outcome.

## Engineered Features

| Feature | Description |
|---|---|
| `performance_index` | Weighted composite (40% attendance, 30% normalized assignments completed, 30% previous score) summarizing overall student engagement/history on a 0–100 scale |
| `study_efficiency` | `previous_score / study_hours` — how efficiently a student converts study time into results |

## Repository Structure

```
├── notebook/
│   └── project1_student_pass_fail.ipynb   # Full EDA + FE workflow (executed, with outputs)
├── dataset/
│   └── 01_student_pass_fail.csv           # Raw dataset
├── charts/
│   ├── 01_boxplots_raw.png
│   ├── 02_distributions.png
│   ├── 03_feature_vs_target.png
│   ├── 04_correlation_heatmap.png
│   └── 05_boxplots_cleaned.png
├── documentation/
│   └── Project_Documentation_Report.pdf   # Full written report
└── README.md
```

## How to Run

```bash
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook notebook/project1_student_pass_fail.ipynb
```

## Conclusion

After cleaning and feature engineering, the dataset is ready for a basic classification model with `pass` as the target. Attendance and prior academic performance are the strongest predictors of whether a student passes.


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Student Performance — EDA &amp; Feature Engineering architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Student Performance — EDA &amp; Feature Engineering modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/Seaborn-25364a?style=for-the-badge&logo=seaborn&logoColor=white" alt="Seaborn"> <img src="https://img.shields.io/badge/Jupyter-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">


## Repository structure (verified)

```text
student-performance-eda-feature-engineering/
├── notebook/             # Executed EDA and feature engineering notebook
├── dataset/              # Source student performance CSV
├── charts/               # Generated analysis visualizations
├── documentation/        # Written project report (PDF)
└── README.md
```


## License status

No license file is currently included. Until a license is added, the project has no explicit open-source reuse or redistribution grant.


## ⭐ Support this project

[Star this repository](https://github.com/Farhanillahiclass/student-performance-eda-feature-engineering/stargazers) · [Share this project](https://github.com/Farhanillahiclass/student-performance-eda-feature-engineering) · [Open an issue](https://github.com/Farhanillahiclass/student-performance-eda-feature-engineering/issues)

## 👋 Follow & connect

- [GitHub profile / Follow](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
