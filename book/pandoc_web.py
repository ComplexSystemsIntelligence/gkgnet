"""Convert every chapter to Markdown for the Sphinx site (docs/book/)."""
import re
import subprocess
from pathlib import Path

from pandoc_prep import CH, ROOT, convert

OUT = ROOT.parent / "docs" / "book"
OUT.mkdir(parents=True, exist_ok=True)
pages = []
for c in CH:
    tex = convert((ROOT / "chapters" / f"{c}.tex").read_text(encoding="utf-8"), "../_static/figures/")
    src = "\\documentclass{book}\n\\begin{document}\n" + tex + "\n\\end{document}\n"
    md = subprocess.run(["pandoc", "-f", "latex", "-t", "commonmark_x-attributes", "--citeproc",
                         "--bibliography", str(ROOT / "refs.bib"), "--wrap=none"],
                        input=src, capture_output=True, text=True, check=True).stdout
    md = "\n".join(re.sub(r"(?<=\d)--(?=\d)", "\u2013", ln) if not ln.startswith("    ") else ln for ln in md.split("\n"))
    md = "\n".join(ln for ln in md.split("\n") if not ln.startswith(":::"))   # drop pandoc div fences
    md = re.sub(r"\s*\$\$(.+?)\$\$\s*", lambda m: "\n\n$$\n" + m.group(1).strip() + "\n$$\n\n", md, flags=re.S)
    (OUT / f"{c}.md").write_text(md, encoding="utf-8")
    pages.append(c)
index = ["# The book (web edition)", "",
         "*News attention networks with gkgnet* — János Abonyi, Tímea Czvetkó, Attila Ficsor, Gergely Honti, "
         "Viktor Sebestyén. Download the [PDF](../_static/gkgnet-book.pdf) or the [EPUB](../_static/gkgnet-book.epub) edition; "
         "all three editions are built from the same LaTeX source.", "",
         "```{toctree}", ":maxdepth: 1", ""] + pages + ["```", ""]
(OUT / "index.md").write_text("\n".join(index), encoding="utf-8")
