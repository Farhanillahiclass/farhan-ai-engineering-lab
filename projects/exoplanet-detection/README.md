<p align="center"><a href="./exoplanet-detection.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Exoplanet Detection project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Exoplanet Detection using Deep Learning isometric project banner" width="100%"></p>

# 🌌 Exoplanet Detection using Deep Learning (1D-CNN)

<p align="center"><a href="https://github.com/Farhanillahiclass/Exoplanet-Detection-DeepLearning./stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/Exoplanet-Detection-DeepLearning.?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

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

The Kepler CSV datasets are downloaded separately and are not committed to this repository.


# 🛠️ Installation & Usage
## 1. Clone the Repository
 ```
Bash
git clone [https://github.com/Farhanillahiclass/Exoplanet-Detection-DeepLearning.git](https://github.com/Farhanillahiclass/Exoplanet-Detection-DeepLearning.git)
cd Exoplanet-Detection-DeepLearning
```

# 2. Install Dependencies
```Bash
pip install -r requirements.txt
```

# 3. Download Data
Download `exoTrain.csv` and `exoTest.csv` from Kaggle and place them inside the data/ folder.

4. Run the Jupyter Notebook
```Bash
jupyter notebook exoplanet_detection.ipynb

```

📈 Results
* Evaluation Accuracy: ~99.12%

* Loss Function: Binary Cross-Entropy

* Optimizer: Adam

  
👤 Author
Muhammad Farhan 

GitHub: [@Farhanillahiclass](https://github.com/Farhanillahiclass)

LinkedIn: [Muhammad Farhan](https://www.linkedin.com/in/farhanmrsofficial)  

Created with 🌌 for Space Science and Machine Learning Exploration.


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Exoplanet Detection using Deep Learning architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Exoplanet Detection using Deep Learning modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/TensorFlow-25364a?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow"> <img src="https://img.shields.io/badge/Keras-25364a?style=for-the-badge&logo=keras&logoColor=white" alt="Keras"> <img src="https://img.shields.io/badge/Pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/scikit-learn-25364a?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/Jupyter-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">

Technology badges reflect the project documentation and declared dependencies.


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


## ⭐ Support this project

If this project is useful, please [star this repository](https://github.com/Farhanillahiclass/Exoplanet-Detection-DeepLearning./stargazers), share it with other developers, or open an issue with suggestions.

## 👋 Follow & connect

- [GitHub profile](https://github.com/Farhanillahiclass) · [Follow on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [Issues and feedback](https://github.com/Farhanillahiclass/Exoplanet-Detection-DeepLearning./issues)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
