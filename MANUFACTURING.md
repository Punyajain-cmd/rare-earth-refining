# Manufacturing, from ore to oxide and from plate to machine

This is the build route for the 1 kg rare-earth-oxide batch plant. Numbers come from `models/size_plant.py` and `manufacturing/design_basis.json`. Grades, settling velocity, and current density are design assumptions. Bond work index 6.96 kWh/t and column HETS near 1 m are literature values, not measurements on this plant.

## Design basis

| Quantity | Value | Kind |
| --- | --- | --- |
| Batch | 1.00 kg rare-earth oxide | matches the closed balance |
| Ore grade | 6% rare-earth oxide | assumption |
| Ore mass | 16.67 kg | from the grade assumption |
| Concentrate grade | 60% rare-earth oxide | assumption |
| Concentrate mass | 1.67 kg | from the grade assumption |
| Leach liquid to solid | 8 | literature leach practice |
| Sulfuric acid | 1.5 mol/L, 1.96 kg per batch | literature starting point, kill-tested on the real concentrate |
| Cerium | 3.50 mol, 8 F, 25 A, 30.1 h | charge from the finish model |
| Anode area | 0.10 m2 at 250 A/m2 | design current density |

If the real ore grade differs, the crusher, mill, and flotation cells change mass. The separation machines stay sized by the 1 kg oxide batch.

## Process route

1. Crush 16.67 kg ore to a closed-side set of 12 mm. Gape 80 mm, jaw width 120 mm, nip angle 22°.
2. Wet-grind in the ball mill to a leach size of 75 µm. Screen aperture is 75 µm. Oversize returns to the mill.
3. Float bastnäsite in the rougher, then the cleaner. Tailings leave. Concentrate is 1.67 kg on the grade assumption.
4. Leach the concentrate in 1.5 mol/L sulfuric acid, liquid-to-solid 8, 50 °C. Direct leach. No oxidative roast.
5. Filter the residue on the Nutsche filter.
6. In the same dirty tank, add calcium carbonate until fluoride is sunk as CaF2, then magnesium oxide to the iron and thorium pH window. Filter the cake.
7. Electrolyze in the divided cerium cell at 1.62 V vs SHE, then raise pH to 4.8 and filter the cerium cake. Eight faradays per mole of cerium.
8. Separate in one mixer-settler, run as a batch countercurrent cascade. Heavies, 20 stages, feed stage 9. Neodymium, 32 stages, feed stage 19. Praseodymium, 33 stages, feed stage 19. Lanthanum remains in the raffinate.
9. Precipitate each aqueous product with oxalic acid in the clean tank. About 1.13 kg oxalic acid dihydrate per kg oxide is the stoichiometric order of magnitude.
10. Filter, then calcine. Assay the oxide.

Oxidative roasting at 550–600 °C is a published bastnäsite route. It is left out because that roast drives cerium toward CeO2, and this plant needs cerium in the leach liquor as Ce3+ so the electrochemical gate can take it out later.

## Why the column was replaced

A published rare-earth extraction column needs about 0.86–1.06 m of height per theoretical stage. Thirty-three stages at 0.95 m is 31 m of column. A sieve-plate stack at 100 mm spacing does not create 33 theoretical stages. One mixer-settler does create one theoretical stage when the phases are mixed to equilibrium and then settled. The batch cascade reuses that one stage. Stage counts stay 20, 32, and 33. The machine count stays at one contactor.

Settler area is 0.056 m2 if the phases disengage at 0.4 mm/s and the batch settles in 10 minutes. That velocity is an assumption. Measure the disengagement time on the real solvent before cutting the settler.

## Materials of construction

The dirty side sees sulfuric acid and fluoride. Glass, silica, carbon steel, and alloy C-276 are the wrong wetted materials there. C-276 is usable in sulfuric acid and is not recommended for hydrofluoric acid. The wetted dirty side is PTFE inside a steel shell: dirty tank, filter, scrubber.

After the fluoride cake is filtered, the clean tank and the mixer-settler are PVDF. The cerium cell body is PTFE. The anode is mixed-metal-oxide on titanium. The cathode is titanium. The reference electrode is Ag/AgCl.

