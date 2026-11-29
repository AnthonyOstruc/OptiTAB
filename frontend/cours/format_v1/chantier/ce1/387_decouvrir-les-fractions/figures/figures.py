# -*- coding: utf-8 -*-
"""Figures « album » de la notion 387 « Découvrir les fractions » (CE1), refonte du 23/11.
Bandes et disques partagés en parts ÉGALES ; la part choisie est coloriée en violet ; la fraction est écrite à côté avec
son nom. Un partage en parts inégales est barré en rouge."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
WB = 6.0


def nom(n):
    return NOMS_FRAC[n][0]


def B(n, colories=(), texte=None, col_txt="otNavy", frac_n=None, numeros=False, divisee=True):
    """Bande + éventuellement la fraction 1/n et son nom à droite, + un texte dessous."""
    o = bande_frac(n, colories, 0, 0, WB, numeros=numeros, divisee=divisee)
    if frac_n:
        o += frac(WB + 0.75, -0.42, 1, frac_n, "moy") + t(WB / 2, -1.2, nom(frac_n), "moy,text=colG", "north")
    if texte:
        o += t(WB / 2, -1.55 if numeros else -1.25, texte, f"moy,text={col_txt}", "north")
    return tikz(o)


def lecture(n, partie):
    """La fraction 1/n en grand, avec la flèche vers le nombre expliqué (« bas » ou « haut »)."""
    o = frac(1.0, 0, 1, n, "moy") + bande_frac(n, (0,), 2.4, 0.45, 4.4, 0.8)
    if partie == "bas":
        o += fleche(1.55, -0.55, 2.35, -1.15, "flG") + t(2.45, -1.25, f"{n} parts égales\\\\dans le tout", "a,text=otNavy", "west")
    else:
        o += fleche(1.55, 0.5, 2.35, 0.9, "flG") + t(2.45, 0.95, "1 part choisie", "a,text=colG", "west")
    return tikz(o)


def recouvrir(n):
    o = bande_frac(n, tuple(range(n)), 0, 0, WB, numeros=True)
    return tikz(o + t(WB / 2, -1.55, f"{n} {NOMS_FRAC[n][1]} = le tout", "moy,text=otGreenDark", "north"))


def inegal_egal(n):
    """Bande en morceaux inégaux (croix) puis bande en parts égales (coche)."""
    larg = [1, 2.2, 0.8, 1.6, 1.2, 0.7, 1.5, 1.0, 1.3, 0.9][:n]
    o = bande_frac(n, (), 0, 0, WB, largeurs=larg, faux=True) + croix(WB + 0.55, -0.45)
    o += t(WB / 2, -1.0, "morceaux inégaux : pas des " + NOMS_FRAC[n][1], "a,text=red!70!black", "north")
    o += bande_frac(n, (), 0, -2.0, WB) + coche(WB + 0.55, -2.45)
    o += t(WB / 2, -3.0, "parts égales : des " + NOMS_FRAC[n][1], "a,text=otGreenDark", "north")
    return tikz(o)


def cartes_frac(ns, montre=False):
    o = ""
    for k, n in enumerate(ns):
        cx = 1.2 + (k % 3) * 2.6
        cy = -(k // 3) * 2.45
        o += carte(cx, cy, "", 1.6, 1.6, "otNavy", "big", 6) + frac(cx, cy, 1, n, "moy")
        if montre:
            o += t(cx, cy - 0.95, nom(n), "petit,text=colG", "north")
    return tikz(o)


def serie_std(k, n, en):
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = B(n, (0,), frac_n=n)
    FIGURES[f"ex{k}_q2"] = lecture(n, "bas")
    FIGURES[f"ex{k}_q3"] = lecture(n, "haut")
    FIGURES[f"ex{k}_q4"] = recouvrir(n)
    FIGURES[f"ex{k}_q5"] = inegal_egal(n)


# ====================================================================== cours
FIGURES["c_tout"] = B(1, divisee=False, texte="le tout : la bande entière")
FIGURES["c_egal"] = inegal_egal(4)
FIGURES["c_moitie"] = tikz(f"\\fill[colG!38] (0,0) rectangle (1.4,2.8);\n\\draw[otNavy,line width=1.0pt] (1.4,0) -- (1.4,2.8);\n"
                           f"\\draw[otNavy,line width=1.4pt] (0,0) rectangle (2.8,2.8);\n" + frac(3.9, 1.75, 1, 2, "moy") + t(3.9, 0.85, "un demi", "a,text=colG", "north"))
FIGURES["c_quart"] = tikz(f"\\fill[colG!38] (0,1.4) rectangle (1.4,2.8);\n\\draw[otNavy,line width=1.0pt] (1.4,0) -- (1.4,2.8) (0,1.4) -- (2.8,1.4);\n"
                          f"\\draw[otNavy,line width=1.4pt] (0,0) rectangle (2.8,2.8);\n" + frac(3.9, 1.75, 1, 4, "moy") + t(3.9, 0.85, "un quart", "a,text=colG", "north"))
FIGURES["c_tiers"] = tikz(disque_frac(3, (0,)) + frac(2.6, 0.45, 1, 3, "moy") + t(2.6, -0.45, "un tiers", "a,text=colG", "north"))
FIGURES["c_lire"] = tikz(frac(1.0, 0, 1, 4, "big") + fleche(1.55, 0.5, 2.35, 0.9, "flG") + t(2.45, 0.95, "1 part choisie", "a,text=colG", "west")
                         + fleche(1.55, -0.55, 2.35, -0.9, "flG") + t(2.45, -0.9, "4 parts égales\\\\dans le tout", "a,text=otNavy", "west"))
FIGURES["c_noms"] = cartes_frac([2, 3, 4, 5, 6, 8, 10], montre=True)
FIGURES["c_recouvrir"] = recouvrir(4)


def plus_petit():
    o = ""
    for k, n in enumerate((2, 4, 8)):
        o += bande_frac(n, (0,), 0, -k * 1.5, WB, 0.8) + frac(WB + 0.7, -k * 1.5 - 0.4, 1, n, "a")
    return tikz(o + t(WB / 2, -4.1, "plus il y a de parts, plus chaque part est petite", "a,text=otNavy", "north"))


FIGURES["c_petit"] = plus_petit()
FIGURES["c_disque"] = tikz(disque_frac(6, (0,)) + frac(2.7, 0.45, 1, 6, "moy") + t(2.7, -0.45, "un sixième", "a,text=colG", "north"))

# ====================================================================== exercices standard
serie_std(1, 5, B(5, (0,)))
serie_std(2, 2, B(1, divisee=False, texte="à partager en 2 parts égales"))
serie_std(3, 3, B(3))
serie_std(4, 5, cartes_frac([2, 3, 4, 5]))
FIGURES["ex4_q1"] = cartes_frac([2, 3, 4, 5], montre=True)
serie_std(5, 10, cartes_frac([6, 8, 10]))
FIGURES["ex5_q1"] = cartes_frac([6, 8, 10], montre=True)
serie_std(6, 6, B(6, (0,)))
serie_std(9, 8, B(8))

# ====================================================================== 5116 : des morceaux inégaux
LARG_ = [1, 2.2, 0.8, 1.6]
FIGURES["en7"] = tikz(bande_frac(4, (), 0, 0, WB, largeurs=LARG_) + t(WB / 2, -1.25, "4 morceaux de Lina", "moy,text=otNavy", "north"))
FIGURES["ex7_q1"] = tikz(bande_frac(4, (), 0, 0, WB, largeurs=LARG_, faux=True) + croix(WB + 0.55, -0.45)
                         + t(WB / 2, -1.25, "pas des quarts", "moy,text=red!70!black", "north"))
FIGURES["ex7_q2"] = inegal_egal(4)
FIGURES["ex7_q3"] = B(4, texte="4 parts égales")
FIGURES["ex7_q4"] = B(4, (0,), frac_n=4)
FIGURES["ex7_q5"] = recouvrir(4)


# ====================================================================== 5117 : la bouteille et les quatre verres
def verres(niveaux, bout=None, texte=None, col="otNavy"):
    o = ""
    x0 = 0.0
    if bout is not None:
        o += bouteille(0.6, 0, bout) + t(0.6, -0.1, "le tout", "a,text=otNavy", "north")
        x0 = 1.8
    for k, nv in enumerate(niveaux):
        o += verre_liquide(x0 + 0.6 + k * 1.3, 0, nv, vide=(nv == 0))
    if texte:
        larg = x0 + len(niveaux) * 1.3
        o += t(larg / 2, -0.75, texte, f"moy,text={col}", "north")
    return tikz(o)


FIGURES["en8"] = verres([0, 0, 0, 0], bout=1.0)
FIGURES["ex8_q1"] = tikz(verres([0.5] * 4).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")
                         + "".join(frac(0.6 + k * 1.3, 1.95, 1, 4, "a") for k in range(4)))
FIGURES["ex8_q2"] = tikz(bouteille(1.2, 0, 1.0) + t(2.4, 1.2, "le tout :\\\\toute la bouteille", "a,text=otNavy", "west"))
FIGURES["ex8_q3"] = tikz(verres([0.3, 0.75, 0.5, 0.4]).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")
                         + croix(2.55, 2.0) + t(2.55, -0.15, "pas pareil : pas des quarts", "a,text=red!70!black", "north"))
FIGURES["ex8_q4"] = verres([0.5] * 4, texte="4 quarts = toute la bouteille", col="otGreenDark")
FIGURES["ex8_q5"] = tikz(verres([2 / 3, 2 / 3, 2 / 3, 0]).replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")
                         + "".join(frac(0.6 + k * 1.3, 1.95, 1, 3, "a") for k in range(3)) + t(4.5, 1.95, "vide", "a,text=otMuted")
                         + t(2.55, -0.15, "3 parts égales : des tiers", "a,text=otGreenDark", "north"))


# ====================================================================== 6430 : le disque de papier
def D_(colories, texte=None, col="otNavy", numeros=False, frac_ok=False):
    o = disque_frac(4, colories, 0, 0, 1.3, numeros=numeros)
    if frac_ok:
        o += frac(2.6, 0.45, 1, 4, "moy") + t(2.6, -0.45, "un quart", "a,text=colG", "north")
    if texte:
        o += t(0, -1.5, texte, f"moy,text={col}", "north")
    return tikz(o)


FIGURES["en10"] = D_((0,))
FIGURES["ex10_q1"] = tikz(disque_frac(4, (0, 1, 2, 3), 0, 0, 1.3) + t(0, -1.5, "le tout : le disque entier", "moy,text=otNavy", "north"))
FIGURES["ex10_q2"] = D_((), "4 parts égales", numeros=True)
FIGURES["ex10_q3"] = D_((0,), frac_ok=True)
FIGURES["ex10_q4"] = D_((0, 1, 2, 3), "4 quarts = le disque", "otGreenDark")
FIGURES["ex10_q5"] = tikz(disque_frac(4, (0,), 0, 0, 1.2) + disque_frac(4, (2,), 3.4, 0, 1.2) + t(1.7, 0, "=", "big,text=otMuted")
                          + t(1.7, -1.45, "toujours un quart", "moy,text=otGreenDark", "north"))
