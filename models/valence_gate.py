"""D-T1 mixed-feed valence gate.

This is an equilibrium-plus-parasitic-current model. It predicts whether a
potential and pH window can meet the kill tests. It is not a measured experiment.
"""

from __future__ import annotations

from dataclasses import dataclass

from electrochemistry import (
    electrical_energy_kwh,
    faradaic_conversion,
    logistic,
    oxidized_fraction,
    parasitic_efficiency,
    reduced_fraction,
)
from ree_data import CE_FORMAL_POTENTIAL_V, EU_SULFATE_KSP, PRECIPITATION_PH, REDOX


@dataclass(frozen=True)
class GateResult:
    removal: float
    co_loss: float
    side_reduction: float
    passed: bool
    notes: str


def cerium_gate(
    anode_v: float,
    pH: float,
    *,
    medium: str = "H2SO4",
    equivalents: float = 3.0,
    oer_onset_v: float = 1.70,
    oer_width_v: float = 0.04,
    pH_width: float = 0.30,
) -> GateResult:
    """Oxidize Ce3+ and precipitate Ce4+ while Nd3+ stays dissolved."""
    formal = CE_FORMAL_POTENTIAL_V[medium]
    f_eq = oxidized_fraction(anode_v, formal)
    ce_current = parasitic_efficiency(anode_v, oer_onset_v, oer_width_v, anodic=True)
    f_ox = min(f_eq, faradaic_conversion(equivalents, ce_current))
    ce4_ppt = logistic(pH, PRECIPITATION_PH["Ce4+"], pH_width)
    ln_ppt = logistic(pH, PRECIPITATION_PH["Ln3+"], 0.35)
    # Unoxidized Ce3+ only leaves solution in the trivalent hydroxide window.
    removal = f_ox * ce4_ppt + (1.0 - f_ox) * ln_ppt
    nd_loss = ln_ppt
    passed = removal >= 0.95 and nd_loss <= 0.05
    return GateResult(
        removal=removal,
        co_loss=nd_loss,
        side_reduction=0.0,
        passed=passed,
        notes=(
            f"medium={medium} E'={formal:.2f} V f_eq={f_eq:.3f} "
            f"CE={ce_current:.3f} f_ox={f_ox:.3f} Ce4_ppt={ce4_ppt:.3f}"
        ),
    )


def europium_gate(
    cathode_v: float,
    *,
    eu_total_m: float = 1.0e-3,
    sulfate_m: float = 0.10,
    equivalents: float = 3.0,
    her_onset_v: float = -0.70,
    her_width_v: float = 0.05,
    oxygen_exposed: bool = False,
) -> GateResult:
    """Reduce Eu3+ and trap Eu2+ as EuSO4. Sm must stay trivalent."""
    eu_formal = REDOX["Eu3+/Eu2+"]["E_V"]
    sm_formal = REDOX["Sm3+/Sm2+"]["E_V"]
    f_eu_eq = reduced_fraction(cathode_v, eu_formal)
    f_sm_eq = reduced_fraction(cathode_v, sm_formal)
    ce_current = parasitic_efficiency(cathode_v, her_onset_v, her_width_v, anodic=False)
    f_eu = min(f_eu_eq, faradaic_conversion(equivalents, ce_current))
    f_sm = min(f_sm_eq, faradaic_conversion(equivalents, ce_current))
    if oxygen_exposed:
        # Eu2+ is oxidized by air on the lab timescale. The trap then sees no Eu2+.
        f_eu = 0.0
    eu2 = f_eu * eu_total_m
    dissolved_eu2 = min(eu2, EU_SULFATE_KSP / sulfate_m) if sulfate_m > 0 else eu2
    trapped = 0.0 if eu2 == 0 else (eu2 - dissolved_eu2) / eu_total_m
    # Nd stays +3 and soluble as the sulfate. Co-loss is the Sm reduction, reported separately.
    passed = trapped >= 0.90 and f_sm <= 0.01
    return GateResult(
        removal=trapped,
        co_loss=0.0,
        side_reduction=f_sm,
        passed=passed,
        notes=(
            f"E'Eu={eu_formal:.2f} V f_eu_eq={f_eu_eq:.3f} CE={ce_current:.3f} "
            f"f_eu={f_eu:.3f} f_sm={f_sm:.3e} O2={oxygen_exposed}"
        ),
    )


def sweep_cerium(
    *,
    medium: str = "H2SO4",
    equivalents: float = 3.0,
) -> list[dict]:
    rows = []
    anode = 1.30
    while anode <= 1.90 + 1e-9:
        pH = 2.0
        while pH <= 5.0 + 1e-9:
            result = cerium_gate(round(anode, 3), round(pH, 2), medium=medium, equivalents=equivalents)
            rows.append(
                {
                    "anode_v": round(anode, 3),
                    "pH": round(pH, 2),
                    "ce_removal": result.removal,
                    "nd_loss": result.co_loss,
                    "passed": result.passed,
                }
            )
            pH += 0.2
        anode += 0.05
    return rows


def sweep_europium(*, oxygen_exposed: bool = False) -> list[dict]:
    rows = []
    cathode = -0.20
    while cathode >= -1.30 - 1e-9:
        result = europium_gate(round(cathode, 3), oxygen_exposed=oxygen_exposed)
        rows.append(
            {
                "cathode_v": round(cathode, 3),
                "eu_removal": result.removal,
                "sm_reduction": result.side_reduction,
                "passed": result.passed,
            }
        )
        cathode -= 0.05
    return rows


def first_passing(rows: list[dict]) -> dict | None:
    for row in rows:
        if row["passed"]:
            return row
    return None


def cerium_energy_kwh_per_kg_reo(ce_mass_fraction: float = 0.50, cell_voltage_v: float = 2.2, current_efficiency: float = 0.85) -> float:
    """Electrical energy to oxidize the cerium in 1 kg of mixed REO.

    Assumes the cerium assay is reported as CeO2 (172.12 g/mol).
    """
    moles = 1000.0 * ce_mass_fraction / 172.12
    return electrical_energy_kwh(moles, 1, cell_voltage_v, current_efficiency)
