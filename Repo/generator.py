"""generator.py

Core Aether Structures generator(s) used in the QADI table-first pipeline.
All quantities are dimensionless / QMU-native (no SI).
"""

from __future__ import annotations

import numpy as np


def G_spin(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Binary half-spin occupancy generator (paper Eq. Gspin):

        G(x,y) = (x/2 - 1/2) * (y/2 + 1/2) = (x-1)(y+1)/4
    """
    x = np.asarray(x)
    y = np.asarray(y)
    return ((x - 1.0) * (y + 1.0)) / 4.0


def G1_legacy(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Legacy product generator:
        G1(x,y) = ((x+1)/2) * ((y-1)/2)
    """
    x = np.asarray(x)
    y = np.asarray(y)
    return ((x + 1.0) / 2.0) * ((y - 1.0) / 2.0)


def G2_legacy(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Legacy ratio generator:
        G2(x,y) = [ (sqrt(y^2+1)-1)/2 ] / [ (sqrt(x^2+1)+1)/2 ]
    """
    x = np.asarray(x)
    y = np.asarray(y)
    num = (np.sqrt(y * y + 1.0) - 1.0) / 2.0
    den = (np.sqrt(x * x + 1.0) + 1.0) / 2.0
    return num / den


GENERATOR_MAP = {
    "G_spin": G_spin,
    "G1_legacy": G1_legacy,
    "G2_legacy": G2_legacy,
}
