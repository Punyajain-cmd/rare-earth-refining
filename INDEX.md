# Project index

Every project file, from the first-principles notes through the batch plant. Model numbers are not plant assays. `__pycache__` is omitted.

## Start here

| File | Contents |
| --- | --- |
| `README.md` | How the program is organized and how to recompute tables |
| `index.html` | Landing page that opens the static site |
| `.gitignore` | Keeps `__pycache__` out of the repository |
| `.nojekyll` | Lets GitHub Pages serve the site files as they are |
| `INDEX.md` | This list |
| `MANIFEST.md` | Package note |
| `REPORT.md` | Closed separation design, what is built, what is killed |
| `IDEA.md` | Dehydration pore, kinetic ligand, cerium finish |
| `PLANT.md` | Minimum bastnäsite line |
| `MANUFACTURING.md` | Build route, materials, STEP list |
| `MACHINE_DESIGN.md` | Each machine, duty and size |
| `HEAT_TREATMENT.md` | Oxide calcination and parts heat treatment |
| `OPERATIONS.md` | One-batch operating procedure |
| `BATCH_SHEET.md` | 1 kg oxide mass and energy sheet |
| `BILL_OF_MATERIALS.md` | Reagents, stock, bought-in parts |
| `CLAY.md` | Ionic-clay line |
| `MAGNET.md` | Magnet-scrap line |
| `PHOSPHATE.md` | Monazite and xenotime lines |
| `LINE_OPERATIONS.md` | Clay, magnet, and phosphate operating procedures |
| `LINE_BATCH.md` | Clay, magnet, phosphate, and metal batch sheets |
| `SAFETY.md` | Hydrogen fluoride, hydrogen, caustic, thorium, and furnace limits |
| `WASTE.md` | Returned streams and held wastes |
| `COMMISSIONING.md` | Measurements required before the plant is called commissioned |
| `COMPLETE.md` | What is finished and what only a measurement can close |
| `METAL.md` | Fluoride conversion and calcium reduction |
| `papers/design_study.md` | Design-study paper. Model results, not assays |
| `site/` | Static site for the design study |
| `papers/expansion_study.md` | Expansion study paper |
| `ELEMENT_TRAINS.md` | Full element trains and cascade sensitivity |
| `SECONDARY_FEEDS.md` | Lamp phosphor, NiMH, polishing powder, SmCo, bauxite residue |
| `TECHNIQUES.md` | Screens for the remaining separation techniques |
| `METAL_ROUTES.md` | Metal route for every rare earth |
| `SCALE_UP.md` | Scale-up, utilities, controls, economics, quality |
| `EXPANSION_TABLES.md` | Generated expansion result tables |
| `ree.py` | Command-line access to the models |
| `PUBLISH.md` | Where the project is published |
| `SOURCES.md` | Constants and literature used |

## Design corpus

| File | Contents |
| --- | --- |
| `A_first_principles.md` | Radii, hydration, kinetics, valence, why neighbors are hard |
| `B_liberation_extraction.md` | Clay exchange, bastnäsite leach, phosphate crack |
| `C_impurity_rejection.md` | Iron, thorium, aluminum, fluoride, phosphate |
| `D_intra_ree_separation.md` | Separation techniques from the physical handles |
| `E_product_finishing.md` | Oxide finishing and why aqueous metal winning fails |
| `F_flowsheets_evaluation.md` | Combined trains and kill tests |

## Experiments

| File | Contents |
| --- | --- |
| `experiments/A_analytics_protocol.md` | ICP lines and the purity-claim rule |
| `experiments/B_clay_exchange_protocol.md` | Clay exchange kill test |
| `experiments/B_phosphate_crack_protocol.md` | Alkali crack and thorium cake |
| `experiments/C_impurity_protocol.md` | Iron, thorium, and aluminum window |
| `experiments/D1_valence_gate_protocol.md` | Cerium and europium cells |
| `experiments/D4_cascade_protocol.md` | Heavies, neodymium, praseodymium |
| `experiments/D5_dehydration_protocol.md` | Yttrium/holmium and dysprosium/holmium kill test |
| `experiments/D6_kinetic_protocol.md` | Kinetic-cell kill test |
| `experiments/E1_metal_protocol.md` | Fluoride and metal lot |
| `experiments/results/model_kill_tests.json` | Gate model grid |
| `experiments/results/flowsheet_balance.json` | Bastnäsite cascade balance |
| `experiments/results/closeout_balance.json` | Clay and magnet balances |
| `experiments/results/idea_targets.json` | Dehydration, kinetic, and cerium-finish targets |
| `experiments/results/phosphate_balance.json` | Monazite and xenotime balances |
| `experiments/G1_secondary_feed_protocol.md` | Secondary feed kill tests |
| `experiments/G2_mixer_settler_protocol.md` | Mixer-settler β and efficiency |
| `experiments/G3_metal_route_protocol.md` | Metal route trials |
| `experiments/results/expansion.json` | Expansion model results |

