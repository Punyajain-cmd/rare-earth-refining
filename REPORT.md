# Rare-earth refining: closed design

This is the finished package. It is a first-principles design with model balances. It is not a measured plant, and no bench cell has been run yet.

The hard problem is neighboring rare earths. Their ions differ by about 0.01 Å. At a separation factor of 1.70 that is only 1.32 kJ/mol, and a real neodymium/praseodymium cascade still needs 56 stages. The techniques below exist to make that difference larger, or to stop treating unlike ions as if they were neighbors.

## What to build

| Decision | Technique | Condition |
| --- | --- | --- |
| Build | Assay rule | A 99.9% claim needs the impurity uncertainty below one third of the impurity budget |
| Build | Cerium anode gate | Sulfuric acid, 1.55–1.65 V vs SHE, pH 3.8–5.0, 4 faradays per mole of cerium |
| Build | Europium cathode gate | −0.45 to −0.60 V vs SHE, inert gas, 0.10 mol/L sulfate |
| Build | Holdback cascade | Strong aqueous holdback. Design β = 2.46 per atomic-number step |
| Build | Cut order | Heavies out before neodymium. Iron and thorium out before any ligand |
| Build | Magnet iron polish | pH 5.0 hydroxide cut before the magnet cascade |

## What is killed

| Proposal | Why it stops |
| --- | --- |
| Cerium gate at 3 faradays | 94.3% cerium removal. The bar is 95% |
| Nitric acid as the default cerium medium | Needs about 8 faradays and sits on oxygen evolution |
| Europium gate in air | Eu2+ is reoxidized. Removal is zero |
| Weak holdback ligand | Combined Pr/Nd β only 1.80. Does not beat the organic ligand by the required 15% |
| Neodymium cut while heavies remain | Purity cannot exceed 89.6% on the bastnäsite feed. Extra stages do not help |
| Tb/Dy split by aqua-ion kinetics | Apparent β is 1.20. The rate ratio is too small |
| Free-ion magnetic separation | The force on a dissolved ion is too small to be a separator |

## Progress past this closeout

`IDEA.md` sizes the three handles the cascade does not use. A dehydration pore aimed at yttrium/holmium reaches β 3.6 if it samples 8% of a 40 kJ/mol gap, and β 9.6 at 14%. The same pore does not fix terbium/dysprosium (β 1.29 at 8%). A kinetic ligand for gadolinium/ytterbium must slow both ions by 1.7×10⁹ to make a 1-second contact, and the β stays 18.5. Raising the cerium gate from 4 faradays at 1.55 V to 8 faradays at 1.62 V and pH 4.8 leaves 0.89 g of cerium instead of 13 g, which is what deletes the 45-stage leftover column. The energy rises from 0.69 to 1.35 kWh per kg of oxide.

## What stays open

| Item | Why it is not adopted |
| --- | --- |
| Gd/Yb kinetic cut | Apparent β is 18.5 at short contact and falls to 1.01 when both ions are loaded. Aqua-ion half-times are about 10−9 s. A ligand must slow both ions by the same large factor before this is a contactor |
| Clay Tb/Dy at 99.9% | Yttrium bleed caps the group at 99.84%. Tighten the yttrium recovery, or accept 99.8% and polish |
| Yttrium from holmium | This model gives them the same separation index. The slope cannot split them. The product is a Y/Ho pair, 96.9% yttrium |
| Residual cerium/lanthanum column | 13 g of leftover cerium costs 45 stages. Raise cerium removal in the electrochemical cell instead |
| Membranes, coordination-number pores, photochemistry, crystallization | Designed from the physical handles. Not sized. Not a flowsheet unit until a mixed-feed kill test exists |

The holdback cascade still uses an organic phase. It cuts the stage count. It does not eliminate solvent.

## Bastnäsite, 1 kg rare-earth oxide

Design feed, Mountain Pass-like: La 332 g, Ce 491 g, Pr 43 g, Nd 120 g, Sm 8 g, Eu 1 g, Gd 2 g, Y 1 g, Dy 2 g.

Cerium gate at the adopted setpoint: 97.3% of the cerium reports to a 478 g cake at 99.98% cerium. Electrical energy is about 0.69 kWh per kg of mixed oxide if four faradays are passed at 2.2 V. One faraday at 85% current efficiency is about 0.20 kWh/kg.

| Product | Mass | Purity | Stages at β 2.46 | Stages at β 1.70 |
| --- | --- | --- | --- | --- |
| Cerium cake | 478 g | 99.98% Ce | electrochemical | electrochemical |
| Sm, Eu, Gd, Y, Dy | 14.0 g | 99.98% as a group | 20 | 32 |
| Neodymium | 120 g | 99.93% | 32 | 56 |
| Praseodymium | 42.9 g | 99.91% | 33 | 57 |
| Residual cerium | 13.1 g | 99.90% | 45 | not used |
| Lanthanum | 332 g | 99.9997% | left in raffinate | left in raffinate |

Masses sum to 1 kg. Recovery target on each cascade is 99.97%, so a leak does not spoil the next product.

## Ionic clay, 1 kg rare-earth oxide

Design feed, cerium-depleted: La 220, Ce 10, Pr 50, Nd 180, Sm 40, Eu 10, Gd 50, Tb 10, Dy 50, Y 310, Ho 10, Er 30, Yb 20, Lu 10, all in grams.

