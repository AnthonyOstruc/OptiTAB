# -*- coding: utf-8 -*-
"""Figures « album » de la notion 390 « Longueurs : cm, m et km » (CE1), refonte du 23/11.
Règle graduée (on lit le départ et l’arrivée), bandes de 1 m = 100 cm, trajets avec leurs distances, objets à mesurer.
Résultat en vert."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "outils"))
from album_ce1 import *  # noqa: E402,F403

PREAMBULE_EXTRA = PREAMBULE_ALBUM
FIGURES = {}
U = 0.68


def R(texte=None, col="otNavy", y_txt=-1.7, **kw):
    o = regle(**kw)
    if texte:
        o += t(5 * U, y_txt, texte, f"moy,text={col}", "north")
    return tikz(o)


def metres(n, cm=0, x=0.0, y=0.0, w=1.9, vert=False, legende=True):
    """n bandes de 1 m (chacune « 100 cm ») puis un morceau de cm (proportionnel, au moins 0.5)."""
    o = ""
    col = "otGreenDark" if vert else "otNavy"
    for k in range(n):
        x0 = x + k * (w + 0.12)
        o += f"\\filldraw[fill=colD!18,draw={col},line width=1.0pt] ({x0:.3f},{y - 0.7:.3f}) rectangle ({x0 + w:.3f},{y:.3f});\n"
        o += t(x0 + w / 2, y - 0.35, "1 m", "a,text=otNavy")
        if legende:
            o += t(x0 + w / 2, y - 0.78, "100 cm", "petit,text=otNavy", "north")
    if cm:
        x0 = x + n * (w + 0.12)
        wc = max(0.55, w * cm / 100)
        o += f"\\filldraw[fill=colC!14,draw=colC,line width=1.0pt] ({x0:.3f},{y - 0.7:.3f}) rectangle ({x0 + wc:.3f},{y:.3f});\n"
        if wc < 1.3:
            o += t(x0 + wc + 0.12, y - 0.35, f"{cm} cm", "a,text=colC!80!black", "west")
        else:
            o += t(x0 + wc / 2, y - 0.78, f"{cm} cm", "petit,text=colC!80!black", "north")
    return o


def M(n, cm=0, texte=None, col="otGreenDark"):
    o = metres(n, cm)
    if texte:
        larg = n * 2.02 + (max(0.55, 1.9 * cm / 100) if cm else 0)
        o += t(max(larg, 4.0) / 2, -1.35, texte, f"moy,text={col}", "north")
    return tikz(o)


def deux_bandes(la, lb, na, nb_, vert_ecart=False, texte=None):
    """Bandes alignées à gauche (en cm), longueurs proportionnelles ; écart au bout de la plus courte."""
    w = 6.0
    k = w / max(la, lb)
    o = f"\\filldraw[fill=colD!18,draw=otNavy,line width=1.0pt] (0,-0.7) rectangle ({la * k:.3f},0);\n" + t(-0.12, -0.35, na, "a,text=otNavy", "east")
    o += t(la * k / 2, -0.35, f"{la} cm", "a,text=otNavy")
    o += f"\\filldraw[fill=colD!18,draw=otNavy,line width=1.0pt] (0,-1.7) rectangle ({lb * k:.3f},-1.0);\n" + t(-0.12, -1.35, nb_, "a,text=otNavy", "east")
    o += t(lb * k / 2, -1.35, f"{lb} cm", "a,text=otNavy")
    if vert_ecart:
        lo, hi = sorted((la, lb))
        yb = -1.7 if lb < la else -0.7
        o += f"\\draw[otGreenDark,line width=1.2pt,dash pattern=on 3pt off 2pt] ({lo * k:.3f},{yb:.3f}) rectangle ({hi * k:.3f},{yb + 0.7:.3f});\n"
        o += t((lo + hi) * k / 2, yb - 0.08, f"{hi - lo} cm", "a,text=otGreenDark", "north")
    if texte:
        for j, ligne in enumerate(texte if isinstance(texte, list) else [texte]):
            o += t(3.0, -2.35 - 0.62 * j, ligne, "moy,text=otGreenDark", "north")
    return tikz(o)


def objet_dessin(sorte, x, y):
    """Petits dessins : livre, porte, villes, trousse, cahier."""
    if sorte == "livre":
        return (f"\\filldraw[fill=colD!25,draw=otNavy,line width=1.0pt,rounded corners=1pt] ({x:.3f},{y:.3f}) rectangle ({x + 1.1:.3f},{y + 1.5:.3f});\n"
                f"\\draw[otNavy,line width=0.8pt] ({x + 0.15:.3f},{y:.3f}) -- ({x + 0.15:.3f},{y + 1.5:.3f});\n")
    if sorte == "porte":
        return (f"\\filldraw[fill=brown!25,draw=brown!60!black,line width=1.0pt] ({x:.3f},{y:.3f}) rectangle ({x + 1.0:.3f},{y + 2.1:.3f});\n"
                f"\\fill[brown!60!black] ({x + 0.8:.3f},{y + 1.0:.3f}) circle (0.06);\n")
    if sorte == "villes":
        o = ""
        for dx in (0.0, 2.4):
            o += (f"\\filldraw[fill=otOrange!25,draw=otOrange!70!black,line width=0.9pt] ({x + dx:.3f},{y:.3f}) rectangle ({x + dx + 0.6:.3f},{y + 0.6:.3f});\n"
                  f"\\filldraw[fill=red!40,draw=red!60!black,line width=0.9pt] ({x + dx - 0.08:.3f},{y + 0.6:.3f}) -- ({x + dx + 0.3:.3f},{y + 0.95:.3f}) -- ({x + dx + 0.68:.3f},{y + 0.6:.3f}) -- cycle;\n")
        return o + f"\\draw[otMuted,line width=1.4pt,dash pattern=on 4pt off 3pt] ({x + 0.7:.3f},{y + 0.3:.3f}) -- ({x + 2.3:.3f},{y + 0.3:.3f});\n"
    if sorte == "trousse":
        return f"\\filldraw[fill=colG!20,draw=colG,line width=1.0pt,rounded corners=6pt] ({x:.3f},{y:.3f}) rectangle ({x + 3.4:.3f},{y + 0.8:.3f});\n"
    return f"\\filldraw[fill=white,draw=otNavy,line width=1.0pt] ({x:.3f},{y:.3f}) rectangle ({x + 2.1:.3f},{y + 1.5:.3f});\n"


def O(sorte, unite, txt_unite, col="otGreenDark"):
    o = objet_dessin(sorte, 0, 0) + t(3.3 if sorte == "villes" else 2.6, 0.5 if sorte != "porte" else 1.0, unite, f"big,text={col}", "west")
    return tikz(o + t(1.5, -0.2, txt_unite, "a,text=otNavy", "north"))


def droite2(a, c, vert=True):
    b = a + c
    return tikz(droite_sauts(sorted((a, b)), [(a, b, f"+{c}" if c > 0 else f"−{-c}")], largeur=5.0, vertes=(b,) if vert else ()))


# ====================================================================== cours (exemples : 6 cm depuis 2, 4 m, 1 m 30 cm, 600 m — absents des exercices)
FIGURES["c_regle"] = R(seg=(0, 6), points={0: "A", 6: "B"}, texte="A au 0, B au 6 : 6 cm")
FIGURES["c_decale"] = R(seg=(2, 8), surligne=(2, 8), texte="de 2 à 8 : 8 − 2 = 6 cm")
FIGURES["c_metre"] = M(1, texte="1 m = 100 cm")
FIGURES["c_km"] = tikz("".join(f"\\filldraw[fill=colD!{12 + 6 * (k % 2)},draw=otNavy,line width=0.8pt] ({k * 0.6:.3f},-0.6) rectangle ({(k + 1) * 0.6:.3f},0);\n" for k in range(10))
                       + t(3.0, -0.7, "10 fois 100 m", "a,text=otNavy", "north") + t(3.0, 0.15, "1 km = 1\\,000 m", "moy,text=otGreenDark", "south"))
FIGURES["c_convertir"] = M(4, texte="4 m = 400 cm")
FIGURES["c_m_cm"] = M(1, 30, texte="1 m et 30 cm = 130 cm")
FIGURES["c_unites"] = tikz(objet_dessin("livre", 0, 0) + t(0.55, -0.15, "cm", "moy,text=otGreenDark", "north")
                           + objet_dessin("porte", 2.1, 0) + t(2.6, -0.15, "m", "moy,text=otGreenDark", "north")
                           + objet_dessin("villes", 4.2, 0.3) + t(5.5, -0.15, "km", "moy,text=otGreenDark", "north"))
FIGURES["c_trajet"] = tikz(trajet(["Maison", "Parc", "École"], ["250 m", "350 m"]) + t(3.0, -1.2, "250 + 350 = 600 m", "moy,text=otGreenDark", "north"))
FIGURES["c_comparer"] = deux_bandes(130, 95, "A", "B", True, "A est plus longue de 35 cm")
FIGURES["c_erreur"] = tikz(faux_vrai("8 cm", "6 cm", w=2.8, legende_f="lu au 8 sans\\\\regarder le départ", legende_v="de 2 à 8"))

# ====================================================================== 5137 : règle décalée
FIGURES["en1"] = R(seg=(1, 8))
FIGURES["ex1_q1"] = R(seg=(1, 8), texte="l’unité : le centimètre (cm)")
FIGURES["ex1_q2"] = R(seg=(1, 8), points={1: "départ"}, texte="départ : 1 cm")
FIGURES["ex1_q3"] = R(seg=(1, 8), points={8: "arrivée"}, texte="arrivée : 8 cm")
FIGURES["ex1_q4"] = R(seg=(1, 8), surligne=(1, 8), texte="8 − 1 = 7 cm", col="otGreenDark")
FIGURES["ex1_q5"] = tikz(faux_vrai("8 cm", "7 cm", w=2.8, legende_f="lu au 8 sans\\\\regarder le départ", legende_v="on part de 1"))

# ====================================================================== 5138 : des centimètres aux kilomètres
FIGURES["en2"] = cartes_calcul("1 m = ? cm", "1 km = ? m", w=3.8, st="moy")
FIGURES["ex2_q1"] = M(1, texte="1 m = 100 cm")
FIGURES["ex2_q2"] = FIGURES["c_km"].replace("10 fois 100 m", "10 fois 100 m")
FIGURES["ex2_q3"] = tikz(objet_dessin("cahier", 0, 0) + regle(4, 0.2, -0.3, 0.55, demi=False) + t(2.6, 0.75, "cm", "big,text=otGreenDark", "west"))
FIGURES["ex2_q4"] = M(2, texte="2 m = 200 cm")
FIGURES["ex2_q5"] = tikz(trajet(["A", "B"], ["1 km"], pas=5.0) + t(2.5, -1.2, "1 km = 1\\,000 m : même trajet", "moy,text=otGreenDark", "north"))

# ====================================================================== 5139 : tracer huit centimètres
FIGURES["en3"] = R(texte="tracer un segment de 8 cm")
FIGURES["ex3_q1"] = R(points={0: "A"}, texte="A en face du 0")
FIGURES["ex3_q2"] = R(points={0: "A", 8: "B"}, texte="B en face du 8")
FIGURES["ex3_q3"] = R(seg=(0, 8), points={0: "A", 8: "B"}, texte="un trait droit de A à B")
FIGURES["ex3_q4"] = R(seg=(0, 8), surligne=(0, 8), texte="contrôle : 8 cm", col="otGreenDark")
FIGURES["ex3_q5"] = tikz(regle(seg=(0, 8)) + "\\draw[colC,line width=2.2pt] (0,1.0) -- (3.4,1.0);\n"
                         + t(3.45, 1.0, "5 cm", "a,text=colC!80!black", "west") + t(6.8, 0.6, "8 cm", "a,text=otNavy", "west")
                         + t(3.4, -1.7, "8 − 5 = 3 cm de moins", "moy,text=otGreenDark", "north"))

# ====================================================================== 5140 : écrire tout en centimètres
FIGURES["en4"] = cartes_calcul("2 m", "1 m 47 cm", "3 m 5 cm", w=3.7, st="moy")
FIGURES["ex4_q1"] = M(2, texte="2 m = 200 cm")
FIGURES["ex4_q2"] = M(1, 47, texte="100 + 47 = 147 cm")
FIGURES["ex4_q3"] = M(3, texte="3 m = 300 cm")
FIGURES["ex4_q4"] = M(3, 5, texte="300 + 5 = 305 cm")
FIGURES["ex4_q5"] = tikz(faux_vrai("350 cm", "305 cm", w=3.8, ecart=0.6, legende_f="5 cm, pas 50 cm", legende_v="300 + 5"))

# ====================================================================== 5141 : comparer deux bandes
FIGURES["en5"] = tikz(t(0, 0, "A : 1 m et 8 cm", "moy,text=otNavy", "west") + t(0, -0.9, "B : 98 cm", "moy,text=otNavy", "west"))
FIGURES["ex5_q1"] = tikz(t(0, 0, "A : 1 m et 8 cm", "moy,text=otNavy", "west") + t(0, -0.9, "B : 98 cm", "moy,text=otNavy", "west")
                         + t(0, -1.8, "même unité pour comparer : le cm", "a,text=otGreenDark", "west"))
FIGURES["ex5_q2"] = M(1, 8, texte="100 + 8 = 108 cm")
FIGURES["ex5_q3"] = deux_bandes(108, 98, "A", "B", texte="A est la plus longue")
FIGURES["ex5_q4"] = deux_bandes(108, 98, "A", "B", True, "108 − 98 = 10 cm")
FIGURES["ex5_q5"] = deux_bandes(108, 98, "A", "B", True, ["débuts alignés :", "on mesure le bout"])

# ====================================================================== 5142 : entre deux graduations
FIGURES["en6"] = R(seg=(0, 6.5))
FIGURES["ex6_q1"] = R(seg=(0, 6.5), points={6: "6"}, texte="plus long que 6 cm")
FIGURES["ex6_q2"] = R(seg=(0, 6.5), points={7: "7"}, texte="plus court que 7 cm")
FIGURES["ex6_q3"] = R(seg=(0, 6.5), surligne=(6, 7), texte="6 cm < longueur < 7 cm", col="otGreenDark")
FIGURES["ex6_q4"] = R(seg=(0, 5), texte="5 cm : trop court", col="red!70!black")
FIGURES["ex6_q5"] = R(seg=(0, 6.5), surligne=(6, 7), texte="entre 6 cm et 7 cm", col="otGreenDark")

# ====================================================================== 5143 : couper une bande
FIGURES["en7"] = tikz(schema_barres(136, [48, 88], ["coupé", "reste"], cache=1, tout_nom="cm"))
FIGURES["ex7_q1"] = tikz(schema_barres(136, [48, 88], ["coupé", "reste"], cache=1, tout_nom="cm") + t(3.2, -2.55, "au départ : 136 cm", "moy,text=otNavy", "north"))
FIGURES["ex7_q2"] = tikz(schema_barres(136, [48, 88], ["coupé", "reste"], cache=1, tout_nom="cm")
                         + carte(3.2, -3.1, "136 − 48", 3.4, 0.95, "otNavy", "moy,text=otNavy", 7))
FIGURES["ex7_q3"] = droite2(136, -40)
FIGURES["ex7_q4"] = droite2(96, -8)
FIGURES["ex7_q5"] = tikz(addition_posee([48, 88]) + t(1.4, -3.78, "48 + 88 = 136", "moy,text=otGreenDark", "north"))

# ====================================================================== 5144 : passer par la mairie
ET_ = ["École", "Mairie", "Piscine"]
FIGURES["en8"] = tikz(trajet(ET_, ["450 m", "350 m"]))
FIGURES["ex8_q1"] = tikz(trajet(ET_, ["450 m", "350 m"]) + t(3.0, -1.2, "école → mairie → piscine", "moy,text=otNavy", "north"))
FIGURES["ex8_q2"] = tikz(trajet(ET_, ["450 m", "350 m"]) + t(3.0, -1.2, "400 + 300 = 700 m", "moy,text=otGreenDark", "north"))
FIGURES["ex8_q3"] = tikz(trajet(ET_, ["450 m", "350 m"]) + t(3.0, -1.2, "50 + 50 = 100 m", "moy,text=otGreenDark", "north"))
FIGURES["ex8_q4"] = tikz(trajet(ET_, ["450 m", "350 m"], vert=(0, 1)) + t(3.0, -1.2, "700 + 100 = 800 m", "moy,text=otGreenDark", "north"))
FIGURES["ex8_q5"] = tikz(schema_barres(1000, [800, 200], ["parcouru", "manque"], vert=1, tout_nom="m"))

# ====================================================================== 5145 : choisir une unité
FIGURES["en9"] = tikz(objet_dessin("livre", 0, 0) + objet_dessin("porte", 2.1, 0) + objet_dessin("villes", 4.2, 0.3))
FIGURES["ex9_q1"] = O("livre", "cm", "largeur du livre")
FIGURES["ex9_q2"] = O("porte", "m", "hauteur de la porte")
FIGURES["ex9_q3"] = O("villes", "km", "entre deux villes")
FIGURES["ex9_q4"] = tikz(objet_dessin("trousse", 1.9, 0.6) + carte(1.1, -0.6, "2 cm", 2.1, 0.85, "otMuted", "moy,text=otMuted", 4)
                         + carte(3.4, -0.6, "20 cm", 2.1, 0.85, "otGreenDark", "moy,text=otGreenDark", 12, epais=1.3)
                         + carte(5.7, -0.6, "2 m", 2.1, 0.85, "otMuted", "moy,text=otMuted", 4) + coche(3.4, -1.4))
FIGURES["ex9_q5"] = tikz(objet_dessin("livre", 0, 0) + regle(3, 0, -0.1, 0.5, demi=False) + t(2.2, 0.75, "je mesure avec la règle", "a,text=otNavy", "west"))

# ====================================================================== 6433 : mesurer avant de couper
FIGURES["en10"] = R(seg=(2, 9))
FIGURES["ex10_q1"] = R(seg=(2, 9), points={2: "départ", 9: "arrivée"}, texte="départ 2 cm, arrivée 9 cm")
FIGURES["ex10_q2"] = R(seg=(2, 9), surligne=(2, 9), texte="9 − 2 = 7 cm", col="otGreenDark")
FIGURES["ex10_q3"] = M(1, 25, texte="100 + 25 = 125 cm")
FIGURES["ex10_q4"] = tikz(schema_barres(125, [7, 118], ["coupé", "reste"], vert=1, tout_nom="cm"))
FIGURES["ex10_q5"] = tikz(addition_posee([118, 7]) + t(1.4, -3.78, "118 + 7 = 125", "moy,text=otGreenDark", "north"))
