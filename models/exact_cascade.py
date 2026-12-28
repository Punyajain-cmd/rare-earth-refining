"""Exact solution of the linear countercurrent cascade in cascade.py.

Each stage i obeys (1 + E) O_i = E O_{i-1} + O_{i+1} + E F_i, where O is the
organic leaving the stage and E is the extraction factor. The system is
tridiagonal, so it is solved directly. cascade.simulate reaches the same
steady state by iteration. This is still a linear-equilibrium model.
"""

from __future__ import annotations

from cascade import _feed_positions, extract_purity_ceiling, extraction_factors, passes, score


def extract_fraction(factor: float, n_stages: int, feed_stage: int) -> float:
    """Fraction of one ion that leaves in the extract."""
    if n_stages < 1 or not 0 <= feed_stage < n_stages:
        raise ValueError("feed stage out of range")
    if factor <= 0.0:
        return 0.0
    # Thomas algorithm on -E O_{i-1} + (1 + E) O_i - O_{i+1} = E F_i
    upper = [0.0] * n_stages
    rhs = [0.0] * n_stages
    diag = 1.0 + factor
    for i in range(n_stages):
        b = factor if i == feed_stage else 0.0
        if i == 0:
            denom = diag
            upper[i] = -1.0 / denom
            rhs[i] = b / denom
        else:
            denom = diag + factor * upper[i - 1]
            upper[i] = -1.0 / denom
            rhs[i] = (b + factor * rhs[i - 1]) / denom
    return min(1.0, max(0.0, rhs[-1]))


def solve(feed: dict[str, float], factors: dict[str, float], n_stages: int, feed_stage: int) -> dict:
    extract: dict[str, float] = {}
    raffinate: dict[str, float] = {}
    for element, grams in feed.items():
        if grams <= 0.0:
            continue
        fraction = extract_fraction(factors[element], n_stages, feed_stage)
        extract[element] = grams * fraction
        raffinate[element] = grams - extract[element]
    return {"extract": extract, "raffinate": raffinate}


def search(
    feed: dict[str, float],
    *,
    beta_per_z: float,
    light_z: float,
    heavy_z: float,
    extract_elements: set[str],
    purity: float = 0.999,
    recovery: float = 0.9997,
    max_stages: int = 64,
    all_feed_positions: bool = False,
) -> dict:
    active = {element: grams for element, grams in feed.items() if grams > 1e-9}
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
        positions = range(1, n_stages - 1) if all_feed_positions else _feed_positions(n_stages)
        for feed_stage in positions:
            result = solve(active, factors, n_stages, feed_stage)
            metrics = score(active, result["extract"], result["raffinate"], extract_elements)
            if passes(metrics, purity, recovery):
                return {
                    "n_stages": n_stages,
                    "feed_stage": feed_stage + 1,
                    "extract_purity_ceiling": ceiling,
                    **result,
                    **metrics,
                }
    return {
        "n_stages": None,
        "feed_stage": None,
        "extract_purity_ceiling": ceiling,
        "reason": f"no cascade within {max_stages} stages",
    }


def polish_raffinate(
    feed: dict[str, float],
    product: str,
    *,
    beta_per_z: float,
    light_z: float,
    heavy_z: float,
    purity: float = 0.999,
    recovery: float = 0.99,
    max_stages: int = 64,
) -> dict:
    """Shortest cascade that leaves `product` pure in the raffinate.

    The extract is a small bleed of the impurity and is recycled. Only the
    raffinate has to meet the purity spec.
    """
    active = {element: grams for element, grams in feed.items() if grams > 1e-9}
    factors = extraction_factors(list(active), beta_per_z, light_z, heavy_z)
    for n_stages in range(2, max_stages + 1):
        for feed_stage in range(n_stages):
            result = solve(active, factors, n_stages, feed_stage)
            raffinate = result["raffinate"]
            total = sum(raffinate.values())
            got = raffinate.get(product, 0.0)
            if total <= 0.0:
                continue
            raff_purity = got / total
            raff_recovery = got / active[product]
            if raff_purity >= purity and raff_recovery >= recovery:
                return {
                    "n_stages": n_stages,
                    "feed_stage": feed_stage + 1,
                    "raffinate_purity": raff_purity,
                    "raffinate_recovery": raff_recovery,
                    "raffinate_g": total,
                    "bleed_g": sum(result["extract"].values()),
                    "raffinate": raffinate,
                    "extract": result["extract"],
                }
    return {"n_stages": None, "feed_stage": None, "reason": f"no polish within {max_stages} stages"}
