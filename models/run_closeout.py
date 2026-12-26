"""Size the clay and magnet trains and write the closeout balance.

Bastnäsite is read back from the existing flowsheet result. It is not searched again.
"""

from __future__ import annotations

import json
from pathlib import Path

from flowsheet import clay_train, magnet_train
from opposing import effective_beta


def main() -> None:
    beta = effective_beta()["beta_combined"]
    print("magnet train...")
    magnet = magnet_train(beta)
    print("clay train...")
    clay = clay_train(beta)
    root = Path(__file__).resolve().parents[1]
    bast = json.loads((root / "experiments" / "results" / "flowsheet_balance.json").read_text(encoding="utf-8"))
    payload = {
        "status": "model balances, not plant assays",
        "beta_per_z": beta,
        "bastnasite_stages": {
            "heavies": bast["bastnasite_combined_beta"]["heavies"].get("n_stages"),
            "neodymium": bast["bastnasite_combined_beta"]["neodymium"].get("n_stages"),
            "praseodymium": bast["bastnasite_combined_beta"]["praseodymium"].get("n_stages"),
            "residual_cerium": bast["bastnasite_combined_beta"]["residual_cerium"].get("n_stages"),
            "organic_neodymium": bast["bastnasite_organic_beta"]["neodymium_stages"],
            "nd_without_heavies_ceiling": bast["bastnasite_combined_beta"]["nd_cut_without_removing_heavies"].get(
                "extract_purity_ceiling"
            ),
        },
        "magnet": magnet,
        "clay": clay,
    }
    out = root / "experiments" / "results" / "closeout_balance.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("magnet Fe left", round(magnet["iron"]["iron_left_in_liquor_g"], 3))
    print("magnet Tb/Dy group", magnet["tb_dy_group"])
    print("magnet Nd", magnet["neodymium"])
    print("magnet Dy from Tb", magnet["dysprosium_from_terbium"])
    print("clay heavies", clay["heavies"])
    print("clay Nd", clay["neodymium"])
    print("clay Pr", clay["praseodymium"])
    print("clay Y cut", clay["yttrium_group_cut"])
    print("clay TbDy", clay["tb_dy"])
    print("clay Er+", clay["erbium_group"])
    print("Y+Ho g", round(clay["yttrium_holmium_g"], 1), "Y fraction", round(clay["yttrium_holmium_y_fraction"], 4))
    print("Wrote", out)


if __name__ == "__main__":
    main()
