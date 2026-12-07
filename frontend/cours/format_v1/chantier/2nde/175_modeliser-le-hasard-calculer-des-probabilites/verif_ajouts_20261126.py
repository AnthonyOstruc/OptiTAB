# -*- coding: utf-8 -*-
"""Valeurs écrites le 26/11 (programme 2026 : probabilités conditionnelles, arbres pondérés, tests ; erreurs fréquentes).
Les calculs plus anciens restent vérifiés par verif_probas.py."""
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_222.txt").read_text(encoding="utf-8")
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT10 = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT10[0].read_text(encoding="utf-8") if _AVANT10 else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
N = [0]


def ok(c, m):
    N[0] += 1
    assert c, m


def d(x):
    return F(str(x))


# ---------------- cours : internes, paiement par carte, test sur 1 000
ok(F(45, 180) == d(0.25) and F(45, 75) == d(0.6) and F(45, 300) == d(0.15) and F(180, 300) == d(0.6) and d(0.15) / d(0.6) == d(0.25), "cours internes")
ok(d(0.6) * d(0.3) == d(0.18) and d(0.6) * d(0.7) == d(0.42) and d(0.4) * d(0.1) == d(0.04) and d(0.4) * d(0.9) == d(0.36), "cours arbre carte")
ok(d(0.18) + d(0.42) + d(0.04) + d(0.36) == 1, "cours arbre : somme des chemins")
mal, sain = 100, 900
vp, fn = 90, 10
fp, vn = 180, 720
ok(mal == d(0.1) * 1000 and vp == d(0.9) * mal and vn == d(0.8) * sain and vp + fn == mal and fp + vn == sain, "cours test 1 000")
ok(F(vp, vp + fp) == F(1, 3), "cours P_T(M) = 1/3")
ok(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 7) == 6, "cours somme 7 (figure)")

# ---------------- nouveau-1 : sport et âge
ok(F(200, 400) == d(0.5) and F(210, 400) == d(0.525) and F(120, 400) == d(0.3), "N1 Q1")
ok(F(120, 200) == d(0.6) and F(120, 210) == F(4, 7) and abs(float(F(4, 7)) - 0.571) < 5e-4, "N1 Q2-Q3")
ok(d(0.3) / d(0.5) == d(0.6) and 120 + 90 == 210 and 80 + 110 == 190 and 120 + 80 == 200, "N1 Q5 et totaux")

# ---------------- nouveau-2 : bus
ok(d(0.7) * d(0.9) == d(0.63) and d(0.3) * d(0.2) == d(0.06) and d(0.7) * d(0.1) == d(0.07) and d(0.07) * 200 == 14 and d(0.3) * d(0.8) == d(0.24), "N2")

# ---------------- nouveau-3 : QCM
ok(F(3, 8) == F(3, 3 + 5) and 1 - d(0.35) == d(0.65) and 1 - d(0.2) - d(0.5) == d(0.3) and F(1, 4) == F(1, 2) * F(1, 2), "QCM Q1-Q4")
ok(F(6, 15) == F(2, 5) and d(0.5) * d(0.8) == d(0.4), "QCM Q5-Q6")

# ---------------- nouveau-4 : test sur 10 000
m_ = d(0.02) * 10000
ok(m_ == 200 and d(0.95) * 200 == 190 and d(0.9) * 9800 == 8820 and 9800 - 8820 == 980 and 200 - 190 == 10, "test Q1-Q3")
ok(190 + 980 == 1170 and abs(190 / 1170 - 0.16) < 5e-3, "test Q5")

# ---------------- nouveau-5 : DS urne
ok(F(3, 5) * F(2, 4) == F(3, 10) and F(2, 5) * F(1, 4) == F(1, 10) and F(3, 10) + F(1, 10) == F(2, 5) and 1 - F(3, 10) == F(7, 10), "DS Q4-Q6")
ok(F(3, 5) * F(1, 2) + F(3, 5) * F(1, 2) + F(2, 5) * F(3, 4) + F(2, 5) * F(1, 4) == 1, "DS : somme des chemins")
ok(F(2993, 10000) == d(0.2993), "DS Q7")
# dénombrement direct des tirages sans remise (contrôle indépendant)
urne = ["R"] * 3 + ["B"] * 2
paires = [(urne[i], urne[j]) for i in range(5) for j in range(5) if i != j]
ok(F(sum(1 for p in paires if p == ("R", "R")), len(paires)) == F(3, 10), "DS dénombrement deux rouges")
ok(F(sum(1 for p in paires if p[0] == p[1]), len(paires)) == F(2, 5), "DS dénombrement même couleur")

# ---------------- erreurs fréquentes ajoutées (valeurs citées)
ok(120 - (52 + 48 - 20) == 40 and 52 - 20 == 32 and F(32, 120) == F(4, 15), "1997")
ok(1 - (d(0.12) + d(0.35) + d(0.28)) == d(0.25) and d(0.35) + d(0.25) == 1 - (d(0.12) + d(0.28)), "1996")
ok(sum(1 for a in range(1, 5) for b in range(1, 7) if a + b == 5) == 4 and sum(1 for a in range(1, 5) for b in range(1, 7) if a + b >= 8) == 6, "1998")
ok(2 * 3 + 3 * 2 == 12 and 3 * 2 == 6 and 2 + 6 == 8, "1999")
ok((110 + 115 + 400) / 1000 == 0.625 and d(0.12) * 2 + d(0.4) == d(0.64), "3754")
ok("Programme de Seconde 2026" in COURS and "Type examen" not in EXOS, "cours : programme 2026 cité ; étiquettes")
print(f"TOUT EST JUSTE ({N[0]} contrôles)")
