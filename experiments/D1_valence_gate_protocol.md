# Experiment D1 — valence-gate protocol

Bench test of D-T1 on mixed feeds. Starting setpoints come from `models/valence_gate.py`. They are predictions to test, not measured optima. Recompute them with `python models/run_experiments.py` before a campaign.

Kill rule, same as stage F:

- Cerium: removal below 95%, or neodymium loss above 5%, fails the test
- Europium: removal below 90%, or samarium reduction above 1%, fails the test

## D1-Ce. Anode gate in sulfate

Feed: mixed chloride or sulfate liquor containing Ce and Nd, plus the other light rare earths if they are in the real feed. Total rare earth about 0.05–0.10 mol/L. Iron and thorium already removed by stage C.

Cell:

- Divided cell. Keep the anode liquor separate from the cathode liquor.
- Anode: platinum or a lead-free oxide anode. Do not use graphite if it sheds into the product.
- Reference: Ag/AgCl, saturated KCl. Confirm its offset on the day. A 1.55 V vs SHE setpoint is about 1.35 V vs that reference.
- Medium: 1 mol/L H2SO4. Formal potential of Ce4+/Ce3+ in this acid is 1.44 V.
- Pass 4 faradays per mole of cerium at 1.55–1.65 V vs SHE.
- Vent the anode gas. Oxygen evolution is the parasitic reaction that closes this window.

Model result at 1.55 V, pH 4.2, 4 F: cerium removal 97.3%, neodymium loss 0.02%. The same potential at 3 F gives 94.3% and fails the 95% bar. Nitric acid is the worse medium: the formal potential is 1.61 V, close to oxygen evolution, and the model needs about 8 F to scrape past 95%.

After electrolysis:

1. Assay Ce4+ by Fe2+ titration and total Ce, Nd by the Experiment A lines.
2. Raise pH to 4.2 with MgO. Stay at or below 5.0. The model’s passing pH band is 3.8–5.0.
3. Filter the ceric solid. Wash with dilute sulfate at the same pH.
4. Assay Ce and Nd in the solid and in the filtrate.

Record anode potential, charge, temperature, pH before and after precipitation, and both assays. A run with no charge record cannot pass.

Energy scale from the model, 50% CeO2 in the mixed oxide, 2.2 V cell: about 0.20 kWh/kg REO at stoichiometric charge and 85% current efficiency, and about 0.69 kWh/kg REO if 4 faradays are actually passed.

## D1-Eu. Cathode gate under inert gas

Feed: Nd/Eu mixed liquor, sulfate at 0.10 mol/L, oxygen removed. Eu near 1 mmol/L is enough for the trap.

Cell:

- Divided cell, cathode compartment purged with inert gas before and during electrolysis.
- Cathode potential −0.45 to −0.60 V vs SHE. That is about −0.65 to −0.80 V vs saturated Ag/AgCl.
- Pass 3 faradays per mole of europium.
- EuSO4 solubility product used in the model is 1.5×10−9. At 0.10 mol/L sulfate the dissolved Eu2+ left behind is negligible if the reduced ion survives.

Model result at −0.55 V, inert gas: europium removal 94.3%, samarium reduction far below 1%. The same setpoint with air exposure removes no europium, because Eu2+ is reoxidized before the trap can hold it. The passing cathode band in the model is only −0.45 to −0.60 V. More negative potentials are consumed by hydrogen evolution, not by a useful extra reduction of europium. Samarium stays trivalent across that band.

After electrolysis, filter under inert gas, then run the Experiment A europium closure.

## D1. What a pass allows

One mixed-feed pass is not a flowsheet unit. Stage F still requires five recycles of the cell liquor and a stage E product that keeps the purity. A pass does authorize the next bench campaign: repeat D1-Ce on a bastnäsite-like Ce/Nd/Pr ratio, then take the filtrate into the D-T4 Pr/Nd test.
