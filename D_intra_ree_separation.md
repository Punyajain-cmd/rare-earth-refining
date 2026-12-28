# D. New intra-REE separation techniques

Industrial solvent extraction is the baseline. Neighboring-pair β is typically 1.2–3.2, and high-purity circuits use dozens to hundreds of stages. The techniques below are built from the handles in stage A. Each one states the physical difference it uses, the unit operation, the expected gain, and the experiment that can kill it.

## D0. Order of attack

Do not start by trying to split Pr from Nd with a slightly better ligand. First remove the ions that are not ordinary Ln3+:

1. Ce, by oxidation to Ce4+
2. Eu, by reduction to Eu2+
3. Light/heavy or CN8/CN9 group cuts
4. Neighboring pairs that remain

That order follows the size of the physical handle.

## D-T1. Electrochemical valence-gated separation

**Handle.** Ce4+/Ce3+ and Eu3+/Eu2+.

**Physics.** A valence change moves charge and radius by far more than a lanthanide-contraction step. After oxidation, Ce4+ hydrolyzes, extracts, or precipitates as a tetravalent ion. After reduction, Eu2+ behaves like Sr2+/Ba2+ and can be taken out as sulfate or with an alkaline-earth ligand.

**Unit operation.**

1. Mixed Ln3+ chloride or nitrate feed, oxygen-controlled.
2. Anode compartment oxidizes Ce3+ to Ce4+ at a potential that leaves other Ln3+ untouched.
3. Ce4+ is removed by hydrolysis, phosphate-free precipitation, or a tetravalent-selective extractant.
4. Cathode compartment reduces Eu3+ to Eu2+.
5. Eu2+ is precipitated as sulfate or extracted before it reoxidizes.
6. Mediator or direct electrode; no bulk chemical oxidant if the electrode kinetics allow it.

**Why it is new relative to the baseline.** Classical Ce and Eu removal often uses chemical oxidants or reductants. The first-principles improvement is potential control: the electrode sets the valence, and the subsequent phase split uses the new charge.

**Kill test.** In a mixed La–Nd–Eu feed, show Ce removal >95% with <5% loss of Nd, then Eu removal >90% without reducing Sm under the same aqueous conditions.

**Limit.** Sm and Yb reductions are not aqueous workhorses. Do not claim them without a nonaqueous or kinetic-trap demonstration.

## D-T2. Coordination-number discontinuity split

**Handle.** CN9 preference of light Ln3+ versus CN8 preference of heavy Ln3+.

**Physics.** The middle of the series is an 8/9 equilibrium. A ligand, pore, or solvent that can bind only one coordination geometry converts a smooth radius trend into a structural cut.

**Unit operation.**

1. Design two receptors: one that saturates at CN9 with a capping water or ligand, one that prefers CN8.
2. Contact the mixed feed under conditions that push light ions into the CN9 receptor and heavy ions into the CN8 receptor.
3. Strip by proton, temperature, or competing ligand.
4. Place the cut near Nd–Tb, where the aqueous CN change actually occurs. Y will follow the heavy side if its CN and radius match.

**Kill test.** Measure distribution ratios across La–Lu. A successful receptor pair shows a step or slope change at the CN crossover, not just a monotonic heavy-preferring line.

**Limit.** If both receptors are just “hard O-donors,” they will reproduce solvent-extraction order and the discontinuity will be weak.

## D-T3. Kinetic ligand-exchange chromatography

**Handle.** Water- and ligand-exchange rates. Heavy aqua-ion k_ex falls from Gd 11.9 to Yb 0.47 × 10^8 s^−1.

**Physics.** Complex formation on Ln3+ is often limited by loss of coordinated water. Faster-exchanging ions load a binding site sooner. If contact time is shorter than the slow ions’ exchange time in that chemical environment, the separation is kinetic.

**Unit operation.**

1. A resin, membrane, or ligand-coated contactor with fast external mass transfer.
2. Residence time set between the fast-ion and slow-ion loading times.
3. Fast ions bind; slow ions pass.
4. Strip the loaded phase.
5. Repeat with a second residence-time window for the next kinetic cut.

This is not equilibrium chromatography with a long column. The column is intentionally too short, or the flow too fast, for equilibrium.

**Kill test.** At fixed chemistry, vary residence time. If selectivity disappears at long contact, the mechanism is kinetic. If selectivity is independent of time, it is equilibrium and belongs to another technique.

**Limit.** External film diffusion can masquerade as ligand-exchange kinetics. The kill test must include particle-size or flow-rate checks.

## D-T4. Dual-phase opposing-selectivity extraction

**Handle.** Opposite d(log K)/dZ slopes.

**Physics.** If a lipophilic extractant prefers heavy Ln and a hydrophilic holdback ligand prefers light Ln, the effective separation factor is approximately the product of the two trends.

**Unit operation.**

1. Organic phase: heavy-selective extractant.
2. Aqueous phase: light-selective holdback ligand that does not enter the organic phase.
3. Counter-current or membrane contactor.
4. Strip by acid or by destroying the holdback complex.

A solid-phase version uses two resins or a membrane with opposite selectivity, still without requiring a free organic solvent inventory.

