import {
  BarChart,
  Callout,
  Card,
  CardBody,
  CardHeader,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  LineChart,
  Pill,
  Row,
  Stack,
  Stat,
  Table,
  Text,
  useCanvasState,
  useHostTheme,
} from "cursor/canvas";

const STAGES = ["A", "B", "C", "D", "E", "F"] as const;
type Stage = (typeof STAGES)[number];

const ELEMENTS = [
  "La",
  "Ce",
  "Pr",
  "Nd",
  "Pm",
  "Sm",
  "Eu",
  "Gd",
  "Tb",
  "Dy",
  "Ho",
  "Er",
  "Tm",
  "Yb",
  "Lu",
];

const RADIUS_CN8 = [
  1.16, 1.143, 1.126, 1.109, 1.093, 1.079, 1.066, 1.053, 1.04, 1.027, 1.015,
  1.004, 0.994, 0.985, 0.977,
];

const HYDRATION = [
  3278, 3326, 3373, 3403, 3427, 3449, 3501, 3517, 3559, 3567, 3623, 3637, 3664,
  3706, 3722,
];

const NEIGHBOR_PAIRS = [
  "La/Ce",
  "Ce/Pr",
  "Pr/Nd",
  "Nd/Pm",
  "Pm/Sm",
  "Sm/Eu",
  "Eu/Gd",
  "Gd/Tb",
  "Tb/Dy",
  "Dy/Ho",
  "Ho/Er",
  "Er/Tm",
  "Tm/Yb",
  "Yb/Lu",
];

const NEIGHBOR_DH = [48, 47, 30, 24, 22, 52, 16, 42, 8, 56, 14, 27, 42, 16];
const BETA_2PCT = [1.47, 1.46, 1.27, 1.21, 1.19, 1.52, 1.14, 1.4, 1.07, 1.57, 1.12, 1.24, 1.4, 1.14];
const BETA_8PCT = [4.71, 4.56, 2.63, 2.17, 2.03, 5.36, 1.68, 3.88, 1.29, 6.09, 1.57, 2.39, 3.88, 1.68];

const CASCADE_BETA = ["1.2", "1.5", "1.7", "2.0", "3.0", "5.0", "10"];
const CASCADE_STAGES = [75.8, 34.1, 26.0, 19.9, 12.6, 8.6, 6.0];

const KEX_ELEMENTS = ["Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb"];
const KEX_VALUES = [11.9, 5.58, 4.34, 2.14, 1.33, 0.91, 0.47];

function StageNav({
  stage,
  onChange,
}: {
  stage: Stage;
  onChange: (next: Stage) => void;
}) {
  return (
    <Row gap={8} wrap>
      {STAGES.map((id) => (
        <Pill key={id} active={id === stage} onClick={() => onChange(id)}>
          {id}
        </Pill>
      ))}
    </Row>
  );
}

function StageA() {
  return (
    <Stack gap={16}>
      <H2>A. First principles</H2>
      <Text>
        Neighboring lanthanides differ by about 0.01 Å. Separation works only
        on a residual free-energy or rate difference. Industrial extractants
        sample a small residual, so neighboring β stays near 1.2–3.2.
      </Text>
      <Grid columns={4} gap={12}>
        <Stat value="0.008–0.017 Å" label="Neighbor CN8 radius step" />
        <Stat value="8–56 kJ/mol" label="Neighbor hydration gap" />
        <Stat value="1.32 kJ/mol" label="ΔΔG at β = 1.70" />
        <Stat value="25×" label="Gd/Yb water-exchange ratio" tone="info" />
      </Grid>
      <H3>Shannon CN8 ionic radius across the lanthanide series</H3>
      <LineChart
        categories={ELEMENTS}
        series={[{ name: "CN8 ionic radius", data: RADIUS_CN8, tone: "info" }]}
        valueSuffix=" Å"
        beginAtZero={false}
        height={240}
      />
      <Text size="small" tone="secondary">
        Source: Shannon, Acta Crystallogr. A32, 751 (1976). Y-axis is effective
        ionic radius in Å, not zero-based.
      </Text>
      <H3>Hydration enthalpy of Ln3+ aqua ions</H3>
      <LineChart
        categories={ELEMENTS}
        series={[{ name: "−ΔH hydration", data: HYDRATION, tone: "neutral" }]}
        valueSuffix=" kJ/mol"
        beginAtZero={false}
        height={240}
      />
      <Text size="small" tone="secondary">
        Source: literature compilation of −ΔH_hyd for Ln3+(g) to Ln3+(aq). The
        series is not a straight line; Eu, Gd, and Dy/Ho are discontinuities.
      </Text>
      <H3>Neighboring hydration gaps and residual-energy β</H3>
      <BarChart
        categories={NEIGHBOR_PAIRS}
        series={[
          { name: "Hydration gap", data: NEIGHBOR_DH, tone: "info" },
        ]}
        valueSuffix=" kJ/mol"
        height={240}
      />
      <Text size="small" tone="secondary">
        Neighboring Δ(−ΔH_hyd), kJ/mol. Tb/Dy is only 8 kJ/mol; Dy/Ho is 56
        kJ/mol. A radius-only model misses that spread.
      </Text>
      <Table
        headers={["Pair", "ΔH gap (kJ/mol)", "β if 2% sampled", "β if 8% sampled"]}
        rows={NEIGHBOR_PAIRS.map((pair, i) => [
          pair,
          String(NEIGHBOR_DH[i]),
          BETA_2PCT[i].toFixed(2),
          BETA_8PCT[i].toFixed(2),
        ])}
        columnAlign={["left", "right", "right", "right"]}
        striped
      />
      <Callout tone="info" title="Design rule">
        If a process samples only ~2% of the neighboring hydration gap, β stays
        in the industrial band. New techniques must sample more of that
        residual, change valence, or separate on kinetics.
      </Callout>
      <H3>Heavy-lanthanide water-exchange rates at 298 K</H3>
      <BarChart
        categories={KEX_ELEMENTS}
        series={[{ name: "k_ex", data: KEX_VALUES, tone: "warning" }]}
        valueSuffix=" ×10^8 s−1"
        height={220}
      />
      <Text size="small" tone="secondary">
        Source: Cossy, Helm, Merbach 17O NMR aqua-ion rates. Light-Ln rates are
        not plotted because they are not treated as measured constants here.
      </Text>
    </Stack>
  );
}