Jaw liners and mill liners are austenitic manganese steel. Shafts are 42CrMo4. The calciner hearth is alumina. The product furnace and the parts furnace are separate machines, so quench scale cannot enter an oxide lot.

## How each machine is made

Shared route for fabricated machines:

1. Cut plate.
2. Roll shells where the part is a cylinder.
3. Weld the steel structure.
4. Heat-treat according to `HEAT_TREATMENT.md`.
5. Machine shafts, bores, and jaw seats on a lathe and a mill.
6. Line the dirty vessels with PTFE after the steel has been heat-treated. A lined vessel is not reheated to the steel stress-relief temperature.
7. Fit the bought-in items that this shop does not make: motors, the membrane sheet, the ICP grating and detector, heater wire.

Casting is not required for the first build. Jaw liners and mill liners are plate, bolted in, then solution-treated and quenched.

### Jaw crusher

Side plates, fixed jaw seat, pitman, eccentric shaft, toggle plate, flywheel, gap adjuster. The toggle plate is the sacrificial part: it breaks before the frame if tramp metal enters. Shaft is turned, then quenched and tempered. Liners are manganese plate.

### Ball mill

Rolled shell, two heads, two trunnions, bolted manganese liners, girth gear, bearing stands. Trunnions are machined in line after welding so the mill runs true. Operating speed is 75% of critical speed.

### Screen

One deck, one mesh at 75 µm, eccentric drive, oversize chute back to the mill. A second deck is not fitted.

### Flotation cells

Rolled tank, standpipe, impeller, shaft, froth launder. The cleaner is the same design at 0.75 scale. Air enters down the standpipe.

### Dirty tank

Steel shell, PTFE liner, lid, agitator, 1 kW immersion heater, vent to the scrubber. Working volume is about 13 L. The heater duty to bring the leach liquor from 25 °C to 50 °C is 1.39 MJ.

### Nutsche filter

Closed steel shell, PTFE liner, perforated plate, cloth, lid, pressure nozzle, filtrate nozzle, cake door. One filter serves every cake. It is washed between duties. Area from a 25 mm cake is 0.058 m2.

### Scrubber

PTFE-lined shell, packing, spray, circulation pump. Gas from the dirty tank and from the calciner afterburner enters here.

### Cerium cell

PTFE box, cation membrane, MMO-titanium anode, titanium cathode, Ag/AgCl reference, gas vent. Anode area 0.10 m2. The rectifier is a separate cabinet: transformer, DC bus, ammeter, voltmeter, 25 A at about 2.2 V.

### Mixer-settler

PVDF mixer box, impeller, PVDF settler, weir, organic pump, aqueous pump. Intermediate stage solutions are stored in bottles between contacts. Those bottles are not machines.

### Clean tank

PVDF vessel, agitator, lid. It never receives leach slurry or impurity cake.

### Calciner

Steel shell, ceramic-fiber lining, alumina hearth, Kanthal-type elements, door, thermocouple, afterburner. The afterburner is part of this machine because oxalate decomposition releases carbon monoxide. Off-gas then goes to the scrubber.

### ICP enclosure

Optical bench, enclosure, torch, spray chamber, sample pump, slit, grating mount, detector mount, RF envelope. The enclosure, torch tube, and mounts are fabricated here. The ruled grating and the detector are precision optical parts. A grating made in this shop will not support a 99.9% purity claim until its resolution is measured on the adopted lines.

### Heat-treatment furnace and quench tank

The parts furnace reaches 1150 °C. The quench tank holds agitated water for manganese steel and a separate oil charge for shafts. This furnace does not calcine product.

## STEP files

The operating sheet is `OPERATIONS.md`. The batch masses are `BATCH_SHEET.md`. The stock list is `BILL_OF_MATERIALS.md`.

Rebuild with:

```powershell
python models\size_plant.py
python manufacturing\cad\build_step.py
python manufacturing\cad\verify_step.py
```

