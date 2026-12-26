# A first-principles design study of rare-earth separation

## Status

This is a design study. Every numerical balance in it is a model result or a stated assumption. No ore lot, clay lot, magnet lot, electrochemical cell, or reduction furnace from this project has been run. The study does not report measured recoveries, purities, or machine efficiencies.

## Problem

The rare earths Sc, Y, and La–Lu occur together. Neighboring lanthanide ions differ by about 0.01 Å in Shannon CN8 radius. At 298 K a separation factor of 1.5 is only 1.01 kJ/mol, and a high-purity neighboring-pair split then needs dozens of stages. A useful process has to use a larger physical difference where one exists, and use a cascade only where the remaining difference is still the radius slope.

The differences used here, largest first, are valence, hydration enthalpy, coordination number, and ligand-exchange kinetics. Magnetism of dissolved ions is too weak to be a separator.

## Method

Constants and the cascade search are in the project models. Shannon radii, hydration enthalpies, formal cerium potentials, and heavy-lanthanide water-exchange rates are literature values cited in `SOURCES.md`. The cascade is a linear equilibrium model at a constant separation factor per atomic-number step. Yttrium is given separation index 67, the same index used for holmium, because oxygen-donor extraction follows holmium rather than atomic number 39. That choice makes the slope unable to split Y from Ho. Their hydration gap remains available to a dehydration gate.

Three design feeds are rounded compositions, not mine assays: a bastnäsite oxide, a cerium-depleted ionic clay oxide, and 1 kg of NdFeB magnet.

## Separation results from the model

On the bastnäsite feed, a sulfuric cerium gate at 4 faradays, 1.55 V vs SHE, and pH 4.2 removes 97.3% of the cerium and leaves about 13 g per kg of oxide. An 8-faraday finish at 1.62 V and pH 4.8 leaves 0.89 g and loses 0.11% of the neodymium. That finish is what removes the 45-stage residual cerium/lanthanum cascade. The model energy at 2.2 V rises from 0.69 to 1.35 kWh per kg of oxide.

With a holdback cascade at β = 2.46 per atomic-number step, the bastnäsite cuts are 20 stages for the heavy group, 32 for neodymium, and 33 for praseodymium. The same cuts at the organic-only β of 1.70 take 32, 56, and 57 stages. A neodymium cut taken before the heavies cannot exceed 89.6% purity.

The europium gate passes in the model only under inert gas. In air the model removal is zero. Bastnäsite europium is 1 g per kg of oxide and is left in the heavy oxide. Clay europium is 10 g per kg and is given a cell.

On the clay feed, the slope leaves a 320 g yttrium/holmium pair at 96.9% yttrium. A dehydration pore that samples 8% of the 40 kJ/mol hydration gap gives a model β of 3.6, and 14% gives 9.6. The same pore at 8% gives only β 1.29 for terbium/dysprosium. The pore is a kill-test target. It is not a measured membrane. Clay terbium/dysprosium is capped at 99.84% by yttrium bleed.

On 1 kg of NdFeB, a pH 5.0 hydroxide cut leaves 0.29 g of iron and loses 0.19% of the rare earths. The magnet cuts are 7 stages for the terbium/dysprosium group, 37 for neodymium, and 38 for dysprosium from terbium.

A kinetic gadolinium/ytterbium cut needs a ligand that slows both ions by about 10^9 before a 1-second contact is meaningful. Terbium/dysprosium stays near β 1.20 and is not a kinetic cut.

## Plant

The bastnäsite line is a 1 kg oxide batch. Assumed grades are 6% ore and 60% concentrate. Machines are sized in `manufacturing/design_basis.json` and drawn as STEP assemblies. A sieve-plate column was rejected because published rare-earth extraction columns need about 1 m per theoretical stage. One mixer-settler is reused as a batch countercurrent cascade.

Clay is leached by magnesium exchange, not by acid destruction. Magnet scrap is dissolved, then polished at pH 5.0. Monazite and xenotime are cracked with sodium hydroxide, washed free of phosphate, dissolved in sulfuric acid, and stripped of thorium before the cascade. On the 4-faraday monazite balance the lanthanum raffinate is 95.0%. The 8-faraday finish raises that model raffinate to 99.65%, still short of 99.9%. Xenotime leaves yttrium and holmium as a pair. Metal is a separate finish: ammonium bifluoride to dry fluoride, then calcium reduction in a CaCl2 flux at 850 °C. Unfluxed reduction of NdF3 has to exceed the 1418 °C melting point of CaF2. Aqueous electrowinning is not used.

## What would falsify the design

The design fails if the 4-faraday cerium gate removes less than 95% of the cerium or loses more than 5% of the neodymium; if the europium gate is run in air; if a neodymium cut is taken before the heavies; if a dehydration membrane gives a binary transport ratio under 5 on Y/Ho or Dy/Ho; or if a kinetic candidate does not lose its selectivity at long contact. Those tests are written in the experiment sheets. They have not been performed.
