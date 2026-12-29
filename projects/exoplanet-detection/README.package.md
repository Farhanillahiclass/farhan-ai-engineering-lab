# Exoplanet Detection with a 1D Convolutional Neural Network

An educational deep-learning notebook that explores classification of Kepler light-curve time series using a TensorFlow/Keras 1D-CNN.

## Project overview

The transit method looks for changes in a star's measured brightness over time. This notebook uses labelled light-curve examples to train a binary classifier for possible exoplanet transit signals.

The main notebook is:

`exoplanet_detection.ipynb`

## Dataset

The notebook is based on the labelled Kepler time-series dataset, commonly distributed with:

- `exoTrain.csv`
- `exoTest.csv`

These CSV files are not included in the repository package. Obtain the dataset from its cited source, check its terms, and place the files where the notebook expects them. Inspect the notebook's path settings before running; adjust local paths if necessary.

## Model and dependencies

- TensorFlow / Keras
- 1D convolutional neural network
- pandas
- NumPy
- scikit-learn
- Jupyter

The declared dependencies are listed in `requirements.txt`.

## Setup

Create and activate an isolated environment:

```bash
python -m venv .venv
```

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash**
```bash
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Download the required dataset separately, then launch the notebook:

```bash
jupyter notebook exoplanet_detection.ipynb
```

Run cells in order and verify the data paths and label mapping before training or evaluation.

## Interpretation limits

A model prediction is not an astronomical confirmation. Results depend on dataset version, class balance, preprocessing, train/test separation, and evaluation choices. The notebook's reported metrics should be reproduced before being used in comparisons. Candidate signals require independent scientific validation and checks for false positives and instrumental effects.

## License

No explicit license file or reuse grant was identified in the inspected project files. Do not assume permission to redistribute or reuse the project until licensing is clarified.
