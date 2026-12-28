# Commissioning measurements

The design package can be built. It cannot be called a commissioned plant until these measurements exist. This sheet does not contain results.

Do the measurements in this order. A failed kill stops the next step.

1. Experiment A. Lines, blanks, and the one-third impurity-budget rule. Sheet: `experiments/A_analytics_protocol.md`.
2. Ore, clay, magnet, monazite, and xenotime assays on the lots that will actually be fed.
3. Clay exchange recovery and aluminum co-extraction. Sheet: `experiments/B_clay_exchange_protocol.md`. Kill if rare-earth recovery is under 80%.
4. Phosphate crack on monazite, then on xenotime. Sheet: `experiments/B_phosphate_crack_protocol.md`. Kill if phosphate remains high enough to precipitate rare earths in the next liquor, or if thorium is not held in its own cake.
5. Direct leach of unroasted bastnäsite at 50 °C. Kill if the 1 kg oxide batch cannot be made from the assayed concentrate.
6. Impurity window on the real liquor. Sheet: `experiments/C_impurity_protocol.md`.
7. Cerium cell, 4 faradays, then the 8-faraday finish if the kill test passes. Sheet: `experiments/D1_valence_gate_protocol.md`.
8. Europium cell under inert gas, clay liquor only.
9. Solvent disengagement time and mixer time to a stable distribution. The 0.4 mm/s settler velocity stays an assumption until this measurement.
10. Cascade campaigns in the order written for that feed.
11. Dehydration cell on binary yttrium/holmium and dysprosium/holmium. Kill if the transport ratio is under 5.
12. Kinetic cell on gadolinium/ytterbium, only with a candidate ligand.
13. Oxide mass loss and assay.
14. Metal finish only after an oxide lot passes. Sheet: `experiments/E1_metal_protocol.md`.

Record the assay, the mass, and the kill decision. Do not replace a missing measurement with a model number.

## Expansion checks

15. Mixer-settler β and stage efficiency. Sheet: `experiments/G2_mixer_settler_protocol.md`.
16. Each secondary feed on a 10 g sample. Sheet: `experiments/G1_secondary_feed_protocol.md`.
17. Each new metal route on a 10 g trial. Sheet: `experiments/G3_metal_route_protocol.md`.
18. Every interlock in `models/controls.py`, tested before the first heated run.
