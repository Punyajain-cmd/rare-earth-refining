"""Generate the expansion pages of the static site from the result files."""

from __future__ import annotations

import html
import json
from pathlib import Path

from write_tables import NAMES

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

NAV = (
    ("index.html", "Home"), ("paper.html", "Design study"), ("expansion.html", "Expansion study"),
    ("feeds.html", "Feeds"), ("phosphate.html", "Phosphates"), ("secondary.html", "Secondary feeds"),
    ("trains.html", "Element trains"), ("calculator.html", "Calculator"), ("metals.html", "Metals"),
    ("scale.html", "Scale-up"), ("machines.html", "Machines"), ("layout.html", "Layout"), ("limits.html", "Limits"),
)

CSS = """body { font-family: Georgia, serif; margin: 0; color: #1c1c1c; background: #f6f4ef; }
main { max-width: 960px; margin: 0 auto; padding: 32px 24px 80px; }
h1, h2, h3 { font-weight: normal; }
p, li { line-height: 1.5; }
a { color: #1d3f72; }
nav { display: flex; flex-wrap: wrap; gap: 6px 16px; border-bottom: 1px solid #cfc9bc; padding-bottom: 12px; font-size: 15px; }
nav a[aria-current] { font-weight: bold; text-decoration: none; }
.note { border-left: 3px solid #1d3f72; padding-left: 12px; }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; margin: 12px 0 24px; font-size: 15px; }
th, td { text-align: left; padding: 6px 10px; border-bottom: 1px solid #ddd7ca; vertical-align: top; }
th { background: #ebe6da; font-weight: normal; }
label { display: block; margin: 10px 0; }
input, select { font: inherit; padding: 4px 6px; margin-left: 8px; }
.bar { background: #1d3f72; height: 12px; display: inline-block; vertical-align: middle; }
svg text { font-family: Georgia, serif; }
"""


def nav(current: str) -> str:
    links = []
    for href, label in NAV:
        mark = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="{href}"{mark}>{label}</a>')
    return "<nav>" + "".join(links) + "</nav>"


def page(name: str, title: str, body: str, script: str = "") -> None:
    text = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    {nav(name)}
    <h1>{html.escape(title)}</h1>
    <p class="note">Model results and design assumptions. No plant lot from this project has been assayed.</p>
{body}
  </main>
{script}
</body>
</html>
"""
    (SITE / name).write_text(text, encoding="utf-8")


def table(headers, rows) -> str:
    head = "".join(f"<th>{html.escape(str(h))}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def pct(x: float) -> str:
    return f"{100 * x:.2f}%"


def markdown(path: Path) -> str:
    out = []
    for block in path.read_text(encoding="utf-8").split("\n\n"):
        block = block.strip()
        if not block or block.startswith("# "):
            continue
        text = html.escape(block).replace("`", "")
        if block.startswith("## "):
            out.append(f"<h2>{text[3:]}</h2>")
        elif block.startswith("- "):
            out.append("<ul>" + "".join(f"<li>{line[2:]}</li>" for line in text.splitlines()) + "</ul>")
        else:
            out.append(f"<p>{text}</p>")
    return "\n".join(out)


def main() -> None:
    d = json.loads((ROOT / "experiments" / "results" / "expansion.json").read_text(encoding="utf-8"))
    layout = json.loads((ROOT / "manufacturing" / "layout.json").read_text(encoding="utf-8"))
    (SITE / "style.css").write_text(CSS, encoding="utf-8")

    page("expansion.html", "Expansion study", markdown(ROOT / "papers" / "expansion_study.md"))

    trains = {NAMES[k]: v for k, v in d["trains"].items()}
    options = "".join(f"<option>{html.escape(k)}</option>" for k in trains)
    s = d["sensitivity"]
    bars = "".join(
        f'<tr><td>{r["beta"]}</td><td><span class="bar" style="width:{r["n_stages"] * 4}px"></span> {r["n_stages"]}</td></tr>'
        for r in s["beta"])
    page("trains.html", "Element trains", f"""
