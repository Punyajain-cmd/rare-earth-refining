"""Batch countercurrent simulation for a single mixer-settler.

The plant has one mixer-settler, so a cascade is run as a sequence of
contacts. Each cycle adds one feed portion, moves every organic portion one
stage toward the extract end, and moves every aqueous portion one stage toward
the raffinate end. The output shows how many cycles it takes to approach the
steady cascade. This is the same linear-equilibrium model as cascade.py.
"""

from __future__ import annotations

from exact_cascade import extract_fraction


def run(factor: float, n_stages: int, feed_stage: int, cycles: int = 200) -> dict:
    organic = [0.0] * n_stages
    aqueous = [0.0] * n_stages
    steady = extract_fraction(factor, n_stages, feed_stage)
    share = factor / (1.0 + factor)
    history = []
    settled_at = None
    for cycle in range(1, cycles + 1):
        new_o = [0.0] * n_stages
        new_a = [0.0] * n_stages
        for i in range(n_stages):
            total = (organic[i - 1] if i > 0 else 0.0) + (aqueous[i + 1] if i < n_stages - 1 else 0.0)
            if i == feed_stage:
                total += 1.0
            new_o[i] = total * share
            new_a[i] = total - new_o[i]
        organic, aqueous = new_o, new_a
        out = organic[-1]
        history.append(out)
        if settled_at is None and cycle > n_stages and abs(out - steady) <= 0.01 * max(steady, 1e-3):
            settled_at = cycle
    return {
        "factor": factor,
        "n_stages": n_stages,
        "feed_stage": feed_stage + 1,
        "steady_extract_fraction": steady,
        "cycles_to_1pct": settled_at,
        "contacts_to_1pct": None if settled_at is None else settled_at * n_stages,
        "extract_fraction_at_end": history[-1],
        "holdup_feed_portions": sum(organic[:-1]) + sum(aqueous[1:]),
    }


def bank_hours(contacts: int, n_stages: int, banks: int, minutes_per_contact: float = 10.0) -> float:
    """Hours to run `contacts` stage contacts on `banks` mixer-settlers in parallel."""
    return contacts / banks * minutes_per_contact / 60.0


def startup_table(n_stages: int = 32, feed_stage: int = 18, beta: float = 2.46) -> dict:
    root = beta ** 0.5
    heavy = run(root, n_stages, feed_stage, 3000)
    light = run(1.0 / root, n_stages, feed_stage, 3000)
    contacts = max(heavy["contacts_to_1pct"] or 0, light["contacts_to_1pct"] or 0)
    return {
        "heavy": heavy,
        "light": light,
        "minutes_per_contact_assumption": 10.0,
        "startup_hours": {str(b): bank_hours(contacts, n_stages, b) for b in (1, 4, 8, 16, n_stages)},
    }
