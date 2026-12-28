# Full element trains, secondary feeds, and scale-up for a first-principles rare-earth plant

## Status

This is a design study that extends `papers/design_study.md`. Every number is a model result, a design assumption, or a literature starting point. No feed lot or machine from this project has been run.

## Abstract

The earlier study separated five feeds into light oxides and mixed heavy groups. This study solves the same linear cascade exactly, plans complete element-by-element trains, adds five secondary feeds, assigns a metal route to each of the sixteen stable rare earths, and scales the plant to 1000 kg of oxide per day.

## Exact cascade solution

The countercurrent cascade with constant extraction factors is a tridiagonal linear system. Solving it directly reproduces the iterative solution to about 1e-8 g and makes exhaustive searches practical.

## Element trains

A dynamic-programming planner chooses the cut order with the fewest stages and carries upstream bleed into every later cut. At β = 2.46 per step, bastnäsite needs 93 stages, monazite 187, xenotime 273, and ionic clay 325. A short polish cascade raises monazite lanthanum from 99.65% to 99.91%. Yttrium and holmium remain paired, and clay terbium remains below 99.9%.

The neodymium cut is sensitive to drift. A 10% increase in the extraction factors lowers purity from 99.93% to 99.75%.

## Batch countercurrent operation

A 32-stage cascade run as batch contacts needs 184 cycles to approach steady state. One mixer-settler would need about 980 hours at 10 minutes per contact. Production therefore uses banks of mixer-settlers.

## Secondary feeds

Lamp phosphor, NiMH batteries, polishing powder, SmCo scrap, and bauxite residue are routed through the same sulfuric chemistry using literature leach conditions. Leaching lamp phosphor selectively and treating the two streams separately needs 26 stages, compared with 62 for a combined stream. SmCo scrap needs no cascade. Scandium from bauxite residue needs about 34 tonnes of residue per kilogram of oxide.

## Technique screens

Screens of the remaining separation techniques show that a coordination-number split is a group cut, temperature swing needs several kJ/mol of enthalpy difference, crystallization needs many crops, and photochemical valence switching costs far more energy than the electrochemical gate unless the quantum yield is high.

## Metal routes

Light metals use fluxed calcium reduction, volatile metals use lanthanothermic reduction-distillation, and high-melting metals use a magnesium intermediate alloy. Neodymium reduced at 850 °C forms as solid particles and needs consolidation or an alloy pool.

## Scale-up

On the stated assumptions the plant uses about 3.5 kWh per kilogram of oxide. Correcting the cerium charge to the oxide basis shortens the 1 kg batch electrolysis from 30.1 to 24.5 hours.

## Limits

The cascade assumes constant extraction factors and ideal stages. Leach recoveries are taken from the literature. The next measurements are the separation factor and stage efficiency on the bench mixer-settler, the recovery from each secondary feed, and a trial of each metal route.

## References

See `SOURCES.md`.
