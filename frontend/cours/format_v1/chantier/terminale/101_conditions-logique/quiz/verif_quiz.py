# -*- coding: utf-8 -*-
"""Vérifications du quiz « Les structures conditionnelles et la logique en Python » (notion 101).

Chaque programme imprimé dans un énoncé ou dans le contexte de l'épreuve est EXÉCUTÉ ; les conditions sont
testées par balayage (entiers et demi-entiers), les clés comparées aux résultats obtenus.

    python verif_quiz.py
"""
import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def code(texte):
    m = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(m) == 1, "un seul programme attendu"
    return m[0]


def executer(c):
    ns, out = {}, io.StringIO()
    with redirect_stdout(out):
        exec(c, ns)
    return out.getvalue().strip(), ns


def sans(s):
    return s.strip().strip("`")


XS = [k / 4 for k in range(-20, 41)]          # balayage de -5 à 10 par pas de 0,25

V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — comparaisons")
aff, _ = executer(code(Q["a1"]["enonce"]))
V.cle(Q["a1"], [aff == sans(c) for c in Q["a1"]["choix"]])

V.titre("a2 — 0.1 * 3 == 0.3")
aff, _ = executer("print(0.1 * 3 == 0.3)\nprint(0.1 * 3)")
V.ok(aff.splitlines() == ["False", "0.30000000000000004"], f"affichage {aff.splitlines()}")
V.vf(Q["a2"], aff.splitlines()[0] == "True")

V.titre("a3 — traduire une condition")
maths = [lambda x: x <= 3, lambda x: 2 <= x < 5, lambda x: not (2 <= x < 5), lambda x: 2 <= x <= 5]
for g, m in zip(Q["a3"]["gauche"], maths):
    V.ok(all(eval(sans(g), {"x": x}) == m(x) for x in XS), f"{sans(g)} : ensemble conforme (balayage)")
V.ok(len(set(Q["a3"]["droite"])) == 4, "ensembles distincts")
# figure : crochets et morceaux recoupés avec le balayage (bornes 2, 3, 5)
V.ok(all(s in FIG["a3_corrige"] for s in ("not (x > 3)", "x >= 2 and x < 5", "x < 2 or x >= 5", "not (x < 2 or x > 5)")),
     "figure a3 : mêmes conditions")

V.titre("a4 — and not")
aff, _ = executer(code(Q["a4"]["enonce"]))
V.ok(aff == "8" and len([n for n in range(1, 49) if n % 4 == 0]) == 12 and len([n for n in range(1, 49) if n % 12 == 0]) == 4,
     f"affichage {aff} = 12 - 4")
V.saisies(Q["a4"], int(aff))

V.titre("a5 — négations et pièges")
paires = [(a, b) for a in XS[::4] for b in XS[::4]]
dm1 = all((not (a > 0 and b > 0)) == (a <= 0 or b <= 0) for a, b in paires)
dm2 = all((not (a > 0 or b > 0)) == (a <= 0 or b <= 0) for a, b in paires)
x = 3
piege = bool(x == 1 or 2)
x = 0
try:
    x != 0 and 10 / x > 1
    erreur = False
except ZeroDivisionError:
    erreur = True
neg = all((not (10 <= t <= 20)) == (t < 10 or t > 20) for t in [k / 2 for k in range(0, 61)])
V.cle(Q["a5"], [dm1, dm2, piege, erreur, neg])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — if … else")
aff, _ = executer(code(Q["b1"]["enonce"]))
V.ok(aff.splitlines() == ["Rattrapage", "Fin"], f"affichage {aff.splitlines()}")
V.cle(Q["b1"], [True, False, False, False])

V.titre("b2 — if sans else")
aff, _ = executer("x = 1\nif x > 5:\n    print('dans le if')\nprint('suite')")
V.vf(Q["b2"], aff != "suite")

V.titre("b3 — ordre des tests")
seuils = [int(re.search(r">= (\d+)", e).group(1)) for e in Q["b3"]["etapes"][:-1]]
V.ok(seuils == sorted(seuils, reverse=True) and Q["b3"]["etapes"][-1].startswith("`else:`"), f"seuils décroissants {seuils}, else en dernier")


def classe(v, ordre):
    for s, nom in ordre:
        if v >= s:
            return nom
    return "modéré"


bon = [(118, "ouragan"), (89, "tempête"), (62, "coup de vent"), (39, "vent fort")]
juste = lambda v: next((n for s, n in bon if v >= s), "modéré")  # noqa: E731
V.ok(all(classe(v, bon) == juste(v) for v in range(0, 200)), "ordre donné : toujours la bonne catégorie")
V.ok(classe(130, list(reversed(bon))) == "vent fort", "ordre inverse : 130 km/h classé « vent fort » (erreur fréquente)")

V.titre("b4 — imbrication")
aff, ns = executer(code(Q["b4"]["enonce"]))
V.ok(aff == "4" and POINTS["b4"] == (ns["x"], ns["y"]), f"affichage {aff} ; figure : mêmes x, y")
V.saisies(Q["b4"], int(aff))
V.ok("\\node[bloc] (q4)" in FIG["b4_corrige"] and FIG["b4_corrige"].count("flecheV") == 2, "figure b4 : chemin vert vers q = 4")

