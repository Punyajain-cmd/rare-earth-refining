# Scale-up, utilities, and controls

`models/scale_up.py` scales the bastnäsite plant from 1 to 1000 kg REO per day. Every efficiency and residence time is a design assumption. The tables are in [EXPANSION_TABLES.md](EXPANSION_TABLES.md).

## Correction to the cerium charge

`models/size_plant.py` and `models/size_lines.py` divide oxide grams by the atomic weight of cerium metal. On the CeO2 basis, 491 g of CeO2 is 2.85 mol of cerium, not 3.50 mol. At 8 faradays and 25 A the cell runs 24.5 h instead of 30.1 h and uses 1.35 kWh. The original sizing files are kept as the conservative basis for the existing machines.

## Assumptions

- Cerium cell finishes the day's charge in 20 h at 250 A/m2.
- Leach tank holds a quarter of the day's slurry.
- Mixer residence 3 min, organic-to-aqueous ratio 1, settling velocity 0.4 mm/s, stage efficiency 80%.
- Calcination heats 2.5 kg of cake per kg REO to 900 °C at 40% furnace efficiency.
- Free acid is neutralized with lime to gypsum.

## Results

The modeled energy is about 3.5 kWh per kg REO. Calcination and the cerium cell are the largest shares. At 100 kg REO per day the plant needs a 0.91 m mill, a 3,060 A cerium cell with 12 m2 of anode, and about 14 m2 of mixer-settler floor.

Water use per kg REO is 27 L gross. At 80% recycle, 5.3 L is fresh. Machines 37 and 38.

## Controls

`models/controls.py` lists eleven control loops with setpoints, alarm bands, and trips, and seven interlocks. The control cabinet is machine 39.

A bastnäsite batch on a full mixer-settler bank takes about 79 h from crushing to calcined oxide. On one 16-stage bank it takes about 239 h.

## Economics

`models/economics.py` values each product basket and the reagent and power cost. The prices in it are illustrative inputs, not market quotes. Replace them with real quotes before using any result. The calculator leaves out feed cost, labor, capital, solvent losses, and waste disposal.

## Quality

`models/quality.py` extends the ICP line list to every rare earth and to cobalt, nickel, calcium, and mercury. The added lines are starting wavelengths to confirm on the instrument. It also checks mass-balance closure and lot release.
