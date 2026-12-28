# Student Performance — EDA & Feature Engineering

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
