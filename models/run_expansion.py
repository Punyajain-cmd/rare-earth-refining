"""Run the expansion models and write their results."""

from __future__ import annotations

import json
from pathlib import Path

import batch_countercurrent
import controls
import economics
import feeds
import metal_routes
import quality
import scale_up
import secondary
import sensitivity
import stoichiometry
import techniques
from element_train import full_train, plan
from flowsheet import magnet_iron_split

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "results" / "expansion.json"

FEEDS = {
    "bastnasite": feeds.BASTNASITE_REO_G,
    "clay": feeds.IONIC_CLAY_REO_G,
    "monazite": feeds.MONAZITE_REO_G,
    "xenotime": feeds.XENOTIME_REO_G,
    "lamp_phosphor": feeds.LAMP_PHOSPHOR_REO_G,
    "nimh": feeds.NIMH_REO_G,
    "polishing": feeds.POLISHING_REO_G,
}


def magnet() -> dict:
    feed = {el: stoichiometry.oxide_from_metal(el, g) for el, g in magnet_iron_split(5.0)["dissolved_ree"].items()}
    tree = plan(feed, minimum_g=2.0)
    return {"beta_per_z": 2.46, "gates": [], "total_stages": tree["stages"], "cuts": tree["cuts"],
            "products": tree["products"], "mass_out_g": sum(p["grams"] for p in tree["products"]),
            "mass_in_g": sum(feed.values())}


def rounded(value):
    if isinstance(value, float):
        return float(f"{value:.6g}")
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [rounded(v) for v in value]
    return value


def build() -> dict:
    trains = {name: full_train(feed) for name, feed in FEEDS.items()}
    trains["magnet"] = magnet()
    lamp = secondary.lamp_phosphor()
    trains["lamp_y_eu_liquor"] = full_train(lamp["y_eu_liquor_g"])
    trains["lamp_residue"] = full_train(lamp["refractory_residue_g"])
    scale = scale_up.scenarios()
    startup = batch_countercurrent.startup_table()
    return rounded({
        "status": "model results on design feeds and literature starting points, not measurements",
        "oxides": stoichiometry.oxide_table(),
        "trains": trains,
        "sensitivity": {
            "beta": sensitivity.beta_sweep(),
            "purity": sensitivity.purity_sweep(),
            "drift": sensitivity.drift(),
            "efficiency": sensitivity.efficiency_table(32),
            "pairs": sensitivity.pair_matrix(),
            "y_ho_dehydration": [sensitivity.binary_cascade("Y", "Ho", 310.0, 10.0, b) for b in (2.0, 3.0, 5.0, 10.0)],
        },
        "batch_countercurrent": startup,
        "techniques": techniques.summary(),
        "secondary": secondary.all_secondary(),
        "metal_routes": metal_routes.all_routes(),
        "magnet_alloy": metal_routes.magnet_alloy(),
        "scale_up": scale,
        "economics": {
            "status": "illustrative prices only, not market quotes",
            "oxide_prices_usd_kg": economics.ILLUSTRATIVE_OXIDE_USD_KG,
            "baskets": {name: economics.basket(t["products"]) for name, t in trains.items()},
            "operating_1kg": economics.operating(scale["plants"][0]),
        },
        "controls": {
            "loops": controls.LOOPS,
            "interlocks": controls.INTERLOCKS,
            "schedule": controls.schedule(scale["cerium_basis_correction"]["oxide_basis"]["hours"],
                                          trains["bastnasite"]["total_stages"]),
            "schedule_full_bank": controls.schedule(scale["cerium_basis_correction"]["oxide_basis"]["hours"],
                                                    trains["bastnasite"]["total_stages"],
                                                    banks=trains["bastnasite"]["total_stages"]),
        },
        "icp_lines": quality.all_lines(),
    })


def main() -> None:
    data = build()
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    for name, train in data["trains"].items():
        print(f"{name}: {train['total_stages']} stages, {len(train['products'])} products")


if __name__ == "__main__":
    main()
