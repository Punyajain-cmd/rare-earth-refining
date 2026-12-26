# Experiment A — analytics protocol

No separation result is accepted until this method can support the purity claim. The decision rule is implemented in `models/analytics.py`.

## A1. What is measured

Every liquor, solid, and trap from later experiments reports:

- ICP-OES: Ce, Pr, Nd, Sm, Eu, Gd, Tb, Dy, Y, Fe, Al, Th
- Valence: Ce4+ by Fe2+ titration; Eu2+ by the sulfate-trap mass balance
- Anions when the feed requires them: F by ion-selective electrode, P by molybdate colorimetry

## A2. ICP-OES lines

Use the primary line unless the matrix note applies. Keep the backup line as a check, not as a silent substitute.

| Element | Primary (nm) | Backup (nm) | Do not use when |
| --- | --- | --- | --- |
| Ce | 418.660 | 413.765 | Zr is present near 418.67 nm |
| Pr | 414.311 | 422.535 | Dy or Mo on the primary; Tb/Nb on some alternates |
| Nd | 406.109 | 415.608 | Ce-rich liquor. Nd 401.225 nm overlaps Ce 401.239 nm |
| Eu | 381.967 | 412.970 | A neighbor sits within 30 pm |
| Fe | 259.940 | 238.204 | 259.940 is saturated in magnet liquor |
| Th | 283.730 | 401.913 | Below about 1 mg/L, switch to ICP-MS |

Calibrate each line with at least five standards in the same acid as the sample. Run a blank and a mid-standard after every ten samples. Reject a batch if the mid-standard drifts by more than 5%.

## A3. Purity-claim rule

For a target purity P, the allowed impurity budget is 1 − P. The absolute uncertainty on the measured impurity must be at most one third of that budget, and the impurity must sit above the detection limit.

Examples already checked by `tests/test_model_kills.py`:

- 99.9% purity, 400 ppm impurity, 5% relative standard deviation: claim allowed
- 99.9% purity, 0.8% impurity, 10% relative standard deviation: claim refused

If the claim is refused, report the assay. Do not round it into a purity.

## A4. Valence cross-check

ICP measures total cerium and total europium. It does not measure oxidation state.

Cerium(IV): titrate an aliquot with standardized Fe2+ to a ferroin endpoint. Ce4+ / total Ce must close within 2% of the ICP total. If the titration exceeds the ICP total, the standard or the endpoint is wrong and the valence gate result is void.

Europium(II): filter the sulfate trap, dissolve it, and measure Eu by ICP. Eu in the trap plus Eu left in the filtrate must close against the feed Eu within 2%. Eu2+ is assigned only to the trap. Filtrate Eu is counted as Eu3+.

## A5. Kill

Experiment A fails, and every later experiment stops, if:

- neighboring rare earths cannot be assayed inside the purity budget, or
- the valence measurement does not close against the ICP total
