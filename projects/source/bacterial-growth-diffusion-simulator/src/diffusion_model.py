"""
diffusion_model.py

1D diffusion simulation based on Fick's Second Law, plus tools to
compare simulated diffusion against real experimental assay data
(e.g., dye or nutrient spreading in agar gel).
"""

import numpy as np


def simulate_diffusion_1d(length=100, D=0.5, steps=400, dt=0.1, dx=1.0,
                           source_position=None, source_strength=100.0):
    """
    Simulates 1D diffusion using the finite-difference approximation of
    Fick's Second Law:

        dC/dt = D * d^2C/dx^2

    Parameters
    ----------
    length          : int, number of spatial points along the line
    D               : float, diffusion coefficient (higher = spreads faster)
    steps           : int, number of time steps to simulate
    dt              : float, time step size
    dx              : float, spatial step size
    source_position : int, index where the substance is injected
                       (defaults to the center of the line)
    source_strength : float, initial concentration at the source

    Returns
    -------
    history : np.ndarray of shape (steps, length), concentration profile
              at every simulated time step
    """
    if source_position is None:
        source_position = length // 2

    C = np.zeros(length)
    C[source_position] = source_strength

    history = np.zeros((steps, length))

    # Stability check for explicit finite-difference scheme
    stability = D * dt / (dx ** 2)
    if stability > 0.5:
        raise ValueError(
            f"Unstable simulation parameters (D*dt/dx^2 = {stability:.2f} > 0.5). "
            "Reduce dt or D, or increase dx."
        )

    for step in range(steps):
        C_new = C.copy()
        C_new[1:-1] = C[1:-1] + stability * (C[2:] - 2 * C[1:-1] + C[:-2])
        C = C_new
        history[step] = C

    return history


def gaussian_diffusion_profile(positions, t, D, source_position=0.0, total_mass=100.0):
    """
    Analytical solution for diffusion from a point source (Gaussian profile),
    used to compare against or fit real experimental diffusion data:

        C(x, t) = M / sqrt(4*pi*D*t) * exp(-(x - x0)^2 / (4*D*t))

    Parameters
    ----------
    positions       : array-like, spatial positions to evaluate concentration at
    t               : float, time since injection
    D               : float, diffusion coefficient
    source_position : float, position of the injection point
    total_mass      : float, total amount of substance injected

    Returns
    -------
    array of concentrations at each position
    """
    positions = np.asarray(positions)
    if t <= 0:
        raise ValueError("Time t must be positive.")
    return (total_mass / np.sqrt(4 * np.pi * D * t)) * \
        np.exp(-((positions - source_position) ** 2) / (4 * D * t))


def estimate_diffusion_coefficient(distance_mm, concentration, t_minutes,
                                    source_position_mm=10.0):
    """
    Estimate the diffusion coefficient D from a single time-point snapshot
    of real experimental data, by fitting the Gaussian diffusion profile.

    Parameters
    ----------
    distance_mm   : array-like, measured distances from source (mm)
    concentration : array-like, measured concentration at each distance
    t_minutes     : float, time at which this snapshot was measured
    source_position_mm : float, known position of the injection point

    Returns
    -------
    estimated diffusion coefficient D
    """
    from scipy.optimize import curve_fit

    distance_mm = np.asarray(distance_mm)
    concentration = np.asarray(concentration)

    def model(x, D, mass):
        return gaussian_diffusion_profile(x, t_minutes, D, source_position_mm, mass)

    popt, _ = curve_fit(
        model, distance_mm, concentration,
        p0=[0.5, concentration.max() * np.sqrt(4 * np.pi * 0.5 * t_minutes)],
        maxfev=10000
    )
    D_est, mass_est = popt
    return D_est
