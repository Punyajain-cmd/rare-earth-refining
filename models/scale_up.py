"""Scale the bastnäsite plant from the 1 kg batch to larger daily throughputs.

Every efficiency, residence time, and heat capacity here is a design
assumption. Cerium moles are computed on the CeO2 basis, which corrects the
metal-mass basis used in size_plant.py and size_lines.py.
"""

from __future__ import annotations

import math

from feeds import BASTNASITE_REO_G
from size_plant import BOND_WI_KWH_PER_T, F80_UM, P80_UM, bond_energy_kwh_per_t, mill_speed_rpm
from stoichiometry import H2SO4, metal_moles_from_oxide, oxalate_charge, stream_moles

F_C = 96485.3321


def cerium_cell(ceo2_g: float, faradays: float = 8.0, current_a: float = 25.0, cell_v: float = 2.2) -> dict:
    moles = metal_moles_from_oxide("Ce", ceo2_g)
    charge = faradays * moles * F_C
    return {
        "ceo2_g": ceo2_g,
        "cerium_mol": moles,
        "faradays": faradays,
        "current_a": current_a,
        "hours": charge / current_a / 3600.0,
        "energy_kwh": charge * cell_v / 3.6e6,
        "anode_area_m2": current_a / 250.0,
    }


def vessel(working_l: float, headspace: float = 0.3, height_to_diameter: float = 1.0) -> dict:
    total_m3 = working_l / 1000.0 / (1.0 - headspace)
    diameter = (4.0 * total_m3 / (math.pi * height_to_diameter)) ** (1.0 / 3.0)
    return {"working_l": working_l, "total_l": total_m3 * 1000.0, "diameter_m": diameter,
            "height_m": diameter * height_to_diameter}


def plant(reo_kg_per_day: float, stages: int = 93, stage_efficiency: float = 0.8) -> dict:
    s = reo_kg_per_day
    ore = s / 0.06
    concentrate = s / 0.60
    leach_l = 8.0 * concentrate
    acid_kg = 1.5 * leach_l * H2SO4 / 1000.0
    stream = {el: g * s for el, g in BASTNASITE_REO_G.items()}
    oxalate = oxalate_charge(stream)

    # Cerium cell sized to finish the day's charge in 20 h.
    ceo2 = BASTNASITE_REO_G["Ce"] * s
    charge_c = 8.0 * metal_moles_from_oxide("Ce", ceo2) * F_C
    current = charge_c / (20.0 * 3600.0)
    cell = cerium_cell(ceo2, current_a=current)

    # Mill: 35% ball charge, 4 h residence assumption, 1.2 t/m3 ore bulk.
    mill_volume = ore / 1200.0 * (4.0 / 24.0) / 0.3
    mill_d = max(0.3, (4.0 * mill_volume / (math.pi * 1.3)) ** (1.0 / 3.0))

    # Mixer-settler bank: aqueous flow over 20 h, O/A = 1 assumption.
    aqueous_m3_s = leach_l / 1000.0 / (20.0 * 3600.0)
    total_flow = 2.0 * aqueous_m3_s
    mixer_m3 = total_flow * 180.0
    settler_m2 = total_flow / 0.0004
    actual_stages = math.ceil(stages / stage_efficiency)

    grind = bond_energy_kwh_per_t(BOND_WI_KWH_PER_T, F80_UM, P80_UM) * ore / 1000.0
    leach_heat = leach_l * 4.18 * 25.0 / 3600.0
    # Calcine: heat 2.5 kg oxalate cake per kg REO to 900 °C at 1 kJ/kg/K, 40% furnace efficiency.
    calcine = 2.5 * s * 1.0 * 875.0 / 3600.0 / 0.4
    mixing = actual_stages * mixer_m3 * 1.0 * 20.0  # 1 kW/m3 mixing power assumption
    energy = {"grinding": grind, "leach_heating": leach_heat, "cerium_cell": cell["energy_kwh"],
              "calcination": calcine, "mixer_settlers": mixing}

    # Neutralize the free acid left after leaching with lime.
    free_acid_mol = 1.5 * leach_l - 1.5 * stream_moles(stream)
    lime_kg = max(free_acid_mol, 0.0) * 74.09 / 1000.0

    return {
        "reo_kg_per_day": s,
        "ore_kg_per_day": ore,
        "concentrate_kg_per_day": concentrate,
        "leach_liquor_l_per_day": leach_l,
        "h2so4_kg_per_day": acid_kg,
        "oxalic_dihydrate_kg_per_day": oxalate["oxalic_dihydrate_charge_g"] / 1000.0,
        "lime_kg_per_day": lime_kg,
        "gypsum_kg_per_day": max(free_acid_mol, 0.0) * 172.17 / 1000.0,
        "mill": {"diameter_m": mill_d, "rpm": mill_speed_rpm(mill_d)["operating_rpm"]},
        "leach_tank": vessel((leach_l + concentrate) / 1.15 / 4.0),
        "cerium_cell": cell,
        "mixer_settler": {"theoretical_stages": stages, "efficiency_assumption": stage_efficiency,
                          "actual_stages": actual_stages, "mixer_l": mixer_m3 * 1000.0,
                          "settler_m2": settler_m2, "bank_floor_m2": settler_m2 * actual_stages * 1.3},
        "energy_kwh_per_day": energy,
        "energy_kwh_per_kg_reo": sum(energy.values()) / s,
        "co_from_calcine_kg_per_day": oxalate["co_released_mol"] * 28.01 / 1000.0,
    }


def water_balance(reo_kg: float = 1.0, recycle: float = 0.8) -> dict:
    leach = 8.0 * reo_kg / 0.60
    wash = 0.5 * leach
    scrub = 0.5 * leach
    gross = leach + wash + scrub
    return {"leach_l": leach, "wash_l": wash, "scrub_l": scrub, "gross_l": gross,
            "recycle_assumption": recycle, "fresh_l": gross * (1.0 - recycle)}


def scenarios() -> dict:
    return {
        "status": "design scenarios from stated assumptions, not plant measurements",
        "cerium_basis_correction": {
            "old_metal_basis_mol": 491.0 / 140.116,
            "oxide_basis": cerium_cell(491.0),
        },
        "plants": [plant(x) for x in (1, 10, 100, 1000)],
        "water": water_balance(),
    }
