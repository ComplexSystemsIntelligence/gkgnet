"""Run every example script and save its figures as PDF for the book.

Usage:  python book/build_figures.py [--png=DIR] [examples/<section>/plot_xx.py ...]

Figures are written to book/figures/<section>/<script>_<n>.pdf where n is
the 1-based figure number in the script, so that the LaTeX macro
``\\exfig{<section>/<script>_<n>}{caption}{label}`` can include them.
"""

from __future__ import annotations

import pathlib
import runpy
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
OUT = ROOT / "book" / "figures"


def build(script: pathlib.Path, png: pathlib.Path | None = None) -> list[pathlib.Path]:
    section = script.parent.name
    out_dir = OUT / section
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.close("all")
    runpy.run_path(str(script), run_name="__main__")
    written = []
    for n, num in enumerate(plt.get_fignums(), start=1):
        target = out_dir / f"{script.stem}_{n}.pdf"
        plt.figure(num).savefig(target, bbox_inches="tight")
        if png is not None:  # previews for checking the layout
            (png / section).mkdir(parents=True, exist_ok=True)
            plt.figure(num).savefig(png / section / f"{script.stem}_{n}.png", bbox_inches="tight", dpi=110)
        written.append(target)
    plt.close("all")
    return written


def main(argv: list[str]) -> int:
    png = None
    if argv and argv[0].startswith("--png="):
        png = pathlib.Path(argv[0][6:]).resolve()
        argv = argv[1:]
    scripts = [pathlib.Path(a).resolve() for a in argv] if argv else sorted(EXAMPLES.glob("*/plot_*.py"))
    for script in scripts:
        try:
            files = build(script, png)
            print(f"{script.relative_to(ROOT)}: {len(files)} figure(s)")
        except Exception as exc:  # keep going, report at the end
            print(f"FAILED {script}: {exc!r}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
