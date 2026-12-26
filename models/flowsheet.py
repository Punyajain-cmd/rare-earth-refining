"""Bastnäsite and magnet trains using the cerium gate and the cascade model.

Masses are grams. Every separation result is a model balance, not a plant assay.
"""

from __future__ import annotations

from cascade import smallest_cascade
from feeds import (
    BASTNASITE_REO_G,
    IONIC_CLAY_REO_G,
    MAGNET_G,
    MONAZITE_REO_G,
    SEPARATION_Z,
    XENOTIME_REO_G,
)
from hydrolysis import precipitated
from valence_gate import cerium_gate

HEAVY = {"Sm", "Eu", "Gd", "Tb", "Dy", "Y", "Ho", "Er", "Tm", "Yb", "Lu"}


def _positive(stream: dict[str, float]) -> dict[str, float]:
    return {element: grams for element, grams in stream.items() if grams > 1e-6}


def cerium_split(feed: dict[str, float], removal: float, other_loss: float) -> tuple[dict[str, float], dict[str, float]]:
    cake: dict[str, float] = {}
    filtrate: dict[str, float] = {}
    for element, grams in feed.items():
        if element == "Ce":
            cake[element] = grams * removal
        elif element in SEPARATION_Z:
            cake[element] = grams * other_loss
        else:
            cake[element] = 0.0
        filtrate[element] = grams - cake[element]
    return _positive(cake), _positive(filtrate)


def purity_of(stream: dict[str, float], element: str) -> float:
    total = sum(stream.values())
    if total <= 0.0:
        return 0.0
    return stream.get(element, 0.0) / total


def _cut(
    feed: dict[str, float],
    beta: float,
    light_z: float,
    heavy_z: float,
    extract_elements: set[str],
    *,
    recovery: float = 0.9997,
) -> dict:
    present = {element for element, grams in feed.items() if grams > 1e-6}
    wanted = extract_elements & present
    wanted_mass = sum(feed.get(element, 0.0) for element in wanted)
    if not wanted or wanted == present or wanted_mass < 1.0:
        return {
            "skipped": True,
            "reason": "nothing to split" if wanted_mass >= 1.0 else "target under 1 g",
            "raffinate": feed,
            "extract": {},
        }
    found = smallest_cascade(
        feed,
        beta_per_z=beta,
        light_z=light_z,
        heavy_z=heavy_z,
        extract_elements=wanted,
        recovery=recovery,
    )
    found["skipped"] = False
    return found


def bastnasite_train(beta_per_z: float = 2.46) -> dict:
    """1 kg bastnäsite REO through Ce removal, then heavy, Nd, Pr, and Ce cuts."""
    gate = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    cake, filtrate = cerium_split(BASTNASITE_REO_G, gate.removal, gate.co_loss)
    heavies = _cut(filtrate, beta_per_z, light_z=60, heavy_z=62, extract_elements=HEAVY)
    lights = heavies.get("raffinate")
    neodymium = _cut(lights, beta_per_z, light_z=59, heavy_z=60, extract_elements={"Nd"}) if lights else _blocked()
    after_nd = neodymium.get("raffinate")
    praseodymium = _cut(after_nd, beta_per_z, light_z=58, heavy_z=59, extract_elements={"Pr"}) if after_nd else _blocked()
    after_pr = praseodymium.get("raffinate")
    cerium_left = _cut(after_pr, beta_per_z, light_z=57, heavy_z=58, extract_elements={"Ce"}) if after_pr else _blocked()
    nd_without_heavy_cut = _cut(filtrate, beta_per_z, light_z=59, heavy_z=60, extract_elements={"Nd"})
    return {
        "beta_per_z": beta_per_z,
        "cerium_gate_passed": gate.passed,
        "cerium_removal": gate.removal,
        "other_ree_loss_to_cake": gate.co_loss,
        "cerium_cake_g": sum(cake.values()),
        "cerium_cake_purity": purity_of(cake, "Ce"),
        "filtrate_g": sum(filtrate.values()),
        "heavies": _public(heavies),
        "neodymium": _public(neodymium),
        "praseodymium": _public(praseodymium),
        "residual_cerium": _public(cerium_left),
        "lanthanum_raffinate_g": sum(cerium_left["raffinate"].values()) if cerium_left.get("raffinate") else None,
        "lanthanum_purity": purity_of(cerium_left["raffinate"], "La") if cerium_left.get("raffinate") else None,
        "nd_cut_without_removing_heavies": _public(nd_without_heavy_cut),
    }


