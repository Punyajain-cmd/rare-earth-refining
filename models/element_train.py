"""Split a mixed rare-earth stream down to single separation indices.

The planner chooses the cut order by dynamic programming over the ideal groups,
then runs that order with every upstream bleed carried forward. A cut whose
products are split again is held tighter, in proportion to the smallest product
downstream, so its bleed does not collect in one later product. If 99.9% is out
of reach, the planner tries 99.5% and then 99% and records the spec used. Ions
that share a separation index stay together. All results are linear-cascade
model balances.
"""

from __future__ import annotations

from functools import lru_cache

from cascade import extraction_factors, passes, score
from exact_cascade import polish_raffinate, solve
from feeds import SEPARATION_Z
from flowsheet import cerium_split, purity_of
from valence_gate import cerium_gate, europium_gate

SPECS = (0.999, 0.995, 0.99)


def _groups(stream: dict[str, float], minimum_g: float, traces: frozenset[str] = frozenset(),
            keep: frozenset[str] = frozenset()) -> list[int]:
    mass: dict[int, float] = {}
    for element, grams in stream.items():
        if element in traces:
            continue
        z = SEPARATION_Z[element]
        mass[z] = mass.get(z, 0.0) + grams
    kept = {SEPARATION_Z[el] for el in keep}
    return sorted(z for z, grams in mass.items() if grams >= minimum_g or z in kept)


def _boundary(stream, light_z, heavy_z):
    """Keep residual ions between two groups on the light side, where a later
    polish can take them off the light product."""
    between = [SEPARATION_Z[el] for el, g in stream.items() if light_z < SEPARATION_Z[el] < heavy_z and g > 1e-6]
    return (max(between) if between else light_z), heavy_z


