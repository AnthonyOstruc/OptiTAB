import re
import pathlib

D = pathlib.Path(__file__).resolve().parent.parent


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi|varepsilon|ell)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp|sum)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


for f in ("exercices.txt", "cours_507.txt", "fiche_445.txt"):
    if not (D / f).exists():
        continue
    for i, l in enumerate((D / f).read_text(encoding="utf-8").split("\n"), 1):
        if l.startswith("$$"):
            if visible(l.strip("$")) > 30:
                print(f, i, "BLOC", repr(l))
            continue
        for m in re.finditer(r"\$([^$]+)\$", l):
            if visible(m.group(1)) > 28:
                print(f, i, repr(m.group(0)))
