"""D-T4 opposing-selectivity model for a neighboring pair.

Organic distribution rises toward the heavier ion. The aqueous holdback
ligand binds the lighter ion more strongly. Effective distribution is the
organic distribution times the free aqueous fraction.
"""

from __future__ import annotations

import math


def distribution(delta_z: float, log10_slope_per_z: float, reference: float = 1.0) -> float:
    return reference * (10.0 ** (log10_slope_per_z * delta_z))


def effective_beta(
    *,
    delta_z: float = 1.0,
    organic_slope: float = 0.230,  # 10^0.230 = 1.70, the P507 Pr/Nd example
    holdback_slope: float = -0.180,
    holdback_level: float = 10.0,
) -> dict:
    """beta of heavy/light for a pair separated by delta_z atomic-number steps.

    holdback_level is K_light * [L] for the lighter ion. Larger means stronger masking.
    """
    d_light = 1.0
    d_heavy = distribution(delta_z, organic_slope, reference=1.0)
    k_light = holdback_level
    k_heavy = holdback_level * distribution(delta_z, holdback_slope, reference=1.0)
    free_light = 1.0 / (1.0 + k_light)
    free_heavy = 1.0 / (1.0 + k_heavy)
    d_eff_light = d_light * free_light
    d_eff_heavy = d_heavy * free_heavy
    beta_organic = d_heavy / d_light
    beta_holdback = (1.0 + k_light) / (1.0 + k_heavy)
    beta_combined = d_eff_heavy / d_eff_light
    return {
        "beta_organic": beta_organic,
        "beta_holdback_alone": beta_holdback,
        "beta_combined": beta_combined,
        "beats_best_single": beta_combined > max(beta_organic, beta_holdback) * 1.15,
        "delta_g_extra_kj": 2.4789 * math.log(beta_combined / beta_organic),
    }
