"""Basic unit tests for verify_constant_W_action.py."""
import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from verify_constant_W_action import spectral_source, v_1loop, main

def test_main_runs_and_passes():
    # Deterministic; asserts inside main must hold
    main()

def test_spectral_source_finite():
    import numpy as np
    evals = np.array([1.0, 2.0, 3.0])
    omega2 = 10.0
    W = 0.1
    result = spectral_source(omega2, W, evals)
    assert np.isfinite(result)
