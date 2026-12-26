# Minimum bastnäsite plant

One line. Feed is bastnäsite ore. Products are lanthanum oxide, cerium oxide, praseodymium oxide, neodymium oxide, and one mixed heavy oxide (Sm, Eu, Gd, Y, Dy). Metals are not made on this line. Aqueous electrowinning cannot make rare-earth metal.

The plant is batch. One vessel is reused wherever a shared vessel would not mix a waste cake into a 99.9% product. Cuts that the models already failed are not given a machine.

## 1. Processes, in order

| Step | Process | Why it exists | Removed instead of this |
| --- | --- | --- | --- |
| 1 | Crush | Break run-of-mine rock to mill size. A mill cannot take boulders. | Secondary and tertiary crusher circuit |
| 2 | Wet grind and one size check | Leach rate is set by surface area. Wet grind sends a slurry forward and avoids a dry-powder plant. | Rod mill plus ball mill, dry grinding, a second classifier |
| 3 | Float the bastnäsite | Acid should dissolve the mineral, not the whole rock. Two cells: rougher, then cleaner. | A long flotation bank. Delete both cells if the feed is already a concentrate |
| 4 | Sulfuric leach | Proton attack of REECO3F releases the rare earths. One acid for the whole line, because the cerium cell is a sulfate cell. | Roaster, nitric leach, hydrochloric circuit, autoclave |
| 5 | Filter the leach residue | Gangue must leave before any separation. | Settling ponds as the only solid-liquid step |
| 6 | Catch fluoride, then drop iron and thorium | Fluoride from bastnäsite locks rare earths. Iron and thorium bind the same ligands as the rare earths. One pH rise in one tank: calcium carbonate for fluoride, then magnesium oxide for the hydroxide cut. | A separate fluoride plant and a separate hydrolysis plant |
| 7 | Filter the impurity cake | The cake is a waste solid. The filtrate is the rare-earth liquor. | — |
| 8 | Cerium electrochemical gate | Oxidize Ce3+ to Ce4+ and precipitate it. Setpoint that leaves under 1 g of cerium per kg of oxide: 1.62 V vs SHE, pH 4.8, 8 faradays, sulfuric acid. | Chemical oxidants, a 45-stage cerium/lanthanum column, a europium cell. Bastnäsite europium is 1 g/kg and leaves with the heavy oxide |
| 9 | Filter the cerium cake | Cerium solid leaves. The filtrate is lanthanum, praseodymium, neodymium, and the heavies. | — |
| 10 | Batch countercurrent cascade in one mixer-settler | Same holdback solvent, β = 2.46 per atomic-number step. Campaign 1: heavies out (20 stages). Campaign 2: neodymium out (32 stages). Campaign 3: praseodymium out (33 stages). Lanthanum stays in the last raffinate. One mix and one settle is one theoretical stage. | A sieve-plate column. Published rare-earth columns need about 1 m per theoretical stage, so 33 stages would be about 31 m. Also removed: 85 separate mixer-settlers, and a neodymium cut taken before the heavies |
| 11 | Precipitate each solution | Oxalate or carbonate drops the rare earth from the aqueous product. One clean tank, run once per product. | A precipitator for every element |
| 12 | Filter the salt | Mother liquor returns to the mixer-settler campaign or the leach. The cake goes to heat. | — |
| 13 | Calcine to oxide | One furnace, one product at a time. Cerium, praseodymium, and terbium form mixed-valence oxides in air. That is acceptable for an oxide product. | A reducing furnace, a molten-salt cell, calcium-metal reduction |
| 14 | Assay | ICP-OES on every liquor and oxide. Cerium(IV) is checked by a ferrous titration, which is glassware, not a machine. | A second spectrometer |

Vapor from the leach and the furnace goes to one scrubber. That scrubber is required because bastnäsite releases hydrogen fluoride and acid fume.

## 2. Materials from ore to oxide

Consumed:

- Bastnäsite ore
- Water
- Sulfuric acid
- Calcium carbonate, fluoride sink only
- Magnesium oxide, pH only
- Heavy-selective acidic extractant
- Hydrocarbon diluent
- Light-selective aqueous holdback ligand
- Oxalic acid or sodium carbonate, for the final salt
- Electric energy. The cerium finish is 1.35 kWh per kg of mixed oxide at 2.2 V and 8 faradays

Not consumed, because the step that needed them was removed:

- Nitric acid, hydrochloric acid, ammonium sulfate
- Chemical oxidant for cerium
- Calcium or lithium metal, fluorine gas, molten fluoride salt
- A second extractant family

Solids out:

- Flotation tailings and leach residue
- Fluoride and iron/thorium cake
- Lanthanum oxide, cerium oxide, praseodymium oxide, neodymium oxide, mixed heavy oxide
- Scrubber brine

## 3. Machines

Fourteen machines. Campaign use is what keeps the count here.

| # | Machine | Duty |
| --- | --- | --- |
| 1 | Jaw crusher | Rock to mill feed |
| 2 | Ball mill | Wet surface generation |
| 3 | Screen | Return oversize to the mill. One deck |
| 4 | Rougher flotation cell | Bastnäsite into a froth. Omit if the feed is a concentrate |
| 5 | Cleaner flotation cell | One cleaning of that froth. Omit with the rougher |
| 6 | Dirty stirred tank | Leach, then fluoride and impurity precipitation. Not used for final oxides |
| 7 | Filter | Every solid-liquid cut, washed between duties |
| 8 | Scrubber | Acid and hydrogen fluoride vapor |
| 9 | Cerium cell | Divided sulfate electrolysis and ceric precipitation |
| 10 | Rectifier | Current for that cell |
| 11 | Mixer-settler | One theoretical stage, reused for the 20-, 32-, and 33-stage campaigns |
| 12 | Clean stirred tank | Product precipitation only |
| 13 | Calciner | Salt to oxide |
| 14 | ICP-OES | Purity claims |

