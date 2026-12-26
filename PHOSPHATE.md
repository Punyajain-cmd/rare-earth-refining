# Phosphate lines: monazite and xenotime

Monazite and xenotime are phosphate lattices. Mild acid does not open them. The design route is an alkali crack, a phosphate wash, sulfuric dissolution of the hydroxide cake, and a thorium cake before any rare-earth cascade. The balances below are model results on rounded design feeds. They are not mine assays.

## Design feeds

Monazite, grams of oxide per kg rare-earth oxide: La 240, Ce 470, Pr 50, Nd 170, Sm 25, Eu 2, Gd 15, Y 18, Dy 10.

Xenotime, grams of oxide per kg rare-earth oxide: La 30, Ce 40, Nd 60, Sm 35, Gd 40, Tb 15, Dy 70, Y 580, Ho 25, Er 50, Yb 40, Lu 15.

Concentrate grades are assumptions so the cracker has a mass: monazite 55% rare-earth oxide and 6% ThO2; xenotime 50% rare-earth oxide and 1% ThO2. One kilogram of monazite oxide then needs 1.82 kg of concentrate. One kilogram of xenotime oxide needs 2.00 kg.

## Crack

Literature starting point, not a recovery measured here: grind near 45 µm, 45 wt% sodium hydroxide, sodium hydroxide to concentrate 1.5, 140 °C, 2 h. Wash the cake at 80 °C. Crystallize trisodium phosphate from the filtrate and return the caustic after assay.

The hydroxide cake is dissolved in sulfuric acid, so the cerium cell stays a sulfate cell. Hydrochloric acid is the classical dissolver and is not the default on this plant.

Machine: `manufacturing/cad/step/23_alkali_cracker.step`. Nickel wetted parts. The PTFE dirty tank is the wrong vessel for hot concentrated sodium hydroxide.

Kill: phosphate left high enough to precipitate rare earths, or thorium not held in its own cake. Sheet: `experiments/B_phosphate_crack_protocol.md`.

## Thorium first

After dissolution, drop thorium before the rare-earth cascade. The thorium cake is a separate solid. Uranium is assayed on the same liquor. A rare-earth product that carries the thorium cake is not a product.

## Monazite separation, 1 kg oxide

The 4-faraday gate is the kill test. It leaves 12.5 g of cerium, and the lanthanum raffinate is then 95.0%. That raffinate is not a product.

The plant setpoint is the 8-faraday finish at 1.62 V and pH 4.8, 28.8 h at 25 A. The model then leaves 0.85 g of cerium.

| Product | Model mass | Model purity | Stages |
| --- | --- | --- | --- |
| Cerium cake | 470 g | 99.88% Ce | electrochemical |
| Heavy group | 70.0 g | 99.93% as a group | 17 |
| Neodymium | 170 g | 99.96% | 33 |
| Praseodymium | 49.9 g | 99.90% | 27 |
| Lanthanum raffinate | 241 g | 99.65% | not a 99.9% product |

The finish raises lanthanum from 95.0% to 99.65%. That is still short of 99.9%. Do not claim 99.9% lanthanum oxide from this monazite model. Re-assay the raffinate. A further lanthanum polish is a measurement decision, not a stage already designed here. Europium is 2 g per kg and leaves with the heavy oxide. No europium cell.

## Xenotime separation, 1 kg oxide

| Product | Model mass | Model note | Stages |
| --- | --- | --- | --- |
| Cerium cake | 39.1 g | 99.54% Ce. Wash it. Do not quote 99.9% | electrochemical |
| Light raffinate | 91.1 g | lights after the heavy cut | 16 |
| Sm–Dy group | 160 g | raffinate of the yttrium-group cut | 36 |
| Erbium and heavier | 105 g | 99.93% | 36 |
| Yttrium + holmium | 605 g | 95.9% yttrium. Holmium stays with yttrium | not separable here |

The radius slope cannot split yttrium from holmium. The dehydration cell is the kill test for that pair. Do not claim 99.9% yttrium from the mixed pair.

## Shared machines

After the cracker, the phosphate lines use the dirty tank, filter, cerium cell, rectifier, mixer-settler, clean tank, calciner, scrubber, and ICP enclosure. Xenotime uses the heavy train. Monazite uses the light train after cerium.
