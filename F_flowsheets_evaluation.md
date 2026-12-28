# F. Integrated flowsheets, evaluation, and experimental program

## F1. Evaluation criteria

A technique stays in the program only if it can be scored on all of the following:

1. Neighboring-pair or valence-pair selectivity
2. Recovery of the target rare earth
3. Stage or contact count versus the solvent-extraction baseline
4. Kinetics and residence time
5. Reagent and solvent intensity, including recycle
6. Energy
7. Waste: acid, salt, organic, fluoride, phosphate, Th/U
8. Impurity tolerance after stage C
9. Ability to deliver a stage E product
10. Scale path from gram to kilogram

A high β with no phase split, no recycle, or no impurity tolerance is a laboratory observation, not a refining technique.

## F2. Flowsheet 1 — ion-adsorption clay

1. **B-T1** ion exchange with a closed Mg or NH4 cycle
2. **C-T1** hydrolysis reject of Al/Fe
3. **C-T2** group precipitation or direct concentrated liquor
4. **D-T1** Ce and Eu valence gates
5. **D-T4** light-pair cascade, Pr/Nd as the hard split
6. **D-T3** or **D-T5** heavy-pair train
7. **E-T1 / E-T2** oxide finishing

This feed is the cleanest chemically and the best first demonstration of new stage D techniques.

## F3. Flowsheet 2 — bastnäsite

1. **B-T2** fluoride-balanced leach
2. **C-T5** fluoride polish
3. **C-T1 / C-T3** Fe, Th if present, Ca/sulfate control
4. **D-T1** Ce removal first, because bastnäsite is Ce-rich
5. Remaining stage D and E as in F2

If fluoride is not closed, every later ligand and membrane is working in the wrong chemical system.

## F4. Flowsheet 3 — monazite or xenotime

1. **B-T3** alkali phosphate crack, optional **B-T5** activation
2. **C-T4** thorium-first rejection
3. **C-T5** phosphate polish
4. Stage D and E as above
5. Xenotime feeds go preferentially to the heavy-rare-earth train after the group cut

## F5. Flowsheet 4 — magnet scrap

1. Demagnetize, roast or dissolve NdFeB in acid
2. **C-T1** iron rejection is the main impurity problem
3. Optional Co recovery as a separate product
4. **D-T4** or a short equilibrium cascade for Nd/Pr, plus Dy/Tb if present
5. **E** oxide or metal

Secondary feed is the fastest route to a stage D test liquor because the mineral lattice problem is already solved.

## F6. Baseline comparison

| Metric | Industrial SX baseline | New-technique target |
| --- | --- | --- |
| Neighboring β | 1.2–3.2 | >3 on hard pairs, or kinetic equivalent |
| High-purity stages | dozens to hundreds | Fenske floor plus a small real-cascade margin |
| Ce removal | chemical oxidation + extraction | D-T1 potential-controlled valence gate |
| Organic inventory | large kerosene circuits | minimize; membranes, resins, or aqueous holdback where possible |
| Clay salt load | high ammonium | closed cation cycle |
| Monazite Th | must be isolated | C-T4 dedicated cake |

The Fenske floor at β = 1.5 and 99.9% binary purity is 34 stages. At β = 3 it is 13. At β = 10 it is 6. Those numbers are the quantitative reason to prefer valence, dehydration, kinetic, and opposing-selectivity techniques over another shallow equilibrium slope.

## F7. Experimental program

Work in this order. Each experiment has a kill criterion.

### Experiment A — constants and analytics

- ICP-OES or ICP-MS method for the rare-earth set plus Fe, Al, Ca, Th
- Ce3+/Ce4+ and Eu2+/Eu3+ checks
- Fluoride and phosphate assays

Kill: if neighboring rare earths cannot be assayed to the needed precision, no separation claim is valid.

### Experiment B — clay exchange

- Batch exchange isotherms with NH4+ and Mg2+
- Al co-extraction versus rare-earth recovery

Kill: recovery <80% or Al so high that C-T1 cannot clean the liquor.

### Experiment C — impurity window

- Hydrolysis curves for Fe, Th, Al, and a representative Ln3+ in the actual anion background

Kill: no pH window that drops Fe/Th without losing the rare-earth group.

### Experiment D1 — valence gate

- Electrochemical Ce oxidation and removal from a Ce/Nd mixture
- Electrochemical Eu reduction and sulfate trap from a Nd/Eu mixture

Kill: target removal <90% or co-loss of Nd >5%.

### Experiment D4 — opposing selectivity

- Pr/Nd β with extractant alone, holdback alone, and both

Kill: combined β not clearly above the better single-ligand β.

### Experiment D3 — kinetic cut

- Gd/Yb or Tb/Yb uptake versus residence time on a short contactor

Kill: selectivity independent of time, or selectivity explained entirely by film diffusion.

### Experiment D5 — dehydration gate

- Single-ion and mixed-ion transport through one water-stable pore membrane

Kill: membrane unstable in the feed acid, or no rate difference beyond ordinary hydrated-size sieving.

### Experiment E — finishing check

- Precipitate, calcine, and assay a D-T1 or D-T4 product

Kill: finishing adds neighboring-element or Fe contamination above the stage D spec.

## F8. Decision rule

Advance a technique to a kilogram-scale train only if:

