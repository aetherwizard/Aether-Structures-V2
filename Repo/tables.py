"""tables.py

Build Z_h tables for the table-first Aether Structures pipeline.

Z_h(i,j) = G(x_i(h), y_j(h))
x_i(h) = Qodd(h*u_i), y_j(h) = Qodd(h*v_j)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Literal, Tuple

import numpy as np

from generator import GENERATOR_MAP
from quantizer import qodd_grid


@dataclass(frozen=True)
class TableSpec:
    N: int = 80
    quant_mode: Literal["shifted", "nearest_odd"] = "shifted"
    tie_break: Literal["half_even", "half_away"] = "half_even"
    generator: Literal["G_spin", "G1_legacy", "G2_legacy"] = "G_spin"


def uv_grid(N: int) -> Tuple[np.ndarray, np.ndarray]:
    if N < 3:
        raise ValueError("N must be >= 3")
    u = np.linspace(-1.0, 1.0, N)
    v = np.linspace(-1.0, 1.0, N)
    return u, v


def build_indices(h: float, spec: TableSpec) -> Tuple[np.ndarray, np.ndarray]:
    u, v = uv_grid(spec.N)
    x = qodd_grid(h, u, mode=spec.quant_mode, tie_break=spec.tie_break)
    y = qodd_grid(h, v, mode=spec.quant_mode, tie_break=spec.tie_break)
    return x, y


def build_table(h: float, spec: TableSpec) -> np.ndarray:
    x, y = build_indices(h, spec)
    G: Callable = GENERATOR_MAP[spec.generator]
    X = x[:, None]
    Y = y[None, :]
    Z = G(X, Y)
    return np.asarray(Z, dtype=float)