function StageB() {
  return (
    <Stack gap={16}>
      <H2>B. Liberation and extraction</H2>
      <Text>
        A rare earth leaves its host only when hydration and complexation pay
        for lattice or surface binding, and when the surface stays open.
      </Text>
      <Table
        headers={["Host", "Binding physics", "First technique", "Must close"]}
        rows={[
          [
            "Ion-adsorption clay",
            "Surface ion exchange",
            "B-T1 closed Mg/NH4 cycle",
            "Al co-extraction and salt recycle",
          ],
          [
            "Bastnäsite",
            "Fluorocarbonate lattice",
            "B-T2 fluoride-balanced leach",
            "Free fluoride before separation",
          ],
          [
            "Monazite",
            "Refractory phosphate",
            "B-T3 alkali crack",
            "Th deportment and phosphate wash",
          ],
          [
            "Xenotime",
            "Refractory YPO4",
            "B-T3, optional B-T5 activation",
            "Same phosphate crack, heavy-REE product",
          ],
        ]}
        striped
      />
      <Callout tone="warning" title="Stage B exit spec">
        Stage C needs a known anion background and a measured impurity vector.
        An undefined leach liquor cannot be repaired downstream.
      </Callout>
    </Stack>
  );
}

function StageC() {
  return (
    <Stack gap={16}>
      <H2>C. Impurity rejection</H2>
      <Text>
        Stage D ligands, pores, and electrodes are built for Ln3+. Fe, Al, Th,
        F, and P will consume them unless this stage removes those ions first.
      </Text>
      <Table
        headers={["Impurity", "Useful difference", "Technique"]}
        rows={[
          ["Fe3+ / Th4+", "Hydrolyze before Ln3+", "C-T1 pH-staged hydrolysis"],
          ["Al3+", "Amphoteric hydrolysis", "C-T1, recycle co-precipitated REE"],
          ["Rare-earth group", "Oxalate/carbonate insolubility", "C-T2 group precipitation"],
          ["Ca in sulfate liquor", "Sulfate solubility window", "C-T3 double-salt rejection"],
          ["Th in monazite", "Charge density and regulation", "C-T4 thorium-first cake"],
          ["F− and PO4^3−", "Complex or precipitate Ln3+", "C-T5 polish before stage D"],
        ]}
        striped
      />
    </Stack>
  );
}