| Product | Mass | Purity or note | Stages |
| --- | --- | --- | --- |
| Cerium cake | 9.9 g | 98.1% Ce. Wash it. The cake is small, so a trace of other rare earths shows up as a low percentage | electrochemical |
| Light/heavy split | 540 g heavies, 450 g lights | both sides above 99.98% | 16 |
| Neodymium | 180 g | 99.96% | 39 |
| Praseodymium | 50 g | 99.94% | 27 |
| Lanthanum raffinate | 220 g | with the trace of cerium the gate did not take | — |
| Yttrium group vs Sm–Dy | 380 g over the cut | 99.99% group | 34 |
| Erbium and heavier | 60 g | 99.93% | 36 |
| Yttrium + holmium | 320 g | 96.9% yttrium. Holmium stays with yttrium | not separable here |
| Tb + Dy | — | stopped at a 99.84% ceiling by yttrium bleed | do not claim 99.9% yet |

## Magnet scrap, 1 kg NdFeB

Design magnet: Fe 660 g, Nd 223 g, Pr 68 g, Dy 16 g, Tb 3 g, B 10 g, Co 20 g.

At pH 5.0 the hydroxide cut drops 659.7 g of the iron and loses 0.19% of the rare earths. Iron left in the liquor is 0.29 g. That is low enough to enter the cascade and still high enough that an iron-sensitive ligand wants a second polish. Cobalt and boron are not part of the rare-earth cascade.

| Product | Mass | Purity | Stages |
| --- | --- | --- | --- |
| Tb + Dy, away from Nd + Pr | 19.0 g | 99.98% | 7 |
| Neodymium | 223 g | 99.99% | 37 |
| Praseodymium raffinate | 68 g | 99.94% | from the Nd cut |
| Dysprosium, from terbium | 16.0 g | 99.996% | 38 |
| Terbium raffinate | 3.0 g | 99.93% | from the Dy cut |

The 7-stage heavy cut is easy because terbium sits five atomic-number steps above neodymium. The neighbor cut, dysprosium from terbium, is the long one.

## First bench week

Do these in order. Do not scale a condition the model already failed.

1. Experiment A on a mixed standard. Lines, the purity-budget rule, and cerium/europium valence closure. Sheet: `experiments/A_analytics_protocol.md`.
2. Cerium cell, sulfuric acid, 1.55 V vs SHE, pH 4.2, 4 faradays. Kill if cerium removal is under 95% or neodymium loss is over 5%. Sheet: `experiments/D1_valence_gate_protocol.md`.
3. Europium cell under inert gas at −0.55 V. The same cell in air is a fail.
4. On that cerium filtrate: heavies, then neodymium, then praseodymium. Sheet: `experiments/D4_cascade_protocol.md`.

## Numbers that set the design

Neighboring Shannon CN8 radii differ by 0.008–0.017 Å. Neighboring hydration-enthalpy gaps are 8–56 kJ/mol. Sampling 2% of that gap reproduces industrial β values near 1.2–1.6. Sampling 8% pushes several pairs to about 2–6.

At 298 K, β = 1.5 is 1.01 kJ/mol and a Fenske floor of 34 stages for 99.9% on both ends. β = 2.46 is the holdback result. The real cascade is longer than the Fenske floor: 32 stages versus a floor near 15 for the neodymium/praseodymium pair.

Cerium(IV)/cerium(III) formal potentials: 1.44 V in 1 mol/L sulfuric acid, 1.61 V in nitric acid, 1.74 V in perchloric acid. Cerium(IV) precipitates near pH 2.7. Trivalent rare-earth hydroxides precipitate near pH 6–8. Europium(III)/europium(II) is −0.35 V. Samarium(III)/samarium(II) is −1.56 V, so the europium window does not reduce samarium. EuSO4 solubility product used here is 1.5×10−9.

## File index

The full file list, including the batch plant and STEP models, is `INDEX.md`. Phosphate feeds are in `PHOSPHATE.md`. On the 4-faraday monazite balance the lanthanum raffinate is 95.0%. The 8-faraday finish raises it to 99.65%, still short of 99.9%.

| File | What it is |
| --- | --- |
| `REPORT.md` | This closeout |
| `A_first_principles.md` … `F_flowsheets_evaluation.md` | The reasoning, stage by stage |
| `SOURCES.md` | Constants and where they came from |
| `models/` | Radii, Nernst gate, cascades, kinetics |
| `experiments/A_analytics_protocol.md` | Assay sheet |
| `experiments/D1_valence_gate_protocol.md` | Cerium and europium cell sheet |
| `experiments/D4_cascade_protocol.md` | Cascade order after cerium |
| `experiments/results/model_kill_tests.json` | Gate pass/fail grid |
| `experiments/results/flowsheet_balance.json` | Bastnäsite train |
| `experiments/results/closeout_balance.json` | Clay and magnet trains |
| `tests/test_model_kills.py` | Gate regressions |
| `tests/test_flowsheet.py` | Mass balance, purity ceiling, kinetic signature |

Recompute the fast checks with `python tests/test_model_kills.py` and `python tests/test_flowsheet.py`. `python models/run_flowsheet.py` searches the bastnäsite cascades and takes several minutes. `python models/run_closeout.py` sizes clay and magnet.
