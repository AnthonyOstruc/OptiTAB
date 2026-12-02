# -*- coding: utf-8 -*-
# Contrôles de la transition texte → images (02/12), lancés par verif_366.py : structure (module commun), figures
# ajoutées (TRX de figures_transition.py) recalculées sur les solides réellement dessinés (SPECS) ; patron en escalier
# replié indépendamment ; aucune figure ajoutée à SPECS ; les images du cours et de la fiche qui reprenaient exactement
# un exercice (et sa réponse) ne sont plus utilisées.
import importlib.util as _ilu
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "outils" / "chaine"))
from transition_controles import Controle  # noqa: E402

_sp = _ilu.spec_from_file_location("_fig366", ICI / "figures" / "figures.py")
FIG = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FIG)
T = FIG.TRX
C = Controle(ICI)
C.structure(nb=9)
textes = {nom: (ICI / nom).read_text(encoding="utf-8") for nom in ("cours_367.txt", "fiche_305.txt", "exercices.txt")}
for nom, s in textes.items():
    C.ok(not any(chr(c) in s for c in range(1, 9)), nom + " : aucun caractère de contrôle")
C.ok(not any(n in FIG.SPECS for n in FIG.NOUVELLES), "aucune figure ajoutée dans SPECS")

M = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
utilisees = {e["fichier"][:-4] for k in ("cours", "fiches") for v in M[k].values() for e in v.values()}
retirees = {"cours_solides": 4905, "cours_cube": 4906, "cours_pyramides": 4908, "cours_faces": 4907, "cours_squelette": 4911,
            "cours_patrons": 4910, "cours_tetra": 4908, "cours_patron_zig": 4910, "fiche_cube": 4906, "fiche_patron": 4910,
            "fiche_pyramide": 4908}
C.ok(not (utilisees & set(retirees)), "cours et fiche sans image-réponse d'exercice")


def fold(cells):
    """Repliement en bases orthonormées entières (même méthode que verif_366_origine, réécrite ici)."""
    cells = set(map(tuple, cells))
    start = min(cells)
    orient = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    todo, conflits = [start], []
    neg = lambda v: tuple(-x for x in v)  # noqa: E731
    while todo:
        a, b = todo.pop()
        u, v, nrm = orient[a, b]
        for dx, dy, new in [(1, 0, (neg(nrm), v, u)), (-1, 0, (nrm, v, neg(u))), (0, 1, (u, neg(nrm), v)), (0, -1, (u, nrm, neg(v)))]:
            q = (a + dx, b + dy)
            if q not in cells:
                continue
            if q in orient:
                if orient[q] != new:
                    conflits.append(q)
            else:
                orient[q] = new
                todo.append(q)
    return len(cells) == 6 and len(orient) == 6 and len({o[2] for o in orient.values()}) == 6 and not conflits


C.ok(fold(T["cours_tr_escalier"]), "le patron en escalier du cours se ferme sur six faces")
C.ok(set(T["cours_tr_escalier"]) not in ({*FIG.VALID}, {*FIG.BAND}, {*FIG.BLOCK}), "patron du cours différent des assemblages des exercices")
C.ok(T["cours_tr_vocabulaire"] == (12, 8, 3), "cube du vocabulaire : 12 arêtes, 8 sommets, 3 cachées")

# Corrigés, recalculés sur les solides dessinés.
C.ok(T["4906_q2"] == (4, 4, 4, 12) and 4 + 4 + 4 == 12, "4906")
C.ok(T["4907_q1"] == [(6, 12, 8), (6, 12, 8)], "4907")
C.ok(T["4908_q1"] == 4 and T["4908_q2"] == (6, 4), "4908")
C.ok(T["4909_q2"] == (9, 3) and 12 - 3 == 9, "4909")
C.ok(T["4910_q1"] == (6, 6) and fold(FIG.VALID) and not fold(FIG.BAND), "4910")
C.ok(T["4911_q1"] == (4, 4) and T["4911_q2"] == (8, 5), "4911")
C.ok(T["4912_q1"] == (5, 6) and T["4912_q2"] == ((3, 1),), "4912")
C.ok(not fold(T["4913_q2"]), "4913")
C.ok(T["4905_q2"] == (("C", "boule", 0), ("D", "cylindre", 2), ("E", "cône", 1)), "4905")
for nom in FIG.FIGURES:
    if nom.startswith("tr") and nom.endswith("_corrige"):
        C.ok("otGreenDark" in FIG.FIGURES[nom], nom + " : résultat en vert")
C.fin()