function StageD() {
  return (
    <Stack gap={16}>
      <H2>D. New intra-REE separation techniques</H2>
      <Text>
        Attack the largest handle first: valence, then structural or group
        cuts, then neighboring pairs. Each technique has a mixed-feed kill
        test.
      </Text>
      <Table
        headers={["ID", "Technique", "Handle", "First kill test"]}
        rows={[
          ["D-T1", "Electrochemical valence gate", "Ce4+ and Eu2+", "Ce/Nd and Nd/Eu mixed feeds"],
          ["D-T2", "CN8/CN9 discontinuity split", "Coordination-number change", "Step or slope change at Nd–Tb"],
          ["D-T3", "Kinetic ligand-exchange cut", "Water-exchange rate", "Selectivity vs residence time"],
          ["D-T4", "Opposing-selectivity extraction", "Opposite log K slopes", "Combined Pr/Nd β beats single ligand"],
          ["D-T5", "Dehydration-gated membrane", "Hydration enthalpy residual", "Acid-stable pore with energy-linked rates"],
          ["D-T6", "Temperature-swing complexation", "ΔΔH of binding", "β shift over ≥30 K"],
          ["D-T7", "Radius-sensitive crystallization", "Lattice solubility", "Binary crop β ≥ 1.3"],
          ["D-T8", "Complexation electromigration", "Fraction complexed", "Mobility spread appears only with ligand"],
          ["D-T9", "Photochemical valence trap", "Optical Ce/Eu switch", "Light conversion, dark control"],
          ["D-T10", "Magnetic carrier collection", "Particle magnetism", "Uncoated particles take up no REE"],
        ]}
        striped
      />
      <H3>Fenske minimum stages at 99.9% binary purity</H3>
      <BarChart
        categories={CASCADE_BETA}
        series={[{ name: "Minimum stages", data: CASCADE_STAGES, tone: "info" }]}
        height={220}
      />
      <Text size="small" tone="secondary">
        X-axis is separation factor β. Y-axis is Fenske minimum equilibrium
        stages. Real cascades need more stages. Raising neighboring β from 1.5
        to 3 cuts the floor from 34 to 13.
      </Text>
      <Callout tone="success" title="First experimental train">
        D-T1 on Ce/Nd/Eu, then D-T4 on Pr/Nd, then D-T3 or D-T5 on the heavy
        cut. D-T2 is the structural light/heavy fallback.
      </Callout>
    </Stack>
  );
}

function StageE() {
  return (
    <Stack gap={16}>
      <H2>E. Product finishing</H2>
      <Text>
        Finishing preserves the purity that stage D already made. It converts
        liquor to salt, oxide, halide, or metal and returns every mother liquor
        to the circuit.
      </Text>
      <Table
        headers={["Step", "Technique", "Constraint"]}
        rows={[
          ["Precipitation", "E-T1 oxalate, carbonate, or hydroxide", "Wash before calcining"],
          ["Oxide", "E-T2 calcination", "Ce/Pr/Tb form mixed-valence oxides in air"],
          ["Halide", "E-T3 dry conversion", "Water left in the salt ruins reduction"],
          ["Metal, small lots", "E-T4 Ca or Li reduction", "Slag and reductant residue"],
          ["Metal, cell route", "E-T5 molten-salt electrolysis", "Feed should already be single-element"],
        ]}
        striped
      />
    </Stack>
  );
}

function StageF() {
  return (
    <Stack gap={16}>
      <H2>F. Flowsheets and kill tests</H2>
      <Text>
        Four feeds, one evaluation rule: mixed-feed selectivity, recycle, and a
        finishable product. Clay and magnet scrap are the fastest stage D
        demonstration liquors.
      </Text>
      <Grid columns={2} gap={12}>
        <Card>
          <CardHeader>Clay and magnet scrap</CardHeader>
          <CardBody>
            <Text>
              Clay: B-T1 → C-T1 → D-T1 → D-T4 → D-T3/D-T5 → E. Magnet scrap:
              dissolve, reject Fe, then the same stage D train.
            </Text>
          </CardBody>
        </Card>
        <Card>
          <CardHeader>Bastnäsite and monazite</CardHeader>
          <CardBody>
            <Text>
              Bastnäsite must close fluoride first. Monazite must crack
              phosphate and isolate Th before any intra-REE separator.
            </Text>
          </CardBody>
        </Card>
      </Grid>
      <H3>Baseline versus new-technique target</H3>
      <Table
        headers={["Metric", "SX baseline", "Target"]}
        rows={[
          ["Neighboring β", "1.2–3.2", ">3 on hard pairs, or kinetic equivalent"],
          ["High-purity stages", "Dozens to hundreds", "Fenske floor plus a small margin"],
          ["Ce removal", "Chemical oxidation", "D-T1 potential-controlled gate"],
          ["Clay salt", "High ammonium", "Closed cation cycle"],
          ["Monazite Th", "Must be isolated", "C-T4 dedicated cake"],
        ]}
        striped
      />
      <Callout tone="info" title="Advance rule">
        A technique moves to kilogram scale only after a mixed-feed kill test,
        five recycle loops, representative stage C impurities, and a stage E
        product that keeps purity.
      </Callout>
    </Stack>
  );
}

export default function RareEarthProgramCanvas() {
  const theme = useHostTheme();
  const [stage, setStage] = useCanvasState<Stage>("stage", "A");

  return (
    <Stack gap={20}>
      <Stack gap={8}>
        <H1>Rare-earth extraction and refining</H1>
        <Text tone="secondary">
          First-principles program, stages A through F. New techniques are
          derived from valence, hydration, coordination number, and kinetics.
        </Text>
      </Stack>
      <StageNav stage={stage} onChange={setStage} />
      <Divider />
      <div style={{ color: theme.text.primary }}>
        {stage === "A" ? <StageA /> : null}
        {stage === "B" ? <StageB /> : null}
        {stage === "C" ? <StageC /> : null}
        {stage === "D" ? <StageD /> : null}
        {stage === "E" ? <StageE /> : null}
        {stage === "F" ? <StageF /> : null}
      </div>
    </Stack>
  );
}
