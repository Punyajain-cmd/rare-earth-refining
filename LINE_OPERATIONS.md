# Operating procedures for clay, magnet, and phosphate

Bastnäsite operations are in `OPERATIONS.md`. These lines use the same rule: a failed kill stops the batch. Masses are design assumptions or model results, not assays. Safety limits are in `SAFETY.md`.

## Clay, 1 kg oxide

1. Assay the clay. Feed enough clay for 1 kg of oxide. On the 0.10% assumption that is 1000 kg.
2. Run ten campaigns of 100 kg clay and 300 L of 3 wt% magnesium sulfate. Sheet: `experiments/B_clay_exchange_protocol.md`. Kill if recovery is under 80%.
3. Precipitate the rare-earth group in the liquor tank. Return the spent magnesium liquor after assay.
4. Redissolve the cake. Drop iron and aluminum only as far as the liquor requires.
5. Cerium cell. Wash the small cerium cake. Do not quote 99.9% cerium without a wash assay.
6. Europium cell under inert gas. Air is a fail.
7. Mixer-settler campaigns in the order in `CLAY.md`.
8. Yttrium and holmium stay paired unless the dehydration cell passes. Clay terbium/dysprosium stays at 99.8% until yttrium bleed is measured lower.
9. Precipitate, calcine, assay.

## Magnet, 1 kg NdFeB

1. Assay the scrap. Crush and grind if the pieces need it.
2. Dissolve in 15 L of 1 mol/L sulfuric acid. Vent hydrogen. Kill if dissolution is incomplete.
3. Raise pH to 5.0. Filter the iron cake. The model leaves 0.29 g of iron.
4. Second iron polish if the ligand is iron-sensitive.
5. Mixer-settler: terbium plus dysprosium, then neodymium, then dysprosium from terbium.
6. Precipitate, calcine, assay. Cobalt is not recovered on this line.

## Monazite and xenotime, 1 kg oxide

1. Assay the concentrate for rare earths, thorium, uranium, and phosphate.
2. Grind near 45 µm. Crack in the nickel alkali cracker at the `PHOSPHATE.md` setpoints. Kill if phosphate remains high or thorium is not held in its own cake.
3. Wash at 80 °C. Crystallize trisodium phosphate. Return caustic after assay.
4. Dissolve the hydroxide cake in sulfuric acid.
5. Drop thorium. Keep that cake separate.
6. Cerium kill test at 4 faradays. On monazite, run the 8-faraday finish before the cascade. The finish model leaves lanthanum at 99.65%. Do not claim 99.9% lanthanum.
7. Monazite: heavies, neodymium, praseodymium. Xenotime: heavy train, then the yttrium/holmium pair unless the dehydration cell passes.
8. Precipitate, calcine, assay.
