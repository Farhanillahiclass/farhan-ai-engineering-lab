# Iris Flower Classification with a KNN Pipeline

An educational scikit-learn notebook that classifies Iris flower species from four numeric measurements using a preprocessing and K-Nearest Neighbors (KNN) pipeline.

## Notebook

Open the notebook using its exact packaged filename:

`iris-classification-knn-pipeline-ipynb (1).ipynb`

## Workflow

The documented workflow includes:

1. Load the Iris dataset.
2. Split data into training and test sets.
3. Fit `StandardScaler` within a scikit-learn pipeline.
4. Train and tune a `KNeighborsClassifier`.
5. Compare KNN with selected baseline classifiers.
6. Evaluate predictions with accuracy and class-level metrics.
7. Save the fitted inference artefact with joblib.

Keeping scaling inside the pipeline helps prevent information from the test fold leaking into preprocessing during cross-validation.

## Dataset

The standard Iris dataset contains 150 samples, four measurements, and three species classes: setosa, versicolor, and virginica.

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it, then install the libraries used by the notebook:

```bash
python -m pip install numpy pandas scikit-learn matplotlib seaborn jupyter joblib
```

Launch Jupyter:

```bash
jupyter notebook
```

Open `iris-classification-knn-pipeline-ipynb (1).ipynb` and run cells in order.

## Results and limitations

The collection README reports a stratified 80/20 evaluation and notebook-recorded metrics for KNN and baseline models. Re-run the notebook to reproduce those results. The Iris dataset is small and widely used for education; results do not establish performance on new species or field measurements.

## License

See the included `LICENSE` file.
