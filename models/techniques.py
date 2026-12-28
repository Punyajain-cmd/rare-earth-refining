"""Quantitative screens for the separation techniques left qualitative in D.

Each screen states its assumptions. A screen that depends on an unmeasured
ligand property reports the property the ligand would need, not a result.
"""

from __future__ import annotations

import math

from ree_data import R_J, T_REF_K, by_symbol
from separation import beta_from_kj, fenske_min_stages

AVOGADRO = 6.02214076e23
PLANCK = 6.62607015e-34
C_LIGHT = 2.99792458e8


def coordination_split(light: str, heavy: str, midpoint_A: float = 1.09, width_A: float = 0.02,
                       mismatch_kj: float = 8.0) -> dict:
    """D-T2. A CN9-only receptor binds an ion in proportion to its CN9 fraction.

    The CN9 fraction is a logistic in the CN8 radius. Midpoint, width, and the
    energy penalty for binding in the wrong geometry are design assumptions.
    """
    table = by_symbol()

    def cn9(el: str) -> float:
        return 1.0 / (1.0 + math.exp(-(table[el].r_cn8_A - midpoint_A) / width_A))

    fl, fh = cn9(light), cn9(heavy)
    off = math.exp(-mismatch_kj * 1000.0 / (R_J * T_REF_K))
    bind_l = fl + (1.0 - fl) * off
    bind_h = fh + (1.0 - fh) * off
    beta = bind_l / bind_h
    return {"pair": f"{light}/{heavy}", "cn9_light": fl, "cn9_heavy": fh, "beta": beta,
            "fenske_stages_99_9": fenske_min_stages(beta) if beta > 1 else None}


def temperature_swing(beta_ref: float, delta_delta_h_kj: float, t1: float = 298.15, t2: float = 338.15) -> dict:
    """D-T6. van 't Hoff shift of beta between two temperatures."""
    ratio = math.exp(-delta_delta_h_kj * 1000.0 / R_J * (1.0 / t2 - 1.0 / t1))
    return {"beta_t1": beta_ref, "t1_k": t1, "t2_k": t2, "delta_delta_h_kj": delta_delta_h_kj,
            "beta_t2": beta_ref * ratio, "change_pct": 100.0 * (ratio - 1.0)}


def crystallization(beta_solid_liquid: float, start_purity: float = 0.5, target: float = 0.999) -> dict:
    """D-T7. Crops needed if each crop multiplies the ratio by beta and the
    mother liquor is recycled."""
    if beta_solid_liquid <= 1.0:
        raise ValueError("beta must exceed 1")
    crops = math.log((target / (1 - target)) / (start_purity / (1 - start_purity))) / math.log(beta_solid_liquid)
    return {"beta": beta_solid_liquid, "start_purity": start_purity, "target": target,
            "crops": math.ceil(crops), "passes_kill_test": beta_solid_liquid >= 1.3}


def electromigration(k_ratio: float, level: float = 1.0, complex_mobility: float = -0.3) -> dict:
    """D-T8. Effective mobility of two ions that are partly complexed.

    `level` is K*[L] for the weaker ion. Mobilities are relative to the free
    aqua ion. A negative complex mobility means an anionic complex.
    """
    def mobility(kl: float) -> float:
        free = 1.0 / (1.0 + kl)
        return free + (1.0 - free) * complex_mobility

    m1, m2 = mobility(level), mobility(level * k_ratio)
    return {"k_ratio": k_ratio, "level": level, "mobility_weak": m1, "mobility_strong": m2,
            "difference": m1 - m2, "opposite_directions": m1 * m2 < 0}


def best_electromigration(k_ratio: float, complex_mobility: float = -0.3) -> dict:
    rows = [electromigration(k_ratio, 10 ** (i / 10), complex_mobility) for i in range(-20, 21)]
    return max(rows, key=lambda r: abs(r["difference"]))


def photochemical(moles: float, wavelength_nm: float = 254.0, quantum_yield: float = 0.1,
                  lamp_efficiency: float = 0.3) -> dict:
    """D-T9. Electrical energy to switch `moles` of ions by light."""
    photon_j = PLANCK * C_LIGHT / (wavelength_nm * 1e-9)
    optical_j = moles / quantum_yield * AVOGADRO * photon_j
    return {"moles": moles, "wavelength_nm": wavelength_nm, "quantum_yield_assumption": quantum_yield,
            "lamp_efficiency_assumption": lamp_efficiency,
            "optical_kwh": optical_j / 3.6e6, "electrical_kwh": optical_j / lamp_efficiency / 3.6e6}


def magnetic_carrier(radius_um: float = 5.0, field_gradient_t_m: float = 100.0,
                     magnetization_a_m: float = 2.0e5, viscosity_pa_s: float = 1.0e-3) -> dict:
    """D-T10. Stokes drift speed of a magnetized carrier particle."""
    r = radius_um * 1e-6
    volume = 4.0 / 3.0 * math.pi * r ** 3
    force = volume * magnetization_a_m * field_gradient_t_m
    speed = force / (6.0 * math.pi * viscosity_pa_s * r)
    return {"radius_um": radius_um, "gradient_t_m": field_gradient_t_m, "drift_mm_s": speed * 1000.0,
            "seconds_per_cm": 0.01 / speed}


def free_ion_magnetism(element: str = "Dy", field_t: float = 1.0) -> dict:
    """Magnetic energy of one dissolved ion compared with kT."""
    mu_b = 9.2740100783e-24
    k_b = 1.380649e-23
    energy = by_symbol()[element].mu_eff * mu_b * field_t
    return {"element": element, "field_t": field_t, "energy_over_kT": energy / (k_b * T_REF_K)}


def summary() -> dict:
    return {
        "status": "screens with stated assumptions, not measurements",
        "coordination": [coordination_split(a, b) for a, b in (("La", "Nd"), ("Nd", "Sm"), ("Pr", "Nd"), ("Sm", "Gd"), ("La", "Dy"))],
        "temperature_swing": [temperature_swing(2.46, h) for h in (1.0, 2.0, 5.0, 10.0)],
        "crystallization": [crystallization(b) for b in (1.1, 1.3, 1.5, 2.0, 3.0)],
        "electromigration": [best_electromigration(k) for k in (1.2, 1.5, 2.0, 3.0)],
        "photochemical_eu_10g": [photochemical(10.0 / 175.96, quantum_yield=q) for q in (0.01, 0.1, 0.5)],
        "magnetic_carrier": [magnetic_carrier(r) for r in (0.05, 0.1, 0.5, 1.0)],
        "free_ion_magnetism": free_ion_magnetism(),
        "beta_per_kj": {str(kj): beta_from_kj(kj) for kj in (1, 2, 4, 6)},
    }
