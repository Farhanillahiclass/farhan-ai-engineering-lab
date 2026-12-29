<p align="center"><a href="./bacterial-growth-diffusion-simulator.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download Bacterial Growth & Diffusion Simulator project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="Bacterial Growth &amp; Diffusion Simulator isometric project banner" width="100%"></p>

# 🧫 Bacterial Growth & Diffusion Simulator

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="https://img.shields.io/badge/Python-16A34A?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/NumPy-16A34A?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"> <img src="https://img.shields.io/badge/SciPy-16A34A?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy"> <img src="https://img.shields.io/badge/Pandas-16A34A?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/Matplotlib-16A34A?style=for-the-badge&logo=matplotlib&logoColor=white" alt="Matplotlib"> <img src="https://img.shields.io/badge/pytest-16A34A?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"></p>

A Python toolkit that fits classic biological models —
**logistic population growth** and **Fickian diffusion** — to real
(simulated-lab-style) experimental datasets, and runs theoretical
simulations from the fitted parameters.

Built as part of a **Computational Biology + AI** learning pathway
(Year 1: Foundations — Biology + Python).

---

## 📋 What This Project Does

1. **Loads synthetic experimental-style data**
   - `data/bacterial_growth_OD600.csv` — simulated E. coli growth curve (OD600 readings every 30 min over 12 hours, with realistic measurement noise)
   - `data/diffusion_assay.csv` — simulated dye/nutrient diffusion assay (concentration measured at multiple distances and time points)

2. **Fits biological models to that data using non-linear regression**
   - Logistic growth model → estimates growth rate (`r`), carrying capacity (`K`), and doubling time
   - Gaussian diffusion profile → estimates the diffusion coefficient (`D`)

3. **Runs simulations** using the parameters learned from synthetic data, so you can predict behavior beyond the measured range.

4. **Generates publication-style plots** comparing synthetic observations against fitted models.

5. **Includes a unit-test suite** — 12 tests cover selected model behaviours and error cases. Run the test command below to verify them in your environment; tests do not prove that a model is scientifically valid for every dataset.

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

Open the project folder in your terminal, then install the declared dependencies:

### 1. Install dependencies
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

**Growth model fitted to synthetic data:**

The logistic model correctly captures the characteristic S-shaped
(sigmoidal) bacterial growth curve — slow start, exponential middle
phase, and plateau as resources become limiting (carrying capacity).

**Diffusion model fitted to synthetic data:**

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
| **Gaussian diffusion profile** | `C(x,t) = M/√(4πDt) · e^(-(x-x₀)²/4Dt)` | The analytical solution used to estimate `D` from synthetic observations |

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



## Technical scope, data and validation

This is a scientific-computing project that fits a logistic population-growth curve and Gaussian diffusion profiles with SciPy, then uses the fitted parameters for simulation and plotting. The README describes the CSVs as simulated experimental-style data, while source-code comments call them real experimental datasets. No provenance record is included to resolve that inconsistency. Treat the files as illustrative example data unless their laboratory origin and collection method can be documented.

| Component | Input | Output |
|---|---|---|
| Growth model | Time and OD600 columns | Estimated growth rate, carrying capacity and doubling time |
| Diffusion model | Time, distance and concentration columns | Estimated diffusion coefficient and concentration profiles |
| CLI pipeline | Data directory and output directory | Model summaries and generated plots |
| Tests | Model functions and known/synthetic cases | Unit-test pass/fail results |

The README documents 12 unit tests: 7 growth-model tests and 5 diffusion-model tests. Run the test command in the project guide to reproduce the result in your environment; a historical README statement is not proof that tests pass on every Python/dependency version.

### Interpretation limits

Model fit quality depends on the chosen equations, data quality and parameter constraints. Synthetic data can demonstrate model behaviour but cannot validate biological conclusions about real bacterial cultures. Use real experimental data only with appropriate metadata, measurement units, controls and domain review.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)