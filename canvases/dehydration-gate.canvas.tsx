import {
  BarChart,
  Callout,
  Grid,
  H1,
  H2,
  Stack,
  Stat,
  Table,
  Text,
} from "cursor/canvas";

export default function DehydrationGate() {
  return (
    <Stack gap={20}>
      <Stack gap={8}>
        <H1>Dehydration gate and cerium finish</H1>
        <Text tone="secondary">
          Design targets from hydration enthalpies and the cerium Nernst model. Not measured pore or cell data.
        </Text>
      </Stack>
      <Grid columns={3} gap={12}>
        <Stat value="3.64" label="Y/Ho beta if 8% of the gap is sampled" tone="success" />
        <Stat value="1.29" label="Tb/Dy beta at the same 8%" tone="danger" />
        <Stat value="0.89 g" label="Cerium left after the 8 F finish" tone="info" />
      </Grid>
      <Callout tone="info" title="Where the pore earns a place">
        Yttrium/holmium and dysprosium/holmium. The radius slope cannot split yttrium from holmium. Terbium/dysprosium stays on the holdback cascade.
      </Callout>
      <H2>Separation factor if the pore samples 8% of the hydration gap</H2>
      <BarChart
        categories={["Pr/Nd", "Tb/Dy", "Dy/Ho", "Y/Ho", "Y/Dy", "Y/Er", "Sm/Eu", "Gd/Tb"]}
        series={[{ name: "beta at 8% of the gap", data: [2.63, 1.29, 6.09, 3.64, 1.68, 5.71, 5.36, 3.88] }]}
        height={260}
        beginAtZero
      />
      <Text size="small" tone="secondary">
        Y-axis is the separation factor beta. X-axis is the element pair. Source: models/dehydration.py, 298 K, 8% of the tabulated hydration-enthalpy gap.
      </Text>
      <H2>Cerium leftover</H2>
      <Table
        headers={["Setpoint", "Cerium left per kg oxide", "Nd loss", "Energy"]}
        rows={[
          ["1.55 V, pH 4.2, 4 F", "13 g", "0.02%", "0.69 kWh/kg"],
          ["1.62 V, pH 4.8, 8 F", "0.89 g", "0.11%", "1.35 kWh/kg"],
        ]}
        columnAlign={["left", "right", "right", "right"]}
        rowTone={["warning", "success"]}
        striped
      />
      <Text>
        The 4-faraday point passes the 95% kill test and still leaves a 45-stage cerium/lanthanum split. The 8-faraday point leaves under 1 g of cerium. A gadolinium/ytterbium ligand must slow both ions by 1.7 billion to make the half-load last one second. That keeps beta at 18.5. The same slowdown leaves terbium/dysprosium at beta 1.20.
      </Text>
    </Stack>
  );
}