V.titre("b5 — ordre de tests erroné")
_, ns = executer(code(Q["b5"]["enonce"]))
fr = ns["frais"]
atteint = any(fr(p / 10) == 15 for p in range(0, 2001))
corrige = lambda p: 15 if p > 5 else (8 if p > 1 else 5)  # noqa: E731
V.cle(Q["b5"], [fr(1) == 8, fr(3) == 8, fr(10) == 15, not atteint, corrige(10) == 15])
V.ok([corrige(p) for p in (1, 1.5, 5, 5.5)] == [5, 8, 8, 15], "version corrigée conforme à l'énoncé")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — est_multiple")
_, ns = executer(code(Q["c1"]["enonce"]))
r = ns["est_multiple"](21, 7)
V.cle(Q["c1"], [repr(r) == sans(c) for c in Q["c1"]["choix"]])

V.titre("c2 — frontières")
V.vf(Q["c2"], False)

V.titre("c3 — f(f(f(7)))")
_, ns = executer(code(Q["c3"]["enonce"]))
f = ns["f"]
V.ok([7, f(7), f(f(7)), f(f(f(7)))] == [7, 22, 11, 34] == POINTS["c3"], "7 → 22 → 11 → 34 (figure aussi)")
V.saisies(Q["c3"], f(f(f(7))))

V.titre("c4 — frontières du musée")
_, ns = executer(code(Q["c4"]["enonce"]))
appels = [ns["prix"](int(sans(g)[5:-1])) for g in Q["c4"]["gauche"]]
V.ok(appels == [int(sans(d)) for d in Q["c4"]["droite"]], f"appels {appels}")
V.ok(POINTS["c4"] == {5: 0, 6: 7, 14: 11, 60: 8}, "figure c4 : mêmes tarifs")
V.ok(all(ns["prix"](a) == V.FIGM.prix_c4(a) for a in range(0, 100)), "figure c4 : même fonction")

V.titre("c5 — nature d'un triangle")
_, ns = executer(code(Q["c5"]["enonce"]))
nat = ns["nature"]


def nature_inversee(a, b, c):
    if a == b or b == c or a == c:
        return "isocèle"
    elif a == b and b == c:
        return "équilatéral"
    return "quelconque"


V.cle(Q["c5"], [nat(3, 3, 3) == "équilatéral", nat(3, 4, 3) == "isocèle", nature_inversee(3, 3, 3) == "isocèle",
                nat(0.1 + 0.2, 0.3, 1) == "isocèle", False])
V.ok(nat(0.1 + 0.2, 0.3, 1) == "quelconque", "0.1 + 0.2 != 0.3 : quelconque")

# ---------------------------------------------------------------- épreuve de synthèse
V.titre("épreuve — parking")
_, ns = executer(code(EXO["contexte"]))
prix = ns["prix"]
V.ok(all(prix(m, False) == V.FIGM.prix(m, False) and prix(m, True) == 0 for m in range(0, 601)), "figures : même fonction")
V.cle(Q["x1"], [repr(prix(45, False)) == sans(c) for c in Q["x1"]["choix"]])
V.vf(Q["x2"], prix(30, False) == 0)
V.saisies(Q["x3"], prix(61, False))
V.ok(prix(61, False) == 4 and 61 // 60 == 1, "61 min : 2 heures commencées (et non 61 // 60 = 1)")
appels = [prix(int(m), b == "True") for m, b in (re.match(r"`prix\((\d+), (\w+)\)`", g).groups() for g in Q["x4"]["gauche"])]
V.ok(appels == [int(sans(d)) for d in Q["x4"]["droite"]], f"x4 : {appels}")
commencees = lambda m: -(-m // 60)  # noqa: E731
V.cle(Q["x5"], [all((m + 59) // 60 == commencees(m) for m in range(1, 1000)), all((m + 59) // 60 == m // 60 for m in range(1, 1000)),
                False, all((m + 59) // 60 == round(m / 60) for m in range(1, 1000))])
# x6 : chemin de prix(500, False)
V.ok((500 + 59) // 60 == 9 and 2 * 9 == 18 and prix(500, False) == 15, "500 min : 9 heures, 18 €, plafond 15 €")
V.ok("559 // 60 = 9" in Q["x6"]["etapes"][2] and "559 // 60 = 9" in FIG["x6_corrige"], "x6 : étapes et figure cohérentes")


def prix_or(minutes, abonne):
    if abonne or minutes <= 30:
        return 0
    return min(2 * ((minutes + 59) // 60), 15)


def prix_strict(minutes, abonne):
    if abonne:
        return 0
    if minutes < 30:
        return 0
    return min(2 * ((minutes + 59) // 60), 15)


V.cle(Q["x7"], [all(prix_or(m, b) == prix(m, b) for m in range(0, 700) for b in (True, False)),
                prix_strict(30, False) != prix(30, False),
                max(prix(m, False) for m in range(0, 2000)) == 20,
                prix(90, False) != prix(91, False),
                prix(30, False) != prix(31, False) and prix(120, False) != prix(121, False)])
seuil = next(m for m in range(0, 2000) if prix(m, False) == 15)
V.ok(seuil == 421 and prix(420, False) == 14 == POINTS["ex"][420] and POINTS["x8"] == 421, "plafond dès 421 min (420 : 14 €)")
V.saisies(Q["x8"], seuil)

V.fin()
