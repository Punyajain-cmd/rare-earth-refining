"""Nernst, charge, and parasitic-reaction helpers for aqueous rare-earth gates."""

from __future__ import annotations

import math

from ree_data import R_J, T_REF_K

F_C = 96485.3321  # C mol^-1


def nernst_ratio(potential_v: float, formal_v: float, temperature_k: float = T_REF_K) -> float:
    """Equilibrium [oxidized]/[reduced] for a one-electron couple."""
    return math.exp((potential_v - formal_v) * F_C / (R_J * temperature_k))


def oxidized_fraction(potential_v: float, formal_v: float, temperature_k: float = T_REF_K) -> float:
    ratio = nernst_ratio(potential_v, formal_v, temperature_k)
    return ratio / (1.0 + ratio)


def reduced_fraction(potential_v: float, formal_v: float, temperature_k: float = T_REF_K) -> float:
    return 1.0 - oxidized_fraction(potential_v, formal_v, temperature_k)


def logistic(value: float, midpoint: float, width: float) -> float:
    if width <= 0:
        raise ValueError("width must be positive")
    return 1.0 / (1.0 + math.exp(-(value - midpoint) / width))


def faradaic_conversion(equivalents: float, current_efficiency: float) -> float:
    """Fraction converted when `equivalents` of charge are passed at a given CE.

    First-order approach to complete conversion. Parasitic current does not
    convert the target ion.
    """
    if equivalents < 0 or not 0.0 <= current_efficiency <= 1.0:
        raise ValueError("equivalents >= 0 and current efficiency in [0, 1]")
    useful = equivalents * current_efficiency
    if useful == 0:
        return 0.0
    return 1.0 - math.exp(-useful)


def parasitic_efficiency(potential_v: float, onset_v: float, width_v: float, *, anodic: bool) -> float:
    """Share of current that still does the desired reaction.

    Anodic: efficiency falls once the potential climbs past the parasitic onset.
    Cathodic: efficiency falls once the potential drops below the parasitic onset.
    """
    if width_v <= 0:
        raise ValueError("width_v must be positive")
    if anodic:
        return 1.0 / (1.0 + math.exp((potential_v - onset_v) / width_v))
    return 1.0 / (1.0 + math.exp((onset_v - potential_v) / width_v))


def electrical_energy_kwh(moles: float, electrons: int, cell_voltage_v: float, current_efficiency: float) -> float:
    if moles < 0 or electrons <= 0 or cell_voltage_v < 0 or current_efficiency <= 0:
        raise ValueError("invalid electrolysis inputs")
    joules = moles * electrons * F_C * cell_voltage_v / current_efficiency
    return joules / 3.6e6
