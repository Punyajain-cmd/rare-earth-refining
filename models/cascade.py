"""Steady countercurrent cascade with constant extraction factors.

Fresh organic enters the raffinate end. Fresh aqueous scrub enters the extract
end. Feed enters one stage. This is fractional extraction, not a single contact.
Extraction factors are constant, so the result is a linear-equilibrium model,
not a measured mixer-settler profile.
"""

from __future__ import annotations

import math

from feeds import SEPARATION_Z


def extraction_factors(elements: list[str], beta_per_z: float, light_z: float, heavy_z: float) -> dict[str, float]:
    """E = 1 on the midpoint between the light and heavy side of a cut.

    beta_per_z is the separation factor for one atomic-number step.
    """
    if beta_per_z <= 1.0:
        raise ValueError("beta_per_z must be > 1")
    mid = 0.5 * (light_z + heavy_z)
    factors = {}
    for element in elements:
        factors[element] = beta_per_z ** (SEPARATION_Z[element] - mid)
    return factors


def simulate(
    feed: dict[str, float],
    factors: dict[str, float],
    n_stages: int,
    feed_stage: int,
    *,
    tol: float = 1e-9,
    max_iter: int = 8000,
) -> dict:
    if n_stages < 1:
        raise ValueError("n_stages must be positive")
    if not 0 <= feed_stage < n_stages:
        raise ValueError("feed_stage out of range")
    elements = [element for element, grams in feed.items() if grams > 0.0]
    aqueous = [{element: 0.0 for element in elements} for _ in range(n_stages)]
    organic = [{element: 0.0 for element in elements} for _ in range(n_stages)]
    for _ in range(max_iter):
        delta = 0.0
        for stage in range(n_stages):
            for element in elements:
                inlet_organic = 0.0 if stage == 0 else organic[stage - 1][element]
                inlet_aqueous = 0.0 if stage == n_stages - 1 else aqueous[stage + 1][element]
                added = feed[element] if stage == feed_stage else 0.0
                total = inlet_organic + inlet_aqueous + added
                factor = factors[element]
                new_organic = total * factor / (1.0 + factor)
                new_aqueous = total - new_organic
                delta = max(delta, abs(new_organic - organic[stage][element]), abs(new_aqueous - aqueous[stage][element]))
                organic[stage][element] = new_organic
                aqueous[stage][element] = new_aqueous
        if delta < tol:
            break
    else:
        raise RuntimeError(f"cascade did not converge in {max_iter} iterations")
    return {
        "extract": dict(organic[-1]),
        "raffinate": dict(aqueous[0]),
        "iterations": _ + 1,
    }


def _fraction(part: float, whole: float) -> float:
    if whole <= 0.0:
        return 1.0
    return part / whole


def score(feed: dict[str, float], extract: dict[str, float], raffinate: dict[str, float], extract_elements: set[str]) -> dict:
    feed_extract = sum(feed.get(element, 0.0) for element in extract_elements)
    feed_raffinate = sum(grams for element, grams in feed.items() if element not in extract_elements and grams > 0.0)
    got_extract = sum(extract.get(element, 0.0) for element in extract_elements)
    got_raffinate = sum(grams for element, grams in raffinate.items() if element not in extract_elements)
    extract_total = sum(extract.values())
    raffinate_total = sum(raffinate.values())
    return {
        "extract_purity": _fraction(got_extract, extract_total),
        "raffinate_purity": _fraction(got_raffinate, raffinate_total),
        "extract_recovery": _fraction(got_extract, feed_extract),
        "raffinate_recovery": _fraction(got_raffinate, feed_raffinate),
        "extract_g": extract_total,
        "raffinate_g": raffinate_total,
    }


def passes(metrics: dict, purity: float, recovery: float) -> bool:
    return (
        metrics["extract_purity"] >= purity
        and metrics["raffinate_purity"] >= purity
        and metrics["extract_recovery"] >= recovery
        and metrics["raffinate_recovery"] >= recovery
    )


def _feed_positions(n_stages: int) -> list[int]:
    raw = (n_stages // 3, n_stages // 2 - 2, n_stages // 2, n_stages // 2 + 2, (2 * n_stages) // 3)
    positions = []
    for position in raw:
        clipped = min(max(position, 1), n_stages - 2)
        if clipped not in positions:
            positions.append(clipped)
    return positions


def extract_purity_ceiling(feed: dict[str, float], heavy_z: float, extract_elements: set[str]) -> float:
    """Best extract purity if every ion at or above heavy_z reports to the extract.

    Heavier neighbors ride with the target. No stage count removes them.
    """
    riding = sum(
        grams
        for element, grams in feed.items()
        if grams > 0.0 and SEPARATION_Z[element] >= heavy_z
    )
    target = sum(feed.get(element, 0.0) for element in extract_elements)
    if riding <= 0.0:
        return 1.0
    return target / riding


def smallest_cascade(
    feed: dict[str, float],
    *,
    beta_per_z: float,
    light_z: float,
    heavy_z: float,
    extract_elements: set[str],
    purity: float = 0.999,
    recovery: float = 0.99,
    max_stages: int = 64,
) -> dict:
    """Smallest stage count, among a few feed locations, that meets both specs."""
    active = {element: grams for element, grams in feed.items() if grams > 0.0}
    ceiling = extract_purity_ceiling(active, heavy_z, extract_elements)
    if ceiling < purity:
        return {
            "n_stages": None,
            "feed_stage": None,
            "extract_purity_ceiling": ceiling,
            "reason": "heavier ions that extract with the target cap the purity",
        }
    factors = extraction_factors(list(active), beta_per_z, light_z, heavy_z)
    for n_stages in range(4, max_stages + 1):
        for feed_stage in _feed_positions(n_stages):
            result = simulate(active, factors, n_stages, feed_stage)
            metrics = score(active, result["extract"], result["raffinate"], extract_elements)
            if passes(metrics, purity, recovery):
                return {
                    "n_stages": n_stages,
                    "feed_stage": feed_stage + 1,
                    "extract_purity_ceiling": ceiling,
                    "extract": result["extract"],
                    "raffinate": result["raffinate"],
                    **metrics,
                }
    return {
        "n_stages": None,
        "feed_stage": None,
        "extract_purity_ceiling": ceiling,
        "reason": f"no cascade within {max_stages} stages",
    }


def beta_from_pair(light: str, heavy: str, beta_per_z: float) -> float:
    steps = SEPARATION_Z[heavy] - SEPARATION_Z[light]
    return beta_per_z ** steps


def fenske_pair(beta: float, purity: float = 0.999) -> float:
    enrichment = (purity / (1.0 - purity)) ** 2
    return math.log(enrichment) / math.log(beta)
