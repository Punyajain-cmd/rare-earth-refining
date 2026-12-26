"""Stage C pH windows from hydrolysis midpoints.

Midpoints are design values, not fitted solubility products. The question is
whether Fe and Th can drop before the rare-earth group, and whether Al shares
that window.
"""

from __future__ import annotations

from electrochemistry import logistic
from ree_data import PRECIPITATION_PH


def precipitated(pH: float, ion: str, width: float = 0.35) -> float:
    return logistic(pH, PRECIPITATION_PH[ion], width)


def impurity_window(pH_start: float = 1.5, pH_end: float = 8.0, step: float = 0.1) -> list[dict]:
    rows = []
    pH = pH_start
    while pH <= pH_end + 1e-9:
        fe = precipitated(pH, "Fe3+")
        th = precipitated(pH, "Th4+")
        al = precipitated(pH, "Al3+")
        ln = precipitated(pH, "Ln3+")
        rows.append(
            {
                "pH": round(pH, 2),
                "Fe": fe,
                "Th": th,
                "Al": al,
                "Ln": ln,
                "fe_th_cut": fe >= 0.95 and th >= 0.95 and ln <= 0.05,
                "al_cut_without_ln": al >= 0.95 and ln <= 0.05,
            }
        )
        pH += step
    return rows


def summarize_window(rows: list[dict]) -> dict:
    fe_th = [row["pH"] for row in rows if row["fe_th_cut"]]
    al = [row["pH"] for row in rows if row["al_cut_without_ln"]]
    return {
        "fe_th_pH_min": min(fe_th) if fe_th else None,
        "fe_th_pH_max": max(fe_th) if fe_th else None,
        "al_pH_min": min(al) if al else None,
        "al_pH_max": max(al) if al else None,
        "single_cut_rejects_fe_th_and_al": bool(fe_th and al and max(fe_th) >= min(al) and min(fe_th) <= max(al)),
    }
