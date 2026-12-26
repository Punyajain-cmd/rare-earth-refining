# Ionic-clay line, 1 kg rare-earth oxide

Clay rare earths sit on the mineral surface. The extraction is ion exchange, not an acid leach. The design feed is the cerium-depleted clay in `models/feeds.py`. Masses below are the closeout model, not an assay.

## Grade assumption

Clay grade is taken as 0.10% rare-earth oxide. One kilogram of oxide then needs 1000 kg of clay. At a bulk density of 1200 kg/m3 the bed is 0.83 m3. The exchange column is 600 mm inside diameter and 3000 mm tall. If the real grade differs, the clay mass and the column height change. The separation machines do not.

The exchange liquor does not fit in the 13 L dirty tank. On the literature starting point of 3 wt% magnesium sulfate and liquid-to-solid 3, the batch needs 3000 kg of liquor and 90 kg of magnesium sulfate. The column and the liquor tank run ten campaigns of 100 kg clay and 300 L liquor. The liquor tank working volume is 400 L. After each campaign the rare-earth group is precipitated, and the separation machines see the redissolved 1 kg oxide batch. Numbers: `manufacturing/line_basis.json`.

## Route

1. Load the clay into the exchange column.
2. Pass 3 wt% magnesium sulfate. Rare earths leave as the sulfate liquor. The clay stays solid. Kill if recovery is under 80%. Sheet: `experiments/B_clay_exchange_protocol.md`.
3. Precipitate the rare-earth group in the clay liquor tank. Return the spent magnesium liquor after assay. Filter fines on the Nutsche filter.
4. Drop iron and aluminum in the dirty tank only as far as the clay liquor requires. Clay exchange already leaves most of the lattice behind.
5. Cerium cell. The clay cerium cake is only 9.9 g and the model purity is 98.1%. Wash it. Do not quote 99.9% cerium from that cake without a wash assay.
6. Europium cell, inert gas, −0.45 to −0.60 V vs SHE, 0.10 mol/L sulfate, 3 faradays. Air is a fail. Clay europium is 10 g per kg oxide, enough to justify the cell. Bastnäsite europium is not.
7. Mixer-settler campaigns, β = 2.46:
   - Light/heavy split, 16 stages. About 540 g heavies and 450 g lights.
   - Neodymium, 39 stages, about 180 g at 99.96%.
   - Praseodymium, 27 stages, about 50 g at 99.94%.
   - Lanthanum raffinate, about 220 g, with the cerium the gate left.
   - Yttrium group away from Sm–Dy, 34 stages, about 380 g.
   - Erbium and heavier, 36 stages, about 60 g at 99.93%.
8. The remaining 320 g is yttrium plus holmium, 96.9% yttrium. The radius slope cannot split them. Run the dehydration cell on a binary yttrium/holmium solution first. If the measured transport ratio is under 5, the product stays the mixed pair.
9. Terbium/dysprosium on this feed stops at a 99.84% ceiling because yttrium bleeds into that cut. Do not claim 99.9%. The allowed claim is 99.8% until yttrium recovery is measured tighter than the model.
10. Precipitate and calcine each accepted solution on the shared clean tank, filter, and calciner.

## Machines added for this feed

- `manufacturing/cad/step/18_clay_exchange_column.step`
- `manufacturing/cad/step/19_europium_cell.step`
- `manufacturing/cad/step/25_clay_liquor_tank.step`
- The dehydration cell, already built, used only after the binary kill test

Shared with the bastnäsite line: filter, dirty tank, cerium cell, rectifier, mixer-settler, clean tank, calciner, scrubber, ICP enclosure.

## Not used

Crusher, ball mill, screen, and flotation cells. Those exist to liberate bastnäsite. Acid destruction of the clay is the wrong first step.