## Models and tests

| File | Contents |
| --- | --- |
| `models/ree_data.py` | Radii, hydration, redox, feeds constants |
| `models/separation.py` | Beta, Fenske, hydration residual |
| `models/electrochemistry.py` | Nernst conversion and energy |
| `models/valence_gate.py` | Cerium and europium gates |
| `models/hydrolysis.py` | Precipitation windows |
| `models/opposing.py` | Holdback separation factor |
| `models/analytics.py` | Assay lines and purity rule |
| `models/feeds.py` | Design feeds for all ten sources |
| `models/cascade.py` | Countercurrent stage search |
| `models/kinetic.py` | Kinetic beta and ligand slowdown |
| `models/flowsheet.py` | Bastnäsite, clay, magnet, monazite, and xenotime trains |
| `models/dehydration.py` | Hydration-gap separation factors |
| `models/cerium_finish.py` | 8-faraday finish search |
| `models/size_plant.py` | 1 kg batch machine sizing |
| `models/size_lines.py` | Clay, magnet, phosphate, metal, and waste sizing |
| `models/run_phosphate.py` | Writes the phosphate balance |
| `models/run_program.py` | Writes `models/program_tables.json` |
| `models/run_experiments.py` | Writes the kill-test JSON |
| `models/run_flowsheet.py` | Writes the bastnäsite balance |
| `models/run_closeout.py` | Writes the clay and magnet balance |
| `models/run_idea.py` | Writes the idea targets |
| `models/program_tables.json` | Program tables |
| `models/exact_cascade.py` | Exact cascade solver and polish search |
| `models/element_train.py` | Full element train planner |
| `models/sensitivity.py` | Cascade sensitivity and binary cascades |
| `models/batch_countercurrent.py` | Batch countercurrent startup |
| `models/stoichiometry.py` | Oxide, fluoride, and oxalate stoichiometry |
| `models/techniques.py` | Screens for D-T2 and D-T6 to D-T10 |
| `models/secondary.py` | Secondary feed sizing |
| `models/metal_routes.py` | Metal routes and charges |
| `models/scale_up.py` | Scale-up, energy, and water |
| `models/economics.py` | Illustrative economics calculator |
| `models/controls.py` | Control loops, interlocks, schedule |
| `models/quality.py` | ICP coverage, closure, lot release |
| `models/run_expansion.py` | Writes the expansion results |
| `models/write_tables.py` | Writes `EXPANSION_TABLES.md` |
| `models/build_site.py` | Writes the expansion site pages |
| `tests/test_expansion.py` | Expansion regressions |
| `tests/test_model_kills.py` | Gate regressions |
| `tests/test_flowsheet.py` | Bastnäsite balance regressions |
| `tests/test_closeout.py` | Clay and magnet regressions |
| `tests/test_idea.py` | Idea-target regressions |
| `tests/test_plant.py` | Batch sizing and STEP inventory |
| `tests/test_phosphate.py` | Phosphate feed and balance limits |

## Manufacturing CAD

