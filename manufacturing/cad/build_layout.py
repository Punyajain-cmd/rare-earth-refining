"""Arrange every machine into a plant layout.

Each machine's footprint is read from its STEP file. Machines are grouped into
zones and placed in rows with a 1 m aisle. The layout STEP holds one named
block per machine; the detailed geometry stays in the individual files.
"""

from __future__ import annotations

import json
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
STEP = HERE / "step"
OUT_STEP = HERE / "plant_layout.step"
OUT_JSON = HERE.parent / "layout.json"

ZONES = {
    "comminution": (1, 2, 3, 4, 5),
    "leaching": (6, 7, 8, 18, 23, 25, 27, 28, 29, 30),
    "separation": (9, 10, 11, 12, 17, 19, 20, 26, 31),
    "thermal": (13, 15, 16, 21, 22, 24, 32, 33, 34, 35, 36),
    "support": (14, 37, 38, 39, 40),
}
COLORS = {
    "comminution": (0.55, 0.45, 0.35),
    "leaching": (0.35, 0.55, 0.65),
    "separation": (0.35, 0.6, 0.45),
    "thermal": (0.7, 0.4, 0.3),
    "support": (0.5, 0.5, 0.55),
}
AISLE = 1000.0


def main() -> None:
    files = {int(p.name[:2]): p for p in STEP.glob("*.step")}
    assy = cq.Assembly(name="plant_layout")
    rows = []
    y = 0.0
    width = 0.0
    for zone, numbers in ZONES.items():
        x = 0.0
        depth = 0.0
        for n in numbers:
            path = files[n]
            bb = cq.importers.importStep(str(path)).val().BoundingBox()
            dx, dy, dz = bb.xlen, bb.ylen, bb.zlen
            block = cq.Workplane("XY").box(dx, dy, dz, centered=False).translate((x, y, 0))
            assy.add(block, name=path.stem, color=cq.Color(*COLORS[zone]))
            rows.append({"machine": path.stem, "zone": zone, "x_mm": round(x), "y_mm": round(y),
                         "dx_mm": round(dx), "dy_mm": round(dy), "dz_mm": round(dz)})
            x += dx + AISLE
            depth = max(depth, dy)
        width = max(width, x - AISLE)
        y += depth + AISLE
    height = y - AISLE
    assy.save(str(OUT_STEP), exportType="STEP")
    OUT_JSON.write_text(json.dumps({"aisle_mm": AISLE, "width_mm": round(width), "depth_mm": round(height),
                                    "machines": rows}, indent=2), encoding="utf-8")
    print(f"{len(rows)} machines on {width / 1000:.1f} x {height / 1000:.1f} m")


if __name__ == "__main__":
    main()
