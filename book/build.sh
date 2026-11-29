#!/usr/bin/env bash
# Build the PDF (XeLaTeX), EPUB and web edition (pandoc) of the gkgnet book from one LaTeX source.
set -euo pipefail
cd "$(dirname "$0")"
(cd tikz && for f in *.tex; do xelatex -interaction=nonstopmode "$f" >/dev/null; b=${f%.tex};
   cp "$b.pdf" ../../docs/_static/figures/tikz_$b.pdf; pdftocairo -png -r 180 -singlefile "$b.pdf" ../../docs/_static/figures/tikz_$b; done)
latexmk -xelatex -interaction=nonstopmode -quiet main.tex
cp main.pdf gkgnet-book.pdf
python3 pandoc_prep.py            # flatten, swap PDF figures for PNG, boxes -> quotes
pandoc build/flat.tex -f latex -t epub3 --citeproc --bibliography refs.bib --toc --toc-depth=2 \
  --mathml --metadata-file pandoc/meta.yaml --css pandoc/epub.css --resource-path=../docs/_static/figures \
  --epub-cover-image=../docs/_static/figures/cover.png -o gkgnet-book.epub
python3 pandoc_web.py             # one Markdown page per chapter for the Sphinx site
echo "built gkgnet-book.pdf, gkgnet-book.epub and ../docs/book/*.md"
