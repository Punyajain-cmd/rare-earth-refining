"""Metal route for every rare earth, chosen from melting and boiling points.

Volatile metals are made by lanthanothermic reduction-distillation. Light
metals use the CaCl2-fluxed calcium reduction of the fluoride. High-melting
metals use the magnesium intermediate-alloy route. Temperatures are literature
starting points. Charges are stoichiometry.
"""

from __future__ import annotations

from stoichiometry import BOILING_C, MELTING_C, fluoride_charge, lanthanum_charge

VOLATILE = {"Sm": 1350, "Eu": 1150, "Yb": 1300, "Tm": 1400}
LIGHT = ("La", "Ce", "Pr", "Nd")
CACL2 = 110.98


def route(element: str, oxide_g: float = 100.0) -> dict:
    row = {"element": element, "melting_c": MELTING_C[element], "boiling_c": BOILING_C[element], "oxide_g": oxide_g}
    if element in VOLATILE:
        charge = lanthanum_charge(element, oxide_g)
        row.update({
            "route": "lanthanothermic reduction-distillation",
            "temperature_c": VOLATILE[element],
            "condenser_c": 350,
            "crucible": "tantalum",
            "atmosphere": "vacuum",
            "charge_g": {"oxide": oxide_g, "La": charge["lanthanum_g"]},
            "metal_g_if_complete": charge["metal_g_if_complete"],
            "finish": "resublime" if element == "Tm" else "collect condensate",
        })
        return row
    charge = fluoride_charge(element, oxide_g)
    if element in LIGHT:
        row.update({
            "route": "CaCl2-fluxed calcium reduction of fluoride",
            "temperature_c": 850,
            "crucible": "mild steel",
            "atmosphere": "argon",
            "charge_g": {"NH4HF2": charge["nh4hf2_g"], "fluoride": charge["fluoride_g"],
                         "Ca": charge["calcium_g"], "CaCl2": 2.0 * charge["metal_mol"] * CACL2},
            "metal_g_if_complete": charge["metal_g_if_complete"],
            "finish": "consolidate above the melting point" if MELTING_C[element] > 850 else "separate from salt",
        })
        return row
    metal = charge["metal_g_if_complete"]
    # Carlson and Schmidt: Y-24% Mg alloy, CaCl2 about 0.9 x YF3 mass on the small run.
    row.update({
        "route": "magnesium intermediate-alloy reduction of fluoride",
        "temperature_c": 960,
        "crucible": "titanium",
        "atmosphere": "helium or argon",
        "charge_g": {"NH4HF2": charge["nh4hf2_g"], "fluoride": charge["fluoride_g"],
                     "Ca": charge["calcium_g"], "Mg": metal * 0.24 / 0.76,
                     "CaCl2": 0.9 * charge["fluoride_g"]},
        "metal_g_if_complete": metal,
        "finish": "sublime magnesium at 900-950 °C under vacuum, then arc melt",
        "basis": "literature for Y and Sc; carried over to this element as a starting point"
        if element not in ("Y", "Sc") else "literature for this element",
    })
    return row


def magnet_alloy(nd_oxide_g: float = 120.0) -> dict:
    """Nd-Fe eutectic pool so the 850 °C product is liquid."""
    charge = fluoride_charge("Nd", nd_oxide_g)
    nd = charge["metal_g_if_complete"]
    return {"nd_g": nd, "fe_g": nd * 0.12 / 0.88, "alloy_g": nd / 0.88, "temperature_c": 850,
            "basis": "88 wt% Nd / 12 wt% Fe pool described in EP 0492681 A2"}


def all_routes(oxide_g: float = 100.0) -> list[dict]:
    return [route(el, oxide_g) for el in MELTING_C]
