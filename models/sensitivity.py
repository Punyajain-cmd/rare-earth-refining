"""Sensitivity of the cascade model to beta, purity, and stage efficiency.

Stage efficiency is applied as a reduced number of theoretical stages:
actual stages = ceil(theoretical / efficiency). Efficiency values are
assumptions to be replaced by a measured mixer-settler profile.
"""

from __future__ import annotations

import math

from cascade import extraction_factors, score
from exact_cascade import search, solve
from feeds import BASTNASITE_REO_G, SEPARATION_Z
from flowsheet import HEAVY, cerium_split
from valence_gate import cerium_gate


def _nd_feed() -> dict[str, float]:
    gate = cerium_gate(1.62, 4.8, medium="H2SO4", equivalents=8.0)
    _, filtrate = cerium_split(BASTNASITE_REO_G, gate.removal, gate.co_loss)
    return {el: g for el, g in filtrate.items() if el not in HEAVY}


def beta_sweep(betas=(1.5, 1.7, 2.0, 2.2, 2.46, 3.0, 4.0, 5.0), purity=0.999) -> list[dict]:
    feed = _nd_feed()
    rows = []
    for beta in betas:
        found = search(feed, beta_per_z=beta, light_z=59, heavy_z=60, extract_elements={"Nd"},
                       purity=purity, recovery=purity, max_stages=120)
        rows.append({"beta": beta, "purity": purity, "n_stages": found["n_stages"], "feed_stage": found["feed_stage"]})
    return rows


def purity_sweep(beta=2.46, purities=(0.95, 0.98, 0.99, 0.995, 0.999, 0.9995, 0.9999)) -> list[dict]:
    feed = _nd_feed()
    rows = []
    for purity in purities:
        found = search(feed, beta_per_z=beta, light_z=59, heavy_z=60, extract_elements={"Nd"},
                       purity=purity, recovery=purity, max_stages=120)
        rows.append({"beta": beta, "purity": purity, "n_stages": found["n_stages"]})
    return rows


def efficiency_table(theoretical: int, efficiencies=(1.0, 0.9, 0.8, 0.7, 0.6)) -> list[dict]:
    return [{"efficiency_assumption": e, "actual_stages": math.ceil(theoretical / e)} for e in efficiencies]


def drift(beta_design=2.46, shifts=(0.8, 0.9, 1.0, 1.1, 1.2)) -> list[dict]:
    """Hold the designed stage count and shift every extraction factor, as a
    pH or phase-ratio error would."""
    feed = _nd_feed()
    design = search(feed, beta_per_z=beta_design, light_z=59, heavy_z=60, extract_elements={"Nd"})
    base = extraction_factors(list(feed), beta_design, 59, 60)
    rows = []
    for shift in shifts:
        factors = {el: f * shift for el, f in base.items()}
        result = solve(feed, factors, design["n_stages"], design["feed_stage"] - 1)
        metrics = score(feed, result["extract"], result["raffinate"], {"Nd"})
        rows.append({"factor_shift": shift, "n_stages": design["n_stages"],
                     "nd_purity": metrics["extract_purity"], "nd_recovery": metrics["extract_recovery"]})
    return rows


def binary_cascade(light: str, heavy: str, light_g: float, heavy_g: float, beta: float,
                   purity: float = 0.999, max_stages: int = 64) -> dict:
    """Cascade for any pair with its own beta, used for the dehydration gate."""
    feed = {light: light_g, heavy: heavy_g}
    root = math.sqrt(beta)
    factors = {light: 1.0 / root, heavy: root}
    for n in range(2, max_stages + 1):
        for feed_stage in range(n):
            result = solve(feed, factors, n, feed_stage)
            metrics = score(feed, result["extract"], result["raffinate"], {heavy})
            if min(metrics["extract_purity"], metrics["raffinate_purity"],
                   metrics["extract_recovery"], metrics["raffinate_recovery"]) >= purity:
                return {"pair": f"{light}/{heavy}", "beta": beta, "n_stages": n, "feed_stage": feed_stage + 1, **metrics}
    return {"pair": f"{light}/{heavy}", "beta": beta, "n_stages": None}


def pair_matrix(elements=("La", "Pr", "Nd", "Sm", "Gd", "Tb", "Dy", "Ho", "Er", "Yb", "Lu"), beta=2.46) -> list[dict]:
    rows = []
    for light, heavy in zip(elements, elements[1:]):
        pair_beta = beta ** (SEPARATION_Z[heavy] - SEPARATION_Z[light])
        rows.append(binary_cascade(light, heavy, 100.0, 100.0, pair_beta))
    return rows
