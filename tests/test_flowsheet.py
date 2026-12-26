"""Fast checks for the cascade, the purity ceiling, and the kinetic cut.

The full bastnäsite search is slow. This file checks the mechanisms that search uses.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "models"))

from cascade import extract_purity_ceiling, simulate, extraction_factors, score  # noqa: E402
from kinetic import best_short_contact  # noqa: E402
from flowsheet import cerium_split  # noqa: E402
from feeds import BASTNASITE_REO_G  # noqa: E402


def main() -> None:
    feed = {"La": 332.0, "Pr": 43.0, "Nd": 120.0, "Sm": 8.0}
    ceiling = extract_purity_ceiling(feed, heavy_z=60, extract_elements={"Nd"})
    assert abs(ceiling - 120.0 / 128.0) < 1e-9, ceiling
    assert ceiling < 0.999

    factors = extraction_factors(list(feed), 2.46, 59, 60)
    result = simulate(feed, factors, 8, 3)
    assert abs(sum(result["extract"].values()) + sum(result["raffinate"].values()) - sum(feed.values())) < 1e-6
    metrics = score(feed, result["extract"], result["raffinate"], {"Nd", "Sm"})
    assert metrics["extract_recovery"] > 0.5

    cake, filtrate = cerium_split(BASTNASITE_REO_G, 0.973, 0.0002)
    assert abs(sum(cake.values()) + sum(filtrate.values()) - sum(BASTNASITE_REO_G.values())) < 1e-6
    assert cake["Ce"] > filtrate["Ce"]

    gadolinium = best_short_contact("Gd", "Yb")
    terbium = best_short_contact("Tb", "Dy")
    assert gadolinium["kinetic_advantage"]
    assert gadolinium["apparent_beta_at_half_load"] > 10
    assert gadolinium["apparent_beta_when_slow_is_99pct"] < 1.05
    assert not gadolinium["operable_on_aqua_ions"]
    assert not terbium["kinetic_advantage"]
    assert terbium["apparent_beta_at_half_load"] < 1.5
    print("flowsheet checks passed")


if __name__ == "__main__":
    main()
