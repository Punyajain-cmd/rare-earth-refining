"""Size the clay, magnet, phosphate, metal, and waste batches.

Grades, liquor ratios, and reagent ratios are design assumptions or literature
starting points named in the line documents. None of them is a plant measurement.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manufacturing" / "line_basis.json"

F_C = 96485.3321
CELL_CURRENT_A = 25.0

# Molar masses, g/mol.
ND2O3 = 336.482
NH4HF2 = 57.043
CA = 40.078
CACL2 = 110.984
ND = 144.242
H2SO4 = 98.079
NAOH = 39.997
MGSO4 = 120.366


def cerium_hours(cerium_g: float, faradays: float = 8.0) -> dict:
    mol = cerium_g / 140.116
    charge_c = faradays * mol * F_C
    return {
        "cerium_g": cerium_g,
        "cerium_mol": mol,
        "faradays_per_mol": faradays,
        "current_a": CELL_CURRENT_A,
        "electrolysis_h": charge_c / CELL_CURRENT_A / 3600.0,
    }


def main() -> None:
    clay_kg = 1.0 / 0.001
    clay_l_s = 3.0
    clay_liquor_kg = clay_kg * clay_l_s
    mgso4_wt = 0.03
    clay_campaign_kg = 100.0
    clay_campaign_liquor_l = clay_campaign_kg * clay_l_s

    magnet_kg = 1.0
    magnet_liquor_l = 15.0
    magnet_acid_mol_l = 1.0
    magnet_acid_kg = magnet_liquor_l * magnet_acid_mol_l * H2SO4 / 1000.0

    monazite_reo_grade = 0.55
    monazite_tho2 = 0.06
    monazite_kg = 1.0 / monazite_reo_grade
    monazite_naoh_ratio = 1.5
    monazite_naoh_kg = monazite_kg * monazite_naoh_ratio
    monazite_naoh_solution_kg = monazite_naoh_kg / 0.45

    xenotime_reo_grade = 0.50
    xenotime_tho2 = 0.01
    xenotime_kg = 1.0 / xenotime_reo_grade
    xenotime_naoh_kg = xenotime_kg * monazite_naoh_ratio
    xenotime_naoh_solution_kg = xenotime_naoh_kg / 0.45

    nd_oxide_g = 120.0
    nd_oxide_mol = (nd_oxide_g / 1000.0) / (ND2O3 / 1000.0)
    nh4hf2_mol = 3.5 * nd_oxide_mol
    ndf3_mol = 2.0 * nd_oxide_mol
    calcium_mol = 1.5 * ndf3_mol * 1.1
    cacl2_mol = 2.0 * ndf3_mol

    bastnasite_concentrate_kg = 1.0 / 0.60
    fluoride_fraction = 0.08
    fluoride_kg = bastnasite_concentrate_kg * fluoride_fraction
    caf2_kg = fluoride_kg * (78.074 / 37.997)

    basis = {
        "status": "design basis from stated assumptions and literature, not plant measurements",
        "clay": {
            "reo_kg": 1.0,
            "grade_assumption": 0.001,
            "clay_kg": clay_kg,
            "bulk_density_kg_m3_assumption": 1200.0,
            "bed_m3": clay_kg / 1200.0,
            "mgso4_wt_fraction_literature": mgso4_wt,
            "liquid_to_solid_literature": clay_l_s,
            "liquor_kg": clay_liquor_kg,
            "mgso4_kg": clay_liquor_kg * mgso4_wt,
            "campaign_clay_kg": clay_campaign_kg,
            "campaign_liquor_l": clay_campaign_liquor_l,
            "campaigns": clay_kg / clay_campaign_kg,
            "liquor_tank_working_l": 400.0,
            "cerium": cerium_hours(10.0),
            "europium_g": 10.0,
            "europium_mol": 10.0 / 151.964,
            "europium_faradays": 3.0,
        },
        "magnet": {
            "scrap_kg": magnet_kg,
            "acid_mol_per_l_literature": magnet_acid_mol_l,
            "liquid_ml_per_g_literature": 15.0,
            "liquor_l": magnet_liquor_l,
            "sulfuric_acid_kg": magnet_acid_kg,
            "iron_polish_pH": 5.0,
            "iron_cake_g_model": 659.7,
        },
        "monazite": {
            "reo_kg": 1.0,
            "concentrate_reo_grade_assumption": monazite_reo_grade,
            "concentrate_kg": monazite_kg,
            "tho2_fraction_assumption": monazite_tho2,
            "tho2_kg_assumption": monazite_kg * monazite_tho2,
            "grind_um_literature": 45.0,
            "naoh_wt_fraction_literature": 0.45,
            "naoh_to_sand_literature": monazite_naoh_ratio,
            "crack_temperature_c_literature": 140.0,
            "crack_hold_h_literature": 2.0,
            "naoh_kg": monazite_naoh_kg,
            "naoh_solution_kg": monazite_naoh_solution_kg,
            "wash_temperature_c_literature": 80.0,
            "hydroxide_dissolution_acid": "H2SO4",
            "cerium": cerium_hours(470.0),
        },
        "xenotime": {
            "reo_kg": 1.0,
            "concentrate_reo_grade_assumption": xenotime_reo_grade,
            "concentrate_kg": xenotime_kg,
            "tho2_fraction_assumption": xenotime_tho2,
            "tho2_kg_assumption": xenotime_kg * xenotime_tho2,
            "same_crack_as_monazite": True,
            "naoh_kg": xenotime_naoh_kg,
            "naoh_solution_kg": xenotime_naoh_solution_kg,
            "cerium": cerium_hours(40.0),
        },
        "metal_nd_from_bastnasite": {
            "nd2o3_g": nd_oxide_g,
            "nd2o3_mol": nd_oxide_mol,
            "nh4hf2_mol_per_mol_oxide_literature": 3.5,
            "nh4hf2_g": nh4hf2_mol * NH4HF2,
            "ndf3_mol": ndf3_mol,
            "calcium_stoich_mol_per_mol_ndf3": 1.5,
            "calcium_excess_design": 1.1,
            "calcium_g": calcium_mol * CA,
            "cacl2_mol_per_mol_ndf3_design": 2.0,
            "cacl2_g": cacl2_mol * CACL2,
            "reduction_c": 850.0,
            "first_hold_min_literature": 50.0,
            "metal_nd_g_if_complete": ndf3_mol * ND,
        },
        "waste_bastnasite": {
            "tailings_kg_on_grade_assumptions": (1.0 / 0.06) - bastnasite_concentrate_kg,
            "fluoride_fraction_assumption": fluoride_fraction,
            "caf2_kg_if_all_fluoride_sunk": caf2_kg,
            "oxalate_mother_liquor": "returned",
            "scrubber_brine": "held for fluoride assay before discharge",
        },
    }
    OUT.write_text(json.dumps(basis, indent=2), encoding="utf-8")
    print(json.dumps(basis, indent=2))


if __name__ == "__main__":
    main()
