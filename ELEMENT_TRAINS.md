# Full element trains

The earlier flowsheets stopped at group products. `models/element_train.py` carries each feed down to single elements. The full cut and product lists are in [EXPANSION_TABLES.md](EXPANSION_TABLES.md). All values are linear-cascade model results at β = 2.46 per atomic-number step.

## Exact cascade solver

`models/exact_cascade.py` solves the same countercurrent cascade as `models/cascade.py` directly. Each stage obeys (1 + E) O_i = E O_(i−1) + O_(i+1) + E F_i, which is a tridiagonal system. The two solvers agree to about 1e-8 g. The direct solution is fast enough to search every cut order.

## How the planner works

1. Remove cerium with the 8-faraday finish. If that cake would be below 99% cerium, use the 4-faraday gate.
2. Remove europium with the inert europium gate when at least 1.5 g is present.
3. Group the remaining ions by separation index. Groups under 5 g ride with a neighbor.
4. Choose the cut order with the fewest total stages by dynamic programming.
5. Run that order with every upstream bleed carried forward. A cut whose products are split again is held tighter, up to 99.99%, so its bleed does not collect in one small product.
6. If a final product is held below 99.9% by a heavier trace, add a polish cascade and recycle its bleed.

## Results

| Feed | Stages | Products at 99.9% or better | Below 99.9% |
| --- | --- | --- | --- |
| Bastnäsite | 93 | La, Pr, Nd | Ce cake 99.89%; 14 g mixed heavies |
| Ionic clay | 325 | La, Pr, Nd, Sm, Eu, Gd, Dy, Er, Yb, Lu | Ce cake 98.11%; Tb 99.57%; Y+Ho |
| Monazite | 187 | La, Pr, Nd, Sm, Eu, Gd, Dy, Y | Ce cake 99.88% |
| Xenotime | 273 | La, Nd, Sm, Gd, Dy, Er, Yb, Lu | Ce cake 99.54%; Tb 99.89%; Y+Ho |
| NdFeB magnet | 79 | Pr, Nd, Tb, Dy | none |
| Lamp phosphor, two streams | 26 | La, Eu, Tb, Y | Ce cake 99.87% |
| NiMH battery | 67 | La, Pr, Nd | Ce cake 99.67% |
| Polishing powder | 30 | La, Ce, Nd | none |

The lanthanum polish closes the gap left by the 8-faraday finish. Monazite lanthanum rises from 99.65% to 99.91% with 12 polish stages, and 2.6 g of bleed returns upstream.

The europium cake is 100% in the model because the gate model has no co-precipitation term. Treat that as a model limit. The first cake needs an assay.

Clay terbium is 99.57% in this train. The earlier 99.84% ceiling still bounds any clay terbium claim.

## Sensitivity

- The neodymium cut needs 49 stages at β = 1.7, 30 at 2.46, and 18 at 4.0 when purity and recovery are both 99.9%.
- Raising the spec from 99% to 99.99% raises the same cut from 19 to 40 stages.
- A 10% rise in every extraction factor drops neodymium purity from 99.93% to 99.75%. A 10% fall drops recovery to 99.86%. The extraction factor has to be held within a few percent.
- At 80% stage efficiency, 32 theoretical stages become 40 real ones.
- If the dehydration gate reaches β = 5 on Y/Ho, the clay pair needs 21 stages.

## Why one mixer-settler is not enough

The original plant ran each cascade as batch contacts in one mixer-settler. `models/batch_countercurrent.py` shows that a 32-stage cascade takes 184 cycles, about 5,900 contacts, to come within 1% of steady state. At 10 minutes per contact that is about 980 hours on one unit, 61 hours on a 16-stage bank, and 31 hours on a full bank.

The single mixer-settler stays as the bench unit for measuring β and stage efficiency. Production uses the 16-stage bank in `manufacturing/cad/step/26_mixer_settler_bank.step`, repeated as needed.
