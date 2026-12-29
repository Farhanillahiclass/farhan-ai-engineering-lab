"""
Unit tests for diffusion_model.py
Run with: python -m pytest tests/ -v
"""

import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from diffusion_model import (
    simulate_diffusion_1d, gaussian_diffusion_profile,
    estimate_diffusion_coefficient,
)


def test_simulation_conserves_total_mass_approximately():
    """Total concentration (mass) should be approximately conserved
    over the simulation (no sources/sinks other than the initial one)."""
    history = simulate_diffusion_1d(length=100, D=0.4, steps=50, dt=0.1, dx=1.0)
    initial_total = history[0].sum()
    final_total = history[-1].sum()
    # Small boundary losses are expected since the line has finite edges
    assert final_total <= initial_total
    assert final_total > initial_total * 0.5


def test_simulation_spreads_out_over_time():
    """As time progresses, the concentration profile should spread out
    (peak value should decrease as the substance diffuses)."""
    history = simulate_diffusion_1d(length=100, D=0.5, steps=200, dt=0.1, dx=1.0)
    peak_early = history[10].max()
    peak_late = history[190].max()
    assert peak_late < peak_early


def test_unstable_parameters_raise_error():
    """Simulation should raise an error if parameters violate the
    numerical stability condition for the finite-difference scheme."""
    try:
        simulate_diffusion_1d(length=50, D=10, steps=10, dt=1.0, dx=1.0)
        assert False, "Expected ValueError for unstable parameters"
    except ValueError:
        pass


def test_gaussian_profile_peaks_at_source():
    """The analytical Gaussian diffusion profile should have its
    maximum value at the source position."""
    positions = np.linspace(-10, 10, 100)
    profile = gaussian_diffusion_profile(positions, t=5, D=0.5, source_position=0.0)
    peak_position = positions[np.argmax(profile)]
    assert np.isclose(peak_position, 0.0, atol=0.5)


def test_estimate_diffusion_coefficient_recovers_known_value():
    """Fitting the Gaussian model to clean data generated from a known D
    should recover approximately that same D."""
    true_D = 0.6
    positions = np.linspace(0, 20, 21)
    t = 30
    clean_data = gaussian_diffusion_profile(positions, t, true_D, source_position=10.0, total_mass=500)

    estimated_D = estimate_diffusion_coefficient(positions, clean_data, t, source_position_mm=10.0)
    assert np.isclose(estimated_D, true_D, rtol=0.1)


if __name__ == "__main__":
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
