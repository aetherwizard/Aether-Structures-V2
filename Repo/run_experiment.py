"""run_experiment.py

The "Driver" script for the Aether Structures Table-First pipeline.
It imports the uploaded library modules to conduct the mirror/motif experiments.
"""

import numpy as np
import pandas as pd
from tabulate import tabulate

# Import your library
import tables
import phase
import invariants
import generator
from tables import TableSpec

def run_mirror_test():
    print("\n=== EXPERIMENT 1: The Mirror Theorem (Data-Level) ===")
    print("Testing if Mirror Distance minimizes at symmetric phase offsets...\n")

    # 1. Define the 'Crossing' at 16pi^2 (approx 157.91)
    Au = phase.AETHER_GEOM_A
    
    # 2. Pick test points: One below (-h) and one above (+h) the crossing
    #    We choose h such that theta(h_minus) ≈ -theta(h_plus)
    offset = 0.5
    h_minus = Au - offset
    h_plus  = Au + offset

    # 3. Generate Tables
    #    We use N=800 to ensure high-resolution integer capture
    spec = TableSpec(N=800, generator="G_spin", quant_mode="shifted")
    
    Z_minus = tables.build_table(h_minus, spec)
    Z_plus  = tables.build_table(h_plus, spec)

    # 4. Compute Invariants
    #    Calculate Modular Phase
    theta_minus = phase.theta(h_minus)
    theta_plus  = phase.theta(h_plus)
    
    #    Calculate Mirror Distance (using x-axis reflection)
    #    If the theorem holds, dist(Z_minus, Reflect(Z_plus)) should be tiny.
    dist_raw   = invariants.mirror_distance(Z_minus, Z_plus, axis='x')
    dist_valid = invariants.mirror_distance(Z_minus, Z_plus, axis='x') # Self-check
    
    # To truly test mirror, we compare Z_minus against the REFLECTION of Z_plus
    # The 'mirror_distance' function inside invariants.py already reflects the second argument.
    # So we pass Z_minus and Z_plus. 
    
    m_score = invariants.mirror_distance(Z_minus, Z_plus, axis='x')

    # 5. Report
    results = [
        ["h Value", h_minus, h_plus],
        ["Modular Phase (theta)", f"{theta_minus:.4f}", f"{theta_plus:.4f}"],
        ["Motif Order (Harmonic)", invariants.motif_order(Z_minus), invariants.motif_order(Z_plus)],
        ["Frobenius Norm", f"{invariants.frob_norm(Z_minus):.2e}", f"{invariants.frob_norm(Z_plus):.2e}"]
    ]
    
    print(tabulate(results, headers=["Metric", "Below Crossing", "Above Crossing"], tablefmt="fancy_grid"))
    print(f"\nMirror Distance Score: {m_score:.6f}")
    
    if m_score < 0.05:
        print(">> PASS: Strong evidence of Mirror Pairing at table level.")
    else:
        print(">> FAIL: Mirror symmetry not detected in data.")

def run_motif_scan():
    print("\n=== EXPERIMENT 2: The Motif Catalog ===")
    print("Scanning integer range to detect stable motif classes...\n")
    
    scan_range = range(10, 160, 10) # Scan h from 10 to 150
    data = []
    
    spec = TableSpec(N=400, generator="G_spin")
    
    for h in scan_range:
        # Build
        Z = tables.build_table(float(h), spec)
        
        # Analyze
        th = phase.theta(h)
        m_order = invariants.motif_order(Z, q=0.5)
        sym_4 = invariants.symmetry_signature(Z, nfold=4)
        
        data.append([h, f"{th:.3f}", m_order, f"{sym_4:.4f}"])
        
    print(tabulate(data, headers=["h", "Theta", "Motif Order", "Sym-4 Score"], tablefmt="simple"))

if __name__ == "__main__":
    run_mirror_test()
    run_motif_scan()
