# C. Group recovery and impurity rejection

## C1. Why this stage exists

Intra-REE separators are built around Ln3+ chemistry. Fe3+, Al3+, Th4+, UO2^2+, Ca2+, F−, PO4^3−, and colloidal silica bind the same ligands, foul membranes, consume redox reagents, and drag radioactivity into every later residue. Stage C produces a mixed rare-earth stream whose impurity levels are low enough that stage D is actually separating rare earths.

## C2. Impurity handles, from first principles

| Impurity | Useful difference from Ln3+ | Preferred rejection handle |
| --- | --- | --- |
| Fe3+ | Hydrolyzes at lower pH; redox to Fe2+ | Hydrolysis / jarosite-like precipitation; keep Fe2+ if a later ligand prefers Fe3+ less |
| Al3+ | Hydrolyzes; amphoteric | pH-controlled hydroxide precipitation; watch rare-earth co-precipitation |
| Th4+ | Higher charge density; hydrolyzes readily | Hydroxide or phosphate precipitation; dedicated Th cake |
| U | Redox and carbonate complexation | Carbonate leach or peroxide/hydroxide control, depending on valence |
| Ca2+, Mg2+ | Lower charge; weaker hard-ligand binding | Sulfate or oxalate selectivity; ion exchange order |
| F− | Hard anion; strong Ln complexes | CaF2 precipitation or Al masking before separation |
| PO4^3− | Precipitates Ln3+ | Keep phosphate out of the separation feed; alkali crack helps |
| Si | Colloids and gels | Coagulation, filtration, avoid high-pH silica dissolution then reprecipitation |

The rule is the same as in A: use the largest real difference. Do not send a mixed dirty liquor into a neighboring-pair cascade and hope the extractant ignores Fe.

## C3. Group-recovery techniques

### C-T1. pH-staged hydrolysis

Raise pH in controlled steps:

1. Drop Fe3+ and Th4+ first.
2. Then drop Al3+, accepting some rare-earth loss or recycling the cake.
3. Keep the rare earths in solution until a deliberate group precipitation.

This works because hydrolysis pH tracks charge density. It fails if pH overshoots and rare-earth hydroxides co-precipitate, or if sulfate/fluoride changes the hydrolysis window.

### C-T2. Oxalate or carbonate group precipitation

Once impurities are down, precipitate the rare-earth group as oxalate or carbonate. Oxalate is selective against many alkali and alkaline-earth ions. Carbonate is cheaper and easier to calcine, but Ca and some impurities follow more readily.

This is a group recovery step, not an intra-REE separator. Neighboring rare-earth oxalates are too similar for high-purity splits unless crystallization is pushed into stage D as a deliberate technique.

### C-T3. Double-salt or sulfate rejection of Ca

Rare-earth sulfates and double sulfates have solubility windows that CaSO4 does not share in the same way. Use this when the leach is sulfuric and Ca is high, especially after bastnäsite or monazite acid routes.

### C-T4. Thorium-first monazite circuit

For monazite, Th is not a trace nuisance. It is a regulated stream.

1. After leach, precipitate Th at a pH or reagent window where most Ln3+ remain dissolved.
2. Store or process the Th cake as a separate material.
3. Only then precipitate or extract the rare-earth group.

A new rare-earth technique that concentrates Th into the product circuit is not acceptable.

### C-T5. Fluoride and phosphate polish

Before any ligand-based separator:

- F must be below the level that forms LnF complexes or LnF3 solids.
- P must be below the level that precipitates rare-earth phosphates inside extractors, resins, or membranes.

This polish is a chemical specification, not a courtesy wash.

## C4. Stage C product specification

The mixed rare-earth feed to stage D should report:

- Total REO concentration
- Individual rare-earth distribution, at least La, Ce, Pr, Nd, Sm, Eu, Gd, Tb, Dy, Y
- Fe, Al, Ca, Th, U, F, P, Si
- Acid and anion background: Cl−, SO4^2−, NO3−
- Redox state of Ce and Fe

If Ce is still mixed-valence, stage D redox techniques will be uncontrolled. If Fe is still high, every O-donor ligand will spend capacity on iron.
