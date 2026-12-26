"""Reimport every STEP file and count solids."""

from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parent / "step"


def main() -> None:
    files = sorted(ROOT.glob("*.step"))
    if len(files) != 22:
        raise SystemExit(f"expected 22 STEP files, found {len(files)}")
    for path in files:
        header = path.read_text(encoding="utf-8", errors="replace")[:20]
        if not header.startswith("ISO-10303-21"):
            raise SystemExit(f"{path.name} is not a STEP file")
        imported = cq.importers.importStep(str(path))
        count = len(imported.solids().vals())
        if count < 1:
            raise SystemExit(f"{path.name} imported with no solids")
        print(f"{path.name}: solids={count} bytes={path.stat().st_size}")
    print("step checks passed")


if __name__ == "__main__":
    main()