def _cut(stream, beta, light_z, heavy_z, spec, max_stages):
    stream = {el: g for el, g in stream.items() if g > 1e-9}
    light_z, heavy_z = _boundary(stream, light_z, heavy_z)
    factors = extraction_factors(list(stream), beta, light_z, heavy_z)
    wanted = {el for el in stream if SEPARATION_Z[el] >= heavy_z}
    for n in range(3, max_stages + 1):
        step = 1 if n <= 12 else max(1, n // 10)
        for feed_stage in range(1, n - 1, step):
            result = solve(stream, factors, n, feed_stage)
            metrics = score(stream, result["extract"], result["raffinate"], wanted)
            if passes(metrics, spec, spec):
                return {"n_stages": n, "feed_stage": feed_stage + 1, "spec": spec, **result, **metrics}
    return None


def _best_cut(stream, beta, light_z, heavy_z, max_stages, tight=None):
    for spec in ((tight,) if tight else ()) + SPECS:
        found = _cut(stream, beta, light_z, heavy_z, spec, max_stages)
        if found:
            return found
    return None


def _label(stream: dict[str, float]) -> str:
    total = sum(stream.values())
    main = [el for el, g in sorted(stream.items(), key=lambda kv: (SEPARATION_Z[kv[0]], kv[0])) if g >= 0.01 * total]
    return "+".join(main) if main else max(stream, key=stream.get)


def _product(stream: dict[str, float], reason: str = "") -> dict:
    total = sum(stream.values())
    top = max(stream, key=stream.get)
    z = SEPARATION_Z[top]
    index_mass = sum(g for el, g in stream.items() if SEPARATION_Z[el] == z)
    row = {
        "product": _label(stream),
        "main": top,
        "grams": total,
        "purity": stream[top] / total,
        "index_purity": index_mass / total,
        "composition": {el: round(g, 4) for el, g in stream.items() if g > 1e-3},
    }
    if reason:
        row["note"] = reason
    return row


def _tight_spec(masses: list[float], lo: int, k: int, hi: int) -> float | None:
    """Spec needed so the bleed of this cut stays under 0.05% of the smallest
    product downstream."""
    need = 0.999
    if k > lo:
        need = max(need, 1.0 - 0.0005 * min(masses[lo:k + 1]) / sum(masses[lo:k + 1]))
    if k + 1 < hi:
        need = max(need, 1.0 - 0.0005 * min(masses[k + 1:hi + 1]) / sum(masses[k + 1:hi + 1]))
    need = min(need, 0.9999)
    return need if need > 0.999 else None


def cut_order(stream, groups, beta, max_stages):
    """Lowest-cost binary cut order on the ideal groups."""
    groups = tuple(groups)
    masses = [sum(g for el, g in stream.items() if SEPARATION_Z[el] == z) for z in groups]

    @lru_cache(maxsize=None)
    def best(lo: int, hi: int):
        if lo == hi:
            return (0.0, None)
        upper = groups[hi + 1] if hi + 1 < len(groups) else 99
        part = {el: g for el, g in stream.items() if groups[lo] <= SEPARATION_Z[el] < upper}
        choice = None
        for k in range(lo, hi):
            tight = _tight_spec(masses, lo, k, hi)
            found = _best_cut(part, beta, groups[k], groups[k + 1], max_stages, tight)
            if not found:
                continue
            left, right = best(lo, k), best(k + 1, hi)
            penalty = 1000.0 if found["spec"] < 0.999 else 0.0
            if tight and found["spec"] < tight:
                penalty += 200.0
            cost = found["n_stages"] + penalty + left[0] + right[0]
            if choice is None or cost < choice[0]:
                choice = (cost, (k, tight, left[1], right[1]))
        return choice or (1e6, None)

    return best(0, len(groups) - 1)[1]


def _leaf(stream, beta, max_stages, cuts, products):
    product = _product(stream)
    z = SEPARATION_Z[product["main"]]
    if product["index_purity"] < 0.9:
        product["note"] = "mixed group of minor elements"
    if 0.9 <= product["index_purity"] < 0.999:
        heavier = [SEPARATION_Z[el] for el, g in stream.items() if SEPARATION_Z[el] > z and g > 1e-6]
        lighter = sum(g for el, g in stream.items() if SEPARATION_Z[el] < z)
        if heavier and lighter / product["grams"] < 0.0005:
            polish = polish_raffinate(
                stream, product["main"], beta_per_z=beta, light_z=z, heavy_z=min(heavier), max_stages=max_stages
            )
            if polish["n_stages"]:
                cuts.append({
                    "cut": f"{product['main']} polish",
                    "n_stages": polish["n_stages"],
                    "feed_stage": polish["feed_stage"],
                    "spec": 0.999,
                    "extract_g": polish["bleed_g"],
                    "raffinate_g": polish["raffinate_g"],
                    "raffinate_purity": polish["raffinate_purity"],
                    "raffinate_recovery": polish["raffinate_recovery"],
                })
                products.append(_product(polish["raffinate"]))
                bleed = _product(polish["extract"], "polish bleed, recycle upstream")
                bleed["recycle"] = True
                products.append(bleed)
                return
    products.append(product)


def plan(stream: dict[str, float], beta: float = 2.46, minimum_g: float = 5.0, max_stages: int = 64,
         traces: frozenset[str] = frozenset(), keep: frozenset[str] = frozenset()) -> dict:
    stream = {el: g for el, g in stream.items() if g > 1e-9}
    groups = _groups(stream, minimum_g, traces, keep)
    cuts: list[dict] = []
    products: list[dict] = []

    def run(current, order):
        if order is None:
            _leaf(current, beta, max_stages, cuts, products)
            return
        k, tight, left, right = order
        found = _best_cut(current, beta, groups[k], groups[k + 1], max_stages, tight)
        if not found:
            products.append(_product(current, "no cascade within the stage limit"))
            return
        cuts.append({
            "cut": f"{_label(found['raffinate'])} | {_label(found['extract'])}",
            "n_stages": found["n_stages"],
            "feed_stage": found["feed_stage"],
            "spec": found["spec"],
            "extract_g": found["extract_g"],
            "raffinate_g": found["raffinate_g"],
            "extract_purity": found["extract_purity"],
            "raffinate_purity": found["raffinate_purity"],
        })
        run(found["raffinate"], left)
        run(found["extract"], right)

    order = cut_order(stream, groups, beta, max_stages) if len(groups) > 1 else None
    run(stream, order)
    return {"cuts": cuts, "products": products, "stages": sum(c["n_stages"] for c in cuts)}


def full_train(feed: dict[str, float], beta: float = 2.46, minimum_g: float = 5.0, liquor_l: float = 20.0) -> dict:
    """Cerium finish, europium gate when it passes, then the split tree."""
    from stoichiometry import metal_moles_from_oxide

    products = []
    gates = []
    traces: set[str] = set()
    keep: set[str] = set()
    stream = dict(feed)
    if stream.get("Ce", 0.0) >= 1.0:
        charge = 8.0
        gate = cerium_gate(1.62, 4.8, medium="H2SO4", equivalents=charge)
        cake, rest = cerium_split(stream, gate.removal, gate.co_loss)
        if purity_of(cake, "Ce") < 0.99:
            # On a low-cerium feed the finish pH drags too much of the rest into the cake.
            charge = 4.0
            gate = cerium_gate(1.55, 4.2, medium="H2SO4", equivalents=charge)
            cake, rest = cerium_split(stream, gate.removal, gate.co_loss)
        stream = rest
        purity = purity_of(cake, "Ce")
        note = "cerium gate cake" if purity >= 0.999 else "cerium gate cake, needs a wash or a second gate pass"
        products.append(_product(cake, note))
        gates.append({"gate": "cerium", "faradays": charge, "removal": gate.removal,
                      "co_loss": gate.co_loss, "cake_purity": purity})
        traces.add("Ce")
    if stream.get("Eu", 0.0) >= 1.5:
        eu_m = metal_moles_from_oxide("Eu", stream["Eu"]) / liquor_l
        gate = europium_gate(-0.55, eu_total_m=eu_m, sulfate_m=0.10, equivalents=3.0)
        if gate.passed:
            cake = {"Eu": stream["Eu"] * gate.removal}
            stream = dict(stream)
            stream["Eu"] -= cake["Eu"]
            products.append(_product(cake, "europium gate cake"))
            gates.append({"gate": "europium", "removal": gate.removal, "eu_mol_per_l": eu_m, "left_g": stream["Eu"]})
            if stream["Eu"] < 1.0:
                traces.add("Eu")
            else:
                keep.add("Eu")
    tree = plan(stream, beta, minimum_g, traces=frozenset(traces), keep=frozenset(keep))
    out = products + tree["products"]
    return {
        "beta_per_z": beta,
        "gates": gates,
        "total_stages": tree["stages"],
        "cuts": tree["cuts"],
        "products": out,
        "mass_out_g": sum(p["grams"] for p in out),
        "mass_in_g": sum(feed.values()),
    }
