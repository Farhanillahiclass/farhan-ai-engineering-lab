# Quantum Star Simulation

An educational quantum-computing project using Qiskit and Qiskit Aer to explore circuit-based quantum-state simulation, generated data, and downstream analysis.

> **Scientific scope:** this is a computational and educational simulation. It is not a validated physical model of stellar interiors, black-hole horizons, or actual astrophysical particles. Interpret the stellar framing as a theme or analogy unless a documented physical model and validation are supplied.

## Project contents

- `notebooks/01_quantum_simulation.ipynb` — main exploratory notebook
- `src/quantum_sim.py` — quantum simulation module
- `src/ml_model.py` — machine-learning-related module
- `data/` — sample/generated data
- `quantum_state_plot.png` — sample visualization
- `requirements.txt` — declared dependencies

## Technology

- Python
- Qiskit
- Qiskit Aer
- pandas
- NumPy
- Matplotlib
- scikit-learn
- Jupyter

## Setup

Open a terminal in the extracted project folder and create an isolated environment:

```bash
python -m venv .venv
```

Activate it:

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

Install the declared project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the notebook

Launch Jupyter:

```bash
jupyter lab
```

Open `notebooks/01_quantum_simulation.ipynb` and execute its cells in order.

If the Jupyter command is unavailable, install the notebook interface in the active environment:

```bash
python -m pip install jupyter
```

## Interpreting the results

The simulation output depends on the circuit construction, chosen parameters, simulator configuration, and measurement process. Review the notebook and source modules to understand which states and observables are represented. A simulated result alone does not establish a physical prediction about stars or black holes.

## License

No license file was present in the inspected project inventory. Until a license is added, do not assume that the project grants permission for reuse or redistribution.
