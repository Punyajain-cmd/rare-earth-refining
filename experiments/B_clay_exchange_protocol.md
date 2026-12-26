# Experiment B — clay exchange

Machine: `manufacturing/cad/step/18_clay_exchange_column.step`. Liquor tank: `25_clay_liquor_tank.step`.

This is a kill test on the real clay. The 0.10% grade, the 3 wt% magnesium sulfate dose, and the 3:1 liquid-to-solid ratio are starting assumptions from `CLAY.md` and `manufacturing/line_basis.json`. They are not recoveries measured on this plant.

## Run

1. Assay the clay for rare earths, aluminum, and iron.
2. Load one campaign, 100 kg on the design basis, unless the assay changes the mass needed for the 1 kg oxide batch.
3. Pass 3 wt% magnesium sulfate at liquid-to-solid 3.
4. Assay the liquor for rare earths, aluminum, and iron.
5. Precipitate the rare-earth group in the liquor tank. Assay the cake and the spent liquor.

## Kill

The clay route fails if rare-earth recovery is under 80%, or if aluminum is high enough that the impurity cut cannot clean the liquor. Acid destruction of the clay is not the fallback. Record the failure.
