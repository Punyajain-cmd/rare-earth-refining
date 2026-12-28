# Metal finish

Oxide is the product of the separation lines. Metal is a separate finish, used only after an oxide lot has passed assay. Aqueous electrolysis cannot reduce Ln3+. The route is dry fluoride, then calcium reduction.

The temperatures below are literature conditions for neodymium. They are the design setpoints for the first metal lot. They are not measurements from this plant. Other rare earths need their own fluoride and reduction checks before the same schedule is reused.

## 1. Oxide to anhydrous fluoride

Water left in the fluoride becomes oxide or oxyfluoride in the reduction and ruins the metal.

1. Mix the oxide with ammonium bifluoride. The literature floor is 3.5 mol NH4HF2 per mol of oxide, held at or above 350 °C for 2 h.
2. Heat to 600 °C in dry inert gas so excess ammonium fluoride leaves. NH4F mostly sublimes near 300 °C. The last of it needs the higher temperature.
3. Keep the charge dry. Heating a wet fluoride in air hydrolyzes it back toward oxyfluoride.

Machine: `manufacturing/cad/step/21_fluoride_dryer.step`. Off-gas goes through the cold trap to the scrubber. Ammonia and hydrogen fluoride both dissolve in the scrubber water.

For the bastnäsite neodymium lot, 120 g Nd2O3 is 0.357 mol of oxide. At the 3.5 ratio that is 1.25 mol of NH4HF2, about 71 g. That mass is stoichiometry from the literature ratio, not a weighed charge from this plant. Off-gas leaves through `manufacturing/cad/step/24_cold_trap.step` before the scrubber.

## 2. Fluoride to metal

Unfluxed calciothermic reduction of NdF3 has to exceed the melting point of CaF2, 1418 °C, or the metal does not separate from the slag. A published optimum for that route is 1740 K, 0.9 ks, with calcium at 1.2 times stoichiometry.

This plant uses the CaCl2 flux route instead. CaCl2 dissolves CaF2, and the published reduction window is 825–900 °C, with 850 °C as the stated operating point. The lower temperature is why the reduction furnace is built for 900 °C rather than 1500 °C.

Charge, design basis:

- Dry NdF3
- Calcium at 1.1 times the stoichiometric 1.5 mol Ca per mol Nd. The 1.1 factor is inside the published ±10% band. It is a design choice, not a measured optimum on this furnace.
- CaCl2 flux, dried. The design charge is 2 mol of CaCl2 per mol of NdF3, about 158 g on this lot. That ratio is a design choice, not a measured optimum
- Calcium on this lot is about 47 g at 1.1 times stoichiometry
- Argon atmosphere
- Mild-steel crucible. A tantalum crucible is reported to leave about 0.03–0.1 wt% Ta in the metal, so steel is the first crucible and the metal is assayed for iron.

Hold at 850 °C. A published fluxed example stirred for 50 minutes. Use that as the first hold, then assay. Machine: `manufacturing/cad/step/22_reduction_furnace.step`.

## 3. After the furnace

Separate the metal from the salt. Record mass, and assay rare-earth purity, calcium, iron, oxygen, and nitrogen. The separation purity is already set by the oxide. This finish can only keep it or spoil it.

The design lot rule, written before any metal is made: rare-earth purity stays at least the oxide-lot purity, and calcium, oxygen, and nitrogen are each assayed. The numeric calcium, oxygen, and nitrogen limits are written on the lot sheet before the run. This file does not invent those measured limits.

Vacuum remelting is not built. Add it only if the first metal lot fails the calcium or oxygen assay.

## 4. Kill

- Fluoride that still loses mass on reheating is not dry. Do not reduce it.
- Metal with oxygen or calcium above the lot specification fails, even if the rare-earth assay passes.
- Do not feed a mixed oxide into this furnace. The reduction does not separate neighbors.

## 5. Product form and other elements

Neodymium melts near 1020 °C, so the 850 °C product forms as solid particles. Consolidate it in the arc melter or reduce into a Nd-Fe pool. Routes for the other rare earths are in `METAL_ROUTES.md`.
