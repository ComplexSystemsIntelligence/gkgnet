"""Sphinx configuration: documentation, web edition of the book and interactive gallery."""
import os
import sys

sys.path.insert(0, os.path.abspath("../src"))
import gkgnet  # noqa: E402

project = "gkgnet"
author = "János Abonyi, Tímea Czvetkó, Attila Ficsor, Gergely Honti, Viktor Sebestyén"
copyright = "2026, " + author
release = version = gkgnet.__version__
extensions = ["myst_parser", "sphinx.ext.autodoc", "sphinx.ext.napoleon", "sphinx.ext.mathjax",
              "sphinx.ext.viewcode", "sphinx.ext.autosummary"]
myst_enable_extensions = ["dollarmath", "colon_fence", "deflist"]
source_suffix = {".md": "markdown", ".rst": "restructuredtext"}
exclude_patterns = ["_build", "figures/*.py", "gallery/*.py"]
autodoc_member_order = "bysource"
autodoc_typehints = "description"
html_theme = "furo"
html_title = f"gkgnet {release}"
html_static_path = ["_static"]
html_extra_path = ["_extra"]          # book PDF/EPUB at the site root
html_css_files = ["pe.css"]
html_favicon = None
html_theme_options = {
    "light_css_variables": {"color-brand-primary": "#285780", "color-brand-content": "#285780",
                            "font-stack": "'IBM Plex Sans', system-ui, sans-serif",
                            "font-stack--headings": "'Raleway', 'IBM Plex Sans', sans-serif"},
    "dark_css_variables": {"color-brand-primary": "#8fb3d9", "color-brand-content": "#8fb3d9"},
    "source_repository": "https://github.com/ComplexSystemsIntelligence/gkgnet/",
    "source_branch": "main", "source_directory": "docs/",
}
suppress_warnings = ["myst.header", "myst.xref_missing"]
