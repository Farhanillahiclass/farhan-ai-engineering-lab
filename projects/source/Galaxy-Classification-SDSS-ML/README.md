# 🌌 Galaxy & Astronomical Object Classification using Machine Learning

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

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/Farhanillahiclass/Galaxy-Classification-SDSS-ML.git](https://github.com/Farhanillahiclass/Galaxy-Classification-SDSS-ML.git)
   cd Galaxy-Classification-SDSS-ML
2. **Install Dependencies:**
```Bash
pip install numpy pandas matplotlib seaborn scikit-learn
```
3. **Execute Notebook:**
Open `Glaxy_classification.ipynb`in VS Code or Jupyter Notebook and run all cells sequentially.
