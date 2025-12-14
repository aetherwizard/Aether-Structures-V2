"""quantizer.py

Deterministic rounding and odd-integer quantizers for Aether Structures.

This module defines the *mathematical* rounding rules used in the table pipeline.
"""

from __future__ import annotations

import numpy as np


def round_half_to_even(x: np.ndarray) -> np.ndarray:
    """Banker's rounding: ties to even (NumPy default)."""
    return np.rint(x)


def round_half_away_from_zero(x: np.ndarray) -> np.ndarray:
    """Round to nearest integer; ties go away from 0."""
    x = np.asarray(x, dtype=float)
    s = np.sign(x)
    ax = np.abs(x)
    eps = np.finfo(float).eps * 4
    return s * np.floor(ax + 0.5 + eps)


def nint(x: np.ndarray, tie_break: str = "half_even") -> np.ndarray:
    """Nearest-integer with explicit tie-breaking."""
    if tie_break == "half_even":
        return round_half_to_even(x)
    if tie_break == "half_away":
        return round_half_away_from_zero(x)
    raise ValueError(f"Unknown tie_break={tie_break!r}")


def qodd(z: np.ndarray, *, mode: str = "shifted", tie_break: str = "half_even") -> np.ndarray:
    """Odd-integer quantizer.

    mode="shifted" (matches your original LaTeX macro):
        Q(z) = 2*nint(z/2) + 1

    mode="nearest_odd" (standard nearest odd integer):
        Q(z) = 2*nint((z-1)/2) + 1
    """
    z = np.asarray(z, dtype=float)
    if mode == "shifted":
        r = nint(z / 2.0, tie_break=tie_break)
        return (2.0 * r + 1.0).astype(np.int64)
    if mode == "nearest_odd":
        r = nint((z - 1.0) / 2.0, tie_break=tie_break)
        return (2.0 * r + 1.0).astype(np.int64)
    raise ValueError(f"Unknown mode={mode!r}")


def qodd_grid(h: float, u: np.ndarray, *, mode: str = "shifted", tie_break: str = "half_even") -> np.ndarray:
    """Convenience: returns Qodd(h*u) for a vector u in [-1,1]."""
    return qodd(h * u, mode=mode, tie_break=tie_break)
