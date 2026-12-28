# Sources

## Physical constants

- Shannon, R. D. Revised effective ionic radii and systematic studies of interatomic distances in halides and chalcogenides. *Acta Crystallogr.* A32, 751–767 (1976). CN8 and CN9 Ln3+ radii used in `models/ree_data.py`.
- Hydration enthalpies of Ln3+: literature compilation values, −ΔH_hyd in kJ/mol: La 3278, Ce 3326, Pr 3373, Nd 3403, Pm 3427, Sm 3449, Eu 3501, Gd 3517, Tb 3559, Dy 3567, Ho 3623, Er 3637, Tm 3664, Yb 3706, Lu 3722, Y 3583.
- Aqueous redox potentials commonly tabulated for acidic solution: Ce4+/Ce3+ +1.72 V; Pr4+/Pr3+ +3.20 V; Tb4+/Tb3+ +3.10 V; Eu3+/Eu2+ −0.35 V; Yb3+/Yb2+ −1.15 V; Sm3+/Sm2+ −1.56 V.
- Water exchange on heavy Ln3+ aqua ions at 298 K, Cossy, Helm, Merbach and related 17O NMR work: Gd 11.9, Tb 5.58, Dy 4.34, Ho 2.14, Er 1.33, Tm 0.91, Yb 0.47 × 10^8 s^−1. Light-Ln aqua-ion rates are not treated as measured constants here.
- Coordination-number change in water: light Ln3+ prefer CN 9, heavy Ln3+ prefer CN 8, with an 8/9 equilibrium through the middle of the series.

## Industrial baseline

- Xie, F., Zhang, T. A., Dreisinger, D., Doyle, F. A critical review on solvent extraction of rare earths from aqueous solutions. *Miner. Eng.* 56, 10–28 (2014).
- Neighboring-pair separation factors with organophosphorus extractants such as P507 commonly fall in the ~1.1–3.2 range. Hard pairs include Pr/Nd, Gd/Eu, and Lu/Yb.
- High-purity individual rare-earth oxide circuits commonly use dozens to hundreds of mixer-settler stages. A published P507 example for 99.99% Pr/Nd at β ≈ 1.70 required 62 stages.

## Valence-gate and assay inputs

- Ce4+/Ce3+ formal potentials in 1 mol/dm3 acid: HClO4 +1.74 V, HNO3 +1.61 V, H2SO4 +1.44 V, HCl +1.28 V. Used as compiled in the electrochemical cerium review literature (Electrochimica Acta, 2016, and the sources cited there).
- Ce(IV) precipitation near pH 2.7, with trivalent rare-earth hydroxides near pH 6–8. Industrial cerium-separation description.
- Flow-cell electrolysis yields used only as context: about 95% Ce(IV) in 3 mol/L H2SO4 and about 80% in 6 mol/L HNO3 have been reported. The model does not copy those yields; it computes conversion from the Nernst equation plus a parasitic oxygen-evolution onset at 1.70 V.
- EuSO4 solubility product 1.5×10−9. Eu3+/Eu2+ formal potential −0.35 V in the project redox table.
- ICP-OES line choice: Nd 401.225 nm overlaps Ce 401.239 nm, so Ce-rich liquors use Nd 406.109 nm. Pr 414.311 nm is the magnet-chain primary, with 422.535 nm as the backup.

## Manufacturing, heat treatment, and machine design

