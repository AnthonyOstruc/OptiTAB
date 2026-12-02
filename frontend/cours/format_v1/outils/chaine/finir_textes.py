# -*- coding: utf-8 -*-
"""Après une réécriture du cours ou de la fiche avec l'outil Write (fins de ligne LF, espaces ordinaires) :
remet les fins de ligne de la sauvegarde (CRLF en général) et les espaces insécables avant les unités.

    python finir_textes.py <dossier du chapitre> [<nom de la sauvegarde>]   (défaut : avant_transition_20261130)
"""
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
sauve = d / "sauvegardes" / (sys.argv[2] if len(sys.argv) > 2 else "avant_transition_20261130")
UNITES = r"(mm|cm|dm|km|m|mL|cL|L|kg|g|h|min|€|ans|°C)"
for motif in ("cours_*.txt", "fiche_*.txt"):
    f = next(d.glob(motif))
    ancien = (sauve / f.name).read_bytes()
    crlf = b"\r\n" in ancien[:4000]
    t = f.read_bytes().decode("utf-8").replace("\r\n", "\n")
    t = re.sub(r"(\$|\d) " + UNITES + r"(?!\w)", lambda m: m.group(1) + chr(160) + m.group(2), t)
    f.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(f.name, len(t), "car.", "CRLF" if crlf else "LF", t.count(chr(160)), "insécables")
