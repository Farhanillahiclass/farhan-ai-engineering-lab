# Galaxy and Astronomical Object Classification

An educational machine-learning notebook that uses SDSS DR16 photometric features and redshift to classify astronomical objects into galaxy, star, and quasar (QSO) categories.

## Project overview

The documented estimator is a Random Forest classifier. The notebook explores data preparation, classification, feature importance, and evaluation metrics.

The notebook filename is preserved exactly as it appears in the package:

`Glaxy_classification.ipynb`

## Dataset and features

The README describes these input features:

- `u`, `g`, `r`, `i`, and `z` photometric bands
- `redshift`
- `class` target label: `GALAXY`, `STAR`, or `QSO`

Check the notebook's data-loading cells to confirm how the dataset is obtained. Do not assume that an external SDSS dataset is bundled unless the corresponding data file is present in the extracted archive.

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it using the command for your platform, then install the notebook dependencies:

```bash
python -m pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

Launch the notebook:

```bash
jupyter notebook Glaxy_classification.ipynb
```

Run cells in order and inspect the data paths before execution.

## Reported results

The collection README reports 99.19% accuracy and high precision, recall, and F1 values. Treat these as notebook-reported results until the dataset version, preprocessing, split strategy, and evaluation cells have been rerun. Accuracy alone is not enough to assess class-wise performance.

## Limitations

This is an educational classification experiment, not a validated astronomical catalogue pipeline. Survey selection effects, class balance, measurement uncertainty, and data leakage can affect reported metrics.

## License

No license file was identified in the inspected project files. Review reuse rights before redistributing or reusing this package.
