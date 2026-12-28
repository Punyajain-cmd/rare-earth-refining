# G2. Mixer-settler protocol

Use the single mixer-settler to measure what the cascade model assumes.

1. Measure the distribution ratio of each element at the operating pH and phase ratio.
2. Compute β for each neighboring pair.
3. Measure stage efficiency by comparing one contact with the equilibrium value.
4. Measure the settling velocity.
5. Rerun the train with `python ree.py train bastnasite --beta <measured>`.

Kill test: if the measured β is below 1.7, the holdback chemistry has not beaten the industrial baseline.
