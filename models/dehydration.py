"""D-T5 dehydration gate.

A pore that forces an ion to pay a fraction of its hydration-enthalpy gap
produces a separation factor without using the solvent-extraction radius slope.
Yttrium and holmium share that slope in this project. They do not share a
hydration enthalpy, so this gate is the handle that can split them.
"""

from __future__ import annotations

from ree_data import by_symbol
from separation import fenske_min_stages, residual_beta_from_hydration


def hydration_gap_kj(left: str, right: str) -> float:
    table = by_symbol()
    return table[right].hydration_enthalpy_kj - table[left].hydration_enthalpy_kj


def pair_at_fraction(left: str, right: str, sampled_fraction: float) -> dict:
    gap = hydration_gap_kj(left, right)
    beta = residual_beta_from_hydration(gap, sampled_fraction)
    return {
        "pair": f"{left}/{right}",
        "gap_kj": gap,
        "sampled_fraction": sampled_fraction,
        "beta": beta,
        "fenske_stages_99_9": fenske_min_stages(beta) if beta > 1.0 else None,
        "beats_holdback_2_46": beta >= 2.46,
        "short_train": beta >= 5.0,
    }


def fraction_for_beta(left: str, right: str, target_beta: float) -> float:
    """Fraction of the hydration gap that must be sampled to reach target_beta."""
    from separation import kj_from_beta

    gap = abs(hydration_gap_kj(left, right))
    if gap <= 0.0:
        raise ValueError(f"{left}/{right} has no hydration gap")
    needed = kj_from_beta(target_beta) / gap
    if needed > 1.0:
        raise ValueError(f"{left}/{right} cannot reach beta {target_beta} inside one hydration gap")
    return needed


FOCUS_PAIRS = (
    ("Pr", "Nd"),
    ("Tb", "Dy"),
    ("Dy", "Ho"),
    ("Y", "Ho"),
    ("Y", "Dy"),
    ("Y", "Er"),
    ("Sm", "Eu"),
    ("Gd", "Tb"),
)
