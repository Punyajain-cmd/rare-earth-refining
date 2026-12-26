"""Experiment A: what an assay must resolve before a separation claim is allowed.

Line choices follow documented ICP-OES interference practice:
- Nd 401.225 nm overlaps Ce 401.239 nm. Use Nd 406.109 nm in Ce-rich liquor.
- Nd 415.608 nm is the fallback when Eu is the interferent.
- Pr 414.311 nm is the magnet-chain line; 422.535 nm avoids Tb/Nb.
"""

from __future__ import annotations

ICP_LINES = (
    {
        "element": "Ce",
        "primary_nm": 418.660,
        "backup_nm": 413.765,
        "avoid_when": "Zr present near 418.67 nm",
    },
    {
        "element": "Pr",
        "primary_nm": 414.311,
        "backup_nm": 422.535,
        "avoid_when": "Dy or Mo on 414.311; use 422.535 if Tb/Nb is high",
    },
    {
        "element": "Nd",
        "primary_nm": 406.109,
        "backup_nm": 415.608,
        "avoid_when": "Ce-rich liquor: do not use 401.225 nm (Ce 401.239 nm)",
    },
    {
        "element": "Sm",
        "primary_nm": 359.260,
        "backup_nm": 442.434,
        "avoid_when": "Confirm against a second line in Fe-rich magnet liquor",
    },
    {
        "element": "Eu",
        "primary_nm": 381.967,
        "backup_nm": 412.970,
        "avoid_when": "Strong line; check neighbors within 30 pm",
    },
    {
        "element": "Gd",
        "primary_nm": 342.247,
        "backup_nm": 336.223,
        "avoid_when": "Use the backup if the primary sits on a matrix line",
    },
    {
        "element": "Tb",
        "primary_nm": 350.917,
        "backup_nm": 367.635,
        "avoid_when": "Low abundance; ICP-MS if the oxide spec is sub-100 ppm",
    },
    {
        "element": "Dy",
        "primary_nm": 353.170,
        "backup_nm": 364.540,
        "avoid_when": "Confirm in Nd-rich magnet liquor",
    },
    {
        "element": "Y",
        "primary_nm": 371.030,
        "backup_nm": 324.228,
        "avoid_when": "371.030 can sit near Fe; switch if Fe is not yet rejected",
    },
    {
        "element": "Fe",
        "primary_nm": 259.940,
        "backup_nm": 238.204,
        "avoid_when": "Use 238.204 if 259.940 is saturated in magnet liquor",
    },
    {
        "element": "Al",
        "primary_nm": 396.152,
        "backup_nm": 308.215,
        "avoid_when": "396.152 is sensitive and easy to contaminate",
    },
    {
        "element": "Th",
        "primary_nm": 283.730,
        "backup_nm": 401.913,
        "avoid_when": "Prefer ICP-MS below 1 mg/L",
    },
)


def purity_claim_supported(
    target_purity: float,
    impurity_mass_fraction: float,
    relative_sd: float,
    limit_of_detection: float,
) -> dict:
    """A purity claim needs the impurity uncertainty below one third of the impurity budget.

    target_purity 0.999 means the allowed impurity budget is 0.001 mass fraction.
    """
    if not 0.5 < target_purity < 1.0:
        raise ValueError("target_purity must be between 0.5 and 1")
    budget = 1.0 - target_purity
    if impurity_mass_fraction < limit_of_detection:
        return {
            "supported": False,
            "reason": "impurity is below the detection limit",
            "budget": budget,
            "uncertainty": None,
        }
    uncertainty = impurity_mass_fraction * relative_sd
    supported = uncertainty <= budget / 3.0
    return {
        "supported": supported,
        "reason": "uncertainty inside budget" if supported else "uncertainty larger than one third of the purity budget",
        "budget": budget,
        "uncertainty": uncertainty,
    }


def valence_split_report(total_ce_mol: float, ce4_by_titration_mol: float, total_eu_mol: float, eu2_trapped_mol: float) -> dict:
    """Cross-check ICP totals against a valence-specific measurement.

    Ce4+ is titrated with Fe2+. Eu2+ is the sulfate-trapped fraction.
    """
    if total_ce_mol < 0 or total_eu_mol < 0:
        raise ValueError("totals must be non-negative")
    ce_fraction = 0.0 if total_ce_mol == 0 else ce4_by_titration_mol / total_ce_mol
    eu_fraction = 0.0 if total_eu_mol == 0 else eu2_trapped_mol / total_eu_mol
    return {
        "ce4_of_total_ce": ce_fraction,
        "eu2_of_total_eu": eu_fraction,
        "ce_valence_closed": 0.0 <= ce4_by_titration_mol <= total_ce_mol * 1.02,
        "eu_valence_closed": 0.0 <= eu2_trapped_mol <= total_eu_mol * 1.02,
    }
