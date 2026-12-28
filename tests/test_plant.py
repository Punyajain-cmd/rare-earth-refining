"""Batch sizing and STEP inventory. Design basis, not plant assays."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_design_basis_batch():
    import json

    basis = json.loads((ROOT / "manufacturing" / "design_basis.json").read_text(encoding="utf-8"))
    assert basis["batch"]["reo_kg"] == 1.0
    assert abs(basis["batch"]["ore_kg"] - 1.0 / 0.06) < 1e-9
    assert basis["comminution"]["screen_aperture_um"] == 75
    assert basis["cerium_cell"]["faradays_per_mol"] == 8.0
    assert basis["separation"]["stages_pr"] == 33
    assert basis["separation"]["rejected_column_height_m_at_literature_hets"] > 30


def test_step_inventory():
    steps = sorted((ROOT / "manufacturing" / "cad" / "step").glob("*.step"))
    assert len(steps) == 40
    assert steps[0].name.startswith("01_")
    assert steps[-1].name.startswith("40_")
    basis = __import__("json").loads((ROOT / "manufacturing" / "line_basis.json").read_text(encoding="utf-8"))
    assert basis["clay"]["clay_kg"] == 1000.0
    assert basis["magnet"]["liquor_l"] == 15.0
    assert basis["monazite"]["crack_temperature_c_literature"] == 140.0
    assert basis["metal_nd_from_bastnasite"]["nd2o3_g"] == 120.0
    for path in steps:
        header = path.read_text(encoding="utf-8", errors="replace")[:16]
        assert header.startswith("ISO-10303-21")
        assert path.stat().st_size > 10000


if __name__ == "__main__":
    test_design_basis_batch()
    test_step_inventory()
    print("plant checks passed")
