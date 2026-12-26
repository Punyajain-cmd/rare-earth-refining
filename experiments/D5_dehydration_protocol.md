# Experiment D5 — dehydration cell

This is a kill test for a candidate membrane or pore. It is not a flowsheet unit. The bastnäsite batch does not use it. The pairs are yttrium/holmium and dysprosium/holmium, because those hydration gaps are large enough that sampling 7–10% of the gap reaches β = 5. Terbium/dysprosium is not tested on this cell. Its gap is 8 kJ/mol, and β = 5 would need half the gap.

Machine: `manufacturing/cad/step/17_dehydration_cell.step`.

## Feed

Binary sulfate solutions, one pair at a time. Yttrium/holmium, then dysprosium/holmium. Equal molar amounts. Record the starting assay on the Experiment A lines: Y 371.030 nm, and the holmium and dysprosium lines chosen on the day if those two are not already on the sheet.

## Run

1. Clamp the candidate membrane between the two chambers.
2. Circulate feed on one side and a receiving solution on the other.
3. Sample both sides on a timed schedule.
4. Compute the transport ratio of the two ions.

## Kill

The candidate fails if the measured transport ratio is under 5 on either binary pair. A ratio computed from a model gap is not a pass.

Do not put the membrane into the clay flowsheet until both binary tests pass. A mixed clay liquor is the next test, not the first.
