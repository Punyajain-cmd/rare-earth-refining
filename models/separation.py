"""First-principles separation math for rare-earth process design."""

from __future__ import annotations

import math
from typing import Iterable

from ree_data import LANTHANIDES, R_J, T_REF_K, RareEarth


def kj_from_beta(beta: float, temperature_k: float = T_REF_K) -> float:
    """Free-energy difference corresponding to a separation factor."""
    if beta <= 1.0:
        raise ValueError("beta must be > 1")
    return (R_J * temperature_k * math.log(beta)) / 1000.0


def beta_from_kj(delta_g_kj: float, temperature_k: float = T_REF_K) -> float:
    return math.exp((delta_g_kj * 1000.0) / (R_J * temperature_k))


def fenske_min_stages(beta: float, purity: float = 0.999) -> float:
    """Minimum equilibrium stages for a binary split, Fenske-like.

    Enrichment is taken from impurity fraction (1-purity) at both ends.
    Real mixer-settler cascades need more stages because of finite reflux,
    multicomponent feeds, and non-ideal contacting.
    """
    if not 0.5 < purity < 1.0:
        raise ValueError("purity must be between 0.5 and 1")
    if beta <= 1.0:
        raise ValueError("beta must be > 1")
    enrichment = (purity / (1.0 - purity)) ** 2
    return math.log(enrichment) / math.log(beta)


def residual_beta_from_hydration(
    delta_h_hyd_kj: float,
    sampled_fraction: float,
    temperature_k: float = T_REF_K,
) -> float:
    """If a process samples a fraction of the hydration-enthalpy difference.

    Neighboring lanthanides differ by tens of kJ/mol in full hydration
    enthalpy. Industrial solvent extraction samples only a few percent of
    that residual, which is why beta stays near 1.5-3.
    """
    if not 0.0 < sampled_fraction <= 1.0:
        raise ValueError("sampled_fraction must be in (0, 1]")
    return beta_from_kj(abs(delta_h_hyd_kj) * sampled_fraction, temperature_k)


def neighbor_rows(elements: Iterable[RareEarth] = LANTHANIDES) -> list[dict]:
    seq = list(elements)
    rows = []
    for left, right in zip(seq, seq[1:]):
        dr = left.r_cn8_A - right.r_cn8_A
        dh = None
        if left.hydration_enthalpy_kj is not None and right.hydration_enthalpy_kj is not None:
            dh = right.hydration_enthalpy_kj - left.hydration_enthalpy_kj
        k_ratio = None
        if left.kex_1e8_s and right.kex_1e8_s:
            k_ratio = left.kex_1e8_s / right.kex_1e8_s
        rows.append(
            {
                "pair": f"{left.symbol}/{right.symbol}",
                "delta_r_cn8_A": dr,
                "delta_hydration_kj": dh,
                "kex_ratio": k_ratio,
                "beta_if_2pct_hydration": residual_beta_from_hydration(dh, 0.02) if dh else None,
                "beta_if_8pct_hydration": residual_beta_from_hydration(dh, 0.08) if dh else None,
            }
        )
    return rows


def cascade_table(betas: Iterable[float], purity: float = 0.999) -> list[dict]:
    rows = []
    for beta in betas:
        rows.append(
            {
                "beta": beta,
                "delta_g_kj": kj_from_beta(beta),
                "fenske_min_stages": fenske_min_stages(beta, purity),
            }
        )
    return rows
