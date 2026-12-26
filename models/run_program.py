"""Print the first-principles tables used by stages A-F."""

from __future__ import annotations

import json
from pathlib import Path

from ree_data import INDUSTRIAL_BASELINE, LANTHANIDES, REDOX, VALENCE_RADII_CN8
from separation import cascade_table, fenske_min_stages, kj_from_beta, neighbor_rows


def main() -> None:
    neighbors = neighbor_rows()
    betas = [1.2, 1.4, 1.5, 1.7, 2.0, 3.0, 5.0, 10.0]
    payload = {
        "elements": [
            {
                "symbol": el.symbol,
                "z": el.z,
                "r_cn8_A": el.r_cn8_A,
                "r_cn9_A": el.r_cn9_A,
                "hydration_enthalpy_kj": el.hydration_enthalpy_kj,
                "water_cn": el.water_cn,
                "kex_1e8_s": el.kex_1e8_s,
                "mu_eff": el.mu_eff,
            }
            for el in LANTHANIDES
        ],
        "neighbors": neighbors,
        "cascade": cascade_table(betas),
        "redox": REDOX,
        "valence_radii_cn8": VALENCE_RADII_CN8,
        "industrial_baseline": INDUSTRIAL_BASELINE,
        "pr_nd_example": {
            "beta": 1.70,
            "delta_g_kj": kj_from_beta(1.70),
            "fenske_min_stages_99_9": fenske_min_stages(1.70, 0.999),
            "fenske_min_stages_99_99": fenske_min_stages(1.70, 0.9999),
        },
        "design_rule": {
            "statement": (
                "A neighboring-pair process that samples only a few percent of the "
                "hydration-enthalpy difference stays in the industrial beta range. "
                "New techniques must raise the sampled residual, change valence, "
                "or separate on kinetics rather than equilibrium radius trends."
            )
        },
    }

    out = Path(__file__).resolve().parent / "program_tables.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("Neighbor pairs (CN8 radius, hydration, kinetic ratio)")
    print(f"{'pair':<8} {'dR_A':>8} {'dH_kJ':>8} {'kex':>8} {'b_2pct':>8} {'b_8pct':>8}")
    for row in neighbors:
        kex = f"{row['kex_ratio']:.2f}" if row["kex_ratio"] else "  n/a"
        b2 = f"{row['beta_if_2pct_hydration']:.2f}" if row["beta_if_2pct_hydration"] else "  n/a"
        b8 = f"{row['beta_if_8pct_hydration']:.2f}" if row["beta_if_8pct_hydration"] else "  n/a"
        dh = f"{row['delta_hydration_kj']:.0f}" if row["delta_hydration_kj"] is not None else "  n/a"
        print(
            f"{row['pair']:<8} {row['delta_r_cn8_A']:8.3f} {dh:>8} {kex:>8} {b2:>8} {b8:>8}"
        )

    print("\nCascade minima at 99.9% binary purity")
    print(f"{'beta':>6} {'dG_kJ':>8} {'Nmin':>8}")
    for row in payload["cascade"]:
        print(f"{row['beta']:6.2f} {row['delta_g_kj']:8.2f} {row['fenske_min_stages']:8.1f}")

    print("\nWrote", out)


if __name__ == "__main__":
    main()
