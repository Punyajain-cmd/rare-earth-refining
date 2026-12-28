# Machine design

Each machine does one physical job. Dimensions below are the design basis in `manufacturing/design_basis.json`. STEP models are in `manufacturing/cad/step/`.

## Jaw crusher

Rock breaks when the jaw pressure exceeds its fracture strength. The moving jaw closes through a nip angle of 22°. Rock-on-steel friction is near 0.3, and the corresponding limiting nip is near 33°, so 22° holds the lump instead of spitting it out.

- Gape 80 mm, width 120 mm, closed side 12 mm
- Manganese liners, 42CrMo4 eccentric shaft, sacrificial toggle
- STEP: `01_jaw_crusher.step`

A second crusher is omitted. The mill takes 12 mm feed.

## Ball mill

Balls are lifted and dropped. Critical speed is `42.3 / sqrt(D)` rpm with D in metres. At D = 0.30 m inside the liners, critical speed is 77.2 rpm. The mill runs at 75% of that, 57.9 rpm. Length is 0.40 m. Ball charge at 35% of mill volume is about 45 kg.

Bond energy, using the literature bastnäsite work index 6.96 kWh/t, from 12 mm to 75 µm, is 0.12 kWh for 16.67 kg of ore. The motor is larger than that batch energy because the mill must lift the ball charge, not because the ore itself stores 0.12 kWh.

- STEP: `02_ball_mill.step`

## Screen

One deck at 75 µm. Undersize goes to flotation. Oversize returns to the mill. The aperture matches the leach size. If the mesh blinds, the circuit is not closed and the leach size is not under control.

- STEP: `03_screen.step`

## Flotation cells

Bastnäsite rides bubbles. Gangue stays in the pulp. The rougher makes the concentrate. The cleaner repeats the split so the leach does not spend acid on barren rock.

- Rougher tank about 280 mm diameter
- Cleaner at 0.75 of that size
- STEP: `04_flotation_rougher.step`, `05_flotation_cleaner.step`

Both cells are omitted if the feed is already concentrate.

## Dirty tank

One PTFE-lined vessel leaches, then sinks fluoride, then drops iron and thorium. Diameter 320 mm, straight side 280 mm. Agitator, 1 kW heater, vent.

Leach setpoint used for sizing: 50 °C. Published roasted-bastnäsite leaches also sit near 50 °C. A direct leach of unroasted concentrate is a kill test on the first lot. The heater can hold 50 °C. It is not a roaster.

- STEP: `06_dirty_tank.step`

## Nutsche filter

Pressure pushes liquor through cloth. The closed shell contains acid mist. Diameter follows a 25 mm cake and is about 270 mm. One filter, washed between cakes.

- STEP: `07_nutsche_filter.step`

## Scrubber

Water contacts the gas. Hydrogen fluoride and acid leave the vapor. Packed section about 0.5 m in a 160 mm lined shell.

- STEP: `08_scrubber.step`

## Cerium cell and rectifier

The anode is held at 1.62 V vs SHE. Cerium(III) becomes cerium(IV). At pH 4.8 the ceric solid drops. Eight faradays per mole is 2.70 million coulombs for this batch. At 25 A the electrolysis takes 30.1 hours. Anode area 0.10 m2 at 250 A/m2.

The membrane keeps cathode hydrogen away from the anode liquor. The reference electrode is what makes the 1.62 V setpoint real.

- STEP: `09_cerium_cell.step`, `10_rectifier.step`

## Mixer-settler

Mixing brings the two phases toward equilibrium. Settling splits them. That pair is one theoretical stage. The settler area is 0.056 m2 on the 0.4 mm/s disengagement assumption.

The cascade is batch countercurrent. For the praseodymium cut, stage solutions are contacted in the order the 33-stage balance requires, with feed at stage 19. The same machine then runs the next campaign.

- STEP: `11_mixer_settler.step`

## Clean tank

PVDF, 300 mm diameter, 320 mm straight side, agitator. Oxalate precipitation only.

- STEP: `12_clean_tank.step`

## Calciner

Hearth, fiber lining, elements, thermocouple, afterburner. Schedule is in `HEAT_TREATMENT.md`. The afterburner is required by the oxalate route.

