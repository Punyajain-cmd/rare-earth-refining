"""Run the bastnäsite train and the kinetic-cut check. Writes a JSON result."""

from __future__ import annotations

import json
from pathlib import Path

from flowsheet import bastnasite_train, magnet_iron_split
from kinetic import best_short_contact
from opposing import effective_beta


def main() -> None:
    beta = effective_beta()["beta_combined"]
    organic = effective_beta()["beta_organic"]
    print(f"combined beta per Z step {beta:.3f}; organic-only {organic:.3f}")
    print("bastnäsite train at combined beta...")
    combined = bastnasite_train(beta)
    print("bastnäsite train at organic-only beta...")
    organic_train = bastnasite_train(organic)
    kinetic = {
        "Gd/Yb": best_short_contact("Gd", "Yb"),
        "Tb/Dy": best_short_contact("Tb", "Dy"),
    }
    payload = {
        "status": "model balances, not plant assays",
        "bastnasite_combined_beta": combined,
        "bastnasite_organic_beta": {
            "beta_per_z": organic_train["beta_per_z"],
            "neodymium_stages": organic_train["neodymium"].get("n_stages"),
            "praseodymium_stages": organic_train["praseodymium"].get("n_stages"),
            "heavies_stages": organic_train["heavies"].get("n_stages"),
        },
        "magnet_iron_split": magnet_iron_split(),
        "kinetic": kinetic,
    }
    out = Path(__file__).resolve().parents[1] / "experiments" / "results" / "flowsheet_balance.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    nd = combined["neodymium"]
    print("Ce cake purity", round(combined["cerium_cake_purity"], 4), "g", round(combined["cerium_cake_g"], 1))
    print("heavies", combined["heavies"])
    print("Nd", nd)
    print("Pr", combined["praseodymium"])
    print("residual Ce", combined["residual_cerium"])
    print("La purity", combined["lanthanum_purity"])
    print("Nd without heavy cut", combined["nd_cut_without_removing_heavies"])
    print("organic-only Nd stages", organic_train["neodymium"].get("n_stages"))
    print("kinetic", kinetic)
    print("magnet Fe left", payload["magnet_iron_split"]["iron_left_in_liquor_g"])
    print("Wrote", out)


if __name__ == "__main__":
    main()