| File | Machine |
| --- | --- |
| `manufacturing/cad/step/01_jaw_crusher.step` | Jaw crusher |
| `manufacturing/cad/step/02_ball_mill.step` | Ball mill |
| `manufacturing/cad/step/03_screen.step` | Screen |
| `manufacturing/cad/step/04_flotation_rougher.step` | Rougher flotation cell |
| `manufacturing/cad/step/05_flotation_cleaner.step` | Cleaner flotation cell |
| `manufacturing/cad/step/06_dirty_tank.step` | Dirty tank |
| `manufacturing/cad/step/07_nutsche_filter.step` | Nutsche filter |
| `manufacturing/cad/step/08_scrubber.step` | Scrubber |
| `manufacturing/cad/step/09_cerium_cell.step` | Cerium cell |
| `manufacturing/cad/step/10_rectifier.step` | Rectifier |
| `manufacturing/cad/step/11_mixer_settler.step` | Mixer-settler |
| `manufacturing/cad/step/12_clean_tank.step` | Clean tank |
| `manufacturing/cad/step/13_calciner.step` | Calciner |
| `manufacturing/cad/step/14_icp_enclosure.step` | ICP enclosure |
| `manufacturing/cad/step/15_heat_treat_furnace.step` | Heat-treatment furnace |
| `manufacturing/cad/step/16_quench_tank.step` | Quench tank |
| `manufacturing/cad/step/17_dehydration_cell.step` | Dehydration kill-test cell |
| `manufacturing/cad/step/18_clay_exchange_column.step` | Clay exchange column |
| `manufacturing/cad/step/19_europium_cell.step` | Europium cell |
| `manufacturing/cad/step/20_kinetic_cell.step` | Kinetic kill-test cell |
| `manufacturing/cad/step/21_fluoride_dryer.step` | Fluoride dryer |
| `manufacturing/cad/step/22_reduction_furnace.step` | Reduction furnace |
| `manufacturing/cad/step/23_alkali_cracker.step` | Monazite and xenotime cracker |
| `manufacturing/cad/step/24_cold_trap.step` | Fluoride and ammonia cold trap |
| `manufacturing/cad/step/25_clay_liquor_tank.step` | Clay campaign liquor tank |

The STEP files are AP214 assemblies and can be opened and edited in FreeCAD, SolidWorks, or any other STEP CAD system. The parametric source is `manufacturing/cad/build_step.py`. Change a dimension there and rebuild.

These models are fabrication layouts: named solids, wall thicknesses, base plates, and four 12 mm holes 18 mm in from each corner. They are not toleranced shop drawings. Weld preps and fits stay open until the kill tests fix the leach temperature, the settler velocity, and the real ore grade.

## Expansion machines

| File | Machine |
| --- | --- |
| `manufacturing/cad/step/26_mixer_settler_bank.step` | Sixteen-stage mixer-settler bank |
| `manufacturing/cad/step/27_mercury_retort.step` | Mercury retort for lamp phosphor |
| `manufacturing/cad/step/28_mercury_condenser.step` | Mercury condenser and carbon guard |
| `manufacturing/cad/step/29_double_sulfate_tank.step` | Double-sulfate precipitation tank |
| `manufacturing/cad/step/30_acid_bake_kiln.step` | Acid-bake kiln for polishing powder |
| `manufacturing/cad/step/31_ion_exchange_column.step` | Paired ion-exchange columns |
| `manufacturing/cad/step/32_distillation_retort.step` | Vacuum reduction-distillation retort |
| `manufacturing/cad/step/33_vacuum_pump_set.step` | Vacuum pump set |
| `manufacturing/cad/step/34_alloy_reduction_retort.step` | Intermediate-alloy reduction retort |
| `manufacturing/cad/step/35_arc_melter.step` | Arc melter |
| `manufacturing/cad/step/36_dry_box.step` | Inert dry box |
| `manufacturing/cad/step/37_neutralization_tank.step` | Lime neutralization tank |
| `manufacturing/cad/step/38_water_recycle_skid.step` | Water recycle skid |
| `manufacturing/cad/step/39_control_cabinet.step` | Control cabinet |
| `manufacturing/cad/step/40_product_packaging_station.step` | Product packaging station |

The source is `manufacturing/cad/build_expansion_step.py`. `manufacturing/cad/build_layout.py` places all 40 machines in five zones on a 17.9 by 7.5 m floor and writes `manufacturing/cad/plant_layout.step` and `manufacturing/layout.json`.
