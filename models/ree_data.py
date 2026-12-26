"""Physical constants for rare-earth extraction and separation design.

Radii: Shannon, Acta Crystallogr. A32, 751 (1976), effective ionic radii.
Hydration enthalpies: literature compilation of -ΔH_hyd for Ln3+(g) → Ln3+(aq).
Water-exchange rates: Cossy, Helm, Merbach, Inorg. Chem. 27 (1988) and related
high-pressure 17O NMR work; light-Ln aqua-ion rates remain poorly measured.
Redox potentials: aqueous acidic values commonly tabulated for analytical use.
"""

from __future__ import annotations

from dataclasses import dataclass


R_J = 8.314462618  # J mol^-1 K^-1
T_REF_K = 298.15


@dataclass(frozen=True)
class RareEarth:
    symbol: str
    name: str
    z: int
    f_electrons_3plus: int
    r_cn8_A: float
    r_cn9_A: float | None
    hydration_enthalpy_kj: float | None  # -ΔH_hyd, kJ/mol
    water_cn: str
    kex_1e8_s: float | None  # aqua-ion water exchange, 10^8 s^-1, 298 K
    mu_eff: float  # typical experimental magnetic moment, Bohr magnetons
    notes: str = ""


# Shannon 1976 CN=8 / CN=9. Ce values from the same compilation.
RARE_EARTHS: tuple[RareEarth, ...] = (
    RareEarth("Sc", "scandium", 21, 0, 0.870, None, None, "6-8", None, 0.00, "much smaller; often excluded from Ln circuits"),
    RareEarth("Y", "yttrium", 39, 0, 1.019, 1.075, 3583.0, "8", None, 0.00, "tracks Ho/Er in many separations"),
    RareEarth("La", "lanthanum", 57, 0, 1.160, 1.216, 3278.0, "9", None, 0.00),
    RareEarth("Ce", "cerium", 58, 1, 1.143, 1.196, 3326.0, "9", None, 2.54, "Ce4+ accessible in water"),
    RareEarth("Pr", "praseodymium", 59, 2, 1.126, 1.179, 3373.0, "9", None, 3.58),
    RareEarth("Nd", "neodymium", 60, 3, 1.109, 1.163, 3403.0, "9 / 8-9", None, 3.62, "CN crossover begins"),
    RareEarth("Pm", "promethium", 61, 4, 1.093, 1.144, 3427.0, "8-9", None, 2.68, "no stable isotope"),
    RareEarth("Sm", "samarium", 62, 5, 1.079, 1.132, 3449.0, "8-9", None, 1.55, "Sm2+ reduces water"),
    RareEarth("Eu", "europium", 63, 6, 1.066, 1.120, 3501.0, "8-9", None, 3.45, "Eu2+ metastable in water"),
    RareEarth("Gd", "gadolinium", 64, 7, 1.053, 1.107, 3517.0, "8-9", 11.9, 7.94, "half-filled 4f; gadolinium break"),
    RareEarth("Tb", "terbium", 65, 8, 1.040, 1.095, 3559.0, "8-9", 5.58, 9.70),
    RareEarth("Dy", "dysprosium", 66, 9, 1.027, 1.083, 3567.0, "8", 4.34, 10.60),
    RareEarth("Ho", "holmium", 67, 10, 1.015, 1.072, 3623.0, "8", 2.14, 10.60),
    RareEarth("Er", "erbium", 68, 11, 1.004, 1.062, 3637.0, "8", 1.33, 9.60),
    RareEarth("Tm", "thulium", 69, 12, 0.994, 1.052, 3664.0, "8", 0.91, 7.60),
    RareEarth("Yb", "ytterbium", 70, 13, 0.985, 1.042, 3706.0, "8", 0.47, 4.50, "Yb2+ reduces water"),
    RareEarth("Lu", "lutetium", 71, 14, 0.977, 1.032, 3722.0, "8", None, 0.00),
)


LANTHANIDES = tuple(el for el in RARE_EARTHS if 57 <= el.z <= 71)


REDOX = {
    "Ce4+/Ce3+": {"E_V": 1.72, "medium": "acidic aqueous", "stable_in_water": True},
    "Pr4+/Pr3+": {"E_V": 3.20, "medium": "acidic aqueous", "stable_in_water": False},
    "Tb4+/Tb3+": {"E_V": 3.10, "medium": "acidic aqueous", "stable_in_water": False},
    "Eu3+/Eu2+": {"E_V": -0.35, "medium": "acidic aqueous", "stable_in_water": True},
    "Yb3+/Yb2+": {"E_V": -1.15, "medium": "acidic aqueous", "stable_in_water": False},
    "Sm3+/Sm2+": {"E_V": -1.56, "medium": "acidic aqueous", "stable_in_water": False},
}

# Formal potentials for Ce4+/Ce3+. Sulfate complexes Ce4+ and shifts E negative.
# Values as tabulated for 1 mol/dm3 acid (see SOURCES.md).
CE_FORMAL_POTENTIAL_V = {
    "HClO4": 1.74,
    "HNO3": 1.61,
    "H2SO4": 1.44,
    "MSA": 1.61,
    "HCl": 1.28,
}

# Design precipitation midpoints. Ce4+ at pH 2.7 is a cited industrial window.
# Ln3+ hydroxides fall in pH 6-8; 7.2 is used as a conservative Nd-like midpoint.
PRECIPITATION_PH = {
    "Fe3+": 2.3,
    "Ce4+": 2.7,
    "Th4+": 3.5,
    "Al3+": 4.8,
    "Ln3+": 7.2,
}

# EuSO4 solubility product used for the sulfate trap. Eu2(SO4)3 is far more soluble.
EU_SULFATE_KSP = 1.5e-9


VALENCE_RADII_CN8 = {
    "Ce4+": 0.97,
    "Eu2+": 1.25,
    "Yb2+": 1.14,
    "Sm2+": 1.22,  # Shannon Sm2+ CN8 is commonly listed near 1.27; use with care
}


INDUSTRIAL_BASELINE = {
    "extractants": ("D2EHPA / P204", "HEHEHP / P507 / PC88A", "Cyanex 272", "TBP", "Aliquat 336"),
    "neighbor_beta_typical": (1.2, 3.2),
    "hard_pairs": {
        "Pr/Nd": 1.4,
        "Gd/Eu": 1.5,
        "Lu/Yb": 1.6,
        "Nd/Pr_P507_example": 1.70,
    },
    "high_purity_stages": "dozens to hundreds of mixer-settlers",
    "example_pr_nd_stages_at_beta_1_70": 62,
}


def by_symbol() -> dict[str, RareEarth]:
    return {el.symbol: el for el in RARE_EARTHS}
