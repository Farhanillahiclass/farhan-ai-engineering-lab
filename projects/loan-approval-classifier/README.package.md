# Loan Approval Screening — Logistic Regression

An educational notebook project that explores binary loan-status classification with Logistic Regression, data preprocessing, model evaluation, and a separate synthetic-data augmentation experiment.

> **Important:** This is a learning experiment, not a real lending service, credit-scoring product, or recommendation for approving or rejecting actual applicants.

## Main files

- `Loan_Approval_Screening_LogisticRegression.ipynb` — main notebook
- `loan_approval_dataset.csv` — source dataset referenced by the project
- `Loan_Approval_Screening_Report.pdf` — project report

The package also contains supporting data and visual materials. Review the notebook's paths if you move files after extraction.

## Workflow

The notebook documents:

1. Dataset inspection and cleaning.
2. Exploratory analysis of applicant and loan-related fields.
3. Preprocessing of numeric and categorical variables.
4. Logistic Regression training.
5. Evaluation of the binary classification results.
6. A separate experiment that expands the dataset with synthetic samples.

The original dataset and augmented experiment should be treated as distinct inputs. Synthetic augmentation does not create new independently observed applicants.

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it, then install the libraries used in the notebook:

```bash
python -m pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

Launch the notebook:

```bash
jupyter notebook Loan_Approval_Screening_LogisticRegression.ipynb
```

Run the notebook cells in order and confirm that the referenced CSV files are available at the expected paths.

## Responsible interpretation

Loan outcomes can reflect historical policy, sampling, and social or economic biases. Notebook metrics do not establish fairness, legal compliance, calibration, or suitability for real lending. Do not use this educational model to make consequential decisions about people.

## License

See the included `LICENSE` file if present in the extracted package. Confirm the actual package contents before redistribution.
