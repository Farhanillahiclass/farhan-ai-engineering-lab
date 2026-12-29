<p align="center"><a href="./loan-approval-classifier.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Loan Approval Classifier project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Loan Approval Screening — Logistic Regression isometric project banner" width="100%"></p>

<div align="center">

# 🏦 Loan Approval Screening — Logistic Regression

<p align="center"><a href="https://github.com/Farhanillahiclass/loan-approval-logistic-regression/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/loan-approval-logistic-regression?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

**A Fintech Credit-Risk Classification Project**

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn)
![Status](https://img.shields.io/badge/status-complete-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Predicting whether a bank loan application should be **Approved** or **Rejected**, using real-world lending data and an interpretable Logistic Regression model.

[Report](Loan_Approval_Screening_Report.pdf) · [Notebook](Loan_Approval_Screening_LogisticRegression.ipynb) · [Dataset](loan_approval_dataset.csv)

</div>

---

## 📖 Table of Contents
- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Business Use Case](#-business-use-case)
- [Dataset](#-dataset)
- [Methodology](#️-methodology)
- [Results](#-results)
- [Key Insights](#-key-insights)
- [Repository Structure](#-repository-structure)
- [How to Run](#-how-to-run)
- [Limitations & Future Work](#-limitations--future-work)
- [Author](#-author)

---

## 🔎 Overview

This project applies **Logistic Regression** to a real, Kaggle-sourced dataset of **4,269 loan applications** to predict loan approval outcomes. It follows a complete, reproducible ML workflow — from data inspection through preprocessing, modeling, evaluation, and business interpretation — and includes a supplementary experiment expanding the dataset to **7,269 rows** via documented synthetic augmentation.

## ❓ Problem Statement

> Predict whether a loan application should be **Approved** or **Rejected**, based on the applicant's income, credit history, requested loan terms, and asset holdings.

This is a binary classification problem central to the banking and fintech industry, where manual, application-by-application review does not scale and can be inconsistent across reviewers.

## 💼 Business Use Case

| Use Case | Description |
|---|---|
| **Automated first-line screening** | Instantly flags clearly strong or clearly weak applications, letting loan officers focus on borderline cases. |
| **Consistency** | Applies the same documented decision logic to every applicant, reducing reviewer-to-reviewer variance. |
| **Decision support** | Outputs an approval probability *and* the key contributing factors — a human reviewer stays in the loop. |
| **Instant applicant feedback** | Could power a pre-qualification check before a full application is submitted. |
| **Portfolio monitoring** | Tracks how approval-driving factors shift over time across a loan book. |

**Why this project matters for a portfolio:** credit-risk modeling is one of the highest-demand ML applications in finance, and it demonstrates working with real (not only synthetic) data, handling class imbalance, and producing model explanations — a practical and often regulatory requirement in real-world lending.

## 📊 Dataset

- **Source**: [Loan-Approval-Prediction-Dataset](https://www.kaggle.com/datasets/architsharma01/loan-approval-prediction-dataset) (Kaggle)
- **Original size**: 4,269 rows × 13 columns
- **Expanded size**: 7,269 rows (4,269 real + 3,000 documented synthetic augmentation — see report §8)
- **Target**: `loan_status` — Approved (61.8%) vs. Rejected (38.2%)
- **Features**: `no_of_dependents`, `education`, `self_employed`, `income_annum`, `loan_amount`, `loan_term`, `cibil_score`, `residential_assets_value`, `commercial_assets_value`, `luxury_assets_value`, `bank_asset_value`
- **Data quality**: no missing values, no duplicates

## 🛠️ Methodology

1. **Inspection & quality checks** — missing values, duplicates, class balance
2. **EDA** — distributions, correlation heatmap, class separation by feature
3. **Preprocessing** — drop identifier column, encode categoricals, standardize numeric features (train-only fit to avoid leakage)
4. **Train/test split** — 80/20, stratified
5. **Baseline** — majority-class `DummyClassifier` for comparison
6. **Model** — Logistic Regression (`penalty='l2'`, `C=1.0`, `solver='lbfgs'`, `class_weight='balanced'`, `random_state=42`)
7. **Evaluation** — accuracy, precision, recall, F1, ROC-AUC, confusion matrix, ROC curve
8. **Interpretation** — standardized coefficients and odds ratios
9. **Dataset expansion experiment** — synthetic augmentation to 7,269 rows, re-evaluated for comparison
10. **Limitations & future improvements**

## ✅ Results

| Metric | Score |
|---|---|
| **Accuracy** | 92.4% |
| **Precision** | 95.5% |
| **Recall** | 92.1% |
| **F1-score** | 93.8% |
| **ROC-AUC** | 0.973 |

Clearly outperforms the 62% majority-class baseline.

## 💡 Key Insights

- **`cibil_score`** is by far the strongest predictor (≈69× odds multiplier per std. dev. increase) — matches real-world lending practice.
- **`income_annum`** shows a counterintuitive *negative* coefficient due to multicollinearity with `loan_amount` — a good illustration of why correlated features must be interpreted jointly, not in isolation.
- **`education`** and **`self_employed`** have near-zero effect once financials and credit score are accounted for.

*(Full explanation in the [PDF report](Loan_Approval_Screening_Report.pdf), Section 7.)*

## 📁 Repository Structure

```
loan-approval-logistic-regression/
├── Loan_Approval_Screening_LogisticRegression.ipynb   # Full executed analysis notebook
├── Loan_Approval_Screening_LogisticRegression.html    # Static HTML view (no Jupyter needed)
├── Loan_Approval_Screening_Report.pdf                 # Professional written report
├── loan_approval_dataset.csv                          # Original real dataset (4,269 rows)
├── loan_approval_dataset_augmented.csv                # Expanded dataset (7,269 rows, documented)
├── supporting_material/                               # Chart images (PNG) used in the report
│   ├── 01_class_balance.png
│   ├── 02_cibil_score_distribution.png
│   ├── 03_correlation_heatmap.png
│   ├── 04_confusion_matrix.png
│   ├── 05_roc_curve.png
│   └── 06_coefficients.png
└── README.md
```

## 🚀 How to Run

```bash
git clone https://github.com/Farhanillahiclass/loan-approval-logistic-regression.git
cd loan-approval-logistic-regression
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
jupyter notebook Loan_Approval_Screening_LogisticRegression.ipynb
```

## ⚠️ Limitations & Future Work

- Reflects one lender's/region's historical decisions — real-world thresholds vary by institution.
- Logistic Regression assumes linear, additive log-odds relationships.
- Predicts the *approval decision*, not actual loan default/repayment — a related but distinct problem.
- **Next steps**: k-fold cross-validation, ratio-based feature engineering (e.g. `loan_amount / income_annum`), and comparison against tree-based models (Random Forest, Gradient Boosting).

## 👤 Author

**Muhammad Farhan**
[LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs) · [GitHub](https://github.com/Farhanillahiclass)

---
<div align="center">
<sub>Built as part of a Logistic Regression applied-projects series (Learn Depth Academy).</sub>
</div>


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Loan Approval Screening — Logistic Regression architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Loan Approval Screening — Logistic Regression project modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/scikit-learn-25364a?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/Seaborn-25364a?style=for-the-badge&logo=seaborn&logoColor=white" alt="Seaborn"> <img src="https://img.shields.io/badge/Jupyter-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">


## Repository structure (verified)

```text
loan-approval-logistic-regression/
├── Loan_Approval_Screening_LogisticRegression.ipynb
├── Loan_Approval_Screening_LogisticRegression.html
├── Loan_Approval_Screening_Report.pdf
├── loan_approval_dataset.csv
├── loan_approval_dataset_augmented.csv
├── supporting_material/       # Analysis and report charts
├── LICENSE
└── README.md
```


## ⭐ Support this project

[Star this repository](https://github.com/Farhanillahiclass/loan-approval-logistic-regression/stargazers) · [Share this project](https://github.com/Farhanillahiclass/loan-approval-logistic-regression) · [Report an issue](https://github.com/Farhanillahiclass/loan-approval-logistic-regression/issues)

## 👋 Follow & connect

- [GitHub profile / Follow](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
