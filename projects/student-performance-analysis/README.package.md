# Student Performance — EDA & Feature Engineering

An educational Jupyter notebook project that explores a student academic dataset, performs data cleaning and exploratory analysis, engineers features, and prepares data for a later classification experiment.

**Decision boundary:** this project is an exploratory data-analysis and feature-engineering exercise. It is not a validated student assessment model and should not be used to rank students or make consequential educational decisions.

## Main files

- `notebook/project1_student_pass_fail.ipynb` — executed analysis notebook
- `dataset/01_student_pass_fail.csv` — input dataset
- `charts/` — five analysis visualizations
- `documentation/Project_Documentation_Report.pdf` — written report

The collection README reports a dataset size of 1,020 rows and five columns. Confirm this against the CSV you use.

## Workflow

The notebook documents:

1. Inspect data types, summary statistics, and missing values.
2. Check duplicates and invalid values.
3. Explore distributions and feature relationships.
4. Clean the data and handle missing or invalid entries.
5. Engineer `performance_index` and `study_efficiency`.
6. Separate feature matrix `X` from target `y`.

The notebook prepares data for a later classification stage; the project entry does not include a trained classifier as its main deliverable.

## Setup and run

No `requirements.txt` is present in the inspected project folder. Create an isolated Python environment and install the libraries used by the notebook:

```bash
python -m venv .venv
python -m pip install pandas numpy matplotlib seaborn jupyter
```

Activate the environment before launching Jupyter, then run:

```bash
jupyter notebook notebook/project1_student_pass_fail.ipynb
```

Run notebook cells in order and keep the dataset at the relative path expected by the notebook.

## Interpretation limits

The notebook's findings are descriptive associations in the supplied dataset, not causal evidence. Dataset provenance, representativeness, missing-data assumptions, and fairness require independent review before any real-world use. Do not use the engineered features or reported associations to make decisions about individual students.

## License

No license file was identified in the inspected project files. Review reuse rights before redistributing or reusing this package.
