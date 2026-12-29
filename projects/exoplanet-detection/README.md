<p align="center"><a href="./exoplanet-detection.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Exoplanet Detection project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Exoplanet Detection using Deep Learning isometric project banner" width="100%"></p>

# 🌌 Exoplanet Detection using Deep Learning (1D-CNN)

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.0%2B-orange?style=for-the-badge&logo=tensorflow)](https://www.tensorflow.org/)
[![Kaggle](https://img.shields.io/badge/Dataset-Kaggle-blue?style=for-the-badge&logo=kaggle)](https://www.kaggle.com/)

A Deep Learning system built using TensorFlow/Keras to detect distant **Exoplanets** using time-series light intensity data collected by **NASA's Kepler Space Telescope**.

---

## 📌 Table of Contents
- [Overview](#-overview)
- [How It Works (Transit Method)](#-how-it-works-transit-method)
- [Dataset](#-dataset)
- [Model Architecture](#-model-architecture)
- [Project Directory Structure](#-project-directory-structure)
- [Installation & Usage](#-installation--usage)
- [Results](#-results)
- [Author](#-author)

---

## 🚀 Overview
When an exoplanet passes directly between its host star and the observer (the Kepler Telescope), it blocks a small fraction of the star's light. This periodic dimming is recorded over time as a **light curve**. 

Using a **1D Convolutional Neural Network (1D-CNN)**, this model analyzes time-series light curves to automatically classify whether a given star hosts an exoplanet or not.

---

## 🔭 How It Works (Transit Method)
1. **Light Curve Analysis:** Stars exhibit variations in flux over time.
2. **Transit Detection:** A dip in flux at regular intervals indicates a potential exoplanet transit.
3. **Deep Learning Classification:** A 1D-CNN extracts features from temporal variations in brightness to distinguish planetary transits from noise.

---

## 📊 Dataset
This project utilizes the **Kepler Labelled Time Series Data** available on Kaggle.

- **`exoTrain.csv`**: Contains training samples with 3,197 flux values per star.
- **`exoTest.csv`**: Contains testing samples for model evaluation.
- **Labels:**
  - `1` (Originally Label `2`): Star has at least one confirmed Exoplanet.
  - `0` (Originally Label `1`): Star does not have a confirmed Exoplanet.

---

## 🧠 Model Architecture

The model utilizes a **1D Convolutional Neural Network (1D-CNN)** designed specifically for sequential, time-series data:

| Layer (Type) | Output Shape | Feature Extraction / Purpose |
| :--- | :--- | :--- |
| **Conv1D** (32 filters, Kernel 5) | `(3193, 32)` | Captures initial temporal features |
| **MaxPool1D** (Pool Size 2) | `(1596, 32)` | Downsamples time steps |
| **Dropout** (0.2) | `(1596, 32)` | Prevents overfitting |
| **Conv1D** (64 filters, Kernel 5) | `(1592, 64)` | Extracts higher-level transit patterns |
| **MaxPool1D** (Pool Size 2) | `(796, 64)` | Downsamples feature maps |
| **Dropout** (0.3) | `(796, 64)` | Regularization |
| **Flatten** | `(50944)` | Converts 2D feature map to 1D |
| **Dense** (64 units, ReLU) | `(64)` | Fully connected decision layer |
| **Dropout** (0.5) | `(64)` | Regularization |
| **Dense** (1 unit, Sigmoid) | `(1)` | Outputs binary probability (0 or 1) |

---

## 📁 Project Directory Structure

```text
Exoplanet-Detection-DeepLearning/
├── exoplanet_detection.ipynb  # Full notebook pipeline and model outputs
├── requirements.txt           # TensorFlow, pandas, NumPy, scikit-learn, Jupyter
├── .gitignore                 # Excludes local data and generated files
└── README.md
```

The Kepler CSV datasets are not committed to this repository. Download the required files separately and place them in the data location expected by the notebook or adjust the notebook paths. The published folder listing does not currently contain a tracked data/ directory, so create it locally if you follow the suggested layout.


## 🛠️ Installation & Usage

Create an isolated Python environment and install the declared requirements:

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Git Bash / macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download the labelled Kepler training and test CSV files from the dataset source referenced in this guide. The files are not included in this repository. Create a local data directory if needed and place the files where the notebook expects them; inspect the notebook's actual file paths before running.

Launch the notebook:

```bash
jupyter notebook exoplanet_detection.ipynb
```

### Reported notebook result

The notebook documentation reports approximately 99.12% evaluation accuracy, binary cross-entropy loss and Adam optimization. This is a reported experiment result, not an independently reproduced benchmark. Re-run the notebook and inspect class balance, preprocessing, leakage controls and per-class metrics before relying on the figure.

## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Exoplanet Detection using Deep Learning architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Exoplanet Detection using Deep Learning modules" width="100%"></p>


## Repository structure (verified)

```text
Exoplanet-Detection-DeepLearning/
├── exoplanet_detection.ipynb  # End-to-end notebook and model analysis
├── requirements.txt           # TensorFlow, pandas, NumPy, scikit-learn, Jupyter
└── .gitignore                 # Local data and generated files

# Dataset files are downloaded separately and are not tracked in this repository.
```


## License status

The repository does not currently declare an SPDX license in its root metadata. Please review the repository's license situation before reusing or redistributing this project; no new license has been assumed in this documentation.



## Reproducibility and scientific limits

The notebook expects the labelled Kepler time-series CSV files to be obtained separately. Record the dataset version and download source, confirm the label mapping and preserve a held-out test set. The reported accuracy should be interpreted in the context of the strong class imbalance often present in exoplanet datasets; include precision, recall, confusion matrix and class-specific results when reassessing the model.

A 1D-CNN can identify patterns associated with labelled transit examples, but a model prediction is not an astronomical confirmation. Candidate signals require independent scientific validation and checks for false positives, instrumental effects and data-quality issues.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)