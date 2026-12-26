# A. First principles of the rare-earth problem

## A1. What has to be separated

The rare earths in this program are Sc, Y, and the lanthanides La–Lu. Industrial value sits mainly in Nd, Pr, Dy, Tb, and to a lesser extent Eu, Y, Gd, and the other magnet, phosphor, catalyst, and ceramic elements. They almost never occur as pure minerals. They occur as a chemical family inside a host lattice or on a clay surface.

The process therefore has two different jobs:

1. **Liberation and group recovery.** Break or exchange the host so the rare earths enter a mobile phase, then reject everything that is not a rare earth.
2. **Intra-group separation.** Split chemically similar rare earths from each other.

Job 2 is the hard one. Job 1 is mineral-specific. A new technique that only improves leaching still leaves the cascade problem unsolved. A new technique that only improves neighboring-pair selectivity still fails if Th, F, or Fe poison the circuit.

## A2. Why the ions look the same

For the trivalent lanthanides:

- The valence electrons that do chemistry are the outer 5s, 5p, and 6s electrons. The 4f electrons are buried and shielded.
- The preferred aqueous oxidation state is +3 for every lanthanide except where a special redox couple is accessible.
- Coordination is ionic and labile. Ligand exchange is fast compared with most transition-metal chemistry.
- Neighboring Shannon CN8 radii differ by only 0.008–0.017 Å.

Y3+ (CN8 1.019 Å) sits near Ho3+/Er3+. Sc3+ (CN8 0.870 Å) is much smaller and is a different chemical problem.

The lanthanide contraction is real, but it is small. Any separation that feels only a weak radius trend will have a neighboring separation factor close to 1.

## A3. The actual physical handles

A new technique is allowed only if it uses at least one measurable difference. The handles, from strongest to weakest for neighboring pairs, are:

### 1. Valence change

Only a few couples are useful in or near water:

| Couple | E° (acidic aqueous) | Consequence |
| --- | --- | --- |
| Ce4+/Ce3+ | +1.72 V | Ce4+ is stable enough to isolate |
| Eu3+/Eu2+ | −0.35 V | Eu2+ can be held in water if oxygen is excluded |
| Yb3+/Yb2+ | −1.15 V | Yb2+ reduces water; needs kinetic trapping or nonaqueous media |
| Sm3+/Sm2+ | −1.56 V | Same problem, worse |
| Pr4+/Pr3+, Tb4+/Tb3+ | +3.1 to +3.2 V | Oxidize water; solid-state or strongly complexed media only |

Valence change is the largest handle in the series:

- Ce3+ CN8 1.143 Å → Ce4+ CN8 0.97 Å, and charge 3 → 4
- Eu3+ CN8 1.066 Å → Eu2+ CN8 1.25 Å, and charge 3 → 2

Eu2+ behaves like an alkaline-earth ion. Ce4+ hydrolyzes and extracts like a tetravalent ion. After a valence switch, the target is no longer a neighboring lanthanide problem.

### 2. Hydration and dehydration energy

Hydration enthalpy becomes more exothermic across the series: La3+ 3278 kJ/mol to Lu3+ 3722 kJ/mol. Neighboring differences are **not** uniform:

| Pair | Δ(−ΔH_hyd) kJ/mol |
| --- | --- |
| La/Ce | 48 |
| Pr/Nd | 30 |
| Eu/Gd | 16 |
| Tb/Dy | 8 |
| Dy/Ho | 56 |
| Yb/Lu | 16 |

The series shows the gadolinium break and tetrad structure. A smooth “radius only” model misses those discontinuities.

Full hydration energy is enormous. Separation works only on the **residual** that remains after both ions are still mostly hydrated. If a process samples fraction `f` of the neighboring hydration-enthalpy difference:

- `f = 0.02` puts most neighboring pairs in the industrial β ≈ 1.1–1.6 band
- `f = 0.08` pushes several pairs to β ≈ 2–6

That is the quantitative design target for membranes, pores, and constrained ligands: force the ion to pay more of its dehydration cost before it can bind or pass.

### 3. Coordination-number discontinuity

