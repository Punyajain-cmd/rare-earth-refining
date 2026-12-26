"""Search the monazite and xenotime cascades and write the phosphate balance.

Thorium is assumed already removed. Masses are model results, not assays.
"""

from __future__ import annotations

import json
from pathlib import Path

from flowsheet import monazite_train, xenotime_train
from opposing import effective_beta


def main() -> None:
    beta = effective_beta()["beta_combined"]
    print("monazite train...")
    monazite = monazite_train(beta)
    print("xenotime train...")
    xenotime = xenotime_train(beta)
    payload = {
        "status": "model balances, not plant assays",
        "beta_per_z": beta,
        "thorium_removed_before_cascade": True,
        "monazite": monazite,
        "xenotime": xenotime,
    }
    out = Path(__file__).resolve().parents[1] / "experiments" / "results" / "phosphate_balance.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("monazite Ce cake", round(monazite["cerium_cake_g"], 1), round(monazite["cerium_cake_purity"], 4))
    print("monazite heavies", monazite["heavies"])
    print("monazite Nd", monazite["neodymium"])
    print("monazite Pr", monazite["praseodymium"])
    print("monazite La", monazite["lanthanum_raffinate_g"], monazite["lanthanum_purity"])
    print("xenotime Ce cake", round(xenotime["cerium_cake_g"], 1), round(xenotime["cerium_cake_purity"], 4))
    print("xenotime heavies", xenotime["heavies"])
    print("xenotime Y cut", xenotime["yttrium_group_cut"])
    print("xenotime Er+", xenotime["erbium_group"])
    print(
        "Y+Ho g",
        round(xenotime["yttrium_holmium_g"], 1),
        "Y fraction",
        round(xenotime["yttrium_holmium_y_fraction"], 4),
    )
    print("Wrote", out)


if __name__ == "__main__":
    main()