- STEP: `13_calciner.step`

## ICP enclosure

The assay instrument. Fabricated parts are the bench, enclosure, torch, spray chamber, and mounts. Resolution depends on the grating. The purity claim waits on a measured calibration, not on the enclosure drawing.

- STEP: `14_icp_enclosure.step`

## Heat-treatment furnace and quench tank

Manufacturing machines. They make the liners and shafts usable. They are not part of the oxide flow.

- STEP: `15_heat_treat_furnace.step`, `16_quench_tank.step`

## Dehydration cell

Two chambers, a clamped membrane, two pumps, two sample ports. It measures a transport ratio. It does not enter the bastnäsite batch. Kill test: measured ratio at least 5 on binary yttrium/holmium and on binary dysprosium/holmium. Protocol: `experiments/D5_dehydration_protocol.md`.

- STEP: `17_dehydration_cell.step`

## Clay exchange column and liquor tank

Magnesium exchange, not acid. Column 600 mm inside diameter, 3000 mm tall, on the 0.10% grade assumption. The liquor tank holds one 300 L campaign and precipitates the rare-earth group.

- STEP: `18_clay_exchange_column.step`, `25_clay_liquor_tank.step`

## Europium cell and kinetic cell

The europium cell is inerted and used on clay. The kinetic cell only tests whether selectivity changes with time.

- STEP: `19_europium_cell.step`, `20_kinetic_cell.step`

## Fluoride dryer, cold trap, and reduction furnace

The dryer makes anhydrous fluoride. The cold trap takes ammonium fluoride and hydrogen fluoride before the scrubber. The reduction furnace holds 850 °C under argon.

- STEP: `21_fluoride_dryer.step`, `24_cold_trap.step`, `22_reduction_furnace.step`

## Alkali cracker

Hot sodium hydroxide opens monazite and xenotime. Wetted parts are nickel. The cracker is not the PTFE dirty tank.

- STEP: `23_alkali_cracker.step`

## Loads that still need a measurement

- Real ore grade and concentrate grade
- Direct-leach recovery of unroasted bastnäsite at 50 °C
- Solvent disengagement velocity
- Mixer time to reach the stage efficiency assumed in the cascade model
- ICP calibration on the adopted lines

Until those five are measured, the STEP models are the build geometry for the kill-test plant, and the batch masses move if the grade moves.

## Expansion machines

| Machine | Duty | Build |
| --- | --- | --- |
| `26_mixer_settler_bank.step` | Sixteen-stage mixer-settler bank | PVDF mixers and settlers on a 2.7 m skid |
| `27_mercury_retort.step` | Mercury retort for lamp phosphor | Steel retort in a 760 °C furnace |
| `28_mercury_condenser.step` | Mercury condenser and carbon guard | Cooled condenser, sealed receiver, sulfur-carbon guard |
| `29_double_sulfate_tank.step` | Double-sulfate precipitation tank | 500 mm jacketed tank, 80 °C |
| `30_acid_bake_kiln.step` | Acid-bake kiln for polishing powder | Acid-resistant tray, 350 °C, fume stack |
| `31_ion_exchange_column.step` | Paired ion-exchange columns | Two 150 mm by 1 m columns |
| `32_distillation_retort.step` | Vacuum reduction-distillation retort | Tantalum crucible, 1450 °C furnace |
| `33_vacuum_pump_set.step` | Vacuum pump set | Roughing and high-vacuum pumps with cold baffle |
| `34_alloy_reduction_retort.step` | Intermediate-alloy reduction retort | Titanium crucible, 1000 °C |
| `35_arc_melter.step` | Arc melter | Water-cooled copper hearth, tungsten electrode |
| `36_dry_box.step` | Inert dry box | Glove ports, antechamber, gas purifier |
| `37_neutralization_tank.step` | Lime neutralization tank | 650 mm tank with pH probe |
| `38_water_recycle_skid.step` | Water recycle skid | Two tanks, filters, pump |
| `39_control_cabinet.step` | Control cabinet | Operator panel and emergency stop |
| `40_product_packaging_station.step` | Product packaging station | Dust hood and balance |

The 16-stage bank replaces the single mixer-settler for production. The single unit remains the bench instrument.
