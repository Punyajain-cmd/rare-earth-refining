"""Size the dehydration gate, the kinetic-ligand clock, and the cerium finish."""

from __future__ import annotations

import json
from pathlib import Path

from cerium_finish import search_finish
from dehydration import FOCUS_PAIRS, fraction_for_beta, pair_at_fraction
from kinetic import ligand_slowdown


def main() -> None:
    fractions = (0.02, 0.08, 0.14)
    rows = []
    for left, right in FOCUS_PAIRS:
        entry = {"pair": f"{left}/{right}", "gap_kj": pair_at_fraction(left, right, 0.08)["gap_kj"]}
        for fraction in fractions:
            point = pair_at_fraction(left, right, fraction)
            entry[f"beta_at_{int(fraction * 100)}pct"] = point["beta"]
            entry[f"fenske_at_{int(fraction * 100)}pct"] = point["fenske_stages_99_9"]
        entry["fraction_for_beta_5"] = fraction_for_beta(left, right, 5.0)
        rows.append(entry)

    payload = {
        "status": "model design targets, not measured membrane or ligand data",
        "dehydration": rows,
        "kinetic_ligand": {
            "Gd/Yb_1s": ligand_slowdown("Gd", "Yb", 1.0),
            "Gd/Yb_10s": ligand_slowdown("Gd", "Yb", 10.0),
            "Tb/Dy_1s": ligand_slowdown("Tb", "Dy", 1.0),
        },
        "cerium_finish": search_finish(),
    }
    out = Path(__file__).resolve().parents[1] / "experiments" / "results" / "idea_targets.json"
    # GateResult-free: chosen notes are strings. energy may be float.
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("Y/Ho at 8% and 14%:", round(rows[3]["beta_at_8pct"], 2), round(rows[3]["beta_at_14pct"], 2))
    print("Pr/Nd at 8%:", round(rows[0]["beta_at_8pct"], 2), "Tb/Dy at 8%:", round(rows[1]["beta_at_8pct"], 2))
    print("Dy/Ho fraction for beta 5:", round(rows[2]["fraction_for_beta_5"], 3))
    print("Gd/Yb slowdown for 1 s:", f"{payload['kinetic_ligand']['Gd/Yb_1s']['slowdown_factor']:.3e}")
    print("Tb/Dy operable:", payload["kinetic_ligand"]["Tb/Dy_1s"]["operable"])
    chosen = payload["cerium_finish"]["chosen"]
    print("Ce finish:", chosen)
    print("Ce energy kWh/kg:", None if payload["cerium_finish"]["energy_kwh_per_kg_reo"] is None else round(payload["cerium_finish"]["energy_kwh_per_kg_reo"], 3))
    print("Wrote", out)


if __name__ == "__main__":
    main()