- Feng, X. et al. Kinetics of rare earth leaching from roasted ore of bastnaesite with sulfuric acid. *Trans. Nonferrous Met. Soc. China* 23, 849–854 (2013). Roasted-ore leach near 1.5 mol/L H2SO4, particle size 0.074–0.100 mm. Used as a leach starting point, not as a measured recovery on this plant.
- Bastnäsite Bond ball-mill work index 6.96 kWh/t, reported in a 2025 grindability study. Used only to estimate batch grind energy.
- HETS for Nd/Pr separation in an extraction column, about 0.86–1.06 m. Used to reject a short sieve-plate column as a 33-stage machine.
- Rare-earth oxalate and carbonate thermal decomposition: oxide formation reported from about 700 °C to 900 °C depending on element and precursor. The calciner setpoint is 900 °C for 2 h, confirmed by mass loss on the first lot.
- ASTM A128 austenitic manganese steel: solution treat near 1050 °C and water quench. Do not reheat above 260 °C.
- Alloy C-276: sulfuric-acid service is established; hydrofluoric-acid service is not recommended by the alloy producer. Dirty-side wetted parts are PTFE.
- 42CrMo4 shaft practice: austenitize near 850 °C, oil quench, temper near 580 °C.

## Clay, magnet, and phosphate starting points

- Magnesium-sulfate clay exchange: published column and batch work uses about 2–4 wt% MgSO4. The design starting point is 3 wt% at liquid-to-solid 3. Recovery on this plant is unmeasured. Kill if recovery is under 80%.
- NdFeB sulfuric dissolution: published starting point near 1 mol/L H2SO4 and about 15 mL per gram of scrap. Used as the magnet leach charge, not as a measured dissolution.
- Monazite caustic crack: Calkins and later summaries place a working window near 45% NaOH, 140 °C, NaOH-to-sand 1.5, and about 2 h, with a fine grind. Wash near 80 °C. Used as the first crack setpoint. Phosphate removal on this plant is unmeasured.

## Metal finish

- Calciothermic reduction of NdF3 without flux: published optimum 1740 K and 0.9 ks at 1.2 times stoichiometric calcium. CaF2 melts at 1418 °C, so the unfluxed route needs a hotter furnace than this plant builds.
- CaCl2-fluxed reduction of NdF3: published window 825–900 °C, with 850 °C as a stated operating point. Used as the reduction-furnace setpoint.
- Ammonium-bifluoride conversion of rare-earth oxide to fluoride: literature floor 3.5 mol NH4HF2 per mol oxide at or above 350 °C. Final heating to 600 °C is used to clear residual ammonium fluoride. Dry inert gas is required.

## Emerging technique landscape, used only as context

- Electrochemical separation reviews, including *Chem. Rev.* 2025, 125, 7965.
- Membrane separation reviews, including *Coord. Chem. Rev.* 2024 work on non-liquid membranes.
- Dual-ligand / opposing-selectivity extraction, including diglycolamide systems reviewed in *Eur. J. Inorg. Chem.* 2024.

These papers inform what has already been tried. The techniques in stage D are derived from the physical handles in stage A, then checked against that landscape.

## Expansion sources

- CaCl2-fluxed NdF3 reduction and particulate product: Byun et al., doi:10.2473/shigentosozai.110.719. Nd-Fe pool: EP 0492681 A2.
- Lanthanothermic reduction-distillation and the intermediate-alloy process: Gupta and Krishnamurthy, *Extractive Metallurgy of Rare Earths*, chapter 4. Industrial distillation range: doi:10.1111/jiec.12491.
- Lamp phosphor mercury removal: doi:10.1016/j.egyr.2023.04.025. Selective Y/Eu leach: doi:10.2473/shigentosozai.117.579.
- NiMH double-sulfate precipitation: doi:10.1021/acs.cgd.1c00834.
- Polishing powder: review at https://pmc.ncbi.nlm.nih.gov/articles/PMC11652923/; sample composition from Poscher, ERES 2014; acid bake from *Separation and Purification Technology* (2021), S1383586620327167.
- SmCo scrap: *Metals* 13, 90 (2023), https://www.mdpi.com/2075-4701/13/1/90; *Journal of Rare Earths* 36, 725 (2018); *Hydrometallurgy* 174 (2017).
- Bauxite residue scandium: https://www.mdpi.com/2673-4605/5/1/129; doi:10.1016/j.mineng.2015.01.005.
- Atomic weights and metal melting and boiling points are standard tabulated values.
