---
pretty_name: Rare-earth refining design study
tags:
  - rare-earth
  - chemistry
  - separation
---

# Rare-earth refining and extraction

Publication links are in [PUBLISH.md](PUBLISH.md). The completion state is [COMPLETE.md](COMPLETE.md). The metal finish is [METAL.md](METAL.md). The design-study paper is [papers/design_study.md](papers/design_study.md). The static site is in `site/`. The complete file list is [INDEX.md](INDEX.md). Clay, magnet, and phosphate routes are [CLAY.md](CLAY.md), [MAGNET.md](MAGNET.md), and [PHOSPHATE.md](PHOSPHATE.md). Waste streams are [WASTE.md](WASTE.md). The measurement order is [COMMISSIONING.md](COMMISSIONING.md). Clay, magnet, and phosphate operations are [LINE_OPERATIONS.md](LINE_OPERATIONS.md). Their batch sheets are [LINE_BATCH.md](LINE_BATCH.md). Safety limits are [SAFETY.md](SAFETY.md). Start with [REPORT.md](REPORT.md) for the closed cascade design. [IDEA.md](IDEA.md) sizes the dehydration pore, the kinetic-ligand clock, and the cerium finish. [PLANT.md](PLANT.md) is the minimum bastnäsite line. [MANUFACTURING.md](MANUFACTURING.md), [OPERATIONS.md](OPERATIONS.md), [BATCH_SHEET.md](BATCH_SHEET.md), [HEAT_TREATMENT.md](HEAT_TREATMENT.md), and [MACHINE_DESIGN.md](MACHINE_DESIGN.md) run that line as a 1 kg oxide batch. Editable STEP models are in `manufacturing/cad/step/`.

The expansion adds [ELEMENT_TRAINS.md](ELEMENT_TRAINS.md), [SECONDARY_FEEDS.md](SECONDARY_FEEDS.md), [TECHNIQUES.md](TECHNIQUES.md), [METAL_ROUTES.md](METAL_ROUTES.md), [SCALE_UP.md](SCALE_UP.md), the tables in [EXPANSION_TABLES.md](EXPANSION_TABLES.md), and the paper [papers/expansion_study.md](papers/expansion_study.md).

This workspace builds new rare-earth extraction and refining techniques from first principles. Industrial solvent extraction is the baseline to beat. The balances are models, not plant assays.

The hard problem is selective separation. The rare earths sit together in the same ores, share the +3 oxidation state, and differ mainly by a ~0.01 Å lanthanide-contraction step between neighbors. Any new technique must turn a small physical difference into a usable chemical-potential split, then survive kinetics, energy, waste, and scale.

## Work sequence

The program runs in this order:

| Stage | Name | Question |
| --- | --- | --- |
| **A** | First principles | Which physical differences actually exist, and how large is each one? |
| **B** | Liberation and extraction | How do we get rare earths out of the host mineral into a mobile phase? |
| **C** | Impurity rejection | How do we recover the rare-earth group while rejecting Fe, Al, Th, U, Ca, P, F, Si? |
| **D** | Intra-REE separation | Which new techniques can split neighboring lanthanides? |
| **E** | Product finishing | How do we convert separated streams into oxides, salts, or metals? |
| **F** | Flowsheets and tests | How do the stages combine, and which experiments can kill a bad idea quickly? |

## Layout

- `A_first_principles.md` through `F_flowsheets_evaluation.md` — the design corpus
- `models/` — constants, separation math, and computed tables
- `SOURCES.md` — data sources and industrial baseline references

## How to recompute the tables

```powershell
cd models
python run_program.py
python run_experiments.py
cd ..
python tests/test_model_kills.py
```

`run_program.py` writes `models/program_tables.json`.

`run_experiments.py` writes `experiments/results/model_kill_tests.json`. Those are model predictions under the assumptions in that file, not laboratory measurements.

```powershell
cd models
python run_flowsheet.py
```

`run_flowsheet.py` writes `experiments/results/flowsheet_balance.json`. It searches cascade lengths and takes several minutes. The bastnäsite result is a linear-equilibrium balance: neodymium falls from 56 stages at β = 1.70 to 32 stages at β = 2.46, and a neodymium cut that skips the heavy group cannot exceed 89.6% purity.

```powershell
python models/run_expansion.py
python models/write_tables.py
python models/build_site.py
python tests/test_expansion.py
python ree.py train bastnasite
```

`run_expansion.py` writes `experiments/results/expansion.json`. `ree.py` runs the train planner, binary cascades, metal routes, and scale-up from the command line.

## Experiments

- `experiments/A_analytics_protocol.md` — assay lines, purity-claim rule, valence closure
- `experiments/D1_valence_gate_protocol.md` — cerium anode gate and europium cathode gate
- `experiments/D4_cascade_protocol.md` — cascade order after the cerium filtrate exists

Model outcome used to set the first bench conditions: sulfuric acid, 1.55 V vs SHE, pH 4.2, 4 faradays per mole of cerium. Three faradays fails the 95% cerium-removal bar. The europium gate passes only under inert gas, at −0.45 to −0.60 V vs SHE.

## Design rule used throughout

A neighboring lanthanide pair typically differs by ~0.01 Å in Shannon CN8 radius and by ~8–56 kJ/mol in hydration enthalpy. Industrial extractants sample only a small residual of that difference, so neighboring separation factors stay near 1.2–3 and high-purity circuits need dozens to hundreds of stages. New techniques in this program must do at least one of the following:

1. Sample a larger fraction of the hydration / complexation residual.
2. Change valence, charge, or coordination number so the ions are no longer chemically similar.
3. Separate on kinetics, where heavy-lanthanide water-exchange rates differ by factors of two, not by a few percent.
4. Multiply two opposing selectivity trends so the effective separation factor is the product of both.
