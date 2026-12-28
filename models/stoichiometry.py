"""Oxide, metal, fluoride, and oxalate stoichiometry for every rare earth.

Atomic weights are standard values. Melting and boiling points are the
commonly tabulated values for the pure metals. Nothing here is a plant assay.
"""

from __future__ import annotations

ATOMIC_WEIGHT = {
    "Sc": 44.956, "Y": 88.906, "La": 138.905, "Ce": 140.116, "Pr": 140.908,
    "Nd": 144.242, "Pm": 145.0, "Sm": 150.36, "Eu": 151.964, "Gd": 157.25,
    "Tb": 158.925, "Dy": 162.50, "Ho": 164.930, "Er": 167.259, "Tm": 168.934,
    "Yb": 173.045, "Lu": 174.967,
}

# Air-calcined oxide: (formula, metal atoms, oxygen atoms)
OXIDE = {el: (f"{el}2O3", 2, 3) for el in ATOMIC_WEIGHT}
OXIDE["Ce"] = ("CeO2", 1, 2)
OXIDE["Pr"] = ("Pr6O11", 6, 11)
OXIDE["Tb"] = ("Tb4O7", 4, 7)

# Melting point and boiling point of the metal, °C.
MELTING_C = {
    "Sc": 1541, "Y": 1526, "La": 920, "Ce": 795, "Pr": 935, "Nd": 1024,
    "Sm": 1072, "Eu": 826, "Gd": 1312, "Tb": 1356, "Dy": 1407, "Ho": 1461,
    "Er": 1529, "Tm": 1545, "Yb": 824, "Lu": 1652,
}
BOILING_C = {
    "Sc": 2836, "Y": 2930, "La": 3464, "Ce": 3443, "Pr": 3130, "Nd": 3074,
    "Sm": 1900, "Eu": 1529, "Gd": 3000, "Tb": 3123, "Dy": 2567, "Ho": 2600,
    "Er": 2868, "Tm": 1950, "Yb": 1196, "Lu": 3402,
}

O = 15.999
F = 18.998
CA = 40.078
NH4HF2 = 57.043
OXALIC_DIHYDRATE = 126.065
H2SO4 = 98.079
NA2SO4 = 142.04


def oxide_molar_mass(element: str) -> float:
    _, metal, oxygen = OXIDE[element]
    return metal * ATOMIC_WEIGHT[element] + oxygen * O


def metal_moles_from_oxide(element: str, oxide_g: float) -> float:
    _, metal, _ = OXIDE[element]
    return oxide_g / oxide_molar_mass(element) * metal


def oxide_from_metal(element: str, metal_g: float) -> float:
    _, metal, _ = OXIDE[element]
    return metal_g / ATOMIC_WEIGHT[element] / metal * oxide_molar_mass(element)


def metal_fraction(element: str) -> float:
    _, metal, _ = OXIDE[element]
    return metal * ATOMIC_WEIGHT[element] / oxide_molar_mass(element)


def stream_moles(stream_oxide_g: dict[str, float]) -> float:
    return sum(metal_moles_from_oxide(el, g) for el, g in stream_oxide_g.items())


def oxalate_charge(stream_oxide_g: dict[str, float], excess: float = 1.1) -> dict:
    """2 Ln3+ + 3 H2C2O4 -> Ln2(C2O4)3 + 6 H+."""
    moles = stream_moles(stream_oxide_g)
    stoich = 1.5 * moles
    return {
        "rare_earth_mol": moles,
        "oxalic_dihydrate_stoich_g": stoich * OXALIC_DIHYDRATE,
        "oxalic_dihydrate_charge_g": stoich * excess * OXALIC_DIHYDRATE,
        "excess_design": excess,
        "co_released_mol": stoich,
        "co2_released_mol": stoich,
    }


def fluoride_charge(element: str, oxide_g: float, ratio: float = 3.5, calcium_excess: float = 1.1) -> dict:
    """Charge for oxide -> LnF3 -> metal by calcium.

    `ratio` is mol NH4HF2 per mol of Ln2O3 equivalent, so mixed-valence oxides
    are charged on the same per-metal basis.
    """
    moles = metal_moles_from_oxide(element, oxide_g)
    sesqui = moles / 2.0
    return {
        "element": element,
        "oxide": OXIDE[element][0],
        "oxide_g": oxide_g,
        "metal_mol": moles,
        "nh4hf2_g": ratio * sesqui * NH4HF2,
        "fluoride_g": moles * (ATOMIC_WEIGHT[element] + 3 * F),
        "calcium_g": 1.5 * moles * calcium_excess * CA,
        "caf2_g": 1.5 * moles * (CA + 2 * F),
        "metal_g_if_complete": moles * ATOMIC_WEIGHT[element],
    }


def lanthanum_charge(element: str, oxide_g: float, excess: float = 1.1) -> dict:
    """Ln2O3 + 2 La -> 2 Ln + La2O3."""
    moles = metal_moles_from_oxide(element, oxide_g)
    return {
        "element": element,
        "oxide_g": oxide_g,
        "lanthanum_g": moles * excess * ATOMIC_WEIGHT["La"],
        "metal_g_if_complete": moles * ATOMIC_WEIGHT[element],
        "excess_design": excess,
    }


def double_sulfate_charge(stream_oxide_g: dict[str, float], sodium_per_ree: float = 3.2) -> dict:
    moles = stream_moles(stream_oxide_g)
    return {
        "rare_earth_mol": moles,
        "na2so4_g": moles * sodium_per_ree / 2.0 * NA2SO4,
        "sodium_per_ree": sodium_per_ree,
    }


def oxide_table() -> list[dict]:
    rows = []
    for element in ATOMIC_WEIGHT:
        if element == "Pm":
            continue
        rows.append({
            "element": element,
            "oxide": OXIDE[element][0],
            "oxide_molar_mass": round(oxide_molar_mass(element), 3),
            "metal_fraction": round(metal_fraction(element), 4),
            "melting_c": MELTING_C[element],
            "boiling_c": BOILING_C[element],
        })
    return rows
