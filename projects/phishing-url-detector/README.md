<p align="center"><a href="./phishing-url-detector.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Phishing URL Detector project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Phishing URL Detector isometric project banner" width="100%"></p>

# 🛡️ Phishing URL Detector

<p align="center"><a href="https://github.com/Farhanillahiclass/phishing-url-detector/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/phishing-url-detector?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

**Classify any URL as legitimate or phishing in milliseconds — using only the URL text.**
No page downloads, no WHOIS lookups, no paid APIs.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
[![Tests](https://github.com/Farhanillahiclass/phishing-url-detector/actions/workflows/tests.yml/badge.svg)](https://github.com/Farhanillahiclass/phishing-url-detector/actions/workflows/tests.yml)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Overview

Phishing links imitate trusted websites to steal passwords and payment details.
This project detects them from the **structure of the URL string alone**, which makes
predictions instant, private and free to run.

| | |
|---|---|
| **Task** | Binary classification — legitimate vs. phishing |
| **Input** | One raw URL string |
| **Output** | Predicted class + confidence score |
| **Deployed model** | K-Nearest Neighbours (k = 11, distance-weighted) |
| **Interface** | Streamlit dashboard (single URL + batch CSV) |
| **Quality checks** | 28 automated tests, GitHub Actions CI, input validation |

## 🏆 Results

Evaluated on a held-out test set (20% split) from the Hannousse & Yahiouche dataset.

| Metric | Score |
|---|---|
| Accuracy | **0.878** |
| Precision | 0.879 |
| Recall | 0.878 |
| F1-score | **0.878** |
| ROC-AUC | **0.945** |

Confusion matrix (KNN, test set):

|  | Predicted legitimate | Predicted phishing |
|---|---|---|
| **Actual legitimate** | 1005 | 138 |
| **Actual phishing** | 140 | 1003 |

### Example predictions

| URL | Prediction | Phishing probability |
|---|---|---|
| `https://www.google.com/search?q=hello` | ✅ Legitimate | 0.00 |
| `https://github.com/Farhanillahiclass` | ✅ Legitimate | 0.09 |
| `http://paypal-secure-login.xyz/verify/update?id=93af93` | 🚨 Phishing | 0.91 |

## ⚙️ How it works

```mermaid
flowchart LR
    A[Raw URL] --> B[Feature extractor<br/>31 numeric features]
    B --> C[StandardScaler]
    C --> D[KNN classifier]
    D --> E[Legitimate / Phishing<br/>+ confidence]
```

The same `url_features.py` module is used by **both** training and the app, so the
model never sees features computed differently from how it was trained
(no train/serve mismatch).

### The 31 features

| Group | Examples |
|---|---|
| **Length & size** | URL length, hostname length, number of words, shortest / longest / average word |
| **Special characters** | dots, hyphens, `@`, `?`, `&`, `=`, `_`, `%`, `/`, repeated characters |
| **Host structure** | IP address as host, number of subdomains, abnormal subdomain, `www` in host, port present |
| **Suspicious patterns** | URL shortener, suspicious TLD, `https` token in wrong place, TLD in path, redirection (`//`) |
| **Content hints** | digit ratio (URL and host), phishing keywords such as `login`, `verify`, `secure`, `update` |

## 📊 Data

Three public datasets are used, each for a clear purpose:

| Dataset | Rows | Role |
|---|---|---|
| Hannousse & Yahiouche (2021) | 11,430 | **Primary** — contains raw URLs, used to train the deployed model |
| UCI Phishing Websites (Mohammad et al.) | 11,055 | Cross-dataset benchmark (pre-engineered features) |
| Vrbančič et al. Phishing Dataset | 88,647 | Cross-dataset benchmark (pre-engineered features) |

Only the primary dataset has raw URL text, so it is the only one the custom extractor
can run on. The other two have incompatible feature schemas, so they are benchmarked
separately instead of being merged.

## 🧪 Model comparison

Each model was tuned with 5-fold cross-validated grid search, then evaluated once on the test set.

| Model | CV F1 | Test Acc. | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|---|
| Logistic Regression (C = 10) | 0.832 | 0.838 | 0.857 | 0.812 | 0.834 | 0.923 |
| **KNN (k = 11, distance-weighted)** | **0.877** | **0.878** | 0.879 | 0.878 | **0.878** | **0.945** |
| Decision Tree | 0.862 | 0.864 | 0.865 | 0.863 | 0.864 | 0.866 |

KNN was selected for the best F1 and ROC-AUC.

### Cross-dataset benchmark

Same three model families retrained on each dataset's own features.

| Dataset | Best model | Accuracy | F1 | ROC-AUC |
|---|---|---|---|---|
| UCI-30 | Decision Tree | 0.970 | 0.965 | 0.976 |
| Vrbančič-111 | Decision Tree | 0.943 | 0.918 | 0.958 |

These scores are higher because those datasets include domain and page-content
features. The deployed model excludes them on purpose so predictions stay instant
and free of external calls. Full tables are in [`reports/`](reports/).

**Leakage check:** the strongest feature–label correlation is about 0.46 (`nb_www`),
far from the level that would suggest a feature encodes the label.

## 🚀 Quick start

```bash
git clone https://github.com/Farhanillahiclass/phishing-url-detector.git
cd phishing-url-detector
pip install -r requirements.txt
streamlit run src/app.py
```

The trained model is included in `models/`, so the app runs immediately.

### Retrain from scratch (optional)

Raw datasets are not stored in the repo. Download them first:

```bash
mkdir -p data
curl -sL -o data/hannousse_raw.csv  "https://raw.githubusercontent.com/Trieuh2/ml-url-phishing-classifier/main/datasets/raw_dataset.csv"
curl -sL -o data/uci_phishing_30.csv "https://raw.githubusercontent.com/HowWilbert/PhishGuard/main/Network_data/phisingData.csv"
curl -sL -o data/grega_phishing_111.csv "https://raw.githubusercontent.com/GregaVrbancic/Phishing-Dataset/master/dataset_full.csv"

python src/train.py                      # train, tune, evaluate, save model
python src/evaluate_cross_dataset.py     # optional benchmark
```

### The dashboard

- **Single URL check** — paste a URL, get the verdict, confidence and key feature values.
- **Batch check** — paste or upload many URLs, review a results table, download as CSV.
- **About this model** — live metrics of the deployed model.

## ✅ Testing

```bash
pip install -r requirements-dev.txt
pytest tests/ -v
```

28 tests cover the feature extractor (validation, correctness, edge cases) and the
saved model pipeline. The suite runs automatically on every push and pull request
through GitHub Actions on Python 3.10, 3.11 and 3.12.

## 📁 Project structure

```
phishing-url-detector/
├── src/
│   ├── config.py                   # Paths and constants
│   ├── url_features.py             # URL -> 31 features (shared by training and app)
│   ├── train.py                    # Tune, train, evaluate, save
│   ├── evaluate_cross_dataset.py   # Benchmark on two other datasets
│   └── app.py                      # Streamlit dashboard
├── tests/                          # Unit + integration tests
├── notebooks/01_eda_and_models.ipynb   # EDA and model comparison
├── models/                         # Saved model, scaler, metadata
├── reports/                        # Metrics tables (JSON / CSV / MD)
├── .github/workflows/tests.yml     # CI pipeline
├── requirements.txt
├── requirements-dev.txt
└── LICENSE
```

## ⚠️ Limitations

- Uses URL structure only. A phishing URL that closely copies a legitimate structure can evade detection.
- Trained on a 2021 dataset, so periodic retraining is advisable as phishing tactics change.
- KNN keeps the full training set in memory. This is fine at this scale but not for very large datasets.
- Educational prototype — not a replacement for a production security product.

## 🗺️ Roadmap

- [ ] Add optional domain-age and DNS features
- [ ] Retrain on a newer dataset (e.g. PhiUSIIL)
- [ ] Try character n-grams and tree ensembles (Random Forest, XGBoost)
- [ ] Tune the decision threshold to favour phishing recall
- [ ] Add SHAP explanations to the app
- [ ] Deploy publicly on Streamlit Community Cloud

## 🧰 Tech stack

Python · pandas · NumPy · scikit-learn · joblib · Streamlit · matplotlib · seaborn · Jupyter · pytest · GitHub Actions

## 📚 Data sources

- Hannousse, A. & Yahiouche, S. (2021). *Towards benchmark datasets for machine learning based website phishing detection.* Engineering Applications of Artificial Intelligence.
- Mohammad, R. M., Thabtah, F. & McCluskey, L. *Phishing Websites* dataset, UCI Machine Learning Repository.
- Vrbančič, G., Fister, I. Jr. & Podgorelec, V. (2020). *Datasets for phishing websites detection.* Data in Brief.

## 👤 Author

**Muhammad Farhan** — Machine Learning Intern, LearnDepth Academy

Built as the Track 1 capstone project of the LearnDepth Academy Machine Learning Internship.

[LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [GitHub](https://github.com/Farhanillahiclass)

## 📄 License

Released under the [MIT License](LICENSE).


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Phishing URL Detector architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Phishing URL Detector project modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/scikit-learn-25364a?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/Streamlit-25364a?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/joblib-25364a?style=for-the-badge&logo=python&logoColor=white" alt="joblib"> <img src="https://img.shields.io/badge/pytest-25364a?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"> <img src="https://img.shields.io/badge/Jupyter-25364a?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">


## Repository structure (verified)

```text
phishing-url-detector/
├── src/                 # Feature extraction, training, evaluation and app
├── tests/               # Unit and integration tests
├── notebooks/           # Exploratory analysis
├── models/              # Saved model and metadata
├── reports/             # Evaluation reports and metrics
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── LICENSE
└── README.md
```


## ⭐ Support this project

[Star this repository](https://github.com/Farhanillahiclass/phishing-url-detector/stargazers) · [Share this project](https://github.com/Farhanillahiclass/phishing-url-detector) · [Report an issue](https://github.com/Farhanillahiclass/phishing-url-detector/issues)

## 👋 Follow & connect

- [GitHub profile / Follow](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [Watch project demo](https://youtu.be/GZZocSfDivo)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
