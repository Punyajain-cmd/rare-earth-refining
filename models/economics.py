"""Scenario calculator for product value and reagent cost.

The prices below are illustrative inputs for exploring the model. They are not
market quotes. Replace them with real quotes before using any result.
"""

from __future__ import annotations

ILLUSTRATIVE_OXIDE_USD_KG = {
    "La": 1.0, "Ce": 1.0, "Pr": 60.0, "Nd": 60.0, "Sm": 2.0, "Eu": 30.0, "Gd": 30.0,
    "Tb": 1000.0, "Dy": 250.0, "Ho": 60.0, "Y": 8.0, "Er": 40.0, "Tm": 100.0,
    "Yb": 15.0, "Lu": 800.0, "Sc": 800.0,
}
ILLUSTRATIVE_REAGENT_USD_KG = {"h2so4": 0.15, "oxalic": 1.0, "lime": 0.15, "naoh": 0.5, "na2so4": 0.15}
ILLUSTRATIVE_POWER_USD_KWH = 0.10


def basket(products: list[dict], prices: dict[str, float] = ILLUSTRATIVE_OXIDE_USD_KG,
           minimum_purity: float = 0.99) -> dict:
    """Value of the products that meet `minimum_purity`. Others count as zero."""
    rows = []
    for p in products:
        if p.get("recycle"):
            continue
        price = prices.get(p["main"], 0.0) if p["purity"] >= minimum_purity else 0.0
        rows.append({"product": p["product"], "grams": p["grams"], "usd": p["grams"] / 1000.0 * price})
    total = sum(r["usd"] for r in rows)
    rows.sort(key=lambda r: -r["usd"])
    return {"total_usd": total, "products": rows}


def operating(plant: dict, reagents: dict[str, float] = ILLUSTRATIVE_REAGENT_USD_KG,
              power: float = ILLUSTRATIVE_POWER_USD_KWH) -> dict:
    costs = {
        "h2so4": plant["h2so4_kg_per_day"] * reagents["h2so4"],
        "oxalic": plant["oxalic_dihydrate_kg_per_day"] * reagents["oxalic"],
        "lime": plant["lime_kg_per_day"] * reagents["lime"],
        "power": sum(plant["energy_kwh_per_day"].values()) * power,
    }
    total = sum(costs.values())
    return {"usd_per_day": costs, "total_usd_per_day": total,
            "usd_per_kg_reo": total / plant["reo_kg_per_day"],
            "excludes": "feed, labor, capital, solvent losses, waste disposal"}
