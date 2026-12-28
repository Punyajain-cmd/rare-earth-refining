# Metal routes for every rare earth

The neodymium finish in [METAL.md](METAL.md) does not carry over to every element. The route follows the melting and boiling points of the metal. `models/metal_routes.py` computes each charge, and [EXPANSION_TABLES.md](EXPANSION_TABLES.md) lists them per 100 g of oxide. Temperatures are literature starting points.

## Light metals: La, Ce, Pr, Nd

CaCl2-fluxed calcium reduction of the fluoride at 850 °C in a mild-steel crucible under argon.

Neodymium melts at about 1020 °C, so at 850 °C it forms as solid particles. The literature describes aggregates of particulates. Two finishes are available:

- Consolidate the particles above the melting point in the arc melter, machine 35.
- For magnet feedstock, reduce into an 88 wt% Nd / 12 wt% Fe pool, which is liquid at 850 °C. The 120 g Nd2O3 lot needs 14 g of iron and gives 117 g of alloy.

Dry the CaCl2 at 450 °C for 4 h under argon before use, as in the cited work.

## Volatile metals: Sm, Eu, Yb, Tm

Lanthanothermic reduction-distillation: Ln2O3 + 2 La → 2 Ln + La2O3. The oxide and lanthanum are heated under vacuum in a tantalum crucible, and the product metal distills onto a condenser at 300–400 °C.

| Metal | Starting temperature |
| --- | --- |
| Eu | 1150 °C |
| Yb | 1300 °C |
| Sm | 1350 °C |
| Tm | 1400 °C, then resublime |

The ytterbium and thulium temperatures are design starting points inside the published range. Machines 32 and 33.

## High-melting metals: Sc, Y, Gd, Tb, Dy, Ho, Er, Lu

Magnesium intermediate-alloy reduction. The fluoride is reduced with calcium in the presence of magnesium and CaCl2 at about 960 °C in a titanium crucible. The alloy is 24% magnesium and is liquid at that temperature. Magnesium is then sublimed off under vacuum at 900–950 °C, and the sponge is arc melted.

This route is published for yttrium and scandium. For the other elements it is a starting point that needs its own trial. Machine 34. Handle the alloy in the dry box, machine 36.

## Common rules

- Reduce only an oxide lot that has passed assay.
- Dry every fluoride and flux before charging.
- Assay the metal for the reductant, the crucible material, oxygen, and nitrogen.
