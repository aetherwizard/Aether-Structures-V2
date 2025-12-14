"""experiments/scan.py

Example scan producing a CSV of theta(h), motif order m(h),
and mirror distance to the best modular-opposite partner.

Run from repo root:
  python -m experiments.scan
"""

from __future__ import annotations

import csv

from phase import theta, AETHER_GEOM_A
from tables import TableSpec, build_table
from invariants import motif_order, mirror_distance, correlation


def select_partner(h: int, H: list[int]) -> int:
    th = theta(float(h))
    best = H[0]
    best_val = 1e9
    for m in H:
        val = abs(theta(float(m)) + th)
        if val < best_val:
            best_val = val
            best = m
    return int(best)


def main():
    spec = TableSpec(N=80, quant_mode="shifted", tie_break="half_even", generator="G_spin")

    H = list(range(1, 401))  # adjust as needed

    tables = {h: build_table(float(h), spec) for h in H}

    rows = []
    for h in H:
        Z = tables[h]
        th = theta(float(h))
        m = motif_order(Z, q=0.5, K=360)
        hp = select_partner(h, H)
        Zp = tables[hp]
        rows.append({
            "h": h,
            "theta": th,
            "motif_m": m,
            "partner_h": hp,
            "mirror_dist_x": mirror_distance(Z, Zp, axis="x"),
            "mirror_dist_y": mirror_distance(Z, Zp, axis="y"),
            "corr": correlation(Z, Zp),
        })

    outpath = "experiments/out_scan.csv"
    with open(outpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {outpath} ({len(rows)} rows)")
    print(f"Aether modulus A = 16*pi^2 = {AETHER_GEOM_A}")


if __name__ == "__main__":
    main()