Pumps are parts of the machines that move fluid: one slurry pump on the mill and filter, one acid pump on the dirty tank, one organic pump and one aqueous pump on the mixer-settler. Four pumps. They are not a fifth process.

## 4. Each machine from first principles

### Jaw crusher

Compressive stress above the fracture strength of the rock. A moving jaw closes on a fixed jaw and lets broken rock fall out of a set gap.

Parts: frame, fixed jaw plate, moving jaw plate, eccentric shaft, motor, gap adjustment.

Left out: gyratory crusher, cone crusher, a second crush stage.

### Ball mill

Impact and attrition. A rotating shell lifts steel balls onto wet ore. Slurry leaves through the trunnion.

Parts: shell, liners, steel balls, motor, bearings, slurry pump.

Left out: a rod mill ahead of it, dry liners and an air classifier.

### Screen

Particles smaller than the leach size pass. Larger particles return to the mill. One cut size.

Parts: deck, frame, drive.

Left out: a second deck and a hydrocyclone in series with the screen.

### Flotation cells

Bastnäsite attaches to air bubbles. Gangue stays in the pulp. The cleaner cell repeats the split on the rougher froth so acid is not spent on barren rock.

Parts, each cell: tank, impeller, air inlet, froth launder.

Left out: a scavenger bank and a regrind mill. Both return only if the tailings assay says rare earth is still leaving.

### Dirty stirred tank

One vessel, two recipes. First, sulfuric acid and heat dissolve the fluorocarbonate. After filtration, calcium carbonate drops fluoride and magnesium oxide raises pH until iron and thorium hydrolyze and the rare earths stay dissolved.

Parts: tank, impeller, motor, electric heater, acid inlet, vent to the scrubber.

Left out: a steam boiler, a roaster, an autoclave, a second impurity tank.

### Filter

Pressure pushes liquor through cloth. Solids stay on the cloth. The same machine is washed and reused after leach residue, impurity cake, cerium cake, and product salt.

Parts: shell, cloth, filtrate outlet, wash-water inlet, cake discharge.

Left out: a dedicated filter for each cake.

### Scrubber

Vapor from the dirty tank and the calciner is contacted with water. Hydrogen fluoride and acid leave the gas.

Parts: tower or tank, packing or spray, circulation pump, discharge.

Left out: a second scrubber and a fluoride-recovery plant.

### Cerium cell

A membrane separates anode and cathode. The anode holds 1.62 V vs SHE in sulfate so Ce3+ becomes Ce4+. Current efficiency falls if the anode is driven into oxygen evolution. At pH 4.8 the ceric ion precipitates and trivalent rare earths mostly stay dissolved. Eight faradays per mole of cerium leaves under 1 g of cerium per kg of oxide.

Parts: anode plate, cathode plate, ion-exchange membrane, two compartments, reference electrode, gas vent, rectifier connection.

Left out: a chemical oxidant feed, a europium cathode compartment, nitric electrolyte.

### Rectifier

Direct current at the cell voltage. The model energy is 1.35 kWh per kg of mixed oxide at 2.2 V and 8 faradays.

Parts: AC to DC supply, current and voltage meters, cables to the cell.

Left out: a second supply.

### Mixer-settler

Mixing brings the organic and aqueous phases toward equilibrium. Settling splits them. That pair is one theoretical stage. The heavy-selective extractant and the light-selective holdback ligand set β at 2.46 per atomic-number step. The same machine runs the heavy cut, then neodymium, then praseodymium, as a batch countercurrent cascade. Feed stages are 9, 19, and 19. Build geometry, heat treatment, and STEP files are in `MANUFACTURING.md`, `HEAT_TREATMENT.md`, and `MACHINE_DESIGN.md`.

Parts: mixer, impeller, settler, weir, organic pump, aqueous pump.

Left out: a 31 m extraction column, one mixer-settler per stage, a separate machine for each element, the cerium/lanthanum campaign.

### Clean stirred tank

The aqueous product from a mixer-settler campaign is precipitated here and nowhere else. The dirty tank does not touch a finished solution.

Parts: tank, impeller, reagent inlet.

Left out: five precipitation tanks.

### Calciner

Heat drives the salt to oxide and sends the gas to the scrubber. One tray or one tube, loaded with one salt at a time.

Parts: chamber, electric heat, gas outlet to the scrubber, thermocouple.

Left out: a molten-salt cell and a reduction furnace.

### ICP-OES

Every purity claim is an assay. The line list and the one-third impurity-budget rule are in `experiments/A_analytics_protocol.md`.

Parts: spectrometer, sample pump, torch.

Left out: a second optical bench and a mass spectrometer. Add mass spectrometry only if thorium in the oxide is below the optical detection limit.

## 5. Build order

Build in the order the material moves, and stop when a step fails its measurement.

1. Crusher, mill, screen. Product: a slurry at the leach size.
2. Two flotation cells, unless the feed is already concentrate.
3. Dirty tank, filter, scrubber. Product: a sulfate liquor with fluoride, iron, and thorium at the separation-feed spec.
4. Cerium cell and rectifier. Product: cerium cake and a filtrate with under 1 g of cerium per kg of rare-earth oxide.
5. Mixer-settler. Product: heavy solution, neodymium solution, praseodymium solution, lanthanum raffinate.
6. Clean tank, the same filter, calciner. Product: five oxides.
7. ICP-OES before any of those solids is called a product.
