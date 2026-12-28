"""Secondary feeds: lamp phosphor, NiMH batteries, polishing powder, SmCo
scrap, and bauxite residue.

Leach conditions and recoveries are literature starting points listed in
SOURCES.md. Compositions are rounded design feeds. None is a measured lot.
"""

from __future__ import annotations

from feeds import BAUXITE_RESIDUE_MG_KG, LAMP_PHOSPHOR_REO_G, NIMH_REO_G, POLISHING_REO_G, SMCO_G
from stoichiometry import (
    ATOMIC_WEIGHT, H2SO4, OXALIC_DIHYDRATE, double_sulfate_charge, metal_moles_from_oxide,
    oxide_from_metal, oxalate_charge,
)


def lamp_phosphor(reo_kg: float = 1.0) -> dict:
    # Design assumption: the phosphor powder is 20 wt% REO.
    grade = 0.20
    powder_kg = reo_kg / grade
    pulp_kg_m3 = 30.0
    liquor_l = powder_kg / pulp_kg_m3 * 1000.0
    y_eu = {el: LAMP_PHOSPHOR_REO_G[el] * reo_kg for el in ("Y", "Eu")}
    refractory = {el: LAMP_PHOSPHOR_REO_G[el] * reo_kg for el in ("La", "Ce", "Tb")}
    return {
        "feed": "spent fluorescent-lamp phosphor",
        "reo_kg": reo_kg,
        "powder_grade_assumption": grade,
        "powder_kg": powder_kg,
        "mercury_retort_c": 700,
        "selective_leach": {
            "h2so4_mol_l": 1.5, "temperature_c": 70, "pulp_kg_m3": pulp_kg_m3,
            "liquor_l": liquor_l, "h2so4_kg": liquor_l * 1.5 * H2SO4 / 1000.0,
            "literature_recovery": {"Y": 0.92, "Eu": 0.98},
        },
        "y_eu_liquor_g": y_eu,
        "refractory_residue_g": refractory,
        "residue_route": "alkali crack on the phosphate cracker; recovery unmeasured",
    }


def nimh(reo_kg: float = 1.0) -> dict:
    stream = {el: g * reo_kg for el, g in NIMH_REO_G.items()}
    charge = double_sulfate_charge(stream, 3.2)
    # Literature PLS: La 8.64, Ce 3.10, Pr 0.64, Nd 1.04 g/L metal, Ni 45.8 g/L.
    pls_reo_g_l = sum(oxide_from_metal(el, g) for el, g in (("La", 8.64), ("Ce", 3.10), ("Pr", 0.64), ("Nd", 1.04)))
    liquor_l = reo_kg * 1000.0 / pls_reo_g_l
    return {
        "feed": "NiMH battery leach liquor",
        "reo_kg": reo_kg,
        "pls_reo_g_l_literature": pls_reo_g_l,
        "liquor_l": liquor_l,
        "nickel_in_liquor_kg": liquor_l * 45.8 / 1000.0,
        "double_sulfate": {"temperature_c": 60, "na2so4_kg": charge["na2so4_g"] / 1000.0,
                           "sodium_per_ree": 3.2, "literature_ree_precipitation": 0.99},
        "conversion": "caustic conversion to hydroxide, then redissolve in sulfuric acid",
        "naoh_kg_stoich": charge["rare_earth_mol"] * 3 * 40.0 / 1000.0,
    }


def polishing(reo_kg: float = 1.0) -> dict:
    grade = 0.78  # 69% CeO2 + 8% La2O3 + 1% Nd2O3 in the cited sample
    powder_kg = reo_kg / grade
    ce_mol = metal_moles_from_oxide("Ce", POLISHING_REO_G["Ce"] * reo_kg)
    return {
        "feed": "spent glass-polishing powder",
        "reo_kg": reo_kg,
        "powder_grade_literature_sample": grade,
        "powder_kg": powder_kg,
        "acid_bake": {"temperature_c": 300, "hours": 2, "h2so4_l": powder_kg * 1.0,
                      "literature_recovery": {"La": 0.9939, "Ce": 0.8902}},
        "peroxide_leach": {"temperature_c": 80, "hours": 2, "liquor_l": powder_kg * 40.0,
                           "h2so4_mol_l": 4.0, "h2o2_mol_l": 0.8,
                           "literature_recovery": {"Ce": 0.993, "La": 0.991}},
        "h2o2_redox_minimum_mol": 0.5 * ce_mol,
        "chosen": "acid bake, because the peroxide leach needs 40 times the liquor volume",
    }


def smco(scrap_kg: float = 1.0) -> dict:
    sm_g = SMCO_G["Sm"] * scrap_kg
    co_g = SMCO_G["Co"] * scrap_kg
    sm_mol = sm_g / ATOMIC_WEIGHT["Sm"]
    co_mol = co_g / 58.933
    sm_oxide = oxide_from_metal("Sm", sm_g)
    return {
        "feed": "SmCo5 magnet scrap",
        "scrap_kg": scrap_kg,
        "sm2o3_g": sm_oxide,
        "co3o4_g": co_mol / 3.0 * 240.8,
        "leach": {"h2so4_vol_pct": 10, "temperature_c": 80, "hours": 1, "literature_recovery_min": 0.95},
        "samarium_double_sulfate": {"temperature_c": 80, "na2so4_per_sm": 4.0,
                                    "na2so4_kg": 4.0 * sm_mol * 142.04 / 1000.0,
                                    "literature_precipitation": 0.984},
        "cobalt_oxalate": {"temperature_c": 60, "oxalate_per_co": 1.25,
                           "oxalic_dihydrate_kg": 1.25 * co_mol * OXALIC_DIHYDRATE / 1000.0,
                           "calcine_c": 450, "literature_precipitation": 0.997},
        "cascade_needed": False,
    }


def bauxite_residue(residue_t: float = 1.0) -> dict:
    sc_g = BAUXITE_RESIDUE_MG_KG["Sc"] * residue_t
    extraction = 0.205
    resin = 0.93
    liquor_m3 = 2.36 * residue_t
    leached = sc_g * extraction
    return {
        "feed": "bauxite residue",
        "residue_t": residue_t,
        "sc_contained_g": sc_g,
        "h2so4_kg": 275.0 * residue_t,
        "water_m3": liquor_m3,
        "sc_leached_g": leached,
        "sc_in_liquor_mg_l": leached / liquor_m3,
        "sc_recovered_g": leached * resin,
        "sc2o3_g": oxide_from_metal("Sc", leached * resin),
        "concentrate_g_at_22pct": leached * resin / 0.22,
        "residue_t_per_kg_sc2o3": 1000.0 / (oxide_from_metal("Sc", leached * resin) / residue_t),
        "literature": {"sc_extraction": extraction, "resin_recovery": resin, "concentrate_sc_fraction": 0.22},
    }


def all_secondary() -> dict:
    rows = {"lamp_phosphor": lamp_phosphor(), "nimh": nimh(), "polishing": polishing(),
            "smco": smco(), "bauxite_residue": bauxite_residue()}
    for key, feed in (("lamp_phosphor", LAMP_PHOSPHOR_REO_G), ("nimh", NIMH_REO_G), ("polishing", POLISHING_REO_G)):
        rows[key]["oxalate"] = oxalate_charge(feed)
    return rows
