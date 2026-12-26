import {
  Callout,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  Stack,
  Stat,
  Table,
  Text,
} from "cursor/canvas";

export default function ProgramCloseout() {
  return (
    <Stack gap={20}>
      <Stack gap={8}>
        <H1>Rare-earth design, closed</H1>
        <Text tone="secondary">
          Model balances for three feeds. Not a measured plant. Bench cells have not been run.
        </Text>
      </Stack>
      <Grid columns={4} gap={12}>
        <Stat value="32" label="Bastnäsite Nd stages at beta 2.46" tone="success" />
        <Stat value="56" label="Same cut at beta 1.70" />
        <Stat value="89.6%" label="Nd cap if heavies stay in" tone="danger" />
        <Stat value="0.69 kWh" label="Ce gate per kg oxide at 4 F" tone="info" />
      </Grid>
      <Callout tone="info" title="Build this">
        Sulfuric cerium gate at 4 faradays, europium gate only under inert gas, then a holdback cascade with the heavy group removed first. Iron and thorium come out before any ligand.
      </Callout>
      <H2>Adopted setpoints</H2>
      <Table
        headers={["Step", "Setpoint", "Bar"]}
        rows={[
          ["Cerium anode", "1.55–1.65 V, pH 3.8–5.0, 4 F, sulfate", "≥95% Ce, ≤5% Nd loss"],
          ["Europium cathode", "−0.45 to −0.60 V, inert gas, sulfate", "≥90% Eu, Sm stays +3"],
          ["Holdback cascade", "beta 2.46 per atomic-number step", "99.9% purity, 99.97% recovery"],
          ["Magnet iron", "pH 5.0 hydroxide", "0.29 g Fe left per kg magnet"],
        ]}
        striped
      />
      <H2>Killed</H2>
      <Table
        headers={["Proposal", "Result"]}
        rows={[
          ["Cerium at 3 faradays", "94.3% removal"],
          ["Nitric acid as the default", "About 8 faradays, on oxygen evolution"],
          ["Europium in air", "0% removal"],
          ["Weak holdback", "Pr/Nd beta 1.80, below the 15% gain"],
          ["Neodymium before heavies", "89.6% purity ceiling"],
          ["Kinetic Tb/Dy on aqua ions", "Apparent beta 1.20"],
        ]}
        rowTone={["danger", "danger", "danger", "danger", "danger", "danger"]}
        striped
      />
      <Divider />
      <H3>Three feeds, neodymium cut</H3>
      <Table
        headers={["Feed", "Nd mass", "Purity", "Stages"]}
        rows={[
          ["Bastnäsite, 1 kg oxide", "120 g", "99.93%", "32"],
          ["Ionic clay, 1 kg oxide", "180 g", "99.96%", "39"],
          ["NdFeB, 1 kg magnet", "223 g", "99.99%", "37"],
        ]}
        columnAlign={["left", "right", "right", "right"]}
        striped
      />
      <Text>
        Clay yttrium and holmium leave together: 320 g at 96.9% yttrium. Clay
        terbium plus dysprosium stops at a 99.84% ceiling because yttrium
        bleeds into that cut. Magnet terbium and dysprosium leave neodymium in
        7 stages; splitting dysprosium from terbium then takes 38.
      </Text>
      <Callout tone="warning" title="Still open">
        A Gd/Yb kinetic cut can show beta 18.5, then falls to 1.01 at long contact. Aqua-ion exchange is about a nanosecond, so a ligand has to slow both ions together before that cut is operable. The holdback cascade still uses an organic phase.
      </Callout>
    </Stack>
  );
}
