import {
  BarChart,
  Callout,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  LineChart,
  Stack,
  Stat,
  Table,
  Text,
} from "cursor/canvas";

const ANODE = ["1.40", "1.45", "1.50", "1.55", "1.60", "1.65", "1.70", "1.75", "1.80"];
const CE_3F = [0.173, 0.592, 0.906, 0.94, 0.931, 0.897, 0.772, 0.484, 0.202];
const CE_4F = [0.173, 0.592, 0.906, 0.973, 0.969, 0.949, 0.859, 0.586, 0.26];

const CATHODE = ["-0.30", "-0.40", "-0.45", "-0.50", "-0.55", "-0.60", "-0.70", "-0.80", "-0.90", "-1.00"];
const EU_REMOVAL = [0.125, 0.875, 0.949, 0.947, 0.943, 0.929, 0.777, 0.301, 0.053, 0.007];

const PH = ["1.5", "2.5", "3.5", "4.5", "5.5", "6.5", "7.5"];
const FE = [0.09, 0.64, 0.97, 1, 1, 1, 1];
const TH = [0, 0.05, 0.5, 0.95, 1, 1, 1];
const AL = [0, 0, 0.02, 0.3, 0.88, 0.99, 1];
const LN = [0, 0, 0, 0, 0.01, 0.12, 0.7];

export default function ValenceGateResults() {
  return (
    <Stack gap={20}>
      <Stack gap={8}>
        <H1>Valence-gate model results</H1>
        <Text tone="secondary">
          Equilibrium-plus-parasitic-current predictions for the first mixed-feed
          kill tests. These are not laboratory measurements.
        </Text>
      </Stack>
      <Grid columns={4} gap={12}>
        <Stat value="97.3%" label="Ce removal at 4 F, sulfate" tone="success" />
        <Stat value="94.3%" label="Ce removal at 3 F, fails" tone="warning" />
        <Stat value="94.3%" label="Eu removal, inert gas" tone="success" />
        <Stat value="2.46" label="Pr/Nd combined beta" tone="info" />
      </Grid>
      <Callout tone="warning" title="What the model refuses">
        Three faradays in sulfate, nitric acid as the default cerium medium, and
        an air-exposed europium cathode all fail their kill tests.
      </Callout>
      <H2>Cerium removal versus anode potential</H2>
      <Text>
        Sulfate formal potential is 1.44 V. Oxygen evolution is assumed to turn
        on near 1.70 V. The useful window is the gap between those two.
      </Text>
      <LineChart
        categories={ANODE}
        series={[
          { name: "3 faradays", data: CE_3F, tone: "warning" },
          { name: "4 faradays", data: CE_4F, tone: "success" },
        ]}
        beginAtZero
        yMax={1}
        height={260}
        valueSuffix=""
      />
      <Text size="small" tone="secondary">
        Y-axis is cerium removal fraction at pH 4.2. X-axis is anode potential
        in V vs SHE. Source: models/valence_gate.py, sulfuric acid, Nd loss
        stays near 0.02% across this plot.
      </Text>
      <H2>Europium removal versus cathode potential</H2>
      <LineChart
        categories={CATHODE}
        series={[{ name: "Eu removal, inert gas", data: EU_REMOVAL, tone: "info" }]}
        beginAtZero
        yMax={1}
        height={240}
      />
      <Text size="small" tone="secondary">
        Y-axis is europium removal fraction. X-axis is cathode potential in V vs
        SHE. Hydrogen evolution is assumed to dominate below −0.70 V. Samarium
        reduction stays negligible. Air exposure drops removal to zero at every
        point and is omitted so it does not hide this curve.
      </Text>
      <H2>Hydrolysis cuts</H2>
      <BarChart
        categories={PH}
        series={[
          { name: "Fe3+", data: FE },
          { name: "Th4+", data: TH },
          { name: "Al3+", data: AL },
          { name: "Ln3+", data: LN },
        ]}
        height={240}
        yMax={1}
      />
      <Text size="small" tone="secondary">
        Y-axis is precipitated fraction from design midpoints, not a fitted
        solubility product. X-axis is pH. Fe and Th are down by pH 4.5–5.5
        while Ln3+ is still dissolved. Al trails into that edge.
      </Text>
      <Divider />
      <H3>Kill-test ledger</H3>
      <Table
        headers={["Test", "Condition", "Outcome", "Verdict"]}
        rows={[
          ["Ce sulfate", "1.55 V, pH 4.4, 3 F", "94.3% Ce, Nd loss ~0", "Fail"],
          ["Ce sulfate", "1.55 V, pH 4.2, 4 F", "97.3% Ce, 0.02% Nd loss", "Pass"],
          ["Ce nitrate", "1.69 V, pH 4.2, 8 F", "95.1% Ce", "Marginal"],
          ["Eu inert", "−0.55 V, 0.10 M sulfate", "94.3% Eu, Sm unchanged", "Pass"],
          ["Eu air", "same potential", "0% Eu", "Fail"],
          ["Pr/Nd ligands", "organic beta 1.70, strong holdback", "combined beta 2.46", "Pass"],
          ["Pr/Nd ligands", "weak holdback", "combined beta 1.80", "Fail"],
          ["99.9% assay", "400 ppm impurity, 5% RSD", "uncertainty inside budget", "Pass"],
        ]}
        rowTone={["danger", "success", "warning", "success", "danger", "success", "danger", "success"]}
        striped
      />
      <Text>
        Cerium oxidation of a 50% CeO2 mixed oxide at 2.2 V costs about 0.20
        kWh/kg REO at one faraday and 85% current efficiency, and about 0.69
        kWh/kg if four faradays are passed.
      </Text>
    </Stack>
  );
}
