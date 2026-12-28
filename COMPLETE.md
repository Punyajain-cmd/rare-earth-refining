# Project state

The design package covers ten feeds, full element trains, metal routes for every rare earth, scale-up, controls, and 40 STEP models.

It is not a commissioned plant. No ore, clay, magnet, monazite, or xenotime lot has been processed, and no cell has been run. Those measurements cannot be written in from the model.

## Finished feeds

| Feed | Document | End product |
| --- | --- | --- |
| Bastnäsite | `PLANT.md`, `OPERATIONS.md`, `BATCH_SHEET.md` | La, Ce, Pr, Nd oxides and one mixed heavy oxide |
| Ionic clay | `CLAY.md` | Light oxides, heavy-group oxides, and a Y/Ho pair unless the dehydration cell passes |
| NdFeB scrap | `MAGNET.md` | Nd, Pr, Dy, Tb oxides |
| Monazite | `PHOSPHATE.md` | La, Ce, Pr, Nd oxides and one mixed heavy oxide, after the thorium cake |
| Xenotime | `PHOSPHATE.md` | Heavy-group oxides and a Y/Ho pair unless the dehydration cell passes |
| Lamp phosphor | `SECONDARY_FEEDS.md` | Y, Eu, Tb, La, Ce oxides |
| NiMH battery | `SECONDARY_FEEDS.md` | La, Ce, Pr, Nd oxides |
| Polishing powder | `SECONDARY_FEEDS.md` | Ce, La, Nd oxides |
| SmCo scrap | `SECONDARY_FEEDS.md` | Sm2O3 and Co3O4 |
| Bauxite residue | `SECONDARY_FEEDS.md` | Scandium concentrate |

Full element trains for these feeds are in `ELEMENT_TRAINS.md`. Oxide is the product of the separation lines. Metal is a separate finish in `METAL.md`: dry fluoride, then calcium reduction in a CaCl2 flux at 850 °C. Aqueous electrowinning is not used. The metal machines are designed. No metal lot has been made. Routes for the other elements are in `METAL_ROUTES.md`.

## What a measurement can still change

- Ore, clay, magnet, monazite, and xenotime assays
- Direct-leach recovery of unroasted bastnäsite
- Solvent settling time and mixer equilibrium time
- ICP calibration
- Dehydration transport ratio on Y/Ho and Dy/Ho
- Kinetic-ligand slowdown
- Fluoride dryness and metal assays
- Clay terbium/dysprosium purity, currently capped at 99.84% by yttrium bleed
- Phosphate-crack recovery and residual phosphate
- Monazite lanthanum purity. The 4-faraday raffinate is 95.0%. The 8-faraday finish model raises it to 99.65%, and a 12-stage polish raises the model to 99.91%
- Mixer-settler separation factor and stage efficiency
- Recovery from each secondary feed
- Yield and purity of each metal route

Until those exist, product claims stay inside the model limits written in the feed documents.
