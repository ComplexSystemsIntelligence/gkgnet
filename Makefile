# gkgnet: one-command builds. Fonts for figures/book are in book/fonts (SIL OFL).
PY ?= python3
export GKGNET_FONTS := $(CURDIR)/book/fonts

.PHONY: test figures gallery book docs all dist clean
test:      ; $(PY) -m pytest -q
figures:   ; cd docs/figures && $(PY) make_figures.py
gallery:   ; cd docs/gallery && $(PY) make_interactive.py
book:      ; cd book && ./build.sh && cp gkgnet-book.pdf gkgnet-book.epub ../docs/_static/
docs:      ; sphinx-build -b html docs docs/_build/html
notebooks: ; $(PY) scripts/make_notebooks.py --execute
all: test figures gallery book docs
dist:      ; $(PY) -m build
clean:     ; rm -rf docs/_build dist build book/build src/*.egg-info
