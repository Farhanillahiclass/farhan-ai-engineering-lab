<p align="center"><a href="./bacterial-growth-diffusion-simulator.zip"><img src="https://img.shields.io/badge/⬇️%20Download-Complete%20Project%20ZIP-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Download Bacterial Growth & Diffusion Simulator project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Bacterial Growth &amp; Diffusion Simulator isometric project banner" width="100%"></p>

# 🧫 Bacterial Growth & Diffusion Simulator

<p align="center"><a href="https://github.com/Farhanillahiclass/bacterial-growth-diffusion-simulator/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/bacterial-growth-diffusion-simulator?style=for-the-badge&logo=github&label=Star%20this%20repo" alt="Star this repository"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow%20Farhan" alt="Follow Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/SciPy-25364a?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy"> <img src="https://img.shields.io/badge/Pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/pytest-25364a?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"></p>

A fully functional Python toolkit that fits classic biological models —
**logistic population growth** and **Fickian diffusion** — to real
(simulated-lab-style) experimental datasets, and runs theoretical
simulations from the fitted parameters.

Built as part of a **Computational Biology + AI** learning pathway
(Year 1: Foundations — Biology + Python).

---

## 📋 What This Project Does

1. **Loads real experimental data**
   - `data/bacterial_growth_OD600.csv` — simulated E. coli growth curve (OD600 readings every 30 min over 12 hours, with realistic measurement noise)
   - `data/diffusion_assay.csv` — simulated dye/nutrient diffusion assay (concentration measured at multiple distances and time points)

2. **Fits biological models to that data using non-linear regression**
   - Logistic growth model → estimates growth rate (`r`), carrying capacity (`K`), and doubling time
   - Gaussian diffusion profile → estimates the diffusion coefficient (`D`)

3. **Runs simulations** using the parameters learned from real data, so you can predict behavior beyond the measured range.

4. **Generates publication-style plots** comparing real data against fitted models.

5. **Is fully tested** — 12 unit tests verify the math is correct.

---

## 📂 Project Structure

