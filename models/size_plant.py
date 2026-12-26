"""Size the 1 kg rare-earth-oxide batch plant from stated assumptions.

Every grade, settling velocity, and current density in this file is a design
assumption or a literature value named in MANUFACTURING.md. None of them is a
measurement on this plant.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manufacturing" / "design_basis.json"

# Design basis. Grades are assumptions so the machines have a mass to hold.
REO_KG = 1.0
ORE_GRADE = 0.06
CONCENTRATE_GRADE = 0.60
F_C = 96485.3321
CE_G = 491.0
CE_MOLAR_G = 140.116
FARADAYS_PER_MOL_CE = 8.0
CELL_CURRENT_A = 25.0
ANODE_CURRENT_DENSITY_A_M2 = 250.0

# Literature, labeled in MANUFACTURING.md. Not measured here.
BOND_WI_KWH_PER_T = 6.96
F80_UM = 12000.0
P80_UM = 75.0
COLUMN_HETS_M = 0.95  # midpoint of published 0.86-1.06 m Nd/Pr column HETS


def bond_energy_kwh_per_t(wi: float, f80: float, p80: float) -> float:
    return 10.0 * wi * (1.0 / math.sqrt(p80) - 1.0 / math.sqrt(f80))


def mill_speed_rpm(diameter_m: float, fraction_of_critical: float = 0.75) -> dict:
    critical = 42.3 / math.sqrt(diameter_m)
    return {
        "critical_rpm": critical,
        "operating_rpm": critical * fraction_of_critical,
        "fraction_of_critical": fraction_of_critical,
    }


def main() -> None:
    ore_kg = REO_KG / ORE_GRADE
    concentrate_kg = REO_KG / CONCENTRATE_GRADE
    leach_liquid_kg = 8.0 * concentrate_kg
    acid_mol = 1.5 * leach_liquid_kg  # 1.5 mol/L, density taken as 1 kg/L
    acid_kg = acid_mol * 0.09808

    ce_mol = (CE_G / 1000.0) / (CE_MOLAR_G / 1000.0)
    charge_c = FARADAYS_PER_MOL_CE * ce_mol * F_C
    electrolysis_h = charge_c / CELL_CURRENT_A / 3600.0
    anode_area_m2 = CELL_CURRENT_A / ANODE_CURRENT_DENSITY_A_M2

    grind_kwh = bond_energy_kwh_per_t(BOND_WI_KWH_PER_T, F80_UM, P80_UM) * (ore_kg / 1000.0)
    mill_d = 0.30
    mill = mill_speed_rpm(mill_d)
    mill_volume_m3 = math.pi / 4.0 * mill_d**2 * 0.40
    ball_charge_kg = 0.35 * mill_volume_m3 * 4500.0

    # Dirty tank: leach slurry plus 30% headspace. Density near 1.15 kg/L.
    slurry_l = (concentrate_kg + leach_liquid_kg) / 1.15
    tank_working_l = slurry_l
    tank_total_l = slurry_l / 0.70

    # Filter cake: 1.67 kg solids, 25 mm cake, wet cake density 1600 kg/m3.
    cake_m3 = (concentrate_kg * 1.4) / 1600.0
    filter_area_m2 = cake_m3 / 0.025
    filter_diameter_m = math.sqrt(4.0 * filter_area_m2 / math.pi)

    # Mixer-settler replaces the column. One theoretical stage is one mix and one settle.
    # Settling velocity 0.4 mm/s is a design assumption to be measured on the solvent.
    settle_velocity_m_s = 0.0004
    batch_aqueous_m3 = leach_liquid_kg / 1000.0
    settle_time_s = 600.0
    settler_area_m2 = (batch_aqueous_m3 / settle_time_s) / settle_velocity_m_s

    column_height_if_used_m = 33.0 * COLUMN_HETS_M

    heater_kj = leach_liquid_kg * 4.18 * (50.0 - 25.0)
    # Oxalate path, order of magnitude: 2 RE need 3 oxalic acid. 1 kg REO ~ 6 mol RE.
    oxalic_kg = 9.0 * 0.12607

    basis = {
        "status": "design basis from stated assumptions and literature, not plant measurements",
        "batch": {
            "reo_kg": REO_KG,
            "ore_grade_assumption": ORE_GRADE,
            "concentrate_grade_assumption": CONCENTRATE_GRADE,
            "ore_kg": ore_kg,
            "concentrate_kg": concentrate_kg,
            "leach_liquid_to_solid": 8.0,
            "leach_liquid_kg": leach_liquid_kg,
            "sulfuric_acid_mol_per_l": 1.5,
            "sulfuric_acid_kg": acid_kg,
            "oxalic_acid_dihydrate_kg_order": oxalic_kg,
        },
        "comminution": {
            "crusher_gape_mm": 80,
            "crusher_width_mm": 120,
            "crusher_closed_side_mm": 12,
            "nip_angle_deg": 22,
            "mill_inside_diameter_m": mill_d,
            "mill_inside_length_m": 0.40,
            "mill_critical_rpm": mill["critical_rpm"],
            "mill_operating_rpm": mill["operating_rpm"],
            "ball_charge_kg": ball_charge_kg,
            "bond_work_index_kwh_per_t_literature": BOND_WI_KWH_PER_T,
            "grind_energy_kwh": grind_kwh,
            "screen_aperture_um": 75,
            "leach_p80_um": P80_UM,
        },
        "vessels": {
            "dirty_tank_working_l": tank_working_l,
            "dirty_tank_total_l": tank_total_l,
            "dirty_tank_diameter_m": 0.32,
            "dirty_tank_straight_side_m": 0.28,
            "leach_temperature_c": 50,
            "leach_heat_kj": heater_kj,
            "heater_kw": 1.0,
            "filter_area_m2": filter_area_m2,
            "filter_diameter_m": filter_diameter_m,
            "clean_tank_working_l": 20.0,
        },
        "cerium_cell": {
            "cerium_mol": ce_mol,
            "faradays_per_mol": FARADAYS_PER_MOL_CE,
            "charge_c": charge_c,
            "current_a": CELL_CURRENT_A,
            "electrolysis_h": electrolysis_h,
            "anode_area_m2": anode_area_m2,
            "anode_v_vs_she": 1.62,
            "precipitation_pH": 4.8,
            "cell_voltage_v": 2.2,
        },
        "separation": {
            "method": "one mixer-settler, batch countercurrent",
            "stages_heavies": 20,
            "stages_nd": 32,
            "stages_pr": 33,
            "feed_stage_heavies": 9,
            "feed_stage_nd": 19,
            "feed_stage_pr": 19,
            "settler_area_m2": settler_area_m2,
            "settling_velocity_m_s_assumption": settle_velocity_m_s,
            "rejected_column_height_m_at_literature_hets": column_height_if_used_m,
            "literature_hets_m": COLUMN_HETS_M,
        },
        "heat": {
            "calcine_dry_c": 120,
            "calcine_decompose_c": 450,
            "calcine_oxide_c": 900,
            "calcine_hold_h": 2,
            "afterburner_c": 800,
            "hadfield_solution_c": 1050,
            "shaft_austenitize_c": 850,
            "shaft_temper_c": 580,
            "heat_treat_furnace_max_c": 1150,
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(basis, indent=2), encoding="utf-8")
    print(json.dumps(basis, indent=2))


if __name__ == "__main__":
    main()
