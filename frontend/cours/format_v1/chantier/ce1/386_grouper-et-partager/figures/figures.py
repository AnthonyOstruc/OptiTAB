# -*- coding: utf-8 -*-
"""Figures « album » de la notion 386 « Grouper et partager » (CE1), refonte du 23/11.
Partager : les objets sont répartis dans les parts (sacs violets). Grouper : on remplit des groupes complets.
Ce qui ne remplit pas un groupe complet est le RESTE, à part dans un cadre rouge. Grands nombres : barres de dix."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}


def _larg_haut(n, taille, pl, numeros=False):
    w, h = taille_sac(taille)
    k = min(n, pl)
    rangs = -(-n // pl)
    return k * w + (k - 1) * 0.3, (0.45 if numeros else 0) + rangs * h + (rangs - 1) * (0.3 + (0.45 if numeros else 0))


def reste_box(x, y, r, montre=True):
    """Le reste : r objets dans un cadre rouge en pointillé, avec le mot « reste » dessous ; (x, y) = haut gauche."""
    if r == 0:
        return t(x, y - 0.35, "reste : 0", "a,text=otGreenDark", "west")
    pas = 0.4
    cols = min(r, 5)
    rangs = -(-r // 5)
    w, h = cols * pas + 0.2, rangs * pas + 0.2
    o = f"\\draw[red!70!black,line width=1.1pt,dash pattern=on 3pt off 2pt,rounded corners=4pt] ({x:.3f},{y - h:.3f}) rectangle ({x + w:.3f},{y:.3f});\n"
    for k in range(r):
        o += objet(x + 0.3 + (k % 5) * pas, y - 0.3 - (k // 5) * pas, "point", "", 0.13)
    if montre:
        o += t(x + w / 2, y - h - 0.08, f"reste {r}", "a,text=red!70!black", "north")
    return o


def S(n, taille, pl, reste=0, numeros=False, vert=None, calc=None, calc_col="otNavy", reste_txt=True):
    """n sacs de `taille` + le reste à droite (ou dessous si la ligne est pleine) ; vert : indice d’un sac en vert."""
    o = groupes(n, taille, 0, 0, pl, numeros=numeros)
    if vert is not None:
        w, h = taille_sac(taille)
        i, j = vert % pl, vert // pl
        cx = i * (w + 0.3) + w / 2
        cy = -(0.45 if numeros else 0) - j * (h + 0.3 + (0.45 if numeros else 0)) - h / 2
        o += f"\\draw[otGreenDark,line width=2.2pt,rounded corners=9pt] ({cx - w / 2 - 0.06:.3f},{cy - h / 2 - 0.06:.3f}) rectangle ({cx + w / 2 + 0.06:.3f},{cy + h / 2 + 0.06:.3f});\n"
    larg, haut = _larg_haut(n, taille, pl, numeros)
    yb = -haut
    if reste or reste_txt:
        o += reste_box(0, yb - 0.35, reste)
        yb -= 0.35 + (0.4 * -(-reste // 5) + 0.2 + 0.55 if reste else 0.6)
    if calc:
        o += t(max(larg, 3.0) / 2, yb - 0.25, calc, f"moy,text={calc_col}", "north")
    return tikz(o)


def dizaines(nb_barres, cubes, numeros=False, page=False, calc=None, calc_col="otNavy"):
    """Paquets de dix (barres) et unités (cubes) ; page=True : les cubes forment une page en plus (pointillé vert)."""
    o = ""
    for k in range(nb_barres):
        x = k * 0.42
        o += barre(x, 0)
        if numeros:
            o += t(x + 0.065, 1.45, str(k + 1), "petit,text=colG", "south")
    x0 = nb_barres * 0.42 + 0.3
    if cubes:
        g, w = groupe_cubes(cubes, x0, 0)
        o += g
        if page:
            o += f"\\draw[otGreenDark,line width=1.2pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] ({x0 - 0.12:.3f},-0.12) rectangle ({x0 + w + 0.12:.3f},1.42);\n"
            o += t(x0 + w / 2, -0.2, "1 page\\\\de plus", "petit,text=otGreenDark", "north")
        else:
            o += f"\\draw[red!70!black,line width=1.1pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] ({x0 - 0.12:.3f},-0.12) rectangle ({x0 + w + 0.12:.3f},0.85);\n"
            o += t(x0 + w / 2, -0.2, f"reste {cubes}", "a,text=red!70!black", "north")
    larg = x0 + (0.6 if cubes else 0)
    if calc:
        o += t(larg / 2, -1.15, calc, f"moy,text={calc_col}", "north")
    return tikz(o)


def sacs_barres(n, b, vert=None, calc=None, calc_col="otNavy"):
    """n sacs contenant chacun b barres de dix."""
    o, w, h = "", 0.42 * b + 0.3, 1.75
    for k in range(n):
        x = k * (w + 0.25)
        col = "otGreenDark" if vert == k else "colG"
        o += f"\\path[fill={col}!6,draw={col},line width={2.0 if vert == k else 1.0}pt,rounded corners=8pt] ({x:.3f},0) rectangle ({x + w:.3f},{h:.3f});\n"
        o += "".join(barre(x + 0.2 + j * 0.42, 0.22) for j in range(b))
    if calc:
        o += t((n * (w + 0.25) - 0.25) / 2, -0.2, calc, f"moy,text={calc_col}", "north")
    return tikz(o)


def carte_q(total_txt, question):
    return tikz(carte(3.3, 0, total_txt, 6.6, 1.0, "otNavy", "a,text=otNavy", 7) + t(3.3, -0.7, question, "a,text=colG", "north"))


def verif_carte(txt):
    """« a × b + r = N » écrit en deux lignes : a × b = P, puis P + r = N."""
    g, n = txt.split(" = ")
    ab, r = g.split(" + ")
    a, b = (int(v) for v in ab.split(" × "))
    lignes = f"{a} × {b} = {a * b}\\\\{a * b} + {r} = {n}"
    return tikz(carte(3.0, 0, lignes, 5.0, 1.5, "otGreenDark", "moy,text=otGreenDark,align=center", 10, epais=1.3)
                + t(3.0, -1.0, "tous les objets sont comptés", "a,text=otNavy", "north"))


# ====================================================================== cours (exemples : 20 / 4 ; 17 en groupes de 5 ; 35 / 10 — absents des exercices)
FIGURES["c_partager"] = S(4, 5, 2, calc="20 partagés en 4 : 5 chacun")
FIGURES["c_grouper"] = S(4, 5, 2, numeros=True, calc="20 en groupes de 5 : 4 groupes")
FIGURES["c_reste"] = S(3, 5, 3, reste=2, calc="17 = 3 × 5 + 2")
FIGURES["c_reste_part"] = S(3, 5, 3, reste=2, calc="3 groupes complets, reste 2", calc_col="otGreenDark")
FIGURES["c_dix"] = dizaines(3, 5, calc="35 : 3 paquets de 10, reste 5")
FIGURES["c_page"] = dizaines(3, 5, page=True, calc="toutes rangées : 4 pages", calc_col="otGreenDark")
FIGURES["c_verifier"] = verif_carte("3 × 5 + 2 = 17")
FIGURES["c_question"] = tikz(carte(1.85, 0, "une part ?", 3.7, 0.95, "colG", "moy,text=colG", 6) + t(1.85, -0.65, "partager", "a,text=otNavy", "north")
                             + carte(5.75, 0, "combien\\\\de groupes ?", 3.5, 1.3, "colG", "a,text=colG", 6) + t(5.75, -0.85, "grouper", "a,text=otNavy", "north"))
FIGURES["c_table"] = tikz(table_sauts(5, 4) + t(1.4, -1.0, "dans 17, il y a 3 fois 5", "moy,text=otNavy", "north"))
FIGURES["c_erreur"] = tikz(faux_vrai("4", "3", legende_f="4 × 5 = 20 :\\\\trop !", legende_v="3 × 5 = 15,\\\\reste 2"))


# ====================================================================== série générale
def serie(k, en, q1_txt, q2, q3, q4, q5):
    FIGURES[f"en{k}"] = en
    FIGURES[f"ex{k}_q1"] = q1_txt
    FIGURES[f"ex{k}_q2"] = q2
    FIGURES[f"ex{k}_q3"] = q3
    FIGURES[f"ex{k}_q4"] = q4
    FIGURES[f"ex{k}_q5"] = q5


serie(1, carte_q("36 cartes pour 4 enfants", "partager"), carte_q("36 cartes pour 4 enfants", "on cherche : une part"),
      S(4, 9, 2, reste_txt=False, calc="9 × 4 = 36"), S(4, 9, 2, calc="reste 0"), S(4, 9, 2, vert=0, reste_txt=False, calc="9 cartes par enfant", calc_col="otGreenDark"),
      verif_carte("9 × 4 + 0 = 36"))
serie(2, carte_q("54 enfants, équipes de 6", "grouper"), carte_q("54 enfants, équipes de 6", "on cherche : le nombre de groupes"),
      S(9, 6, 3, reste_txt=False, calc="9 × 6 = 54"), S(9, 6, 3, calc="reste 0"), S(9, 6, 3, numeros=True, reste_txt=False, calc="9 équipes", calc_col="otGreenDark"),
      verif_carte("9 × 6 + 0 = 54"))
serie(3, carte_q("80 perles en 10 parts", "partager"), carte_q("80 perles en 10 parts", "on cherche : une part"),
      S(10, 8, 3, reste_txt=False, calc="8 × 10 = 80"), S(10, 8, 3, calc="reste 0"), S(10, 8, 3, vert=0, reste_txt=False, calc="8 perles par part", calc_col="otGreenDark"),
      verif_carte("8 × 10 + 0 = 80"))
serie(4, carte_q("120 cartes, paquets de 10", "grouper"), carte_q("120 cartes, paquets de 10", "on cherche : le nombre de groupes"),
      dizaines(12, 0, calc="12 × 10 = 120"), dizaines(12, 0, calc="reste 0"), dizaines(12, 0, numeros=True, calc="12 paquets", calc_col="otGreenDark"),
      verif_carte("12 × 10 + 0 = 120"))
serie(5, carte_q("25 photos, pages de 10", "grouper"), carte_q("25 photos, pages de 10", "on cherche : le nombre de pages"),
      dizaines(2, 5, calc="2 × 10 = 20"), dizaines(2, 5, calc="reste 5"), dizaines(2, 5, page=True, calc="3 pages", calc_col="otGreenDark"),
      verif_carte("2 × 10 + 5 = 25"))
serie(6, carte_q("41 œufs, boîtes de 6", "grouper"), carte_q("41 œufs, boîtes de 6", "on cherche : le nombre de boîtes"),
      S(6, 6, 3, reste=5, calc="6 × 6 = 36"), S(6, 6, 3, reste=5, calc="41 − 36 = 5"), S(6, 6, 3, reste=5, numeros=True, calc="6 boîtes complètes", calc_col="otGreenDark"),
      verif_carte("6 × 6 + 5 = 41"))
serie(7, carte_q("150 cartes pour 5 groupes", "partager"), carte_q("150 cartes pour 5 groupes", "on cherche : une part"),
      sacs_barres(5, 3, calc="30 × 5 = 150"), sacs_barres(5, 3, calc="reste 0"), sacs_barres(5, 3, vert=0, calc="30 cartes par groupe", calc_col="otGreenDark"),
      verif_carte("30 × 5 + 0 = 150"))
serie(8, carte_q("189 images, pages de 10", "grouper"), carte_q("189 images, pages de 10", "on cherche : le nombre de pages"),
      dizaines(18, 9, calc="18 × 10 = 180"), dizaines(18, 9, calc="189 − 180 = 9"), dizaines(18, 9, page=True, calc="19 pages", calc_col="otGreenDark"),
      verif_carte("18 × 10 + 9 = 189"))
serie(9, tikz(bulle(3.0, 1.0, "75 œufs :\\\\il faut 13 boîtes de 6.", w=5.8, h=1.4) + t(-0.15, -0.3, "Noé", "aG", "north")),
      carte_q("75 œufs, boîtes de 6", "on cherche : le nombre de boîtes"),
      S(12, 6, 4, reste=3, calc="12 × 6 = 72"), S(12, 6, 4, reste=3, calc="75 − 72 = 3"),
      S(12, 6, 4, reste=3, numeros=True, calc="12 boîtes, pas 13", calc_col="otGreenDark"), verif_carte("12 × 6 + 3 = 75"))
serie(10, carte_q("27 billes dans 4 sachets", "partager"), carte_q("27 billes dans 4 sachets", "on cherche : une part"),
      S(4, 6, 4, reste=3, calc="6 × 4 = 24"), S(4, 6, 4, reste=3, calc="27 − 24 = 3"), S(4, 6, 4, reste=3, vert=0, calc="6 billes par sachet", calc_col="otGreenDark"),
      verif_carte("6 × 4 + 3 = 27"))
