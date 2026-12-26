"""Run the Experiment A checks and the D-T1 / C / D-T4 model kill tests.

Writes experiments/results/model_kill_tests.json. Every number is a model
result under the assumptions printed in that file.
"""

from __future__ import annotations

import json
from pathlib import Path

from analytics import ICP_LINES, purity_claim_supported, valence_split_report
from hydrolysis import impurity_window, summarize_window
from opposing import effective_beta
from valence_gate import (
    cerium_energy_kwh_per_kg_reo,
    cerium_gate,
    europium_gate,
    first_passing,
    sweep_cerium,
    sweep_europium,
)


def _passing_band(rows: list[dict], keys: tuple[str, ...]) -> dict:
    passed = [row for row in rows if row["passed"]]
    if not passed:
        return {"count": 0, "first": None, "span": None}
    span = {}
    for key in keys:
        values = [row[key] for row in passed]
        span[key] = {"min": min(values), "max": max(values)}
    return {"count": len(passed), "first": passed[0], "span": span}


def main() -> None:
    cerium_rows_3f = sweep_cerium(equivalents=3.0)
    cerium_rows = sweep_cerium(equivalents=4.0)
    europium_rows = sweep_europium(oxygen_exposed=False)
    europium_air = sweep_europium(oxygen_exposed=True)
    hydrolysis_rows = impurity_window()
    pr_nd = effective_beta()
    weak_holdback = effective_beta(holdback_level=0.2)

    setpoint_ce_3f = cerium_gate(1.55, 4.4, medium="H2SO4", equivalents=3.0)
    setpoint_ce = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    setpoint_eu = europium_gate(-0.55, oxygen_exposed=False)
    setpoint_eu_air = europium_gate(-0.55, oxygen_exposed=True)
    nitrate = cerium_gate(1.69, 4.2, medium="HNO3", equivalents=8.0)

    assay_ok = purity_claim_supported(0.999, impurity_mass_fraction=0.0004, relative_sd=0.05, limit_of_detection=1e-5)
    assay_fail = purity_claim_supported(0.999, impurity_mass_fraction=0.008, relative_sd=0.10, limit_of_detection=1e-5)
    valence = valence_split_report(0.050, 0.048, 0.0010, 0.00093)

    payload = {
        "status": "model predictions, not laboratory measurements",
        "assumptions": {
            "ce_formal_V": {"H2SO4": 1.44, "HNO3": 1.61, "HClO4": 1.74},
            "eu_formal_V": -0.35,
            "sm_formal_V": -1.56,
            "ce4_precipitation_pH": 2.7,
            "ln3_precipitation_pH": 7.2,
            "oer_onset_V": 1.70,
            "her_kinetic_onset_V": -0.70,
            "charge_equivalents": 3.0,
            "eu_sulfate_ksp": 1.5e-9,
            "sulfate_M": 0.10,
            "organic_log10_slope": 0.230,
            "holdback_log10_slope": -0.180,
        },
        "experiment_A": {
            "icp_lines": list(ICP_LINES),
            "claim_99_9_with_400_ppm_impurity_rsd_5pct": assay_ok,
            "claim_99_9_with_0_8pct_impurity_rsd_10pct": assay_fail,
            "valence_crosscheck_example": valence,
            "kill": "A separation claim is refused when the impurity uncertainty exceeds one third of the purity budget, or when the valence titration does not close against the ICP total.",
        },
        "experiment_C_hydrolysis": {
            "window": summarize_window(hydrolysis_rows),
            "curve": hydrolysis_rows,
            "reading": (
                "Fe and Th share a broad cut near pH 4.6-5.5 that leaves Ln3+ dissolved. "
                "Al only reaches the same spec on a thin edge near pH 5.9-6.1. "
                "Operate Fe/Th and Al as two cuts."
            ),
        },
        "experiment_D1_cerium": {
            "sulfate_3F_fails": {
                "anode_v": 1.55,
                "pH": 4.4,
                "ce_removal": setpoint_ce_3f.removal,
                "nd_loss": setpoint_ce_3f.co_loss,
                "passed": setpoint_ce_3f.passed,
                "notes": setpoint_ce_3f.notes,
                "passing_cells": _passing_band(cerium_rows_3f, ("anode_v", "pH"))["count"],
            },
            "sulfate_setpoint_1_55V_pH_4_2_4F": {
                "ce_removal": setpoint_ce.removal,
                "nd_loss": setpoint_ce.co_loss,
                "passed": setpoint_ce.passed,
                "notes": setpoint_ce.notes,
            },
            "nitrate_setpoint_1_69V_pH_4_2_8F": {
                "ce_removal": nitrate.removal,
                "nd_loss": nitrate.co_loss,
                "passed": nitrate.passed,
                "notes": nitrate.notes,
            },
            "passing_band_sulfate_4F": _passing_band(cerium_rows, ("anode_v", "pH")),
            "energy_kwh_per_kg_reo_50pct_CeO2_stoichiometric_85pct_CE": cerium_energy_kwh_per_kg_reo(),
            "energy_kwh_per_kg_reo_50pct_CeO2_at_4F_and_2_2V": cerium_energy_kwh_per_kg_reo(
                cell_voltage_v=2.2, current_efficiency=0.25
            ),
            "kill_rule": "Fail if Ce removal < 0.95 or Nd loss > 0.05.",
            "design_choice": "Use sulfuric acid. Three faradays miss the 95% bar. Four faradays open a window. Nitric acid sits on the oxygen-evolution edge and needs about eight faradays.",
        },
        "experiment_D1_europium": {
            "setpoint_minus_0_55V_purged": {
                "eu_removal": setpoint_eu.removal,
                "sm_reduction": setpoint_eu.side_reduction,
                "passed": setpoint_eu.passed,
                "notes": setpoint_eu.notes,
            },
            "same_setpoint_air_exposed": {
                "eu_removal": setpoint_eu_air.removal,
                "sm_reduction": setpoint_eu_air.side_reduction,
                "passed": setpoint_eu_air.passed,
                "notes": setpoint_eu_air.notes,
            },
            "passing_band_purged": _passing_band(europium_rows, ("cathode_v",)),
            "passing_band_air": _passing_band(europium_air, ("cathode_v",)),
            "kill_rule": "Fail if Eu removal < 0.90 or Sm reduction > 0.01. Air exposure is an automatic fail.",
        },
        "experiment_D4_pr_nd": {
            "design_holdback": pr_nd,
            "weak_holdback": weak_holdback,
            "kill_rule": "Fail unless combined beta exceeds the better single-ligand beta by at least 15%.",
        },
    }

    out = Path(__file__).resolve().parents[1] / "experiments" / "results" / "model_kill_tests.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    ce_band = payload["experiment_D1_cerium"]["passing_band_sulfate_4F"]
    eu_band = payload["experiment_D1_europium"]["passing_band_purged"]
    print("Ce 3F passed:", setpoint_ce_3f.passed, f"removal={setpoint_ce_3f.removal:.3f}")
    print("Ce 4F passed:", setpoint_ce.passed, f"removal={setpoint_ce.removal:.3f}", f"Nd loss={setpoint_ce.co_loss:.4f}")
    print("Ce passing cells:", ce_band["count"], "span", ce_band["span"])
    print("Nitrate setpoint passed:", nitrate.passed, f"removal={nitrate.removal:.3f}")
    print("Eu purged passed:", setpoint_eu.passed, f"removal={setpoint_eu.removal:.3f}", f"Sm={setpoint_eu.side_reduction:.3e}")
    print("Eu air passed:", setpoint_eu_air.passed, f"removal={setpoint_eu_air.removal:.3f}")
    print("Eu passing potentials:", eu_band["count"], "span", eu_band["span"])
    print("Fe/Th window:", payload["experiment_C_hydrolysis"]["window"])
    print("Pr/Nd beta organic/holdback/combined:", round(pr_nd["beta_organic"], 2), round(pr_nd["beta_holdback_alone"], 2), round(pr_nd["beta_combined"], 2), "beats", pr_nd["beats_best_single"])
    print("Weak holdback beats:", weak_holdback["beats_best_single"], round(weak_holdback["beta_combined"], 2))
    print("99.9% assay supported:", assay_ok["supported"], "| loose assay supported:", assay_fail["supported"])
    print(
        "Ce energy kWh/kg REO stoichiometric / 4F:",
        round(payload["experiment_D1_cerium"]["energy_kwh_per_kg_reo_50pct_CeO2_stoichiometric_85pct_CE"], 3),
        round(payload["experiment_D1_cerium"]["energy_kwh_per_kg_reo_50pct_CeO2_at_4F_and_2_2V"], 3),
    )
    print("Wrote", out)


if __name__ == "__main__":
    main()
