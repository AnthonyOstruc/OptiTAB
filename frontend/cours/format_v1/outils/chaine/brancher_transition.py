# -*- coding: utf-8 -*-
"""Branche figures/figures_transition.py (figures de la transition texte → images, 30/11) à la fin de
figures/figures.py d'un chapitre, en gardant ses fins de ligne (CRLF). Sans effet si c'est déjà fait.

    python brancher_transition.py <dossier_chapitre>
"""
import sys
from pathlib import Path

BLOC = '''

# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
'''

p = Path(sys.argv[1]) / "figures" / "figures.py"
t = p.read_bytes().decode("utf-8")
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")
if "figures_transition.py" in t:
    print("déjà branché")
else:
    t = t.rstrip("\n") + "\n" + BLOC
    p.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print("branché", "(CRLF)" if crlf else "")
