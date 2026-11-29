"""Write the example notebooks (and execute the tour on the bundled data)."""
import sys
import nbformat as nbf

COLAB = ("[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]"
         "(https://colab.research.google.com/github/ComplexSystemsIntelligence/gkgnet/blob/main/examples/{})")


def nb(name, cells):
    n = nbf.v4.new_notebook()
    n.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    n.cells = [nbf.v4.new_markdown_cell(c[1]) if c[0] == "md" else nbf.v4.new_code_cell(c[1]) for c in cells]
    nbf.write(n, f"examples/{name}")
    return f"examples/{name}"


tour = nb("01_sdg_attention_tour.ipynb", [
 ("md", "# A tour of SDG news attention, Nov 2025 – Nov 2026\n\n" + COLAB.format("01_sdg_attention_tour.ipynb") +
  "\n\nEverything here runs on the data bundled with `gkgnet`; no Google account is needed."),
 ("code", "%pip install -q gkgnet matplotlib"),
 ("code", "import gkgnet\nfrom gkgnet import datasets as ds, timeseries as TS, interlink as IL, multilayer as ML, hypergraph as HG, plotting as P\nprint(gkgnet.__version__)\nman = ds.manifest(); man['source']['window'], man['compact_table']['articles']"),
 ("md", "## Attention over time\nShares of SDG-coded articles, weekday-adjusted."),
 ("code", "share = TS.weekday_adjust(TS.shares(ds.daily(), 'WORLD'))\nax = P.share_lines(share, [2, 6, 7, 13], rolling=7, title='Nexus goals, worldwide')"),
 ("code", "a = TS.anomalies(share[13]); a[a.flag].sort_values('z', ascending=False).head()"),
 ("md", "## Interlinkages\nNPMI from content-supported co-occurrence (mapping-induced links removed)."),
 ("code", "m, p = ds.monthly(), ds.sdg_pairs()\nmonths = sorted(m.month.unique())[:-1]\nt = IL.pair_table(p, m, 'WORLD', months)\nt.sort_values('induced_share', ascending=False)[['sdg_a','sdg_b','n','induced_share','lift','lift_sup']].head(8)"),
 ("code", "ax = P.matrix_heatmap(IL.matrix(t, 'npmi_sup'), vmax=.8, title='NPMI, world')"),
 ("code", "IL.contrast(p, m, 'HU', 'EU27', months)[['sdg_a','sdg_b','npmi_sup_HU','npmi_sup_EU27','diff']].head(8)"),
 ("md", "## Hungary, the V4 and the EU"),
 ("code", "R = ML.relative_attention(ML.profiles(m, months=months, min_articles=50000))\nR.loc[['HU','V4','EU27']].round(2)"),
 ("md", "## Goal combinations"),
 ("code", "H = HG.from_sets(ds.sdg_sets())\n{t: round(HG.higher_order_gain(H, t), 2) for t in [(6,7,13), (2,6,13), (2,6,7)]}"),
])
nb("02_bigquery_pipeline.ipynb", [
 ("md", "# Running the gkgnet pipeline on BigQuery\n\n" + COLAB.format("02_bigquery_pipeline.ipynb") +
  "\n\nNeeds a Google Cloud project (the free BigQuery sandbox is enough). One extraction of twelve months reads about 80 GB, inside the free terabyte."),
 ("code", "%pip install -q \"gkgnet[bigquery]\""),
 ("code", "from google.colab import auth\nauth.authenticate_user()\nPROJECT = 'your-project-id'   # <- change\nDATASET = 'gkg'"),
 ("code", "from gkgnet import bq, sql, sdg_lens\nlens = sdg_lens()\ns = bq.GKGSession(project=PROJECT, max_gb_per_query=100, max_gb_per_session=150)\ntable = f'{PROJECT}.{DATASET}.sdg_articles'\nq = sql.lens_materialize_sql(table, lens, '2025-11-01', '2026-11-29')\nprint(round(s.estimate_gb(q), 1), 'GB would be scanned')"),
 ("code", "s.execute(q)   # one scan of the public GKG"),
 ("code", "e1 = s.query(sql.lens_aggregate_sql(table, lens, kinds=['cm', 'dd', 'hs']))\ne2 = s.query(sql.lens_aggregate_sql(table, lens, kinds=['pc', 'tn', 'te', 'ce']))\ne1.kind.value_counts(), e2.kind.value_counts()"),
 ("md", "The long tables have the same format as the bundled data; `gkgnet.datasets` shows how to reshape them."),
])

if "--execute" in sys.argv:
    from nbclient import NotebookClient
    n = nbf.read(tour, as_version=4)
    pip_src = n.cells[1].source
    n.cells[1].source = "# (installation cell skipped during the documentation build)"
    NotebookClient(n, timeout=300, kernel_name="python3").execute()
    n.cells[1].source, n.cells[1].outputs, n.cells[1].execution_count = pip_src, [], None
    nbf.write(n, tour)
    print("executed", tour)
