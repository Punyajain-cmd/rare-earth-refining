"""Phosphate feeds and balance limits. Model results, not assays."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "models"))

from feeds import MONAZITE_REO_G, XENOTIME_REO_G  # noqa: E402


def main() -> None:
    assert abs(sum(MONAZITE_REO_G.values()) - 1000.0) < 1e-9
    assert abs(sum(XENOTIME_REO_G.values()) - 1000.0) < 1e-9
    balance = json.loads((ROOT / "experiments" / "results" / "phosphate_balance.json").read_text(encoding="utf-8"))
    monazite = balance["monazite"]
    finish = balance["monazite_finish"]
    xenotime = balance["xenotime"]
    assert monazite["neodymium"]["extract_purity"] > 0.999
    assert monazite["lanthanum_purity"] < 0.99
    assert finish["cerium_left_g"] < 1.0
    assert finish["lanthanum_purity"] > 0.99
    assert finish["lanthanum_purity"] < 0.999
    assert xenotime["yttrium_holmium_not_split"] is True
    assert xenotime["yttrium_holmium_y_fraction"] < 0.97
    assert xenotime["cerium_cake_purity"] < 0.999
    print("phosphate checks passed")


if __name__ == "__main__":
    main()