def _blocked() -> dict:
    return {"skipped": False, "reason": "upstream cut did not meet the purity and recovery spec"}


def _public(result: dict) -> dict:
    if result.get("skipped"):
        return {"skipped": True, "reason": result.get("reason", "skipped")}
    keys = (
        "n_stages",
        "feed_stage",
        "extract_purity",
        "raffinate_purity",
        "extract_recovery",
        "raffinate_recovery",
        "extract_g",
        "raffinate_g",
        "extract_purity_ceiling",
        "reason",
    )
    return {key: result[key] for key in keys if key in result}


def _stream_after(result: dict) -> dict[str, float] | None:
    if result.get("skipped"):
        return result.get("raffinate")
    return result.get("raffinate")


def clay_train(beta_per_z: float = 2.46) -> dict:
    """1 kg of Ce-depleted ionic-clay REO.

    Yttrium and holmium share a separation index, so this chemistry does not
    split them. Erbium and the heavier ions can leave that pair.
    """
    gate = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    cake, filtrate = cerium_split(IONIC_CLAY_REO_G, gate.removal, gate.co_loss)
    heavies = _cut(filtrate, beta_per_z, light_z=60, heavy_z=62, extract_elements=HEAVY)
    lights = _stream_after(heavies)
    neodymium = _cut(lights, beta_per_z, light_z=59, heavy_z=60, extract_elements={"Nd"}) if lights else _blocked()
    after_nd = _stream_after(neodymium)
    praseodymium = _cut(after_nd, beta_per_z, light_z=58, heavy_z=59, extract_elements={"Pr"}) if after_nd else _blocked()
    heavy_extract = heavies.get("extract") or {}
    yttrium_group = _cut(heavy_extract, beta_per_z, light_z=66, heavy_z=67, extract_elements={"Y", "Ho", "Er", "Tm", "Yb", "Lu"})
    middle = _stream_after(yttrium_group)
    magnet_heavies = _cut(middle, beta_per_z, light_z=64, heavy_z=65, extract_elements={"Tb", "Dy"}) if middle else _blocked()
    y_feed = yttrium_group.get("extract") or {}
    erbium_group = _cut(y_feed, beta_per_z, light_z=67, heavy_z=68, extract_elements={"Er", "Tm", "Yb", "Lu"})
    y_ho = _stream_after(erbium_group) or {}
    return {
        "beta_per_z": beta_per_z,
        "cerium_cake_g": sum(cake.values()),
        "cerium_cake_purity": purity_of(cake, "Ce"),
        "heavies": _public(heavies),
        "neodymium": _public(neodymium),
        "praseodymium": _public(praseodymium),
        "yttrium_group_cut": _public(yttrium_group),
        "tb_dy": _public(magnet_heavies),
        "erbium_group": _public(erbium_group),
        "yttrium_holmium_g": sum(y_ho.values()),
        "yttrium_holmium_y_fraction": purity_of(y_ho, "Y"),
        "yttrium_holmium_not_split": True,
    }


def magnet_train(beta_per_z: float = 2.46, pH: float = 5.0) -> dict:
    """1 kg NdFeB after an iron hydroxide polish, then Tb/Dy, Nd/Pr, and Tb/Dy split."""
    iron = magnet_iron_split(pH)
    feed = iron["dissolved_ree"]
    heavies = _cut(feed, beta_per_z, light_z=60, heavy_z=65, extract_elements={"Tb", "Dy"})
    lights = _stream_after(heavies)
    neodymium = _cut(lights, beta_per_z, light_z=59, heavy_z=60, extract_elements={"Nd"}) if lights else _blocked()
    terbium = _cut(heavies.get("extract") or {}, beta_per_z, light_z=65, heavy_z=66, extract_elements={"Dy"})
    return {
        "beta_per_z": beta_per_z,
        "iron": iron,
        "tb_dy_group": _public(heavies),
        "neodymium": _public(neodymium),
        "dysprosium_from_terbium": _public(terbium),
    }


