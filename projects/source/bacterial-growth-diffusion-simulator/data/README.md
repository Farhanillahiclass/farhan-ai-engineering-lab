# Datasets

## `bacterial_growth_OD600.csv`

Simulated E. coli growth experiment, measured via optical density (OD600)
every 30 minutes over 12 hours — the standard way microbiology labs track
bacterial growth in liquid culture.

| Column | Description |
|---|---|
| `time_hours` | Time since inoculation (hours) |
| `OD600` | Optical density at 600nm (proxy for cell density) |
| `temperature_C` | Incubation temperature (°C) |
| `replicate` | Experimental replicate ID |

Realistic Gaussian measurement noise (σ = 0.03) was added to a true
logistic growth curve (N0=0.05, r=0.65/hr, K=1.8) to mimic real
pipetting/instrument variation.

## `diffusion_assay.csv`

Simulated dye/nutrient diffusion assay in an agar gel, measuring
concentration at 1mm intervals from an injection point (at 10mm),
recorded at 4 time points after injection.

| Column | Description |
|---|---|
| `time_minutes` | Time since injection (minutes) |
| `distance_mm` | Distance from the injection point (mm) |
| `concentration_percent` | Measured concentration, normalized to 0–100% |

Generated from the analytical Gaussian solution to Fick's Second Law
(D=0.6 mm²/min) with Gaussian measurement noise (σ=2%) added.

---

**Note:** Both datasets are synthetically generated to closely mimic
real experimental data (including realistic noise), so you can
practice model fitting and validate your pipeline. To use real lab
data instead, just replace these CSVs with your own — as long as the
column names match, `src/main.py` will work without modification.
