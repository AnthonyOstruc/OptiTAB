# -*- coding: utf-8 -*-
"""Assemble verif_<id>.py : tête commune + milieu de la notion + fin commune, avec les règles du 25/11 :
figure dans l'énoncé seulement là où elle est utile (liste SANS_FIGURE_ENONCE du milieu) et, si besoin,
corrigés sans schéma quand aucun schéma n'aide (liste facultative SANS_FIGURE_CORRIGE, ex. calculs algébriques).

    python assembler_verif.py <milieu.py> <dossier_notion> <id>
"""
import sys
from pathlib import Path

ch = Path(r"c:\Users\SWEELCO-AT\Desktop\SWINDER\OptiTABV2\frontend\cours\format_v1\outils\chaine")
milieu, dossier, ident = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
pied = (ch / "verif_pied.py").read_text(encoding="utf-8")
a = 'ok("[IMAGE_" in enonce, f"{ident} : énoncé sans schéma")'
assert pied.count(a) == 1
pied = pied.replace(a, 'ok(("[IMAGE_" in enonce) != (ident in SANS_FIGURE_ENONCE), '
                       'f"{ident} : figure de l\'énoncé (liste SANS_FIGURE_ENONCE)")')
b = 'ok("[IMAGE_" in etapes, f"{ident} : corrigé sans schéma")'
assert pied.count(b) == 1
pied = pied.replace(b, 'ok("[IMAGE_" in etapes or ident in globals().get("SANS_FIGURE_CORRIGE", set()), '
                       'f"{ident} : corrigé sans schéma")')
t = ((ch / "verif_tete.py").read_text(encoding="utf-8")
     + f"\n\n# ================================================================ contrôles propres à la notion {ident}\n"
     + milieu.read_text(encoding="utf-8") + "\n" + pied)
(dossier / f"verif_{ident}.py").write_text(t, encoding="utf-8")
print("écrit :", dossier / f"verif_{ident}.py")
