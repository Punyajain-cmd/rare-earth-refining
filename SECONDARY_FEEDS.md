# Secondary feeds

Five more feeds use the same sulfuric chemistry and the same separation rules. Compositions are rounded design feeds. Leach conditions and recoveries are literature starting points listed in [SOURCES.md](SOURCES.md). Sizing is in `models/secondary.py`.

## Spent fluorescent-lamp phosphor

Design feed per kg REO: Y 797, Ce 67, Eu 51, Tb 45, La 40 g.

1. Retort the powder at 700 °C to drive off mercury. Condense the mercury and pass the exhaust through a sulfur-impregnated carbon guard. Machines 27 and 28.
2. Leach in 1.5 mol/L H2SO4 at 70 °C and 30 kg/m3 pulp. The literature recovers 92% of the yttrium and 98% of the europium from Y2O3:Eu. For 5 kg of powder at an assumed 20% REO, that is 167 L and 24.5 kg of acid.
3. Send the Y/Eu liquor to the europium gate and a 10-stage cascade.
4. The residue holds LaPO4:Ce,Tb, which resists that leach. Crack it on the alkali cracker. Its recovery is unmeasured. The cracked residue then needs the cerium gate and 16 stages.

Keeping the two streams apart costs 26 stages. Combining them costs 62.

## NiMH batteries

Design feed per kg REO: La 650, Ce 240, Nd 70, Pr 40 g.

1. Take the sulfate leach liquor. At the literature composition, 1 kg REO is in about 63 L, with 2.9 kg of nickel.
2. Add 1.37 kg Na2SO4 at 60 °C, a sodium-to-rare-earth ratio of 3.2. The literature precipitates more than 99% of the rare earths as a double sulfate and leaves most of the nickel dissolved. Machine 29.
3. Wash the cake. The literature wash lowers nickel from 24 to 1 mg/g.
4. Convert the cake to hydroxide with caustic, 0.72 kg NaOH stoichiometric, and redissolve in sulfuric acid.
5. Run the cerium gate and 67 stages.

## Spent glass-polishing powder

Design feed per kg REO: Ce 884, La 103, Nd 13 g. Cerium is present as CeO2, which does not dissolve readily in acid.

Two literature routes are sized for 1.28 kg of powder:

- Acid bake at 300 °C for 2 h with 1 mL concentrated H2SO4 per gram, then water leach. Literature recovery 99.4% La and 89.0% Ce. Machine 30.
- Peroxide leach at 80 °C with 4 mol/L H2SO4 and 0.8 mol/L H2O2 at 40 mL/g. Literature recovery about 99% for both, in 51 L of liquor.

The design uses the acid bake because it needs far less liquor. Use the peroxide leach if the cerium recovery on a real lot is too low. The liquor then goes to the cerium gate and 30 stages.

## SmCo magnet scrap

1 kg of SmCo5 scrap holds about 338 g Sm and 662 g Co.

1. Leach in 10 vol% H2SO4 at 80 °C for 1 h. The literature reports more than 95% of both metals. A stronger 4 mol/L leach is reported to leave most of the samarium behind, so check samarium recovery on the first lot.
2. Precipitate samarium as NaSm(SO4)2 at 80 °C with 4 mol Na2SO4 per mol Sm, 1.28 kg.
3. Precipitate cobalt as oxalate at 60 °C with 1.25 mol oxalate per mol Co, 1.77 kg oxalic acid dihydrate. Calcine at 450 °C to Co3O4.
4. Convert the samarium cake to hydroxide and then oxide.

No cascade is needed. Complete recovery gives 392 g Sm2O3 and 902 g Co3O4.

## Scandium from bauxite residue

Design residue: 100 mg/kg Sc.

Per tonne of residue, the pilot literature uses about 275 kg H2SO4 and 2.36 m3 of water and extracts 20.5% of the scandium. Resin recovery is 93%. That gives 19 g of scandium, or 29 g Sc2O3, per tonne. One kilogram of Sc2O3 needs about 34 tonnes of residue.

The ion-exchange columns are machine 31. The resin product is a 22% scandium concentrate and still needs refining. This route is sized for completeness. At this scale it is a separate plant, and it is not part of the 1 kg batch line.