| File | Contents |
| --- | --- |
| `manufacturing/design_basis.json` | Sized bastnäsite batch numbers |
| `manufacturing/line_basis.json` | Clay, magnet, phosphate, metal, and waste numbers |
| `manufacturing/cad/build_step.py` | Parametric source for the STEP models |
| `manufacturing/cad/verify_step.py` | Reimports every STEP and counts solids |
| `manufacturing/cad/step/01_jaw_crusher.step` | Jaw crusher |
| `manufacturing/cad/step/02_ball_mill.step` | Ball mill |
| `manufacturing/cad/step/03_screen.step` | 75 µm screen |
| `manufacturing/cad/step/04_flotation_rougher.step` | Rougher cell |
| `manufacturing/cad/step/05_flotation_cleaner.step` | Cleaner cell |
| `manufacturing/cad/step/06_dirty_tank.step` | Leach and impurity tank |
| `manufacturing/cad/step/07_nutsche_filter.step` | Filter |
| `manufacturing/cad/step/08_scrubber.step` | Scrubber |
| `manufacturing/cad/step/09_cerium_cell.step` | Cerium cell |
| `manufacturing/cad/step/10_rectifier.step` | Rectifier |
| `manufacturing/cad/step/11_mixer_settler.step` | Mixer-settler |
| `manufacturing/cad/step/12_clean_tank.step` | Product precipitation tank |
| `manufacturing/cad/step/13_calciner.step` | Calciner and afterburner |
| `manufacturing/cad/step/14_icp_enclosure.step` | ICP enclosure |
| `manufacturing/cad/step/15_heat_treat_furnace.step` | Parts furnace |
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
| `manufacturing/cad/step/26_mixer_settler_bank.step` | Mixer settler bank |
| `manufacturing/cad/step/27_mercury_retort.step` | Mercury retort |
| `manufacturing/cad/step/28_mercury_condenser.step` | Mercury condenser |
| `manufacturing/cad/step/29_double_sulfate_tank.step` | Double sulfate tank |
| `manufacturing/cad/step/30_acid_bake_kiln.step` | Acid bake kiln |
| `manufacturing/cad/step/31_ion_exchange_column.step` | Ion exchange column |
| `manufacturing/cad/step/32_distillation_retort.step` | Distillation retort |
| `manufacturing/cad/step/33_vacuum_pump_set.step` | Vacuum pump set |
| `manufacturing/cad/step/34_alloy_reduction_retort.step` | Alloy reduction retort |
| `manufacturing/cad/step/35_arc_melter.step` | Arc melter |
| `manufacturing/cad/step/36_dry_box.step` | Dry box |
| `manufacturing/cad/step/37_neutralization_tank.step` | Neutralization tank |
| `manufacturing/cad/step/38_water_recycle_skid.step` | Water recycle skid |
| `manufacturing/cad/step/39_control_cabinet.step` | Control cabinet |
| `manufacturing/cad/step/40_product_packaging_station.step` | Product packaging station |
| `manufacturing/cad/build_expansion_step.py` | Parametric source for machines 26 to 40 |
| `manufacturing/cad/build_layout.py` | Plant layout builder |
| `manufacturing/cad/plant_layout.step` | Plant layout model |
| `manufacturing/layout.json` | Machine positions and footprints |
| `canvases/rare-earth-af-program.canvas.tsx` | Program chart |
| `canvases/valence-gate-results.canvas.tsx` | Valence-gate chart |
| `canvases/bastnasite-cascade.canvas.tsx` | Bastnäsite cascade chart |
| `canvases/program-closeout.canvas.tsx` | Closeout chart |
| `canvases/dehydration-gate.canvas.tsx` | Dehydration-gate chart |
| `site/index.html` | Site home |
| `site/paper.html` | Site design study |
| `site/feeds.html` | Site feed routes |
| `site/machines.html` | Site machine list |
| `site/phosphate.html` | Site phosphate routes |
| `site/limits.html` | Site unmeasured limits |
| `site/expansion.html` | Site expansion study |
| `site/secondary.html` | Site secondary feeds |
| `site/trains.html` | Site element trains |
| `site/calculator.html` | Site cascade calculator |
| `site/metals.html` | Site metal routes |
| `site/scale.html` | Site scale-up and controls |
| `site/layout.html` | Site plant layout |
| `site/style.css` | Site styles |
| `site/README.md` | Hugging Face Space card |

## Still unmeasured

The project state is in `COMPLETE.md`. No bench cell and no feed lot have been run. The open measurements are the feed assays, direct-leach recovery, clay exchange recovery, phosphate-crack recovery, solvent settling time, mixer equilibrium time, ICP calibration, the dehydration transport ratio, kinetic-ligand slowdown, fluoride dryness, metal assays, mixer-settler efficiency, secondary-feed recoveries, and metal-route yields. Clay terbium/dysprosium stays at a 99.8% claim until yttrium bleed is measured lower.
