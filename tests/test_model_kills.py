"""Regression checks for the model kill tests.

Run from the repo root:
    python tests/test_model_kills.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "models"))

from analytics import purity_claim_supported  # noqa: E402
from opposing import effective_beta  # noqa: E402
from valence_gate import cerium_gate, europium_gate  # noqa: E402


def main() -> None:
    three_f = cerium_gate(1.55, 4.4, medium="H2SO4", equivalents=3.0)
    four_f = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    assert not three_f.passed, three_f
    assert four_f.passed and four_f.removal >= 0.95 and four_f.co_loss <= 0.05, four_f

    purged = europium_gate(-0.55, oxygen_exposed=False)
    air = europium_gate(-0.55, oxygen_exposed=True)
    assert purged.passed and purged.side_reduction < 0.01, purged
    assert not air.passed and air.removal == 0.0, air

    strong = effective_beta()
    weak = effective_beta(holdback_level=0.2)
    assert strong["beats_best_single"]
    assert not weak["beats_best_single"]
    assert strong["beta_combined"] > strong["beta_organic"]

    tight = purity_claim_supported(0.999, 0.0004, 0.05, 1e-5)
    loose = purity_claim_supported(0.999, 0.008, 0.10, 1e-5)
    assert tight["supported"] and not loose["supported"]
    print("model kill checks passed")


if __name__ == "__main__":
    main()