**Kill test.** Measure β for Pr/Nd and Gd/Tb with extractant alone, holdback alone, and both together. The combined β must exceed the better single-ligand β by a clear margin.

**Limit.** Holdback ligands that also bind Fe or Al will fail unless stage C is tight.

## D-T5. Dehydration-gated membrane or pore transport

**Handle.** Hydration enthalpy differences of tens of kJ/mol between neighbors.

**Physics.** A pore that admits only partially dehydrated ions forces each Ln3+ to pay a dehydration penalty. If the pore samples 8% of the neighboring hydration difference instead of 2%, several pairs move from β ≈ 1.2–1.5 into β ≈ 2–6, according to the residual-energy model in `models/`.

**Unit operation.**

1. A water-stable pore, channel, or MOF/COF membrane with a mouth smaller than the fully hydrated ion.
2. Optional fixed donor sites inside the pore to replace some water ligands.
3. Driving force: concentration, electric field, or pressure.
4. Retentate and permeate collected as the two populations.

**Kill test.** Compare transport rates for La, Nd, Gd, Dy, Yb under identical driving force. Then vary pore chemistry. If rates track hydrated size only weakly and track dehydration energy or binding enthalpy strongly, the gate is working.

**Limit.** Many MOFs fail in acid. A beautiful pore that dissolves in the leach liquor is not a technique.

## D-T6. Temperature-swing complexation

**Handle.** ΔH of complexation differs across the series.

**Physics.** K(T) = exp(−ΔG/RT). If two neighbors have different ΔH, a temperature cycle changes β. The effect is useful when ΔΔH is a few kJ/mol or more and the ligand remains stable.

**Unit operation.** Load at T1, wash at T2, strip at T3. Use a resin or a solvent whose viscosity and phase split survive the cycle.

**Kill test.** Measure β at two temperatures at least 30 K apart. If β does not move, drop the technique.

## D-T7. Radius-sensitive crystallization

**Handle.** Lattice energy and solubility of rare-earth salts.

**Physics.** Historical fractional crystallization worked because repeated dissolution and recrystallization multiplied a small solubility difference. A modern version uses a counterion whose packing is sterically sensitive to 0.01 Å, plus seeding and recycle.

**Unit operation.**

1. Choose oxalate, carbonate, iodate, diglycolate, or a designer anion.
2. Seed with the less soluble neighbor.
3. Crystallize under controlled supersaturation.
4. Recycle mother liquor.
5. Use crystallization for group or easy-pair cuts; do not expect one crop to make 99.99% Nd.

**Kill test.** Measure solid/liquid distribution for a binary Pr/Nd or Dy/Ho pair. If one crop gives β_solid/liquid < 1.3, the anion is not radius-sensitive enough.

## D-T8. Complexation-modulated electromigration

**Handle.** Fraction complexed, which depends on K, which depends on radius.

**Physics.** Free Ln3+ mobilities are similar. In a background electrolyte that partially complexes the series, each ion spends a different fraction of time as a charged aqua ion versus a less mobile or oppositely charged complex. Electromigration then separates on speciation, not on bare-ion mobility.

**Unit operation.** Continuous free-flow electrophoresis, electrodialysis with a complexing receiver, or a packed electromigration bed.

**Kill test.** Show that mobility order reverses or spreads when the complexant is added, and collapses when it is removed.

## D-T9. Photochemical valence trapping

**Handle.** Element-specific optical excitation that produces Ce4+ or Eu2+.

**Physics.** If a photon can switch valence and a trap removes the new ion before back-reaction, the separation uses light instead of a bulk redox reagent.

**Unit operation.** Illuminate a flow cell; immediately contact a Ce4+ or Eu2+ trap. Keep the optical path short because rare-earth solutions absorb and scatter.

**Kill test.** Valence conversion under light, negligible conversion in the dark, and trap recovery of the switched ion.

## D-T10. Magnetic collection of a selective carrier

**Handle.** Magnetism of a particle, not of the dissolved ion.

**Physics.** Dissolved Ln3+ ions are not practically separable by laboratory magnetic fields. A magnetic particle coated with a D-T2, D-T4, or D-T5 receptor can be collected magnetically after it has already done the chemical selection.

**Unit operation.** Bind, magnetically collect, wash, strip, recycle particles.

**Kill test.** Selectivity must come from the coating. Uncoated particles must show negligible rare-earth uptake.

## D1. What not to build first

- A free-ion magnetic separator.
- A mass separator for neighboring lanthanides.
- A single equilibrium ligand whose only claim is “slightly steeper than P507,” unless the measured neighboring β is already above 3.
- Any intra-REE device fed with dirty leach liquor.

## D2. Recommended first experimental train

1. D-T1 on a Ce/Nd/Eu chloride feed.
2. D-T4 on the Ce-free, Eu-free light rare-earth cut, Pr/Nd as the hard pair.
3. D-T3 or D-T5 on the heavy cut, where kinetic and hydration differences are better measured.
4. D-T2 as the light/heavy structural cut if D-T4 cannot make that split cleanly.

Stage E then receives separated streams, not a mixed concentrate.

## D3. Quantitative screens

D-T2 and D-T6 through D-T10 are screened numerically in `TECHNIQUES.md`.
