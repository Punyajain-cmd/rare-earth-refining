# Operating procedure, one 1 kg oxide batch

Setpoints are the design values in `BATCH_SHEET.md` and `MANUFACTURING.md`. A step stops if its kill measurement fails. Do not carry a failed liquor forward.

Hydrogen fluoride leaves the leach. Carbon monoxide leaves the oxalate calcination. Run the scrubber whenever the dirty tank or the calciner is hot. The afterburner stays at 800 °C during calcination.

## 1. Crush, grind, screen

Feed 16.67 kg ore if the grade is near the 6% assumption. Otherwise feed enough ore to hold 1 kg of rare-earth oxide, and record the assay.

- Crusher closed side 12 mm
- Mill 57.9 rpm, wet
- Screen 75 µm. Oversize returns to the mill

Kill: a screen sample coarser than the leach size. Do not leach that slurry.

## 2. Float

Rougher, then cleaner. Record concentrate mass and assay.

Kill: concentrate rare-earth recovery that leaves the leach short of the 1 kg oxide batch. Adjust the next batch mass. Do not invent a grade.

## 3. Leach and impurity cut

Dirty tank, PTFE-lined.

1. 1.5 mol/L sulfuric acid, liquid-to-solid 8, 50 °C.
2. Filter the residue.
3. Calcium carbonate until free fluoride is low enough for the next ligand step. The 0.35 kg dose is an assumption. Stop on the fluoride assay.
4. Magnesium oxide to the iron and thorium window. Filter that cake.

Kill: fluoride, iron, or thorium still high enough to foul the mixer-settler. The assay lines are in `experiments/A_analytics_protocol.md`.

Direct leach of unroasted concentrate at 50 °C is the first kill test. If recovery fails, stop and record it. Do not add a roaster in the middle of the batch.

## 4. Cerium

1. Kill-test the cell at 1.55 V vs SHE, pH 4.2, 4 faradays per mole of cerium. Fail if cerium removal is under 95% or neodymium loss is over 5%.
2. If that passes, run the finish: 1.62 V vs SHE, pH 4.8, 8 faradays. This batch is 3.50 mol cerium, 25 A, 30.1 h.
3. Filter the cerium cake. Assay cake and filtrate.

Kill: more than 1 g of cerium left per kg of oxide, or neodymium loss over 0.5% on the finish.

## 5. Mixer-settler cascade

One mixer-settler. Bottles hold the stage inventories. For the longest cut, 33 stages, that is 33 aqueous bottles and 33 organic bottles.

Order:

1. Heavies, 20 stages, feed at stage 9
2. Neodymium, 32 stages, feed at stage 19
3. Praseodymium, 33 stages, feed at stage 19
4. Lanthanum is the last raffinate

One contact: charge the mixer with that stage's aqueous bottle and organic bottle, mix, transfer to the settler, settle, and return the split phases to the bottles the countercurrent pattern assigns. Fresh organic enters at the raffinate end. Fresh scrub enters at the extract end.

Do not start the neodymium cut while the heavy group remains. The model ceiling is then 89.6%.

Run rows until the product assay stops moving by more than the Experiment A uncertainty. A planning allowance of three rows per stage is a schedule guess, not a measured approach to steady state.

Kill: product under 99.9%, or target recovery under 99.97%.

Measure on the first solvent lot: disengagement time, and mix time to a stable distribution. The 0.4 mm/s settler velocity is an assumption until that measurement exists.

## 6. Oxide

Clean tank only.

1. Precipitate with oxalic acid.
2. Wash. Mother liquor returns.
3. Calcine: 120 °C for 2 h, 450 °C for 1 h, 900 °C for 2 h. Afterburner on.
4. Assay the oxide. Mass loss must match oxide.

Kill: any purity claim whose impurity uncertainty is larger than one third of the impurity budget.

## 7. What this batch does not do

- No europium cell. Bastnäsite europium leaves in the 14 g heavy oxide.
- No residual cerium cascade, once the 8-faraday finish has left under 1 g.
- No metal reduction.
- No dehydration pore on this bastnäsite batch. That cell is a separate kill test for yttrium/holmium and dysprosium/holmium. Sheet: `experiments/D5_dehydration_protocol.md`.
