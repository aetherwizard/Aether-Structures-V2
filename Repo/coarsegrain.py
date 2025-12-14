"""coarsegrain.py

Simple coarse-graining operators for macro-form projection analysis.
"""

from __future__ import annotations

from typing import Literal

import numpy as np


def block_reduce(Z: np.ndarray, block: int = 2, reducer: Literal["mean", "median", "max"] = "mean") -> np.ndarray:
    if block <= 0:
        raise ValueError("block must be positive")
    n, m = Z.shape
    if n % block != 0 or m % block != 0:
        raise ValueError("block must divide both dimensions")
    Zr = Z.reshape(n // block, block, m // block, block)
    if reducer == "mean":
        return Zr.mean(axis=(1, 3))
    if reducer == "median":
        return np.median(Zr, axis=(1, 3))
    if reducer == "max":
        return Zr.max(axis=(1, 3))
    raise ValueError(f"Unknown reducer={reducer!r}")


def ladder(Z: np.ndarray, levels: int = 3, block: int = 2, reducer: str = "mean") -> list[np.ndarray]:
    outs = [np.asarray(Z, dtype=float)]
    cur = outs[0]
    for _ in range(levels):
        cur = block_reduce(cur, block=block, reducer=reducer)  # type: ignore[arg-type]
        outs.append(cur)
    return outs
