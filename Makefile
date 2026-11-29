# gkgnet: one-command builds (see DESIGN.md)
PY ?= python3

.PHONY: test lint api docs interactive figures book all dist clean
test:        ; $(PY) -m pytest -q
lint:        ; ruff check src tests examples book docs scripts
api:         ; $(PY) docs/build_api_pages.py
interactive: ; $(PY) docs/interactive/make_interactive.py
docs: api    ; MPLBACKEND=Agg sphinx-build -b html docs docs/_build/html
figures:     ; MPLBACKEND=Agg $(PY) book/build_figures.py
book:        ; book/build.sh
all: test lint docs book
dist:        ; $(PY) -m build
clean:       ; rm -rf docs/_build docs/auto_examples docs/_gallery_src docs/api/generated dist build book/_build book/figures src/*.egg-info
