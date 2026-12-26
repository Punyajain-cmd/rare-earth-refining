"""D-T3 kinetic cut when two ions share the same equilibrium capacity.

Apparent separation factor is the ratio of amounts loaded. It collapses to 1
at long contact time. That is the kill signature of a kinetic mechanism.
"""

from __future__ import annotations

import math

from ree_data import by_symbol


def loaded_fraction(rate: float, contact_time: float) -> float:
    if rate < 0 or contact_time < 0:
        raise ValueError("rate and contact time must be non-negative")
    return 1.0 - math.exp(-rate * contact_time)


def apparent_beta(rate_heavy: float, rate_light: float, contact_time: float) -> float:
    slow = loaded_fraction(rate_light, contact_time)
    fast = loaded_fraction(rate_heavy, contact_time)
    if slow == 0.0:
        return math.inf
    return fast / slow


def pair_profile(fast: str, slow: str, times: list[float]) -> list[dict]:
    rates = by_symbol()
    k_fast = rates[fast].kex_1e8_s
    k_slow = rates[slow].kex_1e8_s
    if k_fast is None or k_slow is None:
        raise ValueError(f"water-exchange rate missing for {fast}/{slow}")
    rows = []
    for time in times:
        rows.append(
            {
                "time": time,
                "loaded_fast": loaded_fraction(k_fast, time),
                "loaded_slow": loaded_fraction(k_slow, time),
                "apparent_beta": apparent_beta(k_fast, k_slow, time),
            }
        )
    return rows


def best_short_contact(fast: str, slow: str) -> dict:
    """Contact time that loads half of the faster ion."""
    k_fast = by_symbol()[fast].kex_1e8_s
    k_slow = by_symbol()[slow].kex_1e8_s
    half_time = math.log(2.0) / k_fast
    # Long contact loads 99% of the slower ion. A kinetic separation must die there.
    long_time = -math.log(0.01) / k_slow
    beta = apparent_beta(k_fast, k_slow, half_time)
    long_beta = apparent_beta(k_fast, k_slow, long_time)
    return {
        "pair": f"{fast}/{slow}",
        "kex_ratio": k_fast / k_slow,
        "aqua_half_time_s": half_time * 1e-8,
        "apparent_beta_at_half_load": beta,
        "apparent_beta_when_slow_is_99pct": long_beta,
        "kinetic_advantage": beta >= 3.0 and long_beta < 1.05,
        "operable_on_aqua_ions": False,
        "requirement": "A ligand must slow both exchanges by the same large factor into milliseconds or seconds. The aqua-ion half-time is not a contactor setting.",
    }


def ligand_slowdown(fast: str, slow: str, contact_s: float) -> dict:
    """Slowdown, relative to the aqua ion, that puts the fast ion at half-load in contact_s.

    The rate ratio is unchanged, so the apparent beta is unchanged. The ligand
    only moves the clock into a range a contactor can hit.
    """
    if contact_s <= 0.0:
        raise ValueError("contact_s must be positive")
    base = best_short_contact(fast, slow)
    slowdown = contact_s / base["aqua_half_time_s"]
    return {
        "pair": base["pair"],
        "contact_s": contact_s,
        "slowdown_factor": slowdown,
        "apparent_beta": base["apparent_beta_at_half_load"],
        "preserves_rate_ratio": True,
        "operable": base["kinetic_advantage"] and 1e6 <= slowdown <= 1e12,
    }
