"""Flatten the LaTeX book into one file that pandoc understands (EPUB / web edition)."""
import re
from pathlib import Path

ROOT = Path(__file__).parent
CH = ["00_preface", "01_attention", "02_bigquery", "03_lenses", "04_geography", "05_pipeline", "06_time",
      "07_interlinks", "08_layers", "09_hypergraphs", "10_topics", "11_validity"]


def _balanced(tex: str, macro: str, repl) -> str:
    """Replace macro{arg} (balanced braces) by repl(arg)."""
    out, i = [], 0
    while True:
        j = tex.find(macro + "{", i)
        if j < 0:
            return "".join(out) + tex[i:]
        k, depth = j + len(macro) + 1, 1
        while depth:
            depth += {"{": 1, "}": -1}.get(tex[k], 0)
            k += 1
        out += [tex[i:j], repl(tex[j + len(macro) + 1:k - 1])]
        i = k


def _labels() -> dict:
    """Label -> number from the LaTeX .aux file (build the PDF first)."""
    aux = ROOT / "main.aux"
    out = {}
    if aux.exists():
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux.read_text(encoding="utf-8")):
            out[m.group(1)] = m.group(2)
    return out


LABELS = _labels()


def _dashes(text: str) -> str:
    return text.replace("---", "\u2014").replace("--", "\u2013")


def _number_captions(tex: str) -> str:
    out, i = [], 0
    while True:
        j = tex.find("\\caption{", i)
        if j < 0:
            return "".join(out) + tex[i:]
        k, depth = j + 9, 1
        while depth:
            depth += {"{": 1, "}": -1}.get(tex[k], 0)
            k += 1
        m = re.match(r"\\label\{([^}]+)\}", tex[k:k + 80])
        cap = tex[j + 9:k - 1]
        if m and m.group(1) in LABELS:
            kind = "Table" if m.group(1).startswith("tab") else "Figure"
            cap = f"\\textbf{{{kind} {LABELS[m.group(1)]}.}} " + cap
        out += [tex[i:j], "\\caption{" + cap + "}"]
        i = k


def convert(tex: str, img_prefix: str = "") -> str:
    tex = _number_captions(tex)
    tex = re.sub(r"\\ref\{([^}]+)\}", lambda m: LABELS.get(m.group(1), "?"), tex)
    tex = re.sub(r"(?<!\\)(?<=[0-9A-Za-z)])--(?=[0-9A-Za-z(])", "\u2013", tex)
    tex = _balanced(tex, "\\roadmap", lambda a: "\\begin{quote}\\emph{" + a + "}\\end{quote}")
    tex = re.sub(r"\\begin\{methodbox\}\{(.*?)\}", lambda m: "\\begin{quote}\\textbf{" + m.group(1) + "}\n\n", tex)
    tex = tex.replace("\\end{methodbox}", "\\end{quote}")
    tex = re.sub(r"\\includegraphics(\[[^\]]*\])?\{([^}]+)\}", lambda m: "\\includegraphics{" + img_prefix + m.group(2) + ".png}", tex)
    tex = tex.replace("\\begin{tabularx}{\\linewidth}{lX}", "\\begin{tabular}{ll}").replace("\\end{tabularx}", "\\end{tabular}")
    tex = tex.replace("\\chapter*{Preface}", "\\chapter{Preface}")
    tex = re.sub(r"\\addcontentsline\{toc\}\{chapter\}\{Preface\}|\\markboth\{Preface\}\{Preface\}", "", tex)
    tex = re.sub(r"\\citealp\{", r"\\citep{", tex)
    return tex


def flat(img_prefix: str = "") -> str:
    body = "\n".join(convert((ROOT / "chapters" / f"{c}.tex").read_text(encoding="utf-8"), img_prefix) for c in CH)
    return "\\documentclass{book}\n\\begin{document}\n" + body + "\n\\end{document}\n"


if __name__ == "__main__":
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "build" / "flat.tex").write_text(flat(), encoding="utf-8")
