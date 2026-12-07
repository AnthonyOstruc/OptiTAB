# -*- coding: utf-8 -*-
r"""Figures du quiz « Décrire un mouvement » (physique-chimie 5e, notion 556).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils repris du cours (../../figures/figures.py) : chemin() (positions + trajectoire en pointillés), chrono_ligne(),
personnage, tableaux, cartes, barres de vitesses barres_v().
Rigueur : chaque trajectoire et chaque chronophotographie est tracée depuis sa liste de positions (TRAJ_A3, CHR_A4,
GOLF_A5, ARRIVEE) : verif_quiz.py recalcule la forme (droite, cercle, autre courbe) et l'évolution des écarts
(égaux, croissants, décroissants) ; vitesses converties et rangées depuis leurs relevés (B4, X6). Énoncés et contexte :
pas de vert, pas la réponse.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig556_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
tikz, lab, rep, carte, tableau_fig, hauteur_tableau = _c.tikz, _c.lab, _c.rep, _c.carte, _c.tableau_fig, _c.hauteur_tableau
personnage, chemin, barres_v = _c.personnage, _c.chemin, _c.barres_v
LV = "leg,text=otGreenDark"
L, LP, LN, LG, LR = "leg", "legP", "legN", "legG", "legR"
PC = _c.POINT_C


def fr(v):
    if abs(v - round(v)) < 1e-9:
        return f"{int(round(v)):,}".replace(",", "~")
    return f"{v:.2f}".rstrip("0").replace(".", "{,}")


def tableau_bilan(lignes, largeurs, bilan):
    return tikz(tableau_fig(lignes, largeurs), lab(sum(largeurs) / 2, -hauteur_tableau(lignes) - 0.2, bilan, LV, "north"))


def sol(x0, x1, y=0.0):
    return f"\\fill[otInk!12] ({x0:.2f},{y - 0.2:.2f}) rectangle ({x1:.2f},{y:.2f});\n\\draw[otInk!70,line width=0.7pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


def fleche_sens(pts, col=PC):
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return f"\\draw[{col},line width=0.8pt,-{{Stealth[length=2mm]}}] ({x2 + 0.08 * ux:.3f},{y2 + 0.08 * uy:.3f}) -- ({x2 + 0.4 * ux:.3f},{y2 + 0.4 * uy:.3f});\n"


def cycliste(x, haut):
    """Cycliste de profil, roulant vers la droite ; roues posées sur y = 0."""
    s = "".join(f"\\draw[otInk!80,line width=0.9pt] ({x + dx:.2f},0.3) circle (0.3);\n" for dx in (-0.45, 0.45))
    s += (f"\\draw[otInk!70,line width=1pt] ({x - 0.45:.2f},0.3) -- ({x - 0.05:.2f},0.3) -- ({x + 0.25:.2f},0.75) -- ({x - 0.15:.2f},0.75) -- cycle;\n"
          f"\\draw[otInk!70,line width=1pt] ({x + 0.45:.2f},0.3) -- ({x + 0.3:.2f},0.85) -- ({x + 0.2:.2f},0.95);\n")
    s += f"\\fill[{haut},rounded corners=2pt] ({x - 0.3:.2f},0.85) -- ({x - 0.05:.2f},0.85) -- ({x + 0.18:.2f},1.35) -- ({x - 0.05:.2f},1.45) -- cycle;\n"
    s += f"\\draw[{haut},line width=2.4pt,line cap=round] ({x + 0.05:.2f},1.3) -- ({x + 0.25:.2f},0.98);\n"
    s += f"\\draw[blue!45!black,line width=2.6pt,line cap=round] ({x - 0.15:.2f},0.85) -- ({x + 0.05:.2f},0.55) -- ({x - 0.02:.2f},0.35);\n"
    return s + f"\\fill[{_c.PEAU}] ({x + 0.02:.2f},1.6) circle (0.13);\n"


def barres(donnees, k, legende):
    """Barres horizontales de vitesses (km/h), valeurs écrites sans arrondi."""
    s = ""
    for i, (n, v) in enumerate(donnees):
        y = -0.62 * i
        s += lab(-0.12, y, n, "leg", "east")
        s += f"\\filldraw[fill=otNavy!30,draw=otNavy,line width=0.5pt] (0,{y - 0.17:.2f}) rectangle ({v * k:.3f},{y + 0.17:.2f});\n"
        s += lab(v * k + 0.1, y, f"${fr(v)}$ km/h", "leg", "west")
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0.3) -- (0,{-0.62 * (len(donnees) - 1) - 0.3:.2f});\n"
    s += lab(2.2, -0.62 * (len(donnees) - 1) - 0.45, legende, "legN", "north")
    return tikz(s)


# ====================================================================== quiz 1
def telecabine(corr=False):
    s = "\\fill[otInk!10] (0,0) -- (1.6,1.3) -- (2.4,0.9) -- (4.2,2.6) -- (6.0,0.8) -- (6.0,0) -- cycle;\n"
    s += "\\draw[otInk!60,line width=0.7pt] (0,0) -- (1.6,1.3) -- (2.4,0.9) -- (4.2,2.6) -- (6.0,0.8);\n"
    s += "\\draw[otInk!80,line width=0.8pt] (0.2,1.0) -- (5.0,3.4);\n"
    xc, yc = 2.6, 1.0 + 0.5 * 2.4
    s += f"\\draw[otInk!80,line width=0.8pt] ({xc:.2f},{yc:.2f}) -- ({xc:.2f},{yc - 0.45:.2f});\n"
    s += f"\\filldraw[fill=red!45,draw=otInk!80,line width=0.7pt,rounded corners=3pt] ({xc - 0.4:.2f},{yc - 1.15:.2f}) rectangle ({xc + 0.4:.2f},{yc - 0.45:.2f});\n"
    s += f"\\filldraw[fill=cyan!10,draw=otInk!60,line width=0.5pt] ({xc - 0.3:.2f},{yc - 0.85:.2f}) rectangle ({xc + 0.3:.2f},{yc - 0.55:.2f});\n"
    s += f"\\fill[{_c.PEAU}] ({xc:.2f},{yc - 0.68:.2f}) circle (0.09);\n"
    s += f"\\draw[otInk!55,line width=0.7pt,dashed,-{{Stealth[length=1.8mm]}}] ({xc + 0.6:.2f},{yc + 0.7:.2f}) -- ({xc + 1.6:.2f},{yc + 1.2:.2f});\n"
    s += lab(xc + 0.9, yc + 1.0, "la cabine monte", LP, "south east")
    s += rep(xc - 0.1, yc - 0.65, 0.9, 2.05, "Hugo, assis\\\\dans la cabine", "south") + rep(4.2, 2.6, 5.2, 2.0, "sommet", "west")
    s += lab(0.6, -0.12, "station", L, "north")
    if corr:
        s += lab(3.0, -0.65, "par rapport à son siège, Hugo est immobile ;\\\\par rapport au sol, il est en mouvement", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = telecabine()
FIGURES["a1_corrige"] = telecabine(True)


def escalator(corr=False):
    s = sol(-0.5, 1.2, 0.0) + sol(4.0, 6.0, 2.2)
    s += "\\draw[otInk!75,line width=1pt] (1.2,0.0) " + "".join(f"-- ({1.2 + 0.4 * k:.2f},{0.3 + 0.275 * k:.3f}) -- ({1.2 + 0.4 * (k + 1):.2f},{0.3 + 0.275 * k:.3f}) " for k in range(7)) + "-- (4.0,2.2);\n"
    s += "\\draw[otInk!50,line width=2pt] (1.0,0.9) -- (3.9,2.95);\n"
    s += personnage(2.6, 0.3 + 0.275 * 3, 1.3, "otNavy!55")
    s += "\\draw[otInk!55,line width=0.7pt,dashed,-{Stealth[length=1.8mm]}] (3.0,0.55) -- (4.0,1.25);\n" + lab(3.5, 0.75, "l’escalier\\\\monte", LP, "north west")
    s += rep(2.6, 2.4, 1.6, 3.1, "Maya, immobile\\\\sur sa marche", "south") + lab(0.35, -0.3, "rez-de-chaussée", LP, "north") + lab(5.0, 1.95, "étage", LP, "north")
    if corr:
        s += lab(2.8, -0.85, "par rapport au sol, la position de Maya change :\\\\elle est en mouvement ;\\\\par rapport à sa marche, elle est immobile", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = escalator()
FIGURES["a2_corrige"] = escalator(True)

# trajectoires de la question a3 : positions relevées (relues par la vérification)
TRAJ_A3 = [
    ("le tramway sur\\\\une avenue droite", [(0.3 + 0.45 * k, 0.6) for k in range(6)]),
    ("le siège\\\\du carrousel", [(1.5 + 0.55 * math.cos(math.radians(a)), 0.75 + 0.55 * math.sin(math.radians(a))) for a in range(-90, 260, 40)]),
    ("la balle de tennis\\\\lancée", [(0.3 + 0.4 * k, 0.25 + 0.75 * (0.4 * k) - 0.3 * (0.4 * k) ** 2) for k in range(7)]),
    ("la goutte qui tombe\\\\du robinet", [(1.5, 1.25 - 0.025 * ((k + 1) ** 2 - 1)) for k in range(6)]),
    ("le papillon\\\\qui vole", [(0.3 + 0.4 * k, 0.75 + 0.4 * math.sin(1.3 * k)) for k in range(7)]),
]


def robinet():
    return ("\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt] (0.9,1.45) rectangle (1.6,1.6);\n"
            "\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt] (1.4,1.45) rectangle (1.6,1.3);\n")


def vignettes(items, larg=3.0, haut=1.7, pas_x=3.3, pas_y=2.6, extra=None):
    s = ""
    n = len(items)
    for k, (t, pts) in enumerate(items):
        ligne, col = divmod(k, 2)
        x0 = pas_x * col if not (k == n - 1 and n % 2) else pas_x / 2
        y0 = -pas_y * ligne
        corps = chemin(pts) + fleche_sens(pts) + (extra[k] if extra else "")
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + corps + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + larg:.2f},{y0 + haut:.2f});\n" + lab(x0 + larg / 2, y0 - 0.08, f"{k + 1}. {t}", LP, "north")
    return s


FIGURES["a3_enonce"] = tikz(vignettes(TRAJ_A3, extra=["", "", "", robinet(), ""]),
                            lab(3.15, -6.2, "points : positions successives ; pointillés : trajectoire", LG, "north"))
FIGURES["a3_corrige"] = tableau_bilan([["mouvement", "trajectoire"]] + [[t.replace("\\\\", " ").replace(" sur une avenue droite", "").replace(" qui tombe du robinet", "")
                                                                          .replace(" du carrousel", "").replace(" lancée", "").replace(" qui vole", ""), ty]
                                                                         for (t, _), ty in zip(TRAJ_A3, ["rectiligne", "circulaire", "curviligne", "rectiligne", "curviligne"])],
                                      [3.4, 2.8], "$2$ trajectoires rectilignes :\\\\le tramway et la goutte")


# chronophotographies de la question a4 : positions (x, y) toutes les 0,5 s
def le_long(courbe, abscisses):
    return [courbe(s_) for s_ in abscisses]


CHR_A4 = {
    "la luge": [(0.2 + 0.05 * u, 1.3 - 0.022 * u) for u in (0, 2, 6, 12, 20, 30, 42)],
    "le palet\\\\de curling": [(0.2 + 0.05 * u, 0.7) for u in (0, 16, 28, 37, 43, 46, 47)],
    "le petit train\\\\du manège": [(1.5 + 0.6 * math.cos(math.radians(a)), 0.85 + 0.6 * math.sin(math.radians(a))) for a in range(90, -230, -45)],
    "le kayak sur\\\\la rivière": [(0.3 + 0.4 * k, 0.85 + 0.35 * math.sin(0.9 * k)) for k in range(7)],
}
A4_DROITE = {"la luge": "Rectiligne et accéléré.", "le palet\\\\de curling": "Rectiligne et ralenti.",
             "le petit train\\\\du manège": "Circulaire et uniforme.", "le kayak sur\\\\la rivière": "Curviligne et uniforme."}


def kayak_uniforme():
    """Repositionne les points du kayak à abscisse curviligne constante (mouvement uniforme)."""
    f = lambda t: (0.3 + 0.4 * t, 0.85 + 0.35 * math.sin(0.9 * t))
    fins = [f(i / 200) for i in range(0, 6 * 200 + 1)]
    long_ = [0.0]
    for (x1, y1), (x2, y2) in zip(fins, fins[1:]):
        long_.append(long_[-1] + math.hypot(x2 - x1, y2 - y1))
    pts, cible, j = [], 0.0, 0
    pas = long_[-1] / 6
    for k in range(7):
        cible = pas * k
        while j < len(long_) - 1 and long_[j] < cible:
            j += 1
        pts.append(fins[j])
    return pts


CHR_A4["le kayak sur\\\\la rivière"] = kayak_uniforme()
FIGURES["a4_enonce"] = tikz(vignettes(list(CHR_A4.items()), haut=1.8),
                            lab(3.15, -3.55, "une position toutes les $0{,}5$ s", LG, "north"))
FIGURES["a4_corrige"] = tableau_bilan([["objet", "trajectoire", "vitesse"]] +
                                      [[n, d.split(" et ")[0].lower(), {"accéléré.": "augmente", "ralenti.": "diminue", "uniforme.": "constante"}[d.split(" et ")[1]]]
                                       for n, d in A4_DROITE.items()], [2.6, 2.1, 2.2],
                                      "forme du chemin : trajectoire ;\\\\écarts entre les positions : vitesse")

GOLF_A5 = [0, 24, 42, 54, 60]                     # positions de la balle (cm), une image toutes les 0,2 s
K5 = 0.095


def golf(corr=False):
    s = "\\fill[otInk!6] (-0.3,0.25) rectangle (6.2,0.95);\n"
    s += chemin([(p * K5, 0.6) for p in GOLF_A5], trait=False).replace("circle (0.05)", "circle (0.09)").replace(f"\\fill[{PC}]", "\\filldraw[fill=white,draw=otInk!80,line width=0.6pt]")
    s += "\\fill[otInk!85] (6.0,0.6) circle (0.12);\n" + lab(6.18, 0.6, "trou", LP, "west")
    s += "\\draw[otInk!70,line width=0.6pt] (0,0) -- (5.7,0);\n"
    for c in range(0, 61, 10):
        s += f"\\draw[otInk!70,line width=0.5pt] ({c * K5:.3f},0) -- ({c * K5:.3f},-0.12);\n" + lab(c * K5, -0.14, f"{c}", LP, "north")
    for c in range(0, 61, 2):
        if c % 10:
            s += f"\\draw[otInk!55,line width=0.35pt] ({c * K5:.3f},0) -- ({c * K5:.3f},-0.06);\n"
    s += lab(5.95, -0.14, "cm", LP, "north west")
    s += lab(2.8, -0.6, "une image toutes les $0{,}2$ s", LG, "north")
    if corr:
        for a, b in zip(GOLF_A5, GOLF_A5[1:]):
            s += lab((a + b) / 2 * K5, 1.0, f"${b - a}$", LV, "south")
        s += lab(2.8, -1.1, "écarts : $24$, $18$, $12$, $6$ cm (chaque fois $6$ cm de moins) :\\\\trajectoire rectiligne, mouvement ralenti", LV, "north")
    return tikz(s)


FIGURES["a5_enonce"] = golf()
FIGURES["a5_corrige"] = golf(True)


# ====================================================================== quiz 2
RANDO = {"départ": (9, 0), "arrivée": (13, 0), "distance": 18}


def randonnee(corr=False):
    pts = [(0.3 + 0.5 * k, 0.4 + 0.5 * math.sin(0.8 * k) + 0.18 * k) for k in range(11)]
    s = f"\\draw[otInk!60,line width=1.1pt,dashed] " + " -- ".join(f"({x:.2f},{y:.2f})" for x, y in pts) + ";\n"
    s += f"\\filldraw[fill=otOrange!50,draw=otInk!80,line width=0.6pt] ({pts[0][0]:.2f},{pts[0][1]:.2f}) circle (0.12);\n\\filldraw[fill=red!45,draw=otInk!80,line width=0.6pt] ({pts[-1][0]:.2f},{pts[-1][1]:.2f}) circle (0.12);\n"
    s += lab(0.3, 0.2, "village", LP, "north") + lab(pts[-1][0], pts[-1][1] + 0.2, "refuge", LP, "south")
    s += lab(2.8, -0.45, f"départ : ${RANDO['départ'][0]}$ h $00$ ; arrivée : ${RANDO['arrivée'][0]}$ h $00$", L, "north")
    s += lab(2.8, -0.95, f"longueur du sentier : ${RANDO['distance']}$ km", L, "north")
    if corr:
        t = RANDO["arrivée"][0] - RANDO["départ"][0]
        s += lab(2.8, -1.55, f"durée : ${t}$ h ; $v = {RANDO['distance']} \\div {t} = {fr(RANDO['distance'] / t)}$ km/h", LV, "north")
    return tikz(s)


FIGURES["b1_enonce"] = randonnee()
FIGURES["b1_corrige"] = randonnee(True)
DRONE = (600, 60)                                  # mètres, secondes


def drone(corr=False):
    s = ""
    for x in (0.3, 4.8):
        s += f"\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt,rounded corners=2pt] ({x - 0.25:.2f},1.0) rectangle ({x + 0.25:.2f},1.18);\n"
        s += f"\\draw[otInk!80,line width=0.8pt] ({x - 0.45:.2f},1.25) -- ({x + 0.45:.2f},1.25) ({x - 0.3:.2f},1.18) -- ({x - 0.3:.2f},1.25) ({x + 0.3:.2f},1.18) -- ({x + 0.3:.2f},1.25);\n"
    s += "\\draw[otInk!55,line width=0.7pt,dashed,-{Stealth[length=1.8mm]}] (0.8,1.1) -- (4.3,1.1);\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0.3,0.55) -- (4.8,0.55);\n"
    s += lab(2.55, 0.5, f"${DRONE[0]}$ m", L, "north") + lab(0.3, 1.4, "départ", LP, "south") + lab(4.8, 1.4, "arrivée", LP, "south")
    s += lab(2.55, -0.15, "durée du vol : $1$ min", L, "north")
    if corr:
        s += lab(2.55, -0.7, f"$1$ min $= 60$ s ; $v = {DRONE[0]} \\div {DRONE[1]} = {fr(DRONE[0] / DRONE[1])}$ m/s", LV, "north")
    return tikz(s)


FIGURES["b2_enonce"] = drone()
FIGURES["b2_corrige"] = drone(True)
B3_KMH = 54


def ecran(v):
    s = "\\filldraw[fill=otInk!80,draw=otInk!90,line width=0.8pt,rounded corners=5pt] (0,0) rectangle (3.0,1.4);\n"
    s += "\\filldraw[fill=cyan!8,draw=otInk!50,line width=0.5pt,rounded corners=3pt] (0.25,0.25) rectangle (2.75,1.15);\n"
    return s + f"\\node[font=\\otRegular\\fontsize{{20}}{{22}}\\selectfont,text=otInk] at (1.15,0.7) {{{v}}};\n\\node[legP] at (2.2,0.62) {{km/h}};\n"


FIGURES["b3_enonce"] = tikz(ecran(B3_KMH), lab(1.5, -0.12, "compteur de la moto", L, "north"))
FIGURES["b3_corrige"] = tikz(ecran(B3_KMH), lab(1.5, -0.12, f"km/h $\\to$ m/s : on divise par $3{{,}}6$\\\\${B3_KMH} \\div 3{{,}}6 = {fr(B3_KMH / 3.6)}$ m/s", LV, "north"))
B4 = [("rollers", 5, "m/s"), ("cheval au galop", 50, "km/h"), ("balle de tennis", 40, "m/s"), ("trottinette", 20, "km/h")]


def kmh(v, u):
    return v * 3.6 if u == "m/s" else v


B4_RANG = [n for n, v, u in sorted(B4, key=lambda r: kmh(r[1], r[2]))]


def etiquettes_b4():
    s = ""
    for k, (n, v, u) in enumerate(B4):
        x, y = 3.4 * (k % 2), -1.7 * (k // 2)
        s += carte([(n, "legN"), (f"${fr(v)}$ {u}", "legR")], larg=3.1, h_l=0.55, x=x, y=y)
    return tikz(s)


FIGURES["b4_enonce"] = etiquettes_b4()
FIGURES["b4_corrige"] = barres([(n, kmh(v, u)) for n, v, u in sorted(B4, key=lambda r: kmh(r[1], r[2]))], k=0.03,
                                    legende="vitesses en km/h, rangées").replace(
    "\\end{tikzpicture}", lab(2.0, -2.75, "on convertit d’abord : $5$ m/s $= 18$ km/h ;\\\\$40$ m/s $= 144$ km/h", LV, "north") + "\\end{tikzpicture}")
B5 = (6, 20)                                        # km, min


def cahier(corr=False):
    s = carte([("cahier de Jade", "legN"), (f"trajet à vélo : ${B5[0]}$ km en ${B5[1]}$ min", "leg"),
               (f"$v = {B5[0]} \\div {B5[1]} = {fr(B5[0] / B5[1])}$ km/h", "legR")], larg=5.6, h_l=0.6)
    if corr:
        s += lab(0, -0.12, f"${B5[1]}$ min, c’est le tiers d’une heure ($3 \\times {B5[1]} = 60$) :\\\\en $1$ h, Jade parcourrait $3 \\times {B5[0]} = {3 * B5[0]}$ km ; $v = {3 * B5[0]}$ km/h", LV, "north")
    return tikz(s)


FIGURES["b5_enonce"] = cahier()
FIGURES["b5_corrige"] = cahier(True)

# ====================================================================== épreuve : la sortie au lac
SORTIE = {"départ": (14, 0), "arrivée": (14, 40), "distance": 8, "retour": (1, 15)}
ARRIVEE = [0, 5, 9, 12, 14, 15]                    # positions de Margaux (m), une image par seconde
X6 = [("joggeur", 3, "m/s"), ("Elio", 18, "km/h"), ("rollers", 6, "m/s")]
K_A = 0.36


def piste():
    pts = [(0.4 + 0.25 * k, 0.3 + 0.55 * math.sin(0.55 * k) + 0.06 * k) for k in range(19)]
    s = "\\fill[cyan!22] (5.75,1.0) ellipse (0.9 and 0.55);\n\\draw[blue!55!black,line width=0.6pt] (5.75,1.0) ellipse (0.9 and 0.55);\n"
    s += "\\filldraw[fill=otOrange!50,draw=otInk!80,line width=0.6pt] (0.15,0.15) rectangle (0.55,0.5);\n"
    s += "\\draw[otInk!60,line width=1.1pt,dashed] " + " -- ".join(f"({x:.2f},{y:.2f})" for x, y in pts) + ";\n"
    return s + lab(0.35, 0.05, "maison", LP, "north") + lab(5.85, 1.0, "lac", LP, "center"), pts


def arrivee(y0, corr=False):
    s = chemin([(p * K_A, y0 + 0.45) for p in ARRIVEE], trait=False)
    s += f"\\draw[otInk!70,line width=0.6pt] (0,{y0:.2f}) -- ({15 * K_A:.2f},{y0:.2f});\n"
    for m in range(0, 16):
        s += f"\\draw[otInk!70,line width={0.5 if m % 5 == 0 else 0.35}pt] ({m * K_A:.3f},{y0:.2f}) -- ({m * K_A:.3f},{y0 - (0.12 if m % 5 == 0 else 0.06):.2f});\n"
        if m % 5 == 0:
            s += lab(m * K_A, y0 - 0.14, f"{m} m", LP, "north")
    if corr:
        for a, b in zip(ARRIVEE, ARRIVEE[1:]):
            s += lab((a + b) / 2 * K_A, y0 + 0.55, f"${b - a}$", LV, "south")
    return s


def contexte():
    s, _ = piste()
    s += lab(2.9, -0.35, "la piste cyclable : $8$ km entre la maison et le lac", L, "north")
    s += "\\begin{scope}[shift={(0.2,-2.0)}]\n" + arrivee(0.0) + "\\end{scope}\n"
    s += lab(2.9, -2.6, "arrivée de Margaux au lac : une image par seconde", LG, "north")
    return tikz(s)


FIGURES["x_contexte"] = contexte()
FIGURES["x1_corrige"] = tikz(sol(-0.3, 5.5), cycliste(1.4, "otNavy!55"), cycliste(3.2, "red!55"),
                             "\\draw[otInk!55,line width=0.7pt,dashed,-{Stealth[length=1.8mm]}] (1.9,1.85) -- (3.6,1.85);\n",
                             lab(2.75, 1.95, "même vitesse, côte à côte", LP, "south"), lab(1.4, -0.3, "Elio", L, "north"), lab(3.2, -0.3, "Margaux", L, "north"),
                             lab(2.6, -0.85, "la distance entre eux ne change pas : par rapport\\\\à Elio, Margaux est immobile (par rapport au sol, non)", LV, "north"))
_p, _pts = piste()
FIGURES["x2_corrige"] = tikz(_p, lab(2.9, -0.35, "des virages irréguliers : ce n’est pas un cercle ;\\\\la trajectoire est curviligne", LV, "north"))
FIGURES["x3_corrige"] = tikz(arrivee(0.0, True), lab(2.7, -0.65, "écarts : $5$, $4$, $3$, $2$, $1$ m : de plus en plus petits ;\\\\le mouvement est ralenti", LV, "north"))
_t = SORTIE["arrivée"][1] - SORTIE["départ"][1]
FIGURES["x4_corrige"] = tableau_bilan([["distance", "durée"], [f"${SORTIE['distance']}$ km", f"${_t}$ min"], [f"${SORTIE['distance'] // 2}$ km", f"${_t // 2}$ min"],
                                       [f"${SORTIE['distance'] * 60 // _t}$ km", "$60$ min $= 1$ h"]], [3.0, 3.0],
                                      f"$v = {SORTIE['distance'] * 60 // _t}$ km/h : en une heure,\\\\ils parcourraient $12$ km")
FIGURES["x5_corrige"] = tikz(ecran(18), lab(1.5, -0.12, "km/h $\\to$ m/s : on divise par $3{,}6$\\\\$18 \\div 3{,}6 = 5$ m/s", LV, "north"))
FIGURES["x6_corrige"] = barres([(n, kmh(v, u)) for n, v, u in X6], k=0.15, legende="vitesses en km/h").replace(
    "\\end{tikzpicture}", lab(2.0, -2.15, "$3$ m/s $= 10{,}8$ km/h ; $6$ m/s $= 21{,}6$ km/h :\\\\on compare dans la même unité", LV, "north") + "\\end{tikzpicture}")
_tr = SORTIE["retour"][0] + SORTIE["retour"][1] / 60
FIGURES["x7_corrige"] = tableau_bilan([["étape", "calcul"], ["durée", f"$1$ h $15$ min $= {fr(_tr)}$ h"],
                                       ["vitesse", f"$v = {SORTIE['distance']} \\div {fr(_tr)} = {fr(SORTIE['distance'] / _tr)}$ km/h"]], [1.8, 4.6],
                                      "$15$ min, c’est un quart d’heure : $0{,}25$ h\\\\(et non $0{,}15$ h)")
FIGURES["x8_corrige"] = tikz(carte([("$v = d \\div t$", "legN"), ("$d$ en km et $t$ en h $\\to$ $v$ en km/h", "leg"), ("$d$ en m et $t$ en s $\\to$ $v$ en m/s", "leg")], larg=5.6, h_l=0.6),
                             lab(0, -0.12, "pour une vitesse en km/h, la durée\\\\doit d’abord être écrite en heures", LV, "north"))