In water, light Ln3+ prefer nine-coordinate aqua ions. Heavy Ln3+ prefer eight. The middle of the series is an 8/9 equilibrium. This is a structural change, not a smooth radius change. Ligands, pores, or solvents that lock CN9 or CN8 can split the series at the discontinuity instead of walking one neighbor at a time.

### 4. Ligand-exchange kinetics

Measured aqua-ion water-exchange rates at 298 K fall across the heavy series:

| Ion | k_ex (10^8 s^−1) |
| --- | --- |
| Gd3+ | 11.9 |
| Tb3+ | 5.58 |
| Dy3+ | 4.34 |
| Ho3+ | 2.14 |
| Er3+ | 1.33 |
| Tm3+ | 0.91 |
| Yb3+ | 0.47 |

Gd/Tb is a factor of 2.1. Gd/Yb is a factor of 25. Equilibrium complexation constants for those pairs often differ by much less. A short-contact kinetic separator can therefore beat an equilibrium cascade on stage count, provided the contactor residence time is controlled.

Light-Ln aqua-ion rates are not used here as measured constants. The working hypothesis, consistent with sulfate-complexation kinetics and the 8/9 crossover, is a maximum near the middle of the series.

### 5. Complexation thermodynamics

Most O-donor and many N/O-donor ligands bind heavy Ln3+ more strongly than light Ln3+, because charge density rises as radius falls. The slope d(log K)/dZ is the origin of industrial solvent-extraction order. The slope is real and small. Two ligands with **opposite** slopes, one lipophilic and one hydrophilic, multiply the effective separation factor.

### 6. Magnetism, spectroscopy, mass

- Magnetic moments are large and ion-specific (Gd3+ ~7.94 μB, Dy3+ ~10.6 μB), but the force on a dissolved ion in a laboratory field is tiny. Magnetism is useful for collecting a magnetic particle that already carries a selective ligand. It is not, by itself, a neighboring-pair separator in free solution.
- f–f spectra are sharp and element-specific. They are excellent analytical fingerprints and possible photochemical triggers. They are weak bulk separators unless coupled to a valence or binding change.
- Mass differences from La to Lu are large, but chemical similarity dominates. Mass is not the primary handle.

## A4. The free-energy scale

Separation factor β is a free-energy statement:

ΔΔG = RT ln β

At 298 K:

| β | ΔΔG (kJ/mol) | Fenske minimum stages, 99.9% binary |
| --- | --- | --- |
| 1.2 | 0.45 | 76 |
| 1.5 | 1.01 | 34 |
| 1.7 | 1.32 | 26 |
| 2.0 | 1.72 | 20 |
| 3.0 | 2.72 | 13 |
| 5.0 | 3.99 | 9 |
| 10 | 5.71 | 6 |

Fenske numbers are minima. Real cascades need more stages. A published P507 Pr/Nd example at β ≈ 1.70 and 99.99% purity used 62 stages; the Fenske minimum at that purity is about 35. The gap is reflux, multicomponent feed, and imperfect contacting.

The design implication is blunt: a new technique that raises neighboring β from 1.5 to 3 cuts the theoretical stage floor by more than half. A technique that reaches β = 10 changes the plant from a cascade hall to a short train.

## A5. Constraints every new technique must satisfy

1. **Selectivity.** Neighboring-pair β, not just light/heavy group cuts.
2. **Mass transfer.** Fast enough that residence time and inventory stay practical.
3. **Phase split.** The two populations must end in separable phases: solid/liquid, two liquids, membrane permeate/retentate, or electrode/solution.
4. **Reagent cycle.** Extractant, ligand, resin, or redox mediator must be regenerable.
5. **Impurity tolerance.** Fe, Al, Ca, Th, U, F, P, and Si will be present unless stage C already removed them.
6. **Waste.** Acid, salt, organic solvent, and radioactive residue are part of the technique, not an afterthought.
7. **Product path.** The separated species must be convertible to oxide, salt, or metal without undoing the separation.

## A6. What “from first principles” means here

The program does not start from “improve P507 by 10%.” It starts from the handles in A3, asks how large a free-energy or rate difference each handle can produce, and only then designs a unit operation around that difference.

Stage B applies the same rule to minerals: dissolution happens only when hydration and complexation of the products pay for the lattice or surface binding that holds the rare earth in place.
