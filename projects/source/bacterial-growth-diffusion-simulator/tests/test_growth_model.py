"""
Unit tests for growth_model.py
Run with: python -m pytest tests/ -v
"""

import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from growth_model import (
    exponential_growth, logistic_growth,
    fit_logistic_to_data, doubling_time,
)


def test_exponential_growth_at_t0():
    """At t=0, population should equal the starting value N0."""
    result = exponential_growth(t=0, N0=10, r=0.5)
    assert np.isclose(result, 10)


def test_exponential_growth_increases():
    """Exponential growth should always increase over time."""
    t = np.array([0, 1, 2, 3])
    values = exponential_growth(t, N0=10, r=0.5)
    assert all(np.diff(values) > 0)


def test_logistic_growth_approaches_carrying_capacity():
    """Logistic growth should approach K as t becomes large."""
    result = logistic_growth(t=1000, N0=1, r=0.5, K=100)
    assert np.isclose(result, 100, atol=0.01)


def test_logistic_growth_at_t0():
    """At t=0, logistic growth should equal N0."""
    result = logistic_growth(t=0, N0=5, r=0.3, K=100)
    assert np.isclose(result, 5)


def test_fit_recovers_known_parameters():
    """Fitting the model to clean, noise-free data generated from known
    parameters should recover those same parameters."""
    true_N0, true_r, true_K = 1.0, 0.5, 100.0
    t = np.linspace(0, 20, 50)
    clean_data = logistic_growth(t, true_N0, true_r, true_K)

    fit = fit_logistic_to_data(t, clean_data)

    assert np.isclose(fit["N0"], true_N0, rtol=0.05)
    assert np.isclose(fit["r"], true_r, rtol=0.05)
    assert np.isclose(fit["K"], true_K, rtol=0.05)


def test_doubling_time_positive_rate():
    """Doubling time should be positive for a positive growth rate."""
    dt = doubling_time(r=0.5)
    assert dt > 0
    assert np.isclose(dt, np.log(2) / 0.5)


def test_doubling_time_raises_for_nonpositive_rate():
    """Doubling time should raise an error for r <= 0."""
    try:
        doubling_time(r=0)
        assert False, "Expected ValueError for r=0"
    except ValueError:
        pass


if __name__ == "__main__":
    # Allow running this file directly without pytest
    test_functions = [v for k, v in list(globals().items()) if k.startswith("test_")]
    passed, failed = 0, 0
    for fn in test_functions:
        try:
            fn()
            print(f"PASSED: {fn.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAILED: {fn.__name__} -> {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