<p>Each feed is split down to single elements at a separation factor of 2.46 per atomic-number step.</p>
<label>Feed <select id="feed">{options}</select></label>
<div id="train"></div>
<h2>Sensitivity of the neodymium cut</h2>
<div class="scroll"><table><thead><tr><th>Separation factor</th><th>Stages at 99.9%</th></tr></thead><tbody>{bars}</tbody></table></div>
{table(["Extraction-factor shift", "Nd purity", "Nd recovery"], [(r["factor_shift"], pct(r["nd_purity"]), pct(r["nd_recovery"])) for r in s["drift"]])}
<h2>Yttrium and holmium</h2>
<p>The cascade cannot split this pair. These are the stages a dehydration gate would need.</p>
{table(["Y/Ho separation factor", "Stages"], [(r["beta"], r["n_stages"]) for r in s["y_ho_dehydration"]])}
""", f"""<script>
const trains = {json.dumps(trains)};
const esc = s => String(s).replace(/[&<>"]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
const pct = x => (100 * x).toFixed(2) + '%';
function grid(h, rows) {{
  return '<div class="scroll"><table><thead><tr>' + h.map(x => '<th>' + x + '</th>').join('') + '</tr></thead><tbody>' +
    rows.map(r => '<tr>' + r.map(c => '<td>' + esc(c) + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>';
}}
function show() {{
  const t = trains[document.getElementById('feed').value];
  document.getElementById('train').innerHTML = '<h2>' + t.total_stages + ' stages</h2>' +
    grid(['Cut', 'Stages', 'Feed stage'], t.cuts.map(c => [c.cut, c.n_stages, c.feed_stage])) +
    grid(['Product', 'Grams', 'Purity', 'Note'], t.products.map(p => [p.product, p.grams.toFixed(1), pct(p.purity), p.note || '']));
}}
document.getElementById('feed').addEventListener('change', show);
show();
</script>""")

    sec = d["secondary"]
    page("secondary.html", "Secondary feeds", f"""
{table(["Feed", "First step", "Separation"], [
    ("Lamp phosphor", "Retort mercury at 700 °C, leach Y and Eu at 70 °C", "26 stages on two streams"),
    ("NiMH battery", f"Double sulfate at 60 °C, {sec['nimh']['double_sulfate']['na2so4_kg']:.2f} kg Na2SO4 per kg REO", "67 stages"),
    ("Polishing powder", "Acid bake at 300 °C", "30 stages"),
    ("SmCo scrap", "Sulfuric leach at 80 °C, double sulfate", "No cascade"),
    ("Bauxite residue", "Mild sulfuric leach, ion exchange", f"{sec['bauxite_residue']['residue_t_per_kg_sc2o3']:.0f} t residue per kg Sc2O3"),
])}
<p>Leach conditions and recoveries are literature starting points. Compositions are rounded design feeds.</p>
""")

    page("metals.html", "Metal routes", table(
        ["Element", "Route", "°C", "Charge per 100 g oxide (g)", "Metal g"],
        [(r["element"], r["route"], r["temperature_c"], ", ".join(f"{k} {v:.1f}" for k, v in r["charge_g"].items()),
          f"{r['metal_g_if_complete']:.1f}") for r in d["metal_routes"]]))

    plants = d["scale_up"]["plants"]
    page("scale.html", "Scale-up and controls", f"""
{table(["kg REO/day", "Ore kg/day", "H2SO4 kg/day", "Mill m", "Cerium cell A", "Energy kWh/day"],
       [(f"{p['reo_kg_per_day']:g}", f"{p['ore_kg_per_day']:,.0f}", f"{p['h2so4_kg_per_day']:,.1f}", f"{p['mill']['diameter_m']:.2f}",
         f"{p['cerium_cell']['current_a']:,.0f}", f"{sum(p['energy_kwh_per_day'].values()):,.1f}") for p in plants])}
<p>On the oxide basis the 1 kg cerium batch is 2.85 mol and runs 24.5 h at 25 A.</p>
<h2>Control loops</h2>
{table(["Loop", "Setpoint", "Trip", "Action"], [(r["loop"], f"{r['setpoint']} {r['unit']}", r["trip"], r["action"]) for r in d["controls"]["loops"]])}
<h2>Interlocks</h2>
<ul>{"".join(f"<li>{html.escape(i)}</li>" for i in d["controls"]["interlocks"])}</ul>
""")

    colors = {"comminution": "#8c7359", "leaching": "#598ca6", "separation": "#599973", "thermal": "#b3664d", "support": "#80808c"}
    w, h = layout["width_mm"], layout["depth_mm"]
    rects = "".join(
        f'<g><title>{m["machine"]}</title><rect x="{m["x_mm"]}" y="{m["y_mm"]}" width="{m["dx_mm"]}" height="{m["dy_mm"]}" fill="{colors[m["zone"]]}"/>'
        f'<text x="{m["x_mm"] + m["dx_mm"] / 2}" y="{m["y_mm"] + m["dy_mm"] / 2 + 80}" font-size="240" text-anchor="middle" fill="#fff">{m["machine"][:2]}</text></g>'
        for m in layout["machines"])
    legend = " ".join(f'<span class="bar" style="width:14px;background:{c}"></span> {z}' for z, c in colors.items())
    page("layout.html", "Plant layout", f"""
<p>Forty machines in five zones on a {w / 1000:.1f} by {h / 1000:.1f} m floor with 1 m aisles.</p>
<p>{legend}</p>
<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Plant layout">{rects}</svg>
{table(["Machine", "Zone", "Footprint mm"], [(m["machine"], m["zone"], f'{m["dx_mm"]} × {m["dy_mm"]}') for m in layout["machines"]])}
""")

    page("calculator.html", "Cascade calculator", """
<p>Size a binary countercurrent cascade with the same exact solver used in the project.</p>
<label>Separation factor <input id="beta" type="number" value="2.46" min="1.05" step="0.05"></label>
<label>Light element, g <input id="light" type="number" value="100" min="0.001" step="any"></label>
<label>Heavy element, g <input id="heavy" type="number" value="100" min="0.001" step="any"></label>
<label>Purity and recovery, % <input id="purity" type="number" value="99.9" min="90" max="99.99" step="0.01"></label>
<p id="result" aria-live="polite"></p>
""", """<script>
function fraction(E, n, f) {
  const up = new Array(n), r = new Array(n);
  for (let i = 0; i < n; i++) {
    const b = i === f ? E : 0;
    const den = i === 0 ? 1 + E : 1 + E + E * up[i - 1];
    up[i] = -1 / den;
    r[i] = (i === 0 ? b : b + E * r[i - 1]) / den;
  }
  return Math.min(1, Math.max(0, r[n - 1]));
}
function solve(beta, L, H, p) {
  const root = Math.sqrt(beta);
  for (let n = 2; n <= 120; n++) {
    for (let f = 0; f < n; f++) {
      const h = H * fraction(root, n, f), l = L * fraction(1 / root, n, f);
      const ext = h + l, raf = L + H - ext;
      if (ext <= 0 || raf <= 0) continue;
      const m = [h / ext, (L - l) / raf, h / H, (L - l) / L];
      if (Math.min(...m) >= p) return {n, f: f + 1, m};
    }
  }
  return null;
}
function update() {
  const v = id => parseFloat(document.getElementById(id).value);
  const beta = v('beta'), L = v('light'), H = v('heavy'), p = v('purity') / 100;
  const out = document.getElementById('result');
  if (!(beta > 1 && L > 0 && H > 0 && p > 0.5 && p < 1)) { out.textContent = 'Enter a separation factor above 1, positive masses, and a purity between 50 and 100%.'; return; }
  const r = solve(beta, L, H, p);
  out.textContent = r ? r.n + ' stages, feed at stage ' + r.f + '. Heavy product ' + (100 * r.m[0]).toFixed(3) + '% pure, light product ' + (100 * r.m[1]).toFixed(3) + '% pure.'
                      : 'No cascade within 120 stages meets this target.';
}
document.querySelectorAll('input').forEach(i => i.addEventListener('input', update));
update();
</script>""")
    print("site pages written")


if __name__ == "__main__":
    main()
