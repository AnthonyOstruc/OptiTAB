# -*- coding: utf-8 -*-
"""Début commun des scripts verif_<id>.py (assemblés par creer_verif.py).

Charge le cours, la fiche et les exercices du dossier de la notion, et fournit :
  ok(condition, message)          contrôle (arrêt au premier échec, avec le message)
  r(x, d)                         arrondi « demi vers le haut » à d décimales
  egal(x, attendu, d, message)    x arrondi à d décimales doit valoir attendu
  sci(x, mantisse, ch, message)   x en écriture scientifique : mantisse à ch chiffres significatifs
  bilan("2 H2 + O2 -> 2 H2O")     équation chimique équilibrée (éléments et charges)
Le milieu (propre à la notion) recalcule TOUTES les valeurs du texte ; la fin (verif_pied.py)
contrôle la structure et la largeur des formules, puis affiche « TOUT EST JUSTE : n contrôles. »
"""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = next(ICI.glob("cours_*.txt")).read_text(encoding="utf-8")
FICHE = next(ICI.glob("fiche_*.txt")).read_text(encoding="utf-8")
EXOS_GARDES = (ICI / "exercices.txt").read_text(encoding="utf-8")
# 07/12 : 10 exercices au plus par chapitre ; les contrôles relisent la copie d'avant le retrait, et les blocs gardés
# doivent en être des copies exactes (outils/chaine/verif_apres10.py)
_AVANT = sorted((ICI / "sauvegardes").glob("exercices_avant_10_*.txt"))
EXOS = _AVANT[0].read_text(encoding="utf-8") if _AVANT else EXOS_GARDES
_BLOCS_GARDES = [b for b in __import__("re").split(r"(?m)^(?==== )", EXOS_GARDES) if b.startswith("=== ")]
assert 1 <= len(_BLOCS_GARDES) <= 10 and all(b in EXOS for b in _BLOCS_GARDES), \
    "exercices.txt : 10 exercices au plus, copies exactes des exercices vérifiés"
TOUT = COURS + FICHE + EXOS
TITRE = re.search(r"^Titre: (.+)$", COURS, re.M).group(1).strip()
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    ex = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** ex, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{ex}")


# ---------------------------------------------------------------- équations chimiques (mhchem)
def espece(t):
    """'Cr2O7^2-' -> (Counter des atomes, charge)."""
    if t == "e-":
        return Counter(), -1
    if "^" in t:
        corps, c = t.split("^")
        q = int(c[:-1] or 1) * (1 if c[-1] == "+" else -1)
    elif t[-1] in "+-":
        corps, q = t[:-1], (1 if t[-1] == "+" else -1)
    else:
        corps, q = t, 0
    at = re.findall(r"([A-Z][a-z]?)(\d*)", corps)
    ok("".join(a + n for a, n in at) == corps, f"formule illisible : {t}")
    cpt = Counter()
    for a, n in at:
        cpt[a] += int(n or 1)
    return cpt, q


