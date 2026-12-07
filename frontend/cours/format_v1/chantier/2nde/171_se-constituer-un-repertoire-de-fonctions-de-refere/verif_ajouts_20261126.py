# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme de Seconde 2026 : fonction valeur absolue, signe des fonctions de référence,
QCM, DS ; erreurs fréquentes). Les calculs plus anciens restent vérifiés par verif_fonctions.py.
Les ensembles de solutions sont contrôlés par balayage exact (fractions) d’une grille fine."""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_217.txt").read_text(encoding="utf-8")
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


GRILLE = [F(k, 100) for k in range(-600, 601)]          # de -6 à 6, pas de 0,01


def ens(cond, grille=GRILLE):
    return [x for x in grille if cond(x)]


def est_intervalle(sol, a, b, fa=True, fb=True):
    """sol (sous-ensemble de la grille) = grille ∩ [a ; b] (bornes incluses ou non)."""
    att = [x for x in GRILLE if (x > a or (fa and x == a)) and (x < b or (fb and x == b))]
    return sol == att


def bloc(ident):
    return next(b for b in EXOS.split("\n===\n") if re.search(rf"^Id: {ident}$", b, re.M))


# ---------------- cours
ok(abs(3) == 3 and abs(-3) == 3 and abs(0) == 0, "cours : |3|, |-3|, |0|")
ok(ens(lambda x: abs(x) == 4) == [-4, 4] and est_intervalle(ens(lambda x: abs(x) < 4), -4, 4, False, False), "cours : |x| = 4, |x| < 4")
ok(ens(lambda x: abs(x) >= 4) == [x for x in GRILLE if x <= -4 or x >= 4] and ens(lambda x: abs(x) == -2) == [], "cours : |x| >= 4, |x| = -2")
ok(est_intervalle(ens(lambda x: abs(x) <= 2), -2, 2) and est_intervalle(ens(lambda x: abs(x - 3) <= 1), 2, 4), "cours : |x| <= 2, |x - 3| <= 1")
ok(ens(lambda x: -2 * x + 6 == 0) == [3] and -2 * 0 + 6 == 6 and -2 * 4 + 6 == -2, "cours : -2x + 6 s’annule en 3 ; f(0) = 6, f(4) = -2")
ok(all((-2 * x + 6 > 0) == (x < 3) for x in GRILLE if x != 3), "cours : signe de -2x + 6")
ok(-3 < 1 and 9 > 1 and F(1, -1) < F(1, 1) and -5 < 3 and 25 > 9, "cours : vrai ou faux")
ok(est_intervalle(ens(lambda x: x * x < 9), -3, 3, False, False), "cours : x^2 < 9")
# figures
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402
for nom in ("cours_valeur_absolue", "cours_va_ineq", "n171_va_enonce", "n171_va_eq3", "n171_va_sup1", "n171_encadre_va",
            "n171_signe_affine", "n171_qcm_courbes", "n171_qcm_courbes_corr", "n171_qcm_carre", "n171_ds_enonce",
            "n171_ds_fg", "n171_ds_hg"):
    ok(nom in FIG.FIGURES and (ICI / "figures" / "images" / f"{nom}.png").exists(), f"figure {nom}")
ok("samples at={%s,0,%s}" in (ICI / "figures" / "figures.py").read_text(encoding="utf-8"), "figures : le V passe exactement par O")

# ---------------- nouveau-1
ok((abs(-4), abs(0), abs(d(2.5))) == (4, 0, d(2.5)), "N1 Q1")
ok(all(abs(x) == (x if x >= 0 else -x) for x in GRILLE), "N1 Q2")
ok(ens(lambda x: abs(x) == 3) == [-3, 3] and ens(lambda x: abs(x) == 0) == [0] and ens(lambda x: abs(x) == -1) == [], "N1 Q3")
ok(est_intervalle(ens(lambda x: abs(x) <= 2), -2, 2) and -5 <= 2 and abs(-5) > 2, "N1 Q4")
ok(ens(lambda x: abs(x) > 1) == [x for x in GRILLE if x < -1 or x > 1], "N1 Q5")

# ---------------- nouveau-2
ok(abs(d(-2.7)) > abs(d(-1.5)) and d(-2.7) < d(-1.5), "N2 Q1")
ok(d(-0.4) ** 2 == d(0.16) and d(-0.3) ** 2 == d(0.09) and d(0.16) > d(0.09), "N2 Q2")
I3 = [x for x in GRILLE if -3 <= x <= 2]
ok(min(abs(x) for x in I3) == 0 and max(abs(x) for x in I3) == 3, "N2 Q3 : 0 <= |x| <= 3")
I4 = [x for x in GRILLE if -1 <= x <= 4]
ok(min(x * x for x in I4) == 0 and max(x * x for x in I4) == 16, "N2 Q4 : 0 <= x^2 <= 16")
ok(ens(lambda x: -3 * x + 6 == 0) == [2] and all((-3 * x + 6 > 0) == (x < 2) for x in GRILLE if x != 2), "N2 Q5 : signe")
ok(-3 * 0 + 6 == 6 and -3 * 3 + 6 == -3, "N2 Q5 : contrôles")
ok(abs(d(0.5)) > d(0.5) ** 2 and abs(2) <= 4 and all(abs(x) >= x * x for x in GRILLE if -1 <= x <= 1), "N2 Q6")

# ---------------- nouveau-3 (QCM)
b3 = bloc("7186")
ok(re.findall(r"Réponse \*\*(\w)\)\*\*", b3) == list("dbadcbd"), "QCM : réponses d b a d c b d")
ok(ens(lambda x: x * x == 9) == [-3, 3] and 1 / d(0.25) == 4 and F(1, 4) == d(0.25), "QCM Q3-Q4")
I5 = [x for x in GRILLE if -5 < x < -2]
ok(all(4 < x * x < 25 for x in I5) and min(x * x for x in I5) > 4, "QCM Q5")
ok(est_intervalle(ens(lambda x: abs(x) < 3), -3, 3, False, False) and abs(-10) == 10, "QCM Q7")

# ---------------- nouveau-4 (DS)
ok(d(-1.5) ** 2 == d(2.25) and abs(d(-1.5)) == d(1.5) and 1 / d(-1.5) == F(-2, 3), "DS Q1")
ok(ens(lambda x: x * x == abs(x)) == [-1, 0, 1], "DS Q2")
ok(est_intervalle(ens(lambda x: x * x <= abs(x)), -1, 1) and d(0.25) <= d(0.5) and 4 > 2, "DS Q3")
ok(ens(lambda x: x != 0 and 1 / x == abs(x)) == [1] and 1 / F(-1) == -1, "DS Q4")
ok(ens(lambda x: x != 0 and 1 / x >= -1) == [x for x in GRILLE if x <= -1 or x > 0] and 1 / d(-0.5) == -2, "DS Q5")
ok(d(-2.1) ** 2 > d(-2.01) ** 2 and 1 / d(0.3) > 1 / d(0.31) and d(-2.1) < d(-2.01), "DS Q6")

# ---------------- erreurs fréquentes (valeurs citées)
ok(2 * -2 + 3 == -1 and 2 * 4 + 3 == 11 and F(-3, 2) * 2 + 3 == 0, "2025")
ok((-5) ** 2 == 25 and -5 ** 2 == -25 and (-3) ** 2 == 9 and -3 ** 2 == -9 and (-7) ** 2 == 49 and 16 > 1, "2026")
ok((-2) ** 3 == -8 and (-5) ** 3 == -125 and 3 ** 3 == 27, "2029")
ok(1 / F(1, 3) == 3 and 1 / F(-4) == F(-1, 4) and 1 / F(1, 2) == 2 and 1 / F(-3) == -F(1, 3), "2027")
ok(25 ** 0.5 == 5 and 7 ** 2 == 49, "2028")
ok(1 / d(0.5) == 2 and (-3) ** 3 == -27 and -2 * 1 + 5 > -2 * 4 + 5, "2030")
ok(2 ** 2 == 4 and 5 ** 2 == 25 and (-3) ** 3 == -27 and 2 ** 3 == 8, "3743")
ok(2 * 6 - 7 == 5 and 1 / F(-1, 3) == -3 and (-2) ** 2 == 4, "2031")
ok(ens(lambda x: -3 * x + 1 <= 10) == [x for x in GRILLE if x >= -3] and -3 * 0 + 1 <= 10, "2032")
ok(all(1 / x < -1 for x in GRILLE if -1 < x < 0) and 1 / d(0.5) == 2, "3744")
ok(F(1, 2) ** 2 == F(1, 4) and 2 < 4 < 8, "2033")
ok(ens(lambda x: x * x == x) == [0, 1] and ens(lambda x: x != 0 and 1 / x == x) == [-1, 1], "2034")
ok(d(1.4) ** 2 == d(1.96) and d(1.5) ** 2 == d(2.25) and d(1.41) ** 2 == d(1.9881) and d(1.42) ** 2 == d(2.0164), "3745")

# ---------------- textes
ok(EXOS.count("::: attention Erreur fréquente") == EXOS.count("## Question "), "une erreur fréquente par question")
ok(EXOS.count("Approfondissement :") == 2 and EXOS.count("=== DS - ") == 1 and "Type examen" not in EXOS, "étiquettes")
ok("La fonction valeur absolue" in COURS and "Programme de Seconde 2026" in COURS and "Signe des fonctions de référence" in COURS, "cours : programme 2026")
print(f"TOUT EST JUSTE ({N_[0]} contrôles)")
