"""
growth_model.py

Population growth models for biological simulations, plus tools to fit
these models to real experimental data (e.g., OD600 bacterial growth
measurements).

Models included:
- Exponential growth (unlimited resources)
- Logistic growth (limited resources / carrying capacity)
"""

import numpy as np
from scipy.optimize import curve_fit


def exponential_growth(t, N0, r):
    """
    Exponential growth model: N(t) = N0 * e^(r*t)

    Parameters
    ----------
    t  : array-like, time points
    N0 : float, starting population/density
    r  : float, growth rate

    Returns
    -------
    array of population sizes at each time point
    """
    return N0 * np.exp(r * np.asarray(t))


def logistic_growth(t, N0, r, K):
    """
    Logistic growth model: N(t) = K / (1 + ((K - N0) / N0) * e^(-r*t))

    Parameters
    ----------
    t  : array-like, time points
    N0 : float, starting population/density
    r  : float, growth rate
    K  : float, carrying capacity (maximum sustainable population)

    Returns
    -------
    array of population sizes at each time point
    """
    t = np.asarray(t)
    return K / (1 + ((K - N0) / N0) * np.exp(-r * t))


def fit_logistic_to_data(time_data, population_data, initial_guess=None):
    """
    Fit a logistic growth curve to real experimental data using
    non-linear least squares (scipy.optimize.curve_fit).

    Parameters
    ----------
    time_data       : array-like, observed time points (e.g., hours)
    population_data : array-like, observed population/density (e.g., OD600)
    initial_guess    : tuple(N0, r, K), optional starting guess for the fit

    Returns
    -------
    dict with fitted parameters (N0, r, K) and their standard errors
    """
    time_data = np.asarray(time_data)
    population_data = np.asarray(population_data)

    if initial_guess is None:
        N0_guess = max(population_data[0], 1e-3)
        K_guess = population_data.max() * 1.1
        r_guess = 0.5
        initial_guess = (N0_guess, r_guess, K_guess)

    popt, pcov = curve_fit(
        logistic_growth, time_data, population_data,
        p0=initial_guess, maxfev=10000
    )
    perr = np.sqrt(np.diag(pcov))

    N0_fit, r_fit, K_fit = popt
    return {
        "N0": N0_fit, "N0_stderr": perr[0],
        "r": r_fit, "r_stderr": perr[1],
        "K": K_fit, "K_stderr": perr[2],
    }


def fit_exponential_to_data(time_data, population_data, initial_guess=None):
    """
    Fit an exponential growth curve to real experimental data.
    Useful for the early/lag-free phase of growth before resources
    become limiting.
    """
    time_data = np.asarray(time_data)
    population_data = np.asarray(population_data)

    if initial_guess is None:
        N0_guess = max(population_data[0], 1e-3)
        r_guess = 0.3
        initial_guess = (N0_guess, r_guess)

    popt, pcov = curve_fit(
        exponential_growth, time_data, population_data,
        p0=initial_guess, maxfev=10000
    )
    perr = np.sqrt(np.diag(pcov))
    N0_fit, r_fit = popt
    return {
        "N0": N0_fit, "N0_stderr": perr[0],
        "r": r_fit, "r_stderr": perr[1],
    }


def doubling_time(r):
    """
    Compute doubling time from a growth rate r (assuming exponential
    phase). Doubling time = ln(2) / r.
    Useful, real biological metric derived from the fitted model.
    """
    if r <= 0:
        raise ValueError("Growth rate must be positive to compute doubling time.")
    return np.log(2) / r
