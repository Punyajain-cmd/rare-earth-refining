"""Command-line access to the rare-earth design models.

Examples:
    python ree.py train bastnasite
    python ree.py train --feed La=500,Nd=300,Pr=200 --beta 2.2
    python ree.py pair Y Ho --beta 5
    python ree.py metal Sm --oxide 50
    python ree.py scale 100
    python ree.py secondary
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "models"))


def parse_feed(text: str) -> dict[str, float]:
    feed = {}
    for item in text.split(","):
        element, grams = item.split("=")
        feed[element.strip()] = float(grams)
    return feed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Rare-earth refining design models. Results are model values.")
    sub = parser.add_subparsers(dest="command", required=True)

    train = sub.add_parser("train", help="plan a full element separation train")
    train.add_argument("name", nargs="?")
    train.add_argument("--feed", help="custom feed, e.g. La=500,Nd=300")
    train.add_argument("--beta", type=float, default=2.46)

    pair = sub.add_parser("pair", help="size a binary cascade")
    pair.add_argument("light")
    pair.add_argument("heavy")
    pair.add_argument("--beta", type=float, required=True)
    pair.add_argument("--light-g", type=float, default=100.0)
    pair.add_argument("--heavy-g", type=float, default=100.0)
    pair.add_argument("--purity", type=float, default=0.999)

    metal = sub.add_parser("metal", help="metal route and charge for one element")
    metal.add_argument("element")
    metal.add_argument("--oxide", type=float, default=100.0)

    scale = sub.add_parser("scale", help="scale the bastnäsite plant")
    scale.add_argument("kg_per_day", type=float)

    sub.add_parser("secondary", help="secondary feed designs")

    args = parser.parse_args(argv)
    if args.command == "train":
        from element_train import full_train
        from feeds import SEPARATION_Z
        from run_expansion import FEEDS

        if args.feed:
            feed = parse_feed(args.feed)
        elif args.name in FEEDS:
            feed = FEEDS[args.name]
        else:
            parser.error(f"give a feed name ({', '.join(FEEDS)}) or --feed")
        unknown = sorted(set(feed) - set(SEPARATION_Z))
        if unknown:
            parser.error(f"no separation index for {', '.join(unknown)}")
        result = full_train(feed, beta=args.beta)
    elif args.command == "pair":
        from sensitivity import binary_cascade
        result = binary_cascade(args.light, args.heavy, args.light_g, args.heavy_g, args.beta, args.purity)
    elif args.command == "metal":
        from metal_routes import route
        result = route(args.element, args.oxide)
    elif args.command == "scale":
        from scale_up import plant
        result = plant(args.kg_per_day)
    else:
        from secondary import all_secondary
        result = all_secondary()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
