# Bacterial Growth & Diffusion Simulator

A Python scientific-computing project that demonstrates logistic population-growth modelling and one-dimensional diffusion analysis using example CSV data.

**Data note:** the supplied datasets are described as synthetic or simulated experimental-style examples. Do not treat them as measurements from a verified laboratory experiment.

## What it does

- Loads bacterial growth and diffusion CSV files.
- Fits a logistic growth model to optical-density-style observations.
- Estimates growth parameters such as growth rate and carrying capacity.
- Fits a Gaussian diffusion profile to concentration measurements.
- Runs simulations and saves plots.
- Includes unit tests for selected model behaviours and input cases.

## Models and tools

- Logistic population growth
- Gaussian/Fickian diffusion profile
- NumPy and pandas for numerical/data handling
- SciPy for curve fitting
- Matplotlib for plots
- pytest for tests

## Requirements and setup

Python and pip are required. From the extracted project folder:

```bash
python -m venv .venv
```

Activate the environment:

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

## Run the analysis

```bash
python src/main.py
```

The main script runs the project analysis pipeline and writes generated plots to the output directory configured by the application.

## Run tests

```bash
python -m pytest tests/ -v
```

The source README documents 12 tests across the growth and diffusion model modules. Run the command in your environment to verify the current package; a test pass does not prove that the mathematical assumptions are suitable for every real biological dataset.

## Project structure

```text
bacterial-growth-diffusion-simulator/
├── data/
│   ├── bacterial_growth_OD600.csv
│   └── diffusion_assay.csv
├── src/
│   ├── growth_model.py
│   ├── diffusion_model.py
│   └── main.py
├── tests/
│   ├── test_growth_model.py
│   └── test_diffusion_model.py
├── outputs/
├── requirements.txt
└── LICENSE
```

## Interpretation limits

Model fit depends on the selected equations, parameter constraints, data quality, and measurement units. Synthetic data can illustrate numerical methods but cannot establish biological conclusions about real cultures. For real experiments, document data provenance, controls, units, and measurement procedures, and seek appropriate domain review.

## License

See the included `LICENSE` file.
