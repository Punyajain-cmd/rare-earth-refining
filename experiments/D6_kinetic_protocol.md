# Experiment D6 — kinetic cell

Machine: `manufacturing/cad/step/20_kinetic_cell.step`.

This cell does not separate a production lot. It asks whether selectivity changes with contact time. If it does not, the cut is equilibrium chemistry and the holdback cascade stays the separator.

## Pair

Use gadolinium/ytterbium. The aqua-ion rate ratio is large enough that a slowed ligand can show a kinetic β. Do not use terbium/dysprosium. That pair stays near β 1.20 even before both ions finish loading.

The ligand is not chosen in this project. The cell tests a candidate ligand. A candidate that does not slow both ions by about 10^9, so that a 1-second contact is possible, fails before the assay.

## Run

1. Load aqueous rare earth on one side and the candidate organic or ligand phase on the other.
2. Open the contact valve for a short time, then a long time. The long time is long enough for the slower ion to be 99% loaded.
3. Assay both phases at each time.

## Kill

The candidate fails if the short-time β is under 3, or if the long-time β does not fall toward 1. A high β that stays high at long contact is an equilibrium separation, and it belongs in the mixer-settler cascade, not in a kinetic machine.