def membre(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = terme.strip()
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c, qq = espece(sp)
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre(g) == membre(d)


def lance(code):
    """Exécute un programme Python du texte et renvoie ce qu'il affiche."""
    with contextlib.redirect_stdout(io.StringIO()) as s_:
        exec(code, {})
    return s_.getvalue().strip()


BLOCS_PYTHON = re.findall(r"```python\n(.*?)```", TOUT, re.S)


# ================================================================ contrôles propres à la notion 527
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type brevet"] * 2
import importlib.util
import math as m_

spec_ = importlib.util.spec_from_file_location("fig527", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
g_ = 9.8
Ec = lambda m, v: 0.5 * m * v * v
K = lambda v: v / 3.6
dF = lambda v, a=FM.A_SEC: v * v / (2 * a)

# ---------------------------------------------------------------- données des figures = données des textes
ok((FM.A_SEC, FM.A_MOUILLE, FM.T_R) == (7.0, 5.0, 1.0), "figures : décélérations 7 et 5 m/s², réaction 1 s")
ok(2 * FM.A_SEC == 14 and 2 * FM.A_MOUILLE == 10, "d_F = v²/14 (sèche) et v²/10 (mouillée)")
ok((FM.M1, FM.V1, FM.M2, FM.V2, FM.M3, FM.M4) == (80, 10.0, 0.43, 25.0, 1200, 150), "figures ex1 à ex4")
ok((FM.M5, FM.EC5, FM.T5, FM.V6, FM.M8) == (1000, 300.0, 4.0, 25.0, 85), "figures ex5, ex6, ex8")
ok((FM.M9, FM.V9, FM.M10, FM.V10, FM.OBST10) == (10.0, 15000.0, 12000, 20.0, 55.0), "figures ex9, ex10")
ok((FM.M11, FM.V11_KMH, FM.M12) == (1200, 64, 250), "figures ex11, ex12")
ok(FM.V3 == (50, 90, 130) and FM.VITESSES_C == (50, 90, 130), "vitesses 50, 90, 130")

# ---------------------------------------------------------------- cours
egal(Ec(80, 10), 4000, 0, "cours : cycliste 4 000 J")
egal(Ec(60, 5), 750, 0, "cours : coureuse 750 J")
egal(K(50), 13.9, 1, "cours : 50 km/h")
egal(K(90), 25, 0, "cours : 90 km/h")
egal(K(130), 36.1, 1, "cours : 130 km/h")
egal(90 * 3.6, 324, 0, "cours : erreur 324 m/s")
egal(14 * 3.6, 50.4, 1, "cours : scooter 50,4 km/h")
egal(Ec(1000, K(50)) / 1000, 96, 0, "cours : 96 kJ")
egal(Ec(1000, K(100)) / 1000, 386, 0, "cours : 386 kJ")
egal(Ec(1000, K(100)) / Ec(1000, K(50)), 4, 6, "cours : ×4")
egal(m_.sqrt(2 * 200000 / 1000), 20, 6, "cours : v = 20 m/s")
egal(20 * 3.6, 72, 6, "cours : 72 km/h")
egal(Ec(1000, 25), 312500, 0, "cours : 312 500 J")
egal(K(50) ** 2 / (2 * g_), 10, 0, "cours : chute de 10 m à 50 km/h")
ok(K(90) ** 2 / (2 * g_) > 30, "cours : plus de 30 m à 90 km/h")
egal(dF(25), 45, 0, "cours : d_F 45 m")
egal(25 + dF(25), 70, 0, "cours : d_A 70 m")
egal(K(50) + dF(K(50)), 28, 0, "cours : 28 m à 50 km/h")
egal(K(130) + dF(K(130)), 129, 0, "cours : 129 m à 130 km/h")
egal(K(30), 8.3, 1, "cours : 30 km/h")
egal(dF(K(30)), 5, 0, "cours : d_F 5 m à 30 km/h")
ok(13 < K(30) + dF(K(30)) < 14, "cours : un peu plus de 13 m")
ok(2.5 < (50 / 30) ** 2 < 3, "cours : près de 3 fois")
egal(dF(25, FM.A_MOUILLE), 62.5, 1, "cours : 62,5 m mouillée")
egal(25 + dF(25, FM.A_MOUILLE), 87.5, 1, "cours : 87,5 m")
egal(25 * 2, 50, 0, "cours : téléphone 50 m")
egal(2 * K(130), 72, 0, "cours : 2 s à 130 km/h = 72 m")
egal(Ec(38000, 25) / Ec(1000, 25), 38, 6, "cours : camion 38 fois")
egal(50 * 32e6 / 1e9, 1.6, 1, "rappel 526 : 32 MJ/L d'essence")
egal(10 * 3.6, 36, 6, "cours : sprinteur 36 km/h")
egal(80 * 3.6, 288, 6, "cours : TGV 288 km/h")
egal(Ec(38000, 25) / 1e7, 1.2, 1, "cours : camion 1,2e7 J")
ok(2.5 < (50 / 30) ** 2 < 3, "cours : piéton, près de 3 fois")

# ---------------------------------------------------------------- ex1 : cycliste
egal(Ec(FM.M1, FM.V1), 4000, 0, "ex1 : 4 000 J")
egal(0.5 * 80 * 10, 400, 0, "ex1 : erreur 400 J")
ok(abs(40 * g_ * 10 - 4000) < 100, "ex1 : sac 3 920 J ≈ 4 000 J")
egal(Ec(80, 5), 1000, 0, "ex1 : 1 000 J")
egal(4000 / 1000, 4, 0, "ex1 : ÷4")

# ---------------------------------------------------------------- ex2 : ballon
egal(430 / 1000, 0.43, 2, "ex2 : 0,43 kg")
egal(Ec(FM.M2, FM.V2), 134, 0, "ex2 : 134 J")
egal(0.5 * 430 * 625, 134375, 0, "ex2 : erreur 134 375 J")
egal(4000 / Ec(0.43, 25), 30, 0, "ex2 : 30 fois moins")
egal(m_.sqrt(2 * 134375 / 1000) * 3.6, 59, 0, "ex2 : voiture d'une tonne à environ 60 km/h")
egal(25 * 3.6, 90, 0, "ex2 : 90 km/h")
egal(25 / 3.6, 6.9, 1, "ex2 : erreur 6,9 km/h")

# ---------------------------------------------------------------- ex3 : panneaux
egal(Ec(FM.M3, 25), 375000, 0, "ex3 : 375 000 J")
egal(Ec(1200, 90), 4860000, 0, "ex3 : erreur 4 860 000 J")
egal(Ec(1200, 90) / Ec(1200, 25), 13, 0, "ex3 : 13 fois")
egal(Ec(1200, K(130)) / 1e5, 7.8, 1, "ex3 : 7,8e5 J")
egal(Ec(1200, 36.1) / 1e5, 7.8, 1, "ex3 : 7,8e5 J avec 36,1")
egal(Ec(1200, K(130)) / Ec(1200, 25), 2.1, 1, "ex3 : ×2,1")
egal(130 / 90, 1.44, 2, "ex3 : 1,44")
egal(1.44 ** 2, 2.1, 1, "ex3 : 1,44² ≈ 2,1")
egal(Ec(1200, K(50)) / 1e5, 1.16, 2, "ex3 : 1,16e5 J")
egal(Ec(1200, 13.9) / 1e5, 1.16, 2, "ex3 : 1,16e5 J avec 13,9")
egal(375000 / 116000, 3.2, 1, "ex3 : 3,2")
egal(Ec(1200, 25) / Ec(1200, K(50)), 3.2, 1, "ex3 : 3,2 exact")
egal(90 / 50, 1.8, 1, "ex3 : 1,8")
egal(1.8 ** 2, 3.2, 1, "ex3 : 1,8² ≈ 3,2")
egal(Ec(1200, K(130)) / 1000, 782, 0, "ex3 : 782 000")

# ---------------------------------------------------------------- ex4 : scooter
egal(K(30), 8.33, 2, "ex4 : 8,33 m/s")
egal(K(50), 13.89, 2, "ex4 : 13,89 m/s")
egal(8.33 ** 2, 69.4, 1, "ex4 : 69,4")
ok(round(Ec(FM.M4, 8.33), -2) == 5200 and round(Ec(150, K(30)), -2) == 5200, "ex4 : 5 200 J")
egal(Ec(150, K(30)) / 1000, 5.2, 1, "ex4 : 5,2 kJ")
egal(Ec(150, 30), 67500, 0, "ex4 : erreur 67 500 J")
egal(13.89 ** 2, 192.9, 1, "ex4 : 192,9")
ok(round(Ec(150, 13.89), -2) == 14500 and round(Ec(150, K(50)), -2) == 14500, "ex4 : 14 500 J")
egal(Ec(150, K(50)) / 1000, 14.5, 1, "ex4 : 14,5 kJ")
ok(round(2 * Ec(150, K(50)), -3) == 29000, "ex4 : erreur 29 000 J")
egal(14500 / 5200, 2.8, 1, "ex4 : 2,8")
egal((50 / 30) ** 2, 2.8, 1, "ex4 : 1,67² ≈ 2,8")
egal(50 / 30, 1.67, 2, "ex4 : 1,67")
egal(K(30), 8.3, 1, "ex4 : lecture 8,3")
egal(K(50), 13.9, 1, "ex4 : lecture 13,9")

# ---------------------------------------------------------------- ex5 : graphique du freinage
egal(FM.EC5 * 1000, 300000, 0, "ex5 : 300 000 J")
egal(2 * FM.EC5 * 1000 / FM.M5, 600, 0, "ex5 : v² = 600")
egal(m_.sqrt(600), 24.5, 1, "ex5 : 24,5 m/s")
egal(m_.sqrt(600) * 3.6, 88, 0, "ex5 : 88 km/h")
egal(24.5 * 3.6, 88, 0, "ex5 : 24,5 × 3,6")
egal(FM.EC5 * (1 - 2 / FM.T5) ** 2, 75, 0, "ex5 : 75 kJ à 2 s")
egal(m_.sqrt(2 * 75000 / 1000), 12.2, 1, "ex5 : 12,2 m/s")
egal(m_.sqrt(2 * 75000 / 1000) / m_.sqrt(600), 0.5, 6, "ex5 : vitesse divisée par 2")
ok(round(Ec(1000, 12.2), -3) == 74000, "ex5 : 74 000 J")
egal(300 / 4, 75, 0, "ex5 : 300 ÷ 4")

# ---------------------------------------------------------------- ex6 : temps de réaction
egal(K(90), FM.V6, 6, "ex6 : 25 m/s")
egal(FM.V6 * 1, 25, 0, "ex6 : 25 m")
egal(FM.V6 * 2, 50, 0, "ex6 : 50 m")
egal(FM.V6 * 1.5, 37.5, 1, "ex6 : 37,5 m")
egal(25 / 4.2, 6, 0, "ex6 : six voitures")

# ---------------------------------------------------------------- ex7 : tableau des distances
for vk_, dr_, df_, da_ in ((50, 14, 14, 28), (90, 25, 45, 70), (130, 36, 93, 129)):
    v_ = K(vk_)
    egal(v_, dr_, 0, f"ex7 : d_R à {vk_}")
    egal(dF(v_), df_, 0, f"ex7 : d_F à {vk_}")
    egal(v_ + dF(v_), da_, 0, f"ex7 : d_A à {vk_}")
    ok(dr_ + df_ == da_, f"ex7 : somme arrondie à {vk_}")
egal(13.9 ** 2 / 14, 14, 0, "ex7 : 13,9²/14")
egal(36.1 ** 2 / 14, 93, 0, "ex7 : 36,1²/14")
egal(93 / 14, 6.6, 1, "ex7 : 6,6")
egal(dF(K(130)), 93.14, 2, "ex7 : 93,14")
egal(dF(K(50)), 13.78, 2, "ex7 : 13,78")
egal(dF(K(130)) / dF(K(50)), 6.76, 2, "ex7 : 6,76")
egal(2.6 ** 2, 6.76, 2, "ex7 : 2,6²")
egal(130 / 50, 2.6, 1, "ex7 : 2,6")
egal(6.76, 6.8, 1, "ex7 : 6,8")
egal(129 - 93, 36, 0, "ex7 : 36 m de trop peu")

# ---------------------------------------------------------------- ex8 : VAE
egal(K(25), 6.94, 2, "ex8 : 6,94 m/s")
egal(K(45), 12.5, 1, "ex8 : 12,5 m/s")
egal(6.94 ** 2, 48.2, 1, "ex8 : 48,2")
ok(round(Ec(FM.M8, 6.94), -1) == 2050 and round(Ec(85, K(25)), -1) == 2050, "ex8 : 2 050 J")
egal(Ec(85, 7), 2083, 0, "ex8 : erreur 2 083 J")
ok(round(Ec(85, 12.5), -1) == 6640, "ex8 : 6 640 J")
egal(12.5 ** 2, 156.25, 2, "ex8 : 156,25")
ok(round(m_.sqrt(2 * Ec(85, 12.5) / 250) * 3.6) == 26, "ex8 : moto de 250 kg à 26 km/h")
egal(0.5 * 85 * 12.5, 531, 0, "ex8 : erreur 531 J")
egal(6640 / 2050, 3.24, 2, "ex8 : 3,24")
egal((45 / 25) ** 2, 3.24, 2, "ex8 : 1,8²")
egal(6640 - 2050, 4590, 0, "ex8 : différence 4 590 J")
egal(K(25) * 1, 6.9, 1, "ex8 : d_R 6,9 m")
ok(1.5 < 4000 / 2050 < 2.5, "ex8 : environ deux fois moins")

# ---------------------------------------------------------------- ex9 : météorite
egal(FM.V9, 15000, 0, "ex9 : 15 000 m/s")
egal(15000 / 340, 44, 0, "ex9 : 44 fois le son")
egal(1.5 ** 2, 2.25, 2, "ex9 : 1,5²")
egal(Ec(FM.M9, FM.V9) / 1e9, 1.125, 3, "ex9 : 1,125e9 J")
egal(Ec(10, 15000) / 32e6, 35, 0, "ex9 : 35 L d'essence")
egal(Ec(1000, 25), 312500, 0, "ex9 : voiture 312 500 J")
egal(Ec(1000, 90) / 1e6, 4.05, 2, "ex9 : erreur 4,05e6 J")
egal(Ec(10, 15000) / Ec(1000, 25), 3600, 0, "ex9 : 3 600 fois")
egal(15000 / 25, 600, 0, "ex9 : 600 fois plus vite")
egal(600 ** 2 / 100, 3600, 0, "ex9 : 360 000 / 100")

# ---------------------------------------------------------------- ex10 : car scolaire
egal(K(72), FM.V10, 6, "ex10 : 20 m/s")
egal(Ec(FM.M10, 20) / 1e6, 2.4, 1, "ex10 : 2,4e6 J")
egal(Ec(12, 20), 2400, 0, "ex10 : erreur 2 400 J")
egal(Ec(12000, 20) / 312500, 8, 0, "ex10 : près de 8 fois")
egal(dF(20), 28.6, 1, "ex10 : 28,6 m")
egal(20 + dF(20), 48.6, 1, "ex10 : 48,6 m")
egal(20 + dF(20), 49, 0, "ex10 : 49 m")
egal(55 - (20 + dF(20)), 6, 0, "ex10 : 6 m de marge")
egal(55 - dF(20), 26, 0, "ex10 : erreur 26 m")
egal(dF(20, FM.A_MOUILLE), 40, 0, "ex10 : 40 m")
egal(20 + dF(20, FM.A_MOUILLE), 60, 0, "ex10 : 60 m")
ok(20 + dF(20, FM.A_MOUILLE) > FM.OBST10 > 20 + dF(20), "ex10 : percute sur route mouillée seulement")
egal(55 - 20, 35, 0, "ex10 : 35 m restants")
egal(K(54), 15, 6, "ex10 : 15 m/s")
egal(dF(15, FM.A_MOUILLE), 22.5, 1, "ex10 : 22,5 m")
egal(15 + dF(15, FM.A_MOUILLE), 37.5, 1, "ex10 : 37,5 m")
ok(55 - 37.5 > 17, "ex10 : plus de 17 m de marge")

# ---------------------------------------------------------------- ex11 : crash-test
egal(K(FM.V11_KMH), 17.78, 2, "ex11 : 17,78 m/s")
egal(K(64), 17.8, 1, "ex11 : 17,8 m/s")
egal(17.78 ** 2, 316, 0, "ex11 : 316")
egal(Ec(FM.M11, K(64)) / 1e5, 1.9, 1, "ex11 : 1,9e5 J")
egal(0.5 * 1200 * 316, 189600, 0, "ex11 : 189 600 J")
ok(0.55 < 1.9 / 3.1 < 0.65, "ex11 : un peu plus de la moitié")
egal(Ec(1200, 64) / 1e6, 2.5, 1, "ex11 : erreur 2,5e6 J")
egal(Ec(1200, 64) / Ec(1200, K(64)), 13, 0, "ex11 : 13 fois")
egal(189600 / (1200 * g_), 16, 0, "ex11 : 16 m")
egal(Ec(1200, K(64)) / (1200 * g_), 16, 0, "ex11 : 16 m exact")
egal(189600 / 1200, 158, 0, "ex11 : erreur 158")
egal(75 * g_, 735, 0, "ex11 : 735 N")
egal(Ec(75, K(64)) / 1e4, 1.2, 1, "ex11 : 1,2e4 J")
egal(0.5 * 75 * 316 / 1e4, 1.2, 1, "ex11 : 1,2e4 J avec 316")

# ---------------------------------------------------------------- ex12 : moto
egal(FM.M12 * g_, 2450, 0, "ex12 : 2 450 N")
egal(Ec(250, 25), 78125, 0, "ex12 : 78 125 J")
egal(K(80), 22.22, 2, "ex12 : 22,22 m/s")
ok(round(Ec(250, 22.22), -2) == 61700 and round(Ec(250, K(80)), -2) == 61700, "ex12 : 61 700 J")
egal(Ec(250, K(80)), 61728, 0, "ex12 : 61 728 J")
egal(Ec(250, 22), 60500, 0, "ex12 : erreur 60 500 J")
egal((Ec(250, K(80)) - Ec(250, 22)) / Ec(250, K(80)) * 100, 2, 0, "ex12 : erreur de 2 %")
egal(78125 - 61728, 16397, 0, "ex12 : 16 397 J")
egal(16397 / 78125, 0.21, 2, "ex12 : 0,21")
egal((80 / 90) ** 2, 0.79, 2, "ex12 : 0,79")
egal(10 / 90 * 100, 11, 0, "ex12 : vitesse −11 %")
egal(dF(25), 44.6, 1, "ex12 : 44,6 m")
egal(25 + dF(25), 69.6, 1, "ex12 : 69,6 m")
egal(K(80) ** 2, 493.8, 1, "ex12 : 493,8")
egal(dF(K(80)), 35.3, 1, "ex12 : 35,3 m")
egal(K(80) + dF(K(80)), 57.5, 1, "ex12 : 57,5 m")
egal(69.6 - 57.5, 12, 0, "ex12 : 12 m gagnés")
egal((25 + dF(25)) - (K(80) + dF(K(80))), 12, 0, "ex12 : 12 m exact")

# ---------------------------------------------------------------- valeurs écrites dans les figures
ok("100 km/h" in FM.FIGURES["c_ec_v"] and "$386$ kJ" in FM.FIGURES["c_ec_v"] and "$96$ kJ" in FM.FIGURES["c_ec_v"], "figure c_ec_v")
ok("$70$ m" in FM.FIGURES["c_pluie"] and "$88$ m" in FM.FIGURES["c_pluie"], "figure c_pluie")
ok(all(f"${x}$ m" in FM.FIGURES["c_vitesses"] for x in (28, 70, 129)), "figure c_vitesses")
ok("14 + 14 = 28" in FM.FIGURES["ex7_cor"] and "25 + 45 = 70" in FM.FIGURES["ex7_cor"] and "36 + 93 = 129" in FM.FIGURES["ex7_cor"], "figure ex7_cor")
ok("$5{,}2$ kJ" in FM.FIGURES["ex4_cor"] and "$14{,}5$ kJ" in FM.FIGURES["ex4_cor"], "figure ex4_cor")
ok("$75$ kJ" in FM.FIGURES["ex5_cor"], "figure ex5_cor")
ok("$25$ m" in FM.FIGURES["ex6_cor"] and "$50$ m" in FM.FIGURES["ex6_cor"], "figure ex6_cor")
ok("$49$ m" in FM.FIGURES["ex10_cor"] and "$60$ m" in FM.FIGURES["ex10_cor"], "figure ex10_cor")
ok(all(f"${x}$ m/s" in FM.FIGURES["ex3_cor"] for x in ("13{,}9", "25{,}0", "36{,}1")), "figure ex3_cor")
ok("{80};" in FM.FIGURES["en12_moto"] and "{90};" not in FM.FIGURES["en12_moto"], "figure en12 : panneau 80")


# ================================================================ fin commune (outils/chaine/verif_pied.py)
# Nombre et types d'exercices attendus : à adapter en tête du milieu si besoin, par exemple
#   TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2   (5e → CP, 10 exercices)
try:
    TYPES_ATTENDUS
except NameError:
    TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
n_exos = len(TYPES_ATTENDUS)
ok(len(titres) == n_exos and len(set(titres)) == n_exos, f"{n_exos} titres uniques attendus, {len(titres)} trouvés")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == TYPES_ATTENDUS, f"types : {types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == n_exos, "un Id par exercice")
ok(f"Titre: Résumé : {TITRE}" in FICHE, "titre de la fiche = « Résumé : » + titre du cours")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi à la fiche à la fin du cours")
ok("SWEELCO" not in TOUT.upper(), "jamais le nom SWEELCO")
ok("Erreur fréquente\nErreur fréquente" not in EXOS and "::: attention\nErreur fréquente :" not in EXOS,
   "format des erreurs fréquentes : « ::: attention Erreur fréquente »")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\S+)", bloc).group(1)
    enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = bloc.split("Étapes:")[1].split("Solution:")[0]
    sol = bloc.split("Solution:")[1]
    ok("[IMAGE_" in enonce, f"{ident} : énoncé sans schéma")
    ok("[IMAGE_" in etapes, f"{ident} : corrigé sans schéma")
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    sections = re.split(r"^## Question \d+ : ", etapes, flags=re.M)[1:]
    ok(nq == len(sections) == len(re.findall(r"^\d+\. ", sol, re.M)), f"{ident} : {nq} questions, corrigé et solution alignés")
    for k, sec in enumerate(sections, 1):
        ok(sec.count("::: methode") >= 1 and sec.count("::: etape") >= 1 and sec.count("::: resultat") == 1,
           f"{ident} Q{k} incomplète (méthode, étape, résultat)")
        ok(sec.index("::: methode") < sec.index("::: etape") < sec.index("::: resultat"), f"{ident} Q{k} ordre")
        ok("::: attention Erreur fréquente" in sec, f"{ident} Q{k} sans erreur fréquente")
    ok("::: retenir" in etapes, f"{ident} : pas de « retenir » à la fin des étapes")
for t_ in (COURS, FICHE, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large pour le téléphone : {ligne}")


# ---------------------------------------------------------------- largeur des formules et du code (téléphone)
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


larges = []
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            if visible(ligne) > 30:
                larges.append(f"{nom} ({visible(ligne)}) : {ligne.strip()[:110]}")
            OK[0] += 1
    sans = re.sub(r"```.*?```", "", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S), flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        if visible(m.group(1)) > 28:
            larges.append(f"{nom} en ligne ({visible(m.group(1))}) : {m.group(1)[:110]}")
        OK[0] += 1
ok(not larges, "formules trop larges pour le téléphone :\n" + "\n".join(larges))
for code in BLOCS_PYTHON:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne de code trop longue (> 36) : {ligne!r}")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
