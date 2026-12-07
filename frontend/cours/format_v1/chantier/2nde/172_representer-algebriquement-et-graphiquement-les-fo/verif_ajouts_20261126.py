# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : ensemble de définition, équations quotients, modélisation,
outil numérique ; QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_graphes.py.
Les ensembles de solutions sont contrôlés par balayage exact (fractions) d’une grille fine."""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_218.txt").read_text(encoding="utf-8")
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT10 = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
N_ = [0]


def ok(c, m):
    N_[0] += 1
    assert c, m


def d(x):
    return F(str(x))


GRILLE = [F(k, 100) for k in range(-800, 801)]


def ens(cond):
    return [x for x in GRILLE if cond(x)]


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours
ok(ens(lambda x: x - 2 == 0) == [2] and ens(lambda x: (x + 1) * (x - 4) == 0) == [-1, 4] and ens(lambda x: x + 1 >= 0)[0] == -1, "cours : ensembles de définition")
ok([F(x * x - 2 * x - 3) for x in (-2, -1, 0, 1, 2, 3, 4)] == [5, 0, -3, -4, -3, 0, 5], "cours : table de x^2 - 2x - 3")
code = re.search(r"```python\n(def f\(x\):\n    return x\*\*2 - 2\*x - 3\n.*?)```", COURS, re.S).group(1)
import io, contextlib  # noqa: E401,E402
sortie = io.StringIO()
with contextlib.redirect_stdout(sortie):
    exec(code, {})
ok(sortie.getvalue().strip() == "4.0" and 16 - 8 - 3 == 5, "cours : le programme de balayage affiche 4.0")
ok(ens(lambda x: x != -2 and (x * x - 4) / (x + 2) == 0) == [2], "cours : (x^2 - 4)/(x + 2) = 0")
ok(ens(lambda x: x != 3 and (2 * x + 1) / (x - 3) == 1) == [-4] and F(-8 + 1, -4 - 3) == 1, "cours : (2x + 1)/(x - 3) = 1")
ok(ens(lambda x: x != 3 and (x + 1) / (x - 3) >= 0) == [x for x in GRILLE if x <= -1 or x > 3], "cours : inéquation quotient")
ok(ens(lambda x: (x - 1) * (2 * x + 5) == 0) == [F(-5, 2), 1], "cours : produit nul")
ok(ens(lambda x: 3 * x + 30 < 8 * x) == [x for x in GRILLE if x > 6] and 8 * 6 == 3 * 6 + 30 == 48, "cours : salle de sport")
ok(F(1, -1) != 0 and F(-5 - 5) != 0, "cours : vrai ou faux")
# figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
for nom in ("cours_valeur_interdite", "n172_trou", "n172_quot3", "n172_balle_enonce", "n172_balle_15", "n172_qcm_courbe",
            "n172_qcm_ant2", "n172_qcm_pos", "n172_ds_enonce", "n172_ds_inter"):
    ok(nom in FIG.FIGURES and (ICI / "figures" / "images" / f"{nom}.png").exists(), f"figure {nom}")

# ---------------- nouveau-1
ok(ens(lambda x: x - 3 == 0) == [3] and ens(lambda x: 2 * x - 8 == 0) == [4] and ens(lambda x: (x - 1) * (x + 5) == 0) == [-5, 1], "N1 Q1-Q2")
ok(ens(lambda x: x != 4 and (x + 2) / (2 * x - 8) == 0) == [-2], "N1 Q3")
ok(ens(lambda x: x != 3 and (x * x - 9) / (x - 3) == 0) == [-3], "N1 Q4")
ok(all((x * x - 9) / (x - 3) == x + 3 for x in GRILLE if x != 3), "N1 Q4 : schéma, droite y = x + 3 trouée")
ok(ens(lambda x: x != 1 and (x + 2) / (x - 1) == 3) == [F(5, 2)] and d(4.5) / d(1.5) == 3, "N1 Q5")
ok(all((2 * x - 6) / (x - 3) == 2 for x in GRILLE if x != 3), "N1 Q6")

# ---------------- nouveau-2 (balle)
h = lambda t: -5 * t * t + 20 * t  # noqa: E731
ok((h(0), h(1), h(2), h(4)) == (0, 15, 20, 0), "N2 Q1")
ok(all(h(t) == 5 * t * (4 - t) for t in GRILLE) and ens(lambda t: t >= 0 and h(t) >= 0) == [t for t in GRILLE if 0 <= t <= 4], "N2 Q2")
ok(ens(lambda t: 0 <= t <= 4 and h(t) == 15) == [1, 3] and ens(lambda t: 0 <= t <= 4 and h(t) >= 15) == [t for t in GRILLE if 1 <= t <= 3], "N2 Q3")
ok(all(h(t) - 15 == -5 * (t - 1) * (t - 3) for t in GRILLE), "N2 Q4")
ok(3 - 1 == 2 and max(h(t) for t in GRILLE if 0 <= t <= 4) == 20, "N2 Q5 ; sommet 20 m")
ok(20 * 1 - F(1, 2) * 10 * 1 ** 2 == 15, "N2 : modèle physique h = v0 t - g t^2 / 2 avec v0 = 20, g = 10")

# ---------------- nouveau-3 (QCM)
b3 = bloc("7189")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b3) == list("bcabcab"), "QCM : réponses b c a b c a b")


def brisee(x):
    pts = [(-3, -1), (-1, 3), (2, 0), (4, 2)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + F(y1 - y0, x1 - x0) * (x - x0)
    return None


DOM = [x for x in GRILLE if -3 <= x <= 4]
ok(brisee(0) == 2 and [x for x in DOM if brisee(x) == 2] == [d(-1.5), 0, 4], "QCM Q1-Q2")
ok([x for x in DOM if brisee(x) >= 0] == [x for x in DOM if x >= d(-2.5)] and brisee(2) == 0, "QCM Q3")
ok(2 ** 2 + 1 == 5 and 5 ** 2 + 1 == 26 and (-2) ** 2 + 1 == 5, "QCM Q4")
ok(ens(lambda x: x + 2 == 0) == [-2] and ens(lambda x: x != -1 and (x - 5) / (x + 1) == 0) == [5], "QCM Q5-Q6")
ok(ens(lambda x: (x - 1) * (x + 4) < 0) == [x for x in GRILLE if -4 < x < 1], "QCM Q7")

# ---------------- nouveau-4 (DS)
f = lambda x: x * x - 4 * x + 3  # noqa: E731
g = lambda x: -x + 3  # noqa: E731
ok((f(0), f(4), f(5)) == (3, 3, 8), "DS Q1")
ok(all(f(x) == (x - 1) * (x - 3) for x in GRILLE) and ens(lambda x: f(x) == 0) == [1, 3], "DS Q2")
ok(ens(lambda x: f(x) == g(x)) == [0, 3] and ens(lambda x: f(x) < g(x)) == [x for x in GRILLE if 0 < x < 3], "DS Q3")
ok(all(f(x) - g(x) == x * (x - 3) for x in GRILLE) and all(f(x) + x + 3 - 6 == x * x - 3 * x for x in GRILLE), "DS Q4")
ok(f(1) - g(1) == -2 and 1 - 5 + 6 == 2, "DS Q4 : l’erreur x^2 - 5x + 6 est bien fausse (en x = 1 : -2 contre 2)")
ok(ens(lambda x: f(x) != 0 and g(x) / f(x) == 0) == [] and ens(lambda x: g(x) == 0) == [3], "DS Q5")

# ---------------- erreurs fréquentes (valeurs citées)
f35 = lambda x: x * x - 3 * x + 1  # noqa: E731
ok(f35(2) == -1 and f35(0) == 1 and f35(3) == 1 and ens(lambda x: f35(x) == 1) == [0, 3], "2035")
ok(-3 ** 2 - 4 == -13 and (-3) ** 2 - 4 == 5 and ens(lambda x: x * x - 4 == 0) == [-2, 2], "2036")
ok((-1) ** 3 + (-1) ** 2 == 0 and 1 ** 3 + 1 ** 2 == 2, "2040 Q3")
ok(2 * 4 + 3 == 11 and 4 + 8 == 12 and 2 * 5 + 3 == 5 + 8 == 13 and 20 + 8 == 28 and 2 * 20 + 3 == 43, "2044")
ok(all((x + 1) * (x - 2) == x * x - x - 2 for x in GRILLE) and ens(lambda x: x * x - 2 == x) == [-1, 2], "2039")
f48 = lambda x: (x ** 3 - 3 * x) / 2  # noqa: E731
ok(f48(-2) == -1 and f48(1) == -1 and f48(2) == 1 and f48(-1) == 1, "3748")
ok(all((x - 3) * (7 - x) == x * (10 - x) - 21 for x in GRILLE) and 2 * (10 - 2) == 16, "3749")
ok(ens(lambda x: 2 * x - 3 == 0) == [F(3, 2)] and ens(lambda x: (x - 2) * (x + 3) == 0) == [-3, 2], "2042-2043")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("Approfondissement :") == 2 and EXOS.count("=== DS - ") == 1 and "Type examen" not in EXOS, "étiquettes")
ok("Ensemble de définition" in COURS and "Programme de Seconde 2026" in COURS and "Équation quotient" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
