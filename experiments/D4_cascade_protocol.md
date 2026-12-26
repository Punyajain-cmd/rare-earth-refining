# Experiment D4 — cascade order after the cerium gate

This sheet starts from the filtrate of Experiment D1-Ce, after the 8-faraday finish has left under 1 g of cerium per kg of oxide. The stage counts are the linear-equilibrium search in `models/flowsheet.py` for a Mountain Pass-like 1 kg REO, at the combined β of 2.46 per atomic-number step. They are the first guess for cascade length, not a measured profile. The machine is the mixer-settler in `OPERATIONS.md`, not a sieve-plate column.

Purity target 99.9%. Recovery target 99.97%, so a leak from one cut does not cap the next product.

## Order

1. Heavy group, Sm and everything heavier, including Y. Model: 20 stages, feed at stage 9. About 14 g from 1 kg REO.
2. Nd from La, residual Ce, and Pr. Model: 32 stages, feed at stage 19. About 120 g at 99.93% Nd.
3. Pr from La and residual Ce. Model: 33 stages, feed at stage 19. About 43 g at 99.91% Pr.
4. Do not build a residual cerium/lanthanum cascade if the 8-faraday finish left under 1 g of cerium. That leftover stays with the lanthanum raffinate and is checked by assay.

At the organic-only β of 1.70 the same Nd and Pr cuts take 56 and 57 stages.

## Kill

Do not run the neodymium cut while Sm, Gd, Y, or Dy remain in the feed. The model purity ceiling is 89.6%. Extra stages do not fix it.

A cut fails if either product is under 99.9% or recovery of the target group is under 99.97% by the Experiment A assay.

## Kinetic check, separate from this cascade

Gd/Yb can show an apparent β near 18 when the faster ion is half loaded, and that advantage disappears once the slower ion is fully loaded. Tb/Dy stays near 1.2. Aqua-ion exchange is sub-nanosecond, so this test uses a slowed ligand, not the bare aqua ions. If selectivity does not change with contact time, the cut is not kinetic.
