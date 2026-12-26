"""Locks the dehydration, ligand-clock, and cerium-finish targets."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "models"))

from cerium_finish import search_finish  # noqa: E402
from dehydration import fraction_for_beta, pair_at_fraction  # noqa: E402
from kinetic import ligand_slowdown  # noqa: E402


def main() -> None:
    y_ho = pair_at_fraction("Y", "Ho", 0.08)
    tb_dy = pair_at_fraction("Tb", "Dy", 0.08)
    assert y_ho["beta"] > 2.46
    assert tb_dy["beta"] < 1.5
    assert fraction_for_beta("Dy", "Ho", 5.0) < 0.08
    assert fraction_for_beta("Tb", "Dy", 5.0) > 0.4

    gadolinium = ligand_slowdown("Gd", "Yb", 1.0)
    terbium = ligand_slowdown("Tb", "Dy", 1.0)
    assert gadolinium["operable"] and gadolinium["slowdown_factor"] > 1e9
    assert not terbium["operable"]
    assert terbium["apparent_beta"] < 1.5

    finish = search_finish()
    chosen = finish["chosen"]
    assert chosen is not None
    assert chosen["cerium_left_g"] < 1.0
    assert chosen["nd_loss"] <= 0.005
    assert chosen["equivalents"] == 8
    print("idea checks passed")


if __name__ == "__main__":
    main()