```
bacterial-growth-diffusion-simulator/
├── data/
│   ├── bacterial_growth_OD600.csv     # Real-style growth dataset
│   └── diffusion_assay.csv            # Real-style diffusion dataset
├── src/
│   ├── growth_model.py                # Exponential & logistic growth models + curve fitting
│   ├── diffusion_model.py             # 1D diffusion simulation + Gaussian profile fitting
│   └── main.py                        # CLI entry point — runs the full pipeline
├── tests/
│   ├── test_growth_model.py           # 7 unit tests
│   └── test_diffusion_model.py        # 5 unit tests
├── outputs/                            # Generated plots land here
├── notebooks/                          # (optional) space for exploratory analysis
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Farhanillahiclass/bacterial-growth-diffusion-simulator.git
cd bacterial-growth-diffusion-simulator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the full analysis
```bash
python src/main.py
```

This will:
- Fit the logistic growth model to `data/bacterial_growth_OD600.csv`
- Fit the diffusion model to `data/diffusion_assay.csv`
- Save 3 plots into `outputs/`

### Run only one part
```bash
python src/main.py --growth-only
python src/main.py --diffusion-only
```

### Use your own data
```bash
python src/main.py --data-dir path/to/your/data --output-dir path/to/save/plots
```
Your CSV just needs the same column names (`time_hours,OD600` for growth,
or `time_minutes,distance_mm,concentration_percent` for diffusion).

---

## 🧪 Running the Tests

```bash
python -m pytest tests/ -v
```

All 12 tests should pass, covering:
- Model correctness at boundary conditions (t=0, t→∞)
- Parameter recovery from known synthetic data
- Numerical stability of the diffusion simulation
- Error handling for invalid inputs

---

## 📊 Example Output

**Growth model fitted to real data:**

The logistic model correctly captures the characteristic S-shaped
(sigmoidal) bacterial growth curve — slow start, exponential middle
phase, and plateau as resources become limiting (carrying capacity).

**Diffusion model fitted to real data:**

The Gaussian diffusion profile is fit independently at each measured
time point, and the estimated diffusion coefficients agree closely
with each other — a good sign that the underlying physical model
(Fick's Second Law) genuinely explains the data.

---

## 🔬 The Science Behind It

| Concept | Formula | What it tells us |
|---|---|---|
| **Exponential growth** | `N(t) = N0 · e^(rt)` | Growth with unlimited resources |
| **Logistic growth** | `N(t) = K / (1 + ((K-N0)/N0)·e^(-rt))` | Growth limited by a carrying capacity `K` |
| **Doubling time** | `ln(2) / r` | How long it takes the population to double |
| **Fick's Second Law** | `∂C/∂t = D · ∂²C/∂x²` | How a substance's concentration spreads over space and time |
| **Gaussian diffusion profile** | `C(x,t) = M/√(4πDt) · e^(-(x-x₀)²/4Dt)` | The analytical solution used to estimate `D` from real data |

---

## 🛠️ Built With

- [NumPy](https://numpy.org/) — numerical computation
- [SciPy](https://scipy.org/) — curve fitting (`scipy.optimize.curve_fit`)
- [Pandas](https://pandas.pydata.org/) — dataset loading and handling
- [Matplotlib](https://matplotlib.org/) — plotting
- [pytest](https://pytest.org/) — testing

---

## 📖 Educational Context

This project corresponds to **Phase 8, Year 1: Foundations (Biology + Python)**
of a Computational Biology + AI curriculum — combining Python fundamentals
(functions, loops, plotting) with real biological modeling (growth curves
and diffusion simulation), extended here into a complete, testable,
data-driven software project.

---

## 👤 Author

**Muhammad Farhan**
- GitHub: [@Farhanillahiclass](https://github.com/Farhanillahiclass)
- LinkedIn: [muhammadfarhanmrs](https://www.linkedin.com/in/muhammadfarhanmrs)

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Muhammad Farhan

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull
request if you'd like to add new models (e.g., Gompertz growth), new
datasets, or additional analysis features.


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="Bacterial Growth &amp; Diffusion Simulator architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="Bacterial Growth &amp; Diffusion Simulator project modules" width="100%"></p>


## Technology stack

<img src="https://img.shields.io/badge/Python-25364a?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/NumPy-25364a?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/SciPy-25364a?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy"> <img src="https://img.shields.io/badge/Pandas-25364a?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/Matplotlib-25364a?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/pytest-25364a?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest">

The badges represent the platforms and packages documented for this project; they are not a claim of third-party certification.


## Repository structure (verified)

```text
bacterial-growth-diffusion-simulator/
├── data/                 # Experimental-style CSV datasets
├── src/                  # Growth, diffusion and CLI modules
├── tests/                # Unit tests for both models
├── outputs/              # Generated scientific plots
├── requirements.txt
├── LICENSE
└── README.md
```


## ⭐ Support this project

If this project is useful, please consider [starring this repository](https://github.com/Farhanillahiclass/bacterial-growth-diffusion-simulator/stargazers), sharing it with other developers, or opening an issue with suggestions.

## 👋 Follow & connect

- [GitHub profile](https://github.com/Farhanillahiclass) · [Follow on GitHub](https://github.com/Farhanillahiclass)
- [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs)
- [Portfolio](https://github.com/Farhanillahiclass/farhan-ai-engineering-portfolio)
- [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [Project issues](https://github.com/Farhanillahiclass/bacterial-growth-diffusion-simulator/issues)

- [MRS team profile](https://mrsplatform.tech/team/muhammad-farhan/)
- [Kaggle profile](https://www.kaggle.com/muhammadfarhanmrs)
- [MRS official LinkedIn](https://www.linkedin.com/company/mrs-official/)
