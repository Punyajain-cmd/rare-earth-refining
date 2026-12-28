"""Expansion models. Model results, not assays."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "models"))

import batch_countercurrent  # noqa: E402
import controls  # noqa: E402
import feeds  # noqa: E402
import metal_routes  # noqa: E402
import quality  # noqa: E402
import scale_up  # noqa: E402
import secondary  # noqa: E402
import stoichiometry  # noqa: E402
import techniques  # noqa: E402
from cascade import extraction_factors, simulate  # noqa: E402
from element_train import full_train  # noqa: E402
from exact_cascade import solve  # noqa: E402


def main() -> None:
    feed = {"La": 300.0, "Pr": 40.0, "Nd": 120.0}
    factors = extraction_factors(list(feed), 2.46, 59, 60)
    slow, fast = simulate(feed, factors, 16, 8), solve(feed, factors, 16, 8)
    assert max(abs(slow["extract"][k] - fast["extract"][k]) for k in feed) < 1e-6

    for name in ("LAMP_PHOSPHOR_REO_G", "NIMH_REO_G", "POLISHING_REO_G", "SMCO_G"):
        assert abs(sum(getattr(feeds, name).values()) - 1000.0) < 1e-9

    assert abs(stoichiometry.oxide_molar_mass("Ce") - 172.11) < 0.01
    assert abs(stoichiometry.fluoride_charge("Nd", 120.0)["calcium_g"] - 47.2) < 0.1
    assert abs(scale_up.cerium_cell(491.0)["cerium_mol"] - 2.853) < 0.001

    train = full_train(feeds.NIMH_REO_G)
    assert abs(train["mass_out_g"] - train["mass_in_g"]) < 1e-6

    data = json.loads((ROOT / "experiments" / "results" / "expansion.json").read_text(encoding="utf-8"))
    for name, t in data["trains"].items():
        assert abs(t["mass_out_g"] - t["mass_in_g"]) < 0.01, name
    clay = {p["product"]: p for p in data["trains"]["clay"]["products"]}
    assert clay["Ho+Y"]["purity"] < 0.97
    assert clay["Tb"]["purity"] < 0.999
    monazite = {p["main"]: p for p in data["trains"]["monazite"]["products"] if not p.get("recycle")}
    assert monazite["La"]["purity"] >= 0.999

    betas = [r["n_stages"] for r in data["sensitivity"]["beta"]]
    assert betas == sorted(betas, reverse=True)

    run = batch_countercurrent.run(1.5, 8, 4, 400)
    assert abs(run["extract_fraction_at_end"] - run["steady_extract_fraction"]) < 1e-6

    assert techniques.free_ion_magnetism()["energy_over_kT"] < 0.05
    assert not techniques.crystallization(1.1)["passes_kill_test"]

    routes = {r["element"]: r["route"] for r in metal_routes.all_routes()}
    assert len(routes) == 16
    assert routes["Sm"].startswith("lanthanothermic")
    assert routes["Y"].startswith("magnesium")
    assert routes["Nd"].startswith("CaCl2")

    assert secondary.smco()["cascade_needed"] is False
    assert secondary.bauxite_residue()["residue_t_per_kg_sc2o3"] > 10

    assert controls.check("leach temperature", 50.0) == "ok"
    assert controls.check("leach temperature", 70.0) == "trip"
    assert controls.check("afterburner temperature", 700.0) == "trip"

    assert quality.missing_lines(feeds.SEPARATION_Z) == []
    assert quality.closure({"Nd": 10.0}, [{"Nd": 9.9}])["closed"]
    assert quality.release("Nd", {"Nd": 99.95, "Pr": 0.05})["release"]

    layout = json.loads((ROOT / "manufacturing" / "layout.json").read_text(encoding="utf-8"))
    assert len(layout["machines"]) == 40
    print("expansion checks passed")


if __name__ == "__main__":
    main()
