"""Generate docs/api/*.rst (autosummary stubs) from the public API of every module."""

from __future__ import annotations

import importlib
import inspect
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent / "api"
ROOT.mkdir(exist_ok=True)

SECTIONS = [
    ("gkgnet.lens", "Lenses", "Theme-to-group mappings, the bundled SDG lens and the bitmask encoding of articles."),
    ("gkgnet.sql", "SQL builders",
     "Validated BigQuery SQL: one-scan lens extraction into compact tables, two-stage long-format aggregation, and "
     "the slim-table builders of the 2021 reproduction."),
    ("gkgnet.bq", "BigQuery session", "Cost-guarded execution: dry runs, byte caps, ledger and local cache."),
    ("gkgnet.costs", "Cost model", "Measured bytes per GKG column, estimates for windows and designs, prices."),
    ("gkgnet.local", "pandas twin", "The definitions of the BigQuery pipeline in pandas, for raw GKG files and samples."),
    ("gkgnet.datasets", "Data sets", "The bundled SDG news attention data, the article sample and the 2019 reproduction."),
    ("gkgnet.timeseries", "Attention over time",
     "Shares, weekday adjustment, robust anomalies, lead-lag tests and cross-correlation."),
    ("gkgnet.interlink", "Interlinkages",
     "Association measures of goal pairs from raw and content-supported co-occurrence; contrasts and emerging pairs."),
    ("gkgnet.multilayer", "Countries and layers",
     "Goal profiles, relative attention, profile similarity, goal layers, overlap and multiplex participation."),
    ("gkgnet.hypergraph", "Hypergraphs", "Goal sets as weighted hyperedges, supports, closed itemsets, higher-order gain."),
    ("gkgnet.network", "Networks",
     "Normalisations, taxonomy-implied edges, top-k and disparity backbones, graph conversion and GEXF export."),
    ("gkgnet.geo", "Geography", "GKG location types and presets, FIPS country lookup, regions."),
    ("gkgnet.taxonomy", "Taxonomy", "The published 2021 package on Mendeley Data: World Bank taxonomy and mapping."),
    ("gkgnet.reference", "2021 reference", "pandas versions of the analyses of the 2021 package, for reproduction."),
    ("gkgnet.validate", "Validation", "Comparison of re-estimated totals with published tables."),
    ("gkgnet.viz", "Visualization", "Matplotlib views of attention, interlinkages, countries, hypergraphs, topics and the pipeline."),
]


def kind(obj):
    if inspect.isclass(obj):
        return "class"
    if inspect.isfunction(obj) or inspect.isbuiltin(obj):
        return "function"
    return "data"


def main():
    index = ["API reference", "=" * 13, "",
             "The public API of ``gkgnet`` by module. Analyses take the tidy tables of :mod:`gkgnet.datasets` "
             "(or the long-format output of your own extraction) and return pandas objects; every figure function "
             "of :mod:`gkgnet.viz` returns its Axes. The notation is the one of the :doc:`book <../book>`.",
             "", ".. toctree::", "   :maxdepth: 1", "", "   core"]
    core = ["Core objects", "=" * 12, "", ".. currentmodule:: gkgnet", "",
            "The lens class and the two lens constructors, available at the top level.", "", ".. autosummary::",
            "   :toctree: generated/", "", "   Lens", "   sdg_lens", "   custom_lens", ""]
    (ROOT / "core.rst").write_text("\n".join(core))
    for modname, title, blurb in SECTIONS:
        mod = importlib.import_module(modname)
        names = [n for n in getattr(mod, "__all__", []) if not (modname != "gkgnet.lens" and n in ("Lens",))]
        objs = {n: getattr(mod, n) for n in names}
        classes = [n for n in names if kind(objs[n]) == "class"]
        funcs = [n for n in names if kind(objs[n]) == "function"]
        data = [n for n in names if kind(objs[n]) == "data"]
        slug = modname.split(".")[-1]
        lines = [f"{title}", "=" * len(title), "", f".. currentmodule:: {modname}", "",
                 f".. automodule:: {modname}", "   :no-members:", "", blurb, ""]
        for heading, items, tmpl in [("Classes", classes, "autosummary/class.rst"),
                                     ("Functions", funcs, "autosummary/function.rst")]:
            if not items:
                continue
            lines += [heading, "-" * len(heading), "", ".. autosummary::", "   :toctree: generated/"]
            if tmpl:
                lines.append(f"   :template: {tmpl}")
            lines.append("")
            lines += [f"   {n}" for n in items]
            lines.append("")
        if data:
            lines += ["Constants", "-" * 9, ""]
            for n in data:
                lines += [f".. autodata:: {n}", "   :no-value:", ""]
        (ROOT / f"{slug}.rst").write_text("\n".join(lines))
        index.append(f"   {slug}")
    (ROOT / "index.rst").write_text("\n".join(index) + "\n")
    print("api pages written")


if __name__ == "__main__":
    main()