def monazite_train(beta_per_z: float = 2.46, finish: bool = False) -> dict:
    """1 kg monazite REO after the phosphate crack and the thorium cake.

    Thorium is removed before this balance. The cascade starts on the rare-earth
    liquor, then follows the bastnäsite cut order: cerium, heavies, neodymium,
    praseodymium. The 4-faraday gate is the kill test. The 8-faraday finish is
    the plant setpoint, because the kill-test filtrate leaves lanthanum short of
    99.9%.
    """
    if finish:
        gate = cerium_gate(1.62, 4.8, medium="H2SO4", equivalents=8.0)
    else:
        gate = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    cake, filtrate = cerium_split(MONAZITE_REO_G, gate.removal, gate.co_loss)
    heavies = _cut(filtrate, beta_per_z, light_z=60, heavy_z=62, extract_elements=HEAVY)
    lights = _stream_after(heavies)
    neodymium = _cut(lights, beta_per_z, light_z=59, heavy_z=60, extract_elements={"Nd"}) if lights else _blocked()
    after_nd = _stream_after(neodymium)
    praseodymium = _cut(after_nd, beta_per_z, light_z=58, heavy_z=59, extract_elements={"Pr"}) if after_nd else _blocked()
    after_pr = _stream_after(praseodymium)
    return {
        "beta_per_z": beta_per_z,
        "finish": finish,
        "cerium_removal": gate.removal,
        "cerium_left_g": MONAZITE_REO_G["Ce"] * (1.0 - gate.removal),
        "cerium_cake_g": sum(cake.values()),
        "cerium_cake_purity": purity_of(cake, "Ce"),
        "heavies": _public(heavies),
        "neodymium": _public(neodymium),
        "praseodymium": _public(praseodymium),
        "lanthanum_raffinate_g": sum(after_pr.values()) if after_pr else None,
        "lanthanum_purity": purity_of(after_pr, "La") if after_pr else None,
    }


def xenotime_train(beta_per_z: float = 2.46) -> dict:
    """1 kg xenotime REO after the phosphate crack and the thorium cake.

    Yttrium and holmium stay paired. The slope can still take erbium and the
    heavier ions off that pair.
    """
    gate = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=4.0)
    cake, filtrate = cerium_split(XENOTIME_REO_G, gate.removal, gate.co_loss)
    heavies = _cut(filtrate, beta_per_z, light_z=60, heavy_z=62, extract_elements=HEAVY)
    heavy_extract = heavies.get("extract") or {}
    yttrium_group = _cut(
        heavy_extract,
        beta_per_z,
        light_z=66,
        heavy_z=67,
        extract_elements={"Y", "Ho", "Er", "Tm", "Yb", "Lu"},
    )
    y_feed = yttrium_group.get("extract") or {}
    erbium_group = _cut(y_feed, beta_per_z, light_z=67, heavy_z=68, extract_elements={"Er", "Tm", "Yb", "Lu"})
    y_ho = _stream_after(erbium_group) or {}
    return {
        "beta_per_z": beta_per_z,
        "cerium_cake_g": sum(cake.values()),
        "cerium_cake_purity": purity_of(cake, "Ce"),
        "heavies": _public(heavies),
        "yttrium_group_cut": _public(yttrium_group),
        "erbium_group": _public(erbium_group),
        "yttrium_holmium_g": sum(y_ho.values()),
        "yttrium_holmium_y_fraction": purity_of(y_ho, "Y"),
        "yttrium_holmium_not_split": True,
    }


def magnet_iron_split(pH: float = 4.5) -> dict:
    """Hydroxide cut on 1 kg of NdFeB. Iron drops. Rare earths stay dissolved."""
    iron_out = MAGNET_G["Fe"] * precipitated(pH, "Fe3+")
    ree_loss = precipitated(pH, "Ln3+")
    dissolved = {}
    lost = {}
    for element, grams in MAGNET_G.items():
        if element == "Fe":
            lost[element] = iron_out
            dissolved[element] = grams - iron_out
        elif element in SEPARATION_Z:
            lost[element] = grams * ree_loss
            dissolved[element] = grams - lost[element]
        else:
            dissolved[element] = grams
    return {
        "pH": pH,
        "iron_rejected_g": iron_out,
        "iron_left_in_liquor_g": dissolved["Fe"],
        "ree_loss_fraction": ree_loss,
        "dissolved_ree": {element: dissolved[element] for element in ("Nd", "Pr", "Dy", "Tb")},
    }
