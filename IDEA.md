# The idea, taken one step past the cascade

The holdback cascade is an improved solvent circuit. The idea is a separation that uses a physical difference the radius slope does not. Three of those differences are now sized. They are design targets, not measured membranes or ligands.

## 1. Dehydration gate

A pore that makes the ion pay part of its hydration-enthalpy gap produces a separation factor directly. Industrial extractants sample only about 2% of that gap. The design question is how much of the gap a pore must sample.

| Pair | Gap (kJ/mol) | β if 8% is sampled | Fenske stages at 8% | Fraction of the gap needed for β = 5 |
| --- | --- | --- | --- | --- |
| Pr/Nd | 30 | 2.63 | 14 | 13% |
| Tb/Dy | 8 | 1.29 | 54 | 50% |
| Dy/Ho | 56 | 6.09 | 8 | 7.1% |
| Y/Ho | 40 | 3.64 | 11 | 10% |
| Y/Dy | 16 | 1.68 | 27 | 25% |
| Y/Er | 54 | 5.71 | 8 | 7.4% |
| Sm/Eu | 52 | 5.36 | 8 | 7.7% |
| Gd/Tb | 42 | 3.88 | 10 | 9.5% |

What this decides:

- At 8% of the gap, praseodymium/neodymium reaches β 2.63. That matches the holdback cascade (β 2.46). A dehydration pore is not a better neodymium machine unless it samples about 13% of the gap, where β reaches 5 and the Fenske floor falls to about 8 stages.
- Terbium/dysprosium has only an 8 kJ/mol gap. Sampling 8% gives β 1.29. Reaching β 5 would mean sampling half the gap. Do not assign the hard magnet pair to this gate.
- Dysprosium/holmium, yttrium/erbium, and samarium/europium are the pairs the pore is for. They reach β 5 when the pore samples 7–8% of the gap.
- Yttrium and holmium are the pair the radius slope cannot split, because this project gives them the same separation index. Their hydration gap is 40 kJ/mol. At 14% sampled, β is 9.6 and the Fenske floor is 6 stages. That is the clay product: the 320 g yttrium/holmium pair from 1 kg of clay oxide.

The pore specification is therefore pair-specific. Build it first for yttrium/holmium and dysprosium/holmium. Require a measured transport ratio of at least 5 on a binary solution before it enters a flowsheet.

## 2. Kinetic ligand clock

Gadolinium/ytterbium already has an apparent β of 18.5 when the faster ion is half loaded. The aqua-ion half-time is 5.8×10−10 s. A contactor cannot use that clock.

To put the half-load at 1 second, a ligand must slow both ions by a factor of **1.7×10⁹**, and by the same factor. The rate ratio, and therefore the β of 18.5, stays. Ten seconds of contact needs a slowdown of 1.7×10¹⁰.

The same slowdown applied to terbium/dysprosium leaves β at 1.20. Slowing the clock does not create a rate ratio that is not there.

Ligand requirement: retard ligand exchange by about 10⁹ relative to the aqua ion, equally across the pair, and prove the selectivity collapses when the contact is long. If it does not collapse, the cut is equilibrium chemistry and belongs in the cascade, not in this gate.

## 3. Finish the cerium so the 45-stage column goes away

The adopted 4-faraday gate at 1.55 V and pH 4.2 removes 97.3% of the cerium and leaves 13 g in 1 kg of bastnäsite oxide. That 13 g is why a cerium/lanthanum split takes 45 stages.

Precipitation, not only charge, caps the removal. At pH 4.2 the ceric solid does not finish dropping. The search finds a point that leaves under 1 g of cerium and loses 0.11% of the neodymium:

| | 4 F, the 95% bar | 8 F, delete the leftover column |
| --- | --- | --- |
| Potential | 1.55 V | 1.62 V |
| pH | 4.2 | 4.8 |
| Cerium left in 1 kg oxide | 13 g | 0.89 g |
| Neodymium loss | 0.02% | 0.11% |
| Energy at 2.2 V | 0.69 kWh/kg | 1.35 kWh/kg |

Use 4 faradays to pass the kill test. Use 8 faradays at 1.62 V and pH 4.8 when the goal is to skip the residual cerium column. The extra 0.66 kWh/kg replaces 45 stages.

## What to do with this

1. Keep the holdback cascade for praseodymium/neodymium and for terbium/dysprosium.
2. Build the dehydration pore against yttrium/holmium and dysprosium/holmium, with β ≥ 5 as the kill test.
3. Build the kinetic ligand only for a pair whose aqua-ion rate ratio is already large, and specify a 10⁹ slowdown.
4. On the cerium cell, add the 8-faraday finish once the 4-faraday kill test has passed.
