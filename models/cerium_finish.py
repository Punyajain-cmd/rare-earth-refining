"""Find a cerium-gate setpoint that leaves under 1 g of cerium in 1 kg of bastnäsite REO.

The 4-faraday, pH 4.2 point removes 97.3% and leaves about 13 g. That remainder
is what forces the 45-stage cerium/lanthanum column. Precipitation, not charge,
caps removal if the pH is too low for Ce4+ to finish dropping.
"""

from __future__ import annotations

from feeds import BASTNASITE_REO_G
from valence_gate import cerium_energy_kwh_per_kg_reo, cerium_gate


CE_FEED_G = BASTNASITE_REO_G["Ce"]
RESIDUAL_LIMIT_G = 1.0
ND_LOSS_LIMIT = 0.005


def residual_cerium_g(removal: float, feed_g: float = CE_FEED_G) -> float:
    return feed_g * (1.0 - removal)


def search_finish(
    *,
    potentials: tuple[float, ...] = (1.55, 1.58, 1.60, 1.62, 1.65),
    pH_values: tuple[float, ...] = (4.2, 4.4, 4.6, 4.8, 5.0),
    equivalents: tuple[float, ...] = (4, 6, 8, 10, 12),
) -> dict:
    passing = []
    best = None
    for potential in potentials:
        for pH in pH_values:
            for charge in equivalents:
                result = cerium_gate(potential, pH, medium="H2SO4", equivalents=charge)
                left = residual_cerium_g(result.removal)
                row = {
                    "anode_v": potential,
                    "pH": pH,
                    "equivalents": charge,
                    "removal": result.removal,
                    "nd_loss": result.co_loss,
                    "cerium_left_g": left,
                    "passed_finish": left <= RESIDUAL_LIMIT_G and result.co_loss <= ND_LOSS_LIMIT,
                    "notes": result.notes,
                }
                if best is None or left < best["cerium_left_g"]:
                    best = row
                if row["passed_finish"]:
                    passing.append(row)
    chosen = min(passing, key=lambda row: (row["equivalents"], row["pH"], row["anode_v"])) if passing else None
    energy = None
    if chosen is not None:
        # cerium_energy divides by current efficiency. equivalents/1 is the charge ratio.
        energy = cerium_energy_kwh_per_kg_reo(
            ce_mass_fraction=CE_FEED_G / 1000.0,
            cell_voltage_v=2.2,
            current_efficiency=1.0 / chosen["equivalents"],
        )
    return {
        "feed_ce_g": CE_FEED_G,
        "residual_limit_g": RESIDUAL_LIMIT_G,
        "nd_loss_limit": ND_LOSS_LIMIT,
        "passing_count": len(passing),
        "chosen": chosen,
        "energy_kwh_per_kg_reo": energy,
        "lowest_residual": best,
    }