- the kill test is passed on a mixed feed, not only on single-ion solutions
- recycle of the ligand, resin, membrane, or redox mediator is shown at least five times
- stage C impurity levels are representative of the chosen feedstock
- the product can be finished by stage E without losing purity

Until then the technique remains a candidate, not a flowsheet unit.

## F9. Model kill tests

`models/run_experiments.py` has been run. The numbers below are predictions. Bench results replace them when Experiment A and D1 are executed.

| Test | Setpoint | Result |
| --- | --- | --- |
| Ce, sulfate, 3 F | 1.55 V, pH 4.4 | 94.3% Ce removal. Fails the 95% bar |
| Ce, sulfate, 4 F | 1.55 V, pH 4.2 | 97.3% Ce removal, 0.02% Nd loss. Passes |
| Ce, nitrate, 8 F | 1.69 V, pH 4.2 | 95.1% Ce removal. Passes only on the oxygen-evolution edge |
| Eu, inert gas | −0.55 V | 94.3% Eu removal, Sm unchanged. Passes |
| Eu, air | −0.55 V | 0% Eu removal. Fails |
| Pr/Nd opposing ligands | organic slope matching β = 1.70, strong holdback | combined β = 2.46. Passes the 15% improvement rule |
| Pr/Nd, weak holdback | holdback level 0.2 | combined β = 1.80. Fails that rule |
| Fe/Th hydrolysis | design midpoints | usable cut near pH 4.6–5.5. Al needs its own later cut |

Sulfate is the cerium medium. The europium cell is inerted. Holdback ligand concentration is a kill variable, not a free parameter.

## F10. Bastnäsite balance

`models/run_flowsheet.py` puts 1 kg of a Mountain Pass-like REO through the 4-faraday sulfate gate and then a countercurrent cascade at the combined β of 2.46 per atomic-number step. Targets are 99.9% purity and 99.97% recovery, so a leak from one cut does not cap the next product. These are linear-equilibrium balances.

| Cut | Product | Mass | Purity | Stages at β 2.46 | Stages at β 1.70 |
| --- | --- | --- | --- | --- | --- |
| D-T1 | Ce cake | 478 g | 99.98% Ce | electrochemical | electrochemical |
| Heavy group | Sm+Eu+Gd+Y+Dy | 14.0 g | 99.98% group | 20 | 32 |
| Nd from La/Ce/Pr | Nd | 120 g | 99.93% | 32 | 56 |
| Pr from La/Ce | Pr | 42.9 g | 99.91% | 33 | 57 |
| Residual Ce from La | Ce | 13.1 g | 99.90% | 45 | not rerun |
| Raffinate | La | 332 g | 99.9997% | — | — |

Skipping the heavy cut caps neodymium purity at 89.6%. Heavier ions ride into the neodymium extract, and extra stages do not remove them.

The 45-stage cerium/lanthanum split is the cost of leaving 13 g of cerium after a 97.3% gate. Finishing cerium in the electrochemical cell is worth more than building that cascade.

On 1 kg of NdFeB, the adopted polish is pH 5.0. The model rejects 659.7 g of 660 g of iron, leaves 0.29 g of iron, and loses 0.19% of the rare earths. The earlier pH 4.5 point left 1.2 g of iron. A second polish is still required if the ligand is iron-sensitive.

## F11. Kinetic cut

At equal equilibrium capacity, a contact that loads half of the faster ion gives an apparent β of 18.5 for Gd/Yb and 1.20 for Tb/Dy. When the slower ion is 99% loaded, both fall to about 1.01. Gd/Yb is a kinetic group cut. Tb/Dy is not.

Aqua-ion half-times are sub-nanosecond. The rate ratio is usable only if a ligand slows both ions by the same large factor into the contactor’s time window.

## F12. Closeout

The design is closed in `REPORT.md`. Clay and magnet trains are in `experiments/results/closeout_balance.json`.

Adopt the sulfuric cerium gate at 4 faradays, the inert europium gate, and the holdback cascade with heavies removed first. Kill the 3-faraday cerium gate, the air-exposed europium gate, a neodymium cut taken before the heavies, and a kinetic Tb/Dy split. Yttrium and holmium are not separated by this slope. The clay Tb/Dy group is capped at 99.84% by yttrium bleed.

The bench sequence is Experiment A, then D1-Ce, then D1-Eu under inert gas, then the D4 cascade on the cerium filtrate.

## F13. Phosphate balances

`models/run_phosphate.py` writes `experiments/results/phosphate_balance.json`. Thorium is removed before the cascade. On the 4-faraday monazite balance, neodymium is 170 g at 99.96% and the lanthanum raffinate is 95.0%. The 8-faraday finish leaves 0.85 g of cerium and raises lanthanum to 99.65%. That is still short of 99.9%. Xenotime leaves a 605 g yttrium/holmium pair at 95.9% yttrium. The slope does not split that pair.

## F14. Expansion

`models/run_expansion.py` writes `experiments/results/expansion.json`. Full element trains are in `ELEMENT_TRAINS.md`, secondary feeds in `SECONDARY_FEEDS.md`, technique screens in `TECHNIQUES.md`, metal routes in `METAL_ROUTES.md`, and scale-up in `SCALE_UP.md`.
