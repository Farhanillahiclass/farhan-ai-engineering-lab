<p align="center"><a href="./iris-knn-classifier.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Iris KNN Classifier project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Iris Flower Classification using KNN Pipeline isometric project banner" width="100%"></p>

# 🌸 Iris Flower Classification using KNN Pipeline

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Latest-orange.svg)](https://scikit-learn.org/)
[![Kaggle](https://img.shields.io/badge/Kaggle-Notebook-20BEFF.svg)](https://www.kaggle.com/code/muhammadfarhanmrs/iris-classification-knn-pipeline-ipynb/notebook)

An end-to-end Machine Learning project demonstrating data preprocessing, feature scaling, and classification using the **K-Nearest Neighbors (KNN)** algorithm implemented as a modular notebook workflow with train-only StandardScaler fitting, KNN hyperparameter search and a saved inference artefact. 

> **Project Context:** This repository represents my **2nd Machine Learning Project** as an **AI Intern at DecodeLab**.

---

## 📌 Table of Contents
- [Project Overview](#-project-overview)
- [Dataset Details](#-dataset-details)
- [Pipeline Architecture](#-pipeline-architecture)
- [Installation & Setup](#-installation--setup)
- [Results & Evaluation](#-results--evaluation)
- [Repository Structure](#-repository-structure)
- [Author & Acknowledgments](#-author--acknowledgments)
- [License](#-license)

---

## 📌 Project Overview

The primary objective of this project is to build a robust classification workflow for predicting the species of the Iris flower based on its morphological measurements. By incorporating Scikit-Learn's `Pipeline`, the workflow prevents data leakage during cross-validation and feature scaling, ensuring clean and reproducible code execution.

---

## 📊 Dataset Details

The **Iris Dataset** consists of 150 samples across 3 classes:
- **Features:**
  1. `Sepal Length` (cm)
  2. `Sepal Width` (cm)
  3. `Petal Length` (cm)
  4. `Petal Width` (cm)
- **Target Classes:**
  - `Iris-setosa`
  - `Iris-versicolor`
  - `Iris-virginica`

---

## ⚙️ Pipeline Architecture

The documented training workflow consists of these main components:
1. **Feature Scaling (`StandardScaler`):** Standardizes numerical features by removing the mean and scaling to unit variance (essential for distance-based algorithms like KNN).
2. **Classification (`KNeighborsClassifier`):** Classifies instances based on the majority vote of nearest neighbours in the scaled feature space.
3. **Hyperparameter search:** tests neighbour counts 1–20, uniform/distance weights and Euclidean/Manhattan/Minkowski metrics using 5-fold cross-validation.
4. **Benchmarking:** compares optimized KNN with Logistic Regression, Random Forest and SVM.
5. **Inference artifacts:** saves the fitted scaler and selected model with joblib for raw-feature prediction.

```text
Raw Data ➔ Train/Test Split ➔ StandardScaler ➔ KNeighborsClassifier ➔ Prediction & Evaluation
```

---

## 🚀 Installation & Setup

1. **Open the project folder** in your terminal or editor.

2. **Set Up Virtual Environment (Optional but Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install numpy pandas scikit-learn matplotlib seaborn jupyter
   ```

4. **Launch Notebook:**
   ```bash
   jupyter notebook
   ```

---

## 📈 Results & Evaluation

The executed notebook reports the following results for its stratified 80/20 split (120 training and 30 test samples; random seed 42):

| Model | Test accuracy | Macro F1 |
|---|---:|---:|
| Optimized KNN | 0.9667 | 0.9666 |
| Logistic Regression | 0.9333 | 0.9333 |
| Random Forest | 0.9000 | 0.8997 |
| SVM | 0.9667 | 0.9666 |

The KNN grid search selected 17 neighbours, distance weighting and Euclidean distance; its reported best 5-fold CV macro F1 was 0.9747. These are notebook-recorded results, not a guarantee of generalization beyond the small Iris benchmark. Evaluation also includes precision, recall, confusion matrix and a classification report.

---

## 📁 Repository Structure

```text
Iris-Classification-using-KNN-Pipeline/
├── iris-classification-knn-pipeline-ipynb (1).ipynb
├── LICENSE
└── README.md
```


## 👨‍💻 Author & Acknowledgments

- **Muhammad Farhan**
- **Role:** AI Intern at DecodeLab
- **Kaggle Profile:** [@muhammadfarhanmrs](https://www.kaggle.com/muhammadfarhanmrs)
- **GitHub Profile:** [@muhammadfarhanmrs](https://github.com/muhammadfarhanmrs)

Special thanks to **DecodeLab** for guiding this learning experience.

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Iris Flower Classification using KNN Pipeline architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Iris Flower Classification using KNN Pipeline project modules" width="100%"></p>


## Repository structure (verified)

```text
Iris-Classification-using-KNN-Pipeline/
├── iris-classification-knn-pipeline-ipynb (1).ipynb
├── LICENSE
└── README.md
```



## Pipeline behaviour and evaluation

The project uses the Iris dataset with four numeric measurements (sepal length/width and petal length/width) to classify three species. The documented scikit-learn pipeline applies StandardScaler and then KNeighborsClassifier. Keeping scaling inside the pipeline ensures that scaling parameters are learned from the training data when the pipeline is fitted, rather than from the full dataset before splitting.

### Inputs and outputs

- Input: four flower measurements in the units expected by the dataset.
- Processing: train/test split, scaling, KNN fitting and prediction.
- Output: predicted Iris class, accuracy and classification diagnostics such as confusion matrix and precision/recall/F1 report.

### Limitations

The Iris dataset is small and widely used for education. Results on it do not demonstrate performance on new species, field measurements or production botanical data. KNN predictions depend on feature scaling, the chosen neighbour count and the split/validation strategy. Re-run evaluation with a fixed random seed and report the actual metrics from the notebook rather than assuming a score.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)