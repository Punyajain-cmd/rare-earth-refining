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

export default function BastnasiteCascade() {
  return (
    <Stack gap={20}>
      <Stack gap={8}>
        <H1>Bastnäsite cascade balance</H1>
        <Text tone="secondary">
          Linear-equilibrium model for 1 kg of Mountain Pass-like rare-earth
          oxide after the 4-faraday cerium gate. Not a plant assay.
        </Text>
      </Stack>
      <Grid columns={4} gap={12}>
        <Stat value="32" label="Nd stages at beta 2.46" tone="success" />
        <Stat value="56" label="Nd stages at beta 1.70" />
        <Stat value="89.6%" label="Nd purity cap if heavies stay" tone="danger" />
        <Stat value="18.5" label="Gd/Yb kinetic beta, short contact" tone="info" />
      </Grid>
      <Callout tone="warning" title="Cut order">
        Remove Sm and the heavier ions before neodymium. They extract with
        neodymium, and more stages cannot unmix them. The 45-stage cerium
        leftover split is the cost of stopping the electrochemical gate at 97.3% removal.
      </Callout>
      <H2>Stages for a 99.9% cut</H2>
      <BarChart
        categories={["Heavies", "Neodymium", "Praseodymium"]}
        series={[
          { name: "beta 1.70, organic only", data: [32, 56, 57], tone: "neutral" },
          { name: "beta 2.46, with holdback", data: [20, 32, 33], tone: "success" },
        ]}
        height={260}
      />
      <Text size="small" tone="secondary">
        Y-axis is countercurrent stages. Recovery target is 99.97% so the leak
        does not cap the next product. Source: models/flowsheet.py on the
        design bastnäsite feed.
      </Text>
      <H2>Products from 1 kg REO</H2>
      <Table
        headers={["Product", "Mass (g)", "Purity", "Stages"]}
        rows={[
          ["Cerium cake", "478", "99.98% Ce", "electrochemical"],
          ["Sm, Eu, Gd, Y, Dy", "14.0", "99.98% group", "20"],
          ["Neodymium", "120", "99.93%", "32"],
          ["Praseodymium", "42.9", "99.91%", "33"],
          ["Residual cerium", "13.1", "99.90%", "45"],
          ["Lanthanum raffinate", "332", "99.9997%", "from the Ce split"],
        ]}
        columnAlign={["left", "right", "right", "right"]}
        striped
      />
      <Text>
        Masses sum to 1 kg. On 1 kg of NdFeB, pH 4.5 hydrolysis leaves 1.2 g of
        iron with the rare earths, so the magnet liquor still needs an iron
        polish before this cascade. A Gd/Yb kinetic cut can reach apparent β
        18.5 and then falls to 1.01 at long contact. Tb/Dy stays near 1.2.
        Aqua-ion exchange is too fast to operate; the ligand has to slow both
        ions together.
      </Text>
    </Stack>
  );
}
