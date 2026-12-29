<p align="center"><a href="./galaxy-classification.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Galaxy Classification project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Galaxy &amp; Astronomical Object Classification isometric project banner" width="100%"></p>

# 🌌 Galaxy & Astronomical Object Classification using Machine Learning

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-6366F1?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/pandas-6366F1?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/NumPy-6366F1?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/scikit-learn-6366F1?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/Matplotlib-6366F1?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/Seaborn-6366F1?style=for-the-badge&logo=seaborn&logoColor=white" alt="Seaborn"> <img src="https://img.shields.io/badge/Jupyter-6366F1?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter"></p>

An End-to-End Data Science & Machine Learning project that classifies astronomical objects into **GALAXY**, **STAR**, or **PSO/QSO (Quasar)** using data from the **Sloan Digital Sky Survey (SDSS DR16)** dataset.

---

## 🎯 Project Highlights
- **Model Accuracy:** `99.19%`
- **Primary Algorithm:** Random Forest Classifier
- **Dataset:** Sloan Digital Sky Survey (SDSS DR16)
- **Key Insight:** `redshift` is identified as the most crucial feature for celestial object classification.

---

## 📊 Dataset Overview
The dataset contains photometric spectral readings of celestial objects measured across 5 visual spectrum filters along with their respective astronomical redshift values:
- **`u`**: Ultraviolet filter band
- **`g`**: Green filter band
- **`r`**: Red filter band
- **`i`**: Near-Infrared filter band
- **`z`**: Infrared filter band
- **`redshift`**: Measure of wavelength stretching due to cosmic expansion
- **`class`**: Target variable (`GALAXY`, `STAR`, `QSO`)

---

## 🛠️ Tech Stack & Libraries
- **Language:** Python 3.x
- **Data Manipulation:** `pandas`, `numpy`
- **Visualization:** `matplotlib`, `seaborn`
- **Machine Learning:** `scikit-learn` (Random Forest, Train-Test Split, Evaluation Metrics)

---

## 📈 Results & Evaluation

### Classification Metrics
- **Accuracy:** `99.19%`
- **Precision, Recall, F1-Score:** High performance (~0.99) across all three classes (`GALAXY`, `STAR`, `QSO`).

### Key Learnings
- **Redshift Dominance:** Feature importance analysis proves that redshift contributes the most to predicting whether an object is a Galaxy, Star, or Quasar.
- **Confusion Matrix:** Shows near-zero misclassifications, confirming the strength of the Random Forest algorithm on photometric data.

---

## 🚀 How to Run Locally

Open the project directory and install the libraries used by the notebook:

```bash
python -m pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

Launch the notebook whose filename is preserved in the repository:

```bash
jupyter notebook Glaxy_classification.ipynb
```

Run the notebook cells in order. The README reports 99.19% accuracy, but reproduce the result with the same dataset, preprocessing and split before relying on it. Review class balance, per-class precision/recall and possible data leakage; accuracy alone is not a complete evaluation.

## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Galaxy &amp; Astronomical Object Classification architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Galaxy &amp; Astronomical Object Classification project modules" width="100%"></p>


## Repository structure (verified)

```text
Galaxy-Classification-SDSS-ML/
├── Glaxy_classification.ipynb
└── README.md
```


## License status

No license file is currently included. Until a license is added, the project has no explicit open-source reuse or redistribution grant.



## Model scope and interpretation

The notebook describes a three-class classification task using SDSS DR16 photometric bands (u, g, r, i, z) and redshift to distinguish galaxies, stars and quasars (QSO). The documented estimator is a Random Forest classifier, with feature-importance and classification diagnostics used to interpret results.

### Data and reproducibility

The notebook is the main implementation artifact. The README lists the input features and reports 99.19% accuracy, but the result should be treated as a notebook-reported experiment until the exact data version, preprocessing, split strategy and evaluation cells are rerun. The dataset is not described as bundled with this collection entry, so verify how the notebook obtains its data before reproducing it.

### Limitations

This is an educational classification experiment, not a validated astronomical catalogue pipeline. Class balance, survey selection effects, measurement uncertainty and dataset leakage can affect reported metrics. No explicit open-source licence is included in this project directory; review reuse rights before redistributing project materials.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)