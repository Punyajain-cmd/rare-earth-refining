"""Assay coverage, mass-balance closure, and lot release checks.

The extra ICP lines are commonly listed starting wavelengths. Each must be
confirmed on the instrument and the matrix before use.
"""

from __future__ import annotations

from analytics import ICP_LINES, purity_claim_supported

EXTRA_ICP_LINES = (
    {"element": "La", "primary_nm": 408.672, "backup_nm": 333.749},
    {"element": "Ho", "primary_nm": 345.600, "backup_nm": 339.898},
    {"element": "Er", "primary_nm": 337.271, "backup_nm": 349.910},
    {"element": "Tm", "primary_nm": 313.126, "backup_nm": 346.220},
    {"element": "Yb", "primary_nm": 328.937, "backup_nm": 369.419},
    {"element": "Lu", "primary_nm": 261.542, "backup_nm": 291.139},
    {"element": "Sc", "primary_nm": 361.384, "backup_nm": 357.253},
    {"element": "Co", "primary_nm": 228.616, "backup_nm": 238.892},
    {"element": "Ni", "primary_nm": 231.604, "backup_nm": 221.647},
    {"element": "Ca", "primary_nm": 317.933, "backup_nm": 393.366},
    {"element": "Hg", "primary_nm": 194.227, "backup_nm": 253.652},
)


def all_lines() -> list[dict]:
    return [dict(row, source="A protocol") for row in ICP_LINES] + [
        dict(row, source="starting wavelength, confirm on instrument") for row in EXTRA_ICP_LINES
    ]


def missing_lines(elements) -> list[str]:
    covered = {row["element"] for row in all_lines()}
    return sorted(set(elements) - covered)


def closure(feed: dict[str, float], outputs: list[dict[str, float]], tolerance: float = 0.02) -> dict:
    """Compare each element in the feed with the sum over all outputs."""
    rows = {}
    for element, grams in feed.items():
        out = sum(o.get(element, 0.0) for o in outputs)
        error = (out - grams) / grams if grams else 0.0
        rows[element] = {"in_g": grams, "out_g": out, "error": error, "closed": abs(error) <= tolerance}
    return {"tolerance": tolerance, "closed": all(r["closed"] for r in rows.values()), "elements": rows}


def release(product: str, assay: dict[str, float], target: float = 0.999,
            relative_sd: float = 0.02, detection_limit: float = 1e-5) -> dict:
    """Decide whether an assayed lot can be released at `target` purity."""
    total = sum(assay.values())
    purity = assay.get(product, 0.0) / total
    impurities = {el: g / total for el, g in assay.items() if el != product and g > 0}
    worst = max(impurities, key=impurities.get) if impurities else None
    claim = purity_claim_supported(target, 1.0 - purity, relative_sd, detection_limit)
    return {
        "product": product,
        "purity": purity,
        "target": target,
        "largest_impurity": worst,
        "meets_spec": purity >= target,
        "assay_supports_claim": claim["supported"],
        "release": purity >= target and claim["supported"],
        "reason": claim["reason"],
    }
