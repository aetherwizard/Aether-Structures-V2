"""phase.py

Modular phase coordinate for cycles:

theta(h) = cfrac(h / A) in (-1/2, 1/2], where A = 16*pi^2.
"""

from __future__ import annotations

import math

AETHER_GEOM_A = 16.0 * math.pi * math.pi


def frac(x: float) -> float:
    return x - math.floor(x)


def cfrac(x: float) -> float:
    return frac(x + 0.5) - 0.5


def theta(h: float, A: float = AETHER_GEOM_A) -> float:
    return cfrac(h / A)
