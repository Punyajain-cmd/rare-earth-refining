"""Checks that do not rerun the long cascade search."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "models"))

from cascade import extract_purity_ceiling  # noqa: E402
from feeds import SEPARATION_Z  # noqa: E402
from flowsheet import magnet_iron_split  # noqa: E402


def main() -> None:
    assert SEPARATION_Z["Y"] == SEPARATION_Z["Ho"]
    ceiling = extract_purity_ceiling({"Y": 310.0, "Ho": 10.0}, 67, {"Y"})
    assert abs(ceiling - 310.0 / 320.0) < 1e-9

    polish = magnet_iron_split(5.0)
    assert polish["iron_left_in_liquor_g"] < 0.5
    assert polish["ree_loss_fraction"] < 0.01
    print("closeout checks passed")


if __name__ == "__main__":
    main()
