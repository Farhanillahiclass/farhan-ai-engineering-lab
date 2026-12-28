"""
main.py

Command-line entry point for the Bacterial Growth & Diffusion Simulator.

This script:
1. Loads real experimental datasets (bacterial growth OD600 readings,
   and a diffusion assay) from the data/ folder.
2. Fits biological models (logistic growth, Gaussian diffusion) to the
   real data using non-linear regression.
3. Runs a theoretical diffusion simulation using the fitted diffusion
   coefficient.
4. Saves all plots to the outputs/ folder.

Usage
-----
    python src/main.py                     # run full pipeline with defaults
    python src/main.py --growth-only        # only run the growth analysis
    python src/main.py --diffusion-only      # only run the diffusion analysis
    python src/main.py --data-dir data --output-dir outputs
"""

import argparse
import os
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Allow running as `python src/main.py` from the project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from growth_model import (
    logistic_growth, exponential_growth,
    fit_logistic_to_data, doubling_time,
)
from diffusion_model import (
    simulate_diffusion_1d, gaussian_diffusion_profile,
    estimate_diffusion_coefficient,
)


def run_growth_analysis(data_dir, output_dir):
    print("=" * 65)
    print("BACTERIAL GROWTH ANALYSIS (real OD600 dataset)")
    print("=" * 65)

    csv_path = os.path.join(data_dir, "bacterial_growth_OD600.csv")
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} measurements from {csv_path}")
    print(df.head(), "\n")

    time_data = df["time_hours"].values
    od_data = df["OD600"].values

    # Fit the logistic model to the real, noisy experimental data
    fit = fit_logistic_to_data(time_data, od_data)
    print("Fitted logistic growth model to real data:")
    print(f"  N0 (starting OD600) = {fit['N0']:.4f} +/- {fit['N0_stderr']:.4f}")
    print(f"  r  (growth rate)    = {fit['r']:.4f} +/- {fit['r_stderr']:.4f} per hour")
    print(f"  K  (carrying cap.)  = {fit['K']:.4f} +/- {fit['K_stderr']:.4f}")

    dt = doubling_time(fit["r"])
    print(f"  Doubling time       = {dt:.2f} hours\n")

    # Generate smooth fitted curve for plotting
    t_smooth = np.linspace(time_data.min(), time_data.max(), 300)
    fitted_curve = logistic_growth(t_smooth, fit["N0"], fit["r"], fit["K"])

    plt.figure(figsize=(8, 5))
    plt.scatter(time_data, od_data, color="black", s=25, label="Real measurements (OD600)", zorder=3)
    plt.plot(t_smooth, fitted_curve, color="tab:blue", linewidth=2, label="Fitted logistic model")
    plt.axhline(fit["K"], color="gray", linestyle="--", linewidth=1, label=f"Carrying capacity K={fit['K']:.2f}")
    plt.title("Bacterial Growth: Real Data vs Fitted Logistic Model")
    plt.xlabel("Time (hours)")
    plt.ylabel("OD600 (optical density)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    out_path = os.path.join(output_dir, "growth_fit_to_real_data.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved: {out_path}\n")

    return fit


def run_diffusion_analysis(data_dir, output_dir):
    print("=" * 65)
    print("DIFFUSION ANALYSIS (real assay dataset)")
    print("=" * 65)

    csv_path = os.path.join(data_dir, "diffusion_assay.csv")
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} measurements from {csv_path}")
    print(df.head(), "\n")

    # Estimate the diffusion coefficient D from each time snapshot in the real data
    estimates = []
    plt.figure(figsize=(8, 5))
    for t_val, group in df.groupby("time_minutes"):
        distances = group["distance_mm"].values
        concentrations = group["concentration_percent"].values
        D_est = estimate_diffusion_coefficient(distances, concentrations, t_val, source_position_mm=10.0)
        estimates.append(D_est)
        print(f"  t = {t_val:>3} min  ->  estimated D = {D_est:.4f} mm^2/min")

        plt.scatter(distances, concentrations, s=20, label=f"Data t={t_val}min")
        x_smooth = np.linspace(distances.min(), distances.max(), 200)
        fitted = gaussian_diffusion_profile(x_smooth, t_val, D_est, source_position=10.0,
                                             total_mass=concentrations.max() * np.sqrt(4 * np.pi * D_est * t_val))
        plt.plot(x_smooth, fitted, linewidth=1.5)

    D_avg = float(np.mean(estimates))
    print(f"\n  Average estimated diffusion coefficient D = {D_avg:.4f} mm^2/min\n")

    plt.title("Diffusion Assay: Real Data vs Fitted Gaussian Profiles")
    plt.xlabel("Distance from source (mm)")
    plt.ylabel("Concentration (%)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    out_path = os.path.join(output_dir, "diffusion_fit_to_real_data.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved: {out_path}\n")

    # Run a theoretical simulation using the fitted D
    print("Running theoretical diffusion simulation with fitted D...")
    history = simulate_diffusion_1d(length=100, D=D_avg, steps=400, dt=0.05, dx=1.0)

    plt.figure(figsize=(8, 5))
    for step in [0, 99, 199, 399]:
        plt.plot(history[step], label=f"t = {step} steps")
    plt.title(f"Simulated Diffusion Using Fitted D = {D_avg:.3f} mm^2/min")
    plt.xlabel("Position")
    plt.ylabel("Concentration")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    out_path = os.path.join(output_dir, "diffusion_simulation_fitted.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved: {out_path}\n")

    return D_avg


def main():
    parser = argparse.ArgumentParser(
        description="Bacterial Growth & Diffusion Simulator - fits real biological "
                    "data to growth and diffusion models, and runs simulations."
    )
    parser.add_argument("--data-dir", default="data", help="Path to the data directory (default: data)")
    parser.add_argument("--output-dir", default="outputs", help="Path to save output plots (default: outputs)")
    parser.add_argument("--growth-only", action="store_true", help="Only run the growth analysis")
    parser.add_argument("--diffusion-only", action="store_true", help="Only run the diffusion analysis")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    if args.diffusion_only:
        run_diffusion_analysis(args.data_dir, args.output_dir)
    elif args.growth_only:
        run_growth_analysis(args.data_dir, args.output_dir)
    else:
        run_growth_analysis(args.data_dir, args.output_dir)
        run_diffusion_analysis(args.data_dir, args.output_dir)

    print("=" * 65)
    print("All done! Check the outputs/ folder for generated plots.")
    print("=" * 65)


if __name__ == "__main__":
    main()
