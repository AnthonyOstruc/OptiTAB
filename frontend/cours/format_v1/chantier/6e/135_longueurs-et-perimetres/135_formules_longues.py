# -*- coding: utf-8 -*-
"""Liste les formules centrées trop longues pour un téléphone (à découper en aligned)."""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
for nom in ("cours_137.txt", "fiche_208.txt", "exercices.txt"):
    t = (ICI / nom).read_text(encoding="utf-8")
    for m in re.finditer(r"\$\$(.*?)\$\$", t, re.S):
        s = m.group(1)
        if "aligned" in s:
            continue
        vis = re.sub(r"\\(times|div|lt|gt|le|quad|text)", "x", s).replace("{,}", ",").replace("\\,", "")
        if len(vis.strip()) > 32:
            print(nom, len(vis.strip()), s.strip())
