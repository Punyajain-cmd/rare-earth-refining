# G1. Secondary feed protocol

Run each secondary feed on a 10 g sample before any batch.

1. Assay the feed for every rare earth and for the main impurity: mercury in lamp phosphor, nickel in NiMH, silicon in polishing powder, cobalt in SmCo, iron and titanium in bauxite residue.
2. Leach at the literature starting point in `SECONDARY_FEEDS.md`.
3. Assay the liquor and the residue. Close the mass balance within 2% with `models/quality.py`.
4. Record recovery of each element.

Kill tests:

- Lamp phosphor: mercury in the retorted powder must be below the site limit before leaching.
- NiMH: nickel in the washed double sulfate must fall on washing.
- Polishing powder: if the acid bake recovers less than 85% of the cerium, switch to the peroxide leach.
- SmCo: if samarium recovery is below 90%, lower the acid strength or add peroxide.
