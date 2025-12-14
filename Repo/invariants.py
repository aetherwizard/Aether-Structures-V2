"""invariants.py

Table-level invariants (no pictures):
- mirror distance
- correlation
- motif order from radial boundary Fourier mode
- symmetry signature via rotation distance
"""

from __future__ import annotations

from typing import Literal

import numpy as np


def reflect(Z: np.ndarray, axis: Literal["x", "y"]) -> np.ndarray:
    if axis == "x":
        return Z[::-1, :]
    if axis == "y":
        return Z[:, ::-1]
    raise ValueError(f"Unknown axis={axis!r}")


def frob_norm(Z: np.ndarray) -> float:
    return float(np.sqrt(np.sum(Z * Z)))


def frob_inner(A: np.ndarray, B: np.ndarray) -> float:
    return float(np.sum(A * B))


def mirror_distance(Z1: np.ndarray, Z2: np.ndarray, axis: Literal["x", "y"] = "x") -> float:
    RZ2 = reflect(Z2, axis=axis)
    denom = frob_norm(Z1)
    if denom == 0.0:
        return float("nan")
    return frob_norm(Z1 - RZ2) / denom


def correlation(Z1: np.ndarray, Z2: np.ndarray) -> float:
    n1 = frob_norm(Z1)
    n2 = frob_norm(Z2)
    if n1 == 0.0 or n2 == 0.0:
        return float("nan")
    return frob_inner(Z1, Z2) / (n1 * n2)


def quantile_mask(Z: np.ndarray, q: float = 0.5, observable: Literal["abs", "raw"] = "abs") -> np.ndarray:
    if not (0.0 < q < 1.0):
        raise ValueError("q must be in (0,1)")
    A = np.abs(Z) if observable == "abs" else Z
    tau = float(np.quantile(A, q))
    return (A >= tau)


def _bilinear_sample(arr: np.ndarray, x: np.ndarray, y: np.ndarray) -> np.ndarray:
    n, m = arr.shape
    x0 = np.floor(x).astype(int)
    y0 = np.floor(y).astype(int)
    x1 = x0 + 1
    y1 = y0 + 1

    x0 = np.clip(x0, 0, n - 1)
    y0 = np.clip(y0, 0, m - 1)
    x1 = np.clip(x1, 0, n - 1)
    y1 = np.clip(y1, 0, m - 1)

    Ia = arr[x0, y0]
    Ib = arr[x0, y1]
    Ic = arr[x1, y0]
    Id = arr[x1, y1]

    wa = (x1 - x) * (y1 - y)
    wb = (x1 - x) * (y - y0)
    wc = (x - x0) * (y1 - y)
    wd = (x - x0) * (y - y0)

    return wa * Ia + wb * Ib + wc * Ic + wd * Id


def rotate_table(Z: np.ndarray, angle_rad: float) -> np.ndarray:
    n, m = Z.shape
    cx = (n - 1) / 2.0
    cy = (m - 1) / 2.0

    xi, yi = np.meshgrid(np.arange(n, dtype=float), np.arange(m, dtype=float), indexing="ij")
    x = xi - cx
    y = yi - cy
    c = np.cos(angle_rad)
    s = np.sin(angle_rad)

    x_src = c * x + s * y + cx
    y_src = -s * x + c * y + cy
    return _bilinear_sample(Z, x_src, y_src)


def symmetry_signature(Z: np.ndarray, nfold: int) -> float:
    if nfold <= 0:
        raise ValueError("nfold must be positive")
    ang = 2.0 * np.pi / float(nfold)
    Zr = rotate_table(Z, ang)
    denom = frob_norm(Z)
    if denom == 0.0:
        return float("nan")
    return frob_norm(Z - Zr) / denom


def radial_profile_from_mask(mask: np.ndarray, K: int = 360, step: float = 0.5) -> np.ndarray:
    n, m = mask.shape
    cx = (n - 1) / 2.0
    cy = (m - 1) / 2.0
    max_r = np.hypot(cx, cy)

    angles = np.linspace(0.0, 2.0 * np.pi, K, endpoint=False)
    rvals = np.zeros(K, dtype=float)

    inside0 = bool(mask[int(round(cx)), int(round(cy))])

    for k, ang in enumerate(angles):
        c = np.cos(ang)
        s = np.sin(ang)
        r = 0.0
        prev = inside0
        while r <= max_r:
            x = cx + r * c
            y = cy + r * s
            xi = int(np.clip(round(x), 0, n - 1))
            yi = int(np.clip(round(y), 0, m - 1))
            cur = bool(mask[xi, yi])
            if cur != prev:
                rvals[k] = r
                break
            prev = cur
            r += step
        else:
            rvals[k] = max_r
    return rvals


def motif_order(Z: np.ndarray, q: float = 0.5, K: int = 360) -> int:
    mask = quantile_mask(Z, q=q, observable="abs")
    r = radial_profile_from_mask(mask, K=K)
    r0 = r - np.mean(r)
    spec = np.fft.rfft(r0)
    mag = np.abs(spec)
    if mag.shape[0] <= 2:
        return 1
    return int(np.argmax(mag[1:]) + 1)
