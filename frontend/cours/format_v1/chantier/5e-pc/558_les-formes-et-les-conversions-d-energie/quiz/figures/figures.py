# -*- coding: utf-8 -*-
r"""Figures du quiz « Les formes et les conversions d'énergie » (physique-chimie 5e, notion 558).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils repris du cours (../../figures/figures.py) : diagramme énergétique diag() (flèche entrante au-dessus, sortantes
au-dessous, une couleur par forme d'énergie : COUL), chaîne chaine_v(), barres de puissance barres_p(), cartes,
tableaux, petits dessins (ampoule, soleil, panneau solaire, radiateur, thermomètre).
Rigueur : chaque diagramme est construit à partir de son relevé (DIAGS : convertisseur, énergies reçues, énergies
fournies avec leur statut) relu par verif_quiz.py ; puissances rangées et rapports calculés depuis PUISS_B4 et
REFUGE ; thermomètres des bouteilles tracés depuis leurs températures (T_B2). Énoncés et contexte : pas de vert,
pas la réponse.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig558_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
tikz, lab, rep, carte, tableau_fig, hauteur_tableau = _c.tikz, _c.lab, _c.rep, _c.carte, _c.tableau_fig, _c.hauteur_tableau


def tableau_bilan(lignes, largeurs, bilan):
    """Tableau puis phrase-bilan placée sous sa dernière ligne (jamais dessus)."""
    return tikz(tableau_fig(lignes, largeurs), lab(sum(largeurs) / 2, -hauteur_tableau(lignes) - 0.2, bilan, LV, "north"))
diag, chaine_v, barres_p, COUL = _c.diag, _c.chaine_v, _c.barres_p, _c.COUL
soleil_, panneau_solaire, radiateur, thermometre, flamme_ = _c.soleil_, _c.panneau_solaire, _c.radiateur, _c.thermometre, _c.flamme_
LV = "leg,text=otGreenDark"
L, LR, LG, LN = "leg", "legR", "legG", "legN"


def avec(fig, *extra):
    """Ajoute des éléments à la fin d'une figure déjà fermée par \\end{tikzpicture}."""
    return fig.replace("\\end{tikzpicture}", "".join(extra) + "\\end{tikzpicture}")


def fmt(v):
    """Nombre décimal français pour LaTeX : 1,5 ; 2~200."""
    if abs(v - round(v)) < 1e-9:
        return f"{int(round(v)):,}".replace(",", "~")
    return f"{v:.1f}".replace(".", "{,}")


# ---------------------------------------------------------------- relevé des diagrammes (relu par la vérification)
DIAGS = {
    "a4": ("perceuse", ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")]),
    "a5": ("grille-pain", ["électrique"], [("thermique", "utile"), ("lumineuse", "perdue")]),
    "b5_paul": ("radiateur", ["électrique"], [("thermique", "perdue")]),
    "b5": ("radiateur", ["électrique"], [("thermique", "utile")]),
    "x3": ("pompe", ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")]),
    "x5": ("poche noire", ["lumineuse"], [("thermique", "l’eau chauffe")]),
}


def diag_(cle, **kw):
    conv, e, s = DIAGS[cle]
    return diag(conv, e, s, **kw)


# ---------------------------------------------------------------- petits dessins
def sol(x0, x1, y):
    return f"\\draw[otInk!60,line width=0.8pt] ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f});\n"


def quille(x, y, h=0.9):
    return (f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({x:.2f},{y + 0.62 * h:.2f}) circle ({0.12 * h:.2f});\n"
            f"\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] ({x - 0.07 * h:.2f},{y + 0.5 * h:.2f}) .. controls ({x - 0.3 * h:.2f},{y + 0.3 * h:.2f}) "
            f"and ({x - 0.2 * h:.2f},{y:.2f}) .. ({x - 0.08 * h:.2f},{y:.2f}) -- ({x + 0.08 * h:.2f},{y:.2f}) .. controls ({x + 0.2 * h:.2f},{y:.2f}) "
            f"and ({x + 0.3 * h:.2f},{y + 0.3 * h:.2f}) .. ({x + 0.07 * h:.2f},{y + 0.5 * h:.2f}) -- cycle;\n"
            f"\\draw[red!70!black,line width=1.2pt] ({x - 0.1 * h:.2f},{y + 0.45 * h:.2f}) -- ({x + 0.1 * h:.2f},{y + 0.45 * h:.2f});\n")


def bowling(corr=False):
    s = sol(-0.3, 5.6, 0.0)
    s += "\\filldraw[fill=otNavy!80,draw=otInk!85,line width=0.7pt] (1.2,0.38) circle (0.38);\n"
    s += "".join(f"\\fill[white] ({1.2 + dx:.2f},{0.5 + dy:.2f}) circle (0.045);\n" for dx, dy in ((0.0, 0.1), (-0.12, 0.0), (0.1, -0.02)))
    s += "".join(f"\\draw[otInk!55,line width=0.7pt] ({0.0:.2f},{y:.2f}) -- ({0.6:.2f},{y:.2f});\n" for y in (0.2, 0.38, 0.56))
    s += f"\\draw[otInk!75,line width=1.2pt,-{{Stealth[length=2.6mm]}}] (1.7,0.38) -- (2.7,0.38);\n" + lab(2.5, 0.95, "sens du mouvement", "legP", "south")
    s += "".join(quille(x, 0.0) for x in (4.0, 4.45, 4.9))
    s += lab(1.2, -0.12, "boule lancée", L, "north") + lab(4.45, -0.12, "quilles", L, "north")
    if corr:
        s += lab(2.6, -0.75, "la boule roule : elle possède\\\\de l’énergie de mouvement", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = bowling()
FIGURES["a1_corrige"] = bowling(True)
A2_V = {"en haut de la pente": 0.55, "en bas de la pente": 1.5}       # longueur des flèches de vitesse (cm)


def planche_(x, y, ang):
    s = f"\\begin{{scope}}[shift={{({x:.2f},{y:.2f})}},rotate={ang:.1f}]\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!80,line width=0.6pt,rounded corners=2pt] (-0.45,0.12) rectangle (0.45,0.22);\n"
    s += "".join(f"\\filldraw[fill=otInk!70,draw=otInk!85] ({dx:.2f},0.06) circle (0.06);\n" for dx in (-0.3, 0.3))
    return s + "\\end{scope}\n"


def skate(corr=False):
    ang = -25.0
    t = math.tan(math.radians(ang))
    s = f"\\draw[otInk!60,line width=0.8pt] (0,0) -- (5.0,{5.0 * t:.3f}) -- (6.3,{5.0 * t:.3f});\n"
    s += f"\\fill[otInk!6] (0,0) -- (5.0,{5.0 * t:.3f}) -- (5.0,{5.0 * t - 0.25:.3f}) -- (0,{5.0 * t - 0.25:.3f}) -- cycle;\n"
    for (nom, v), xp in zip(A2_V.items(), (0.9, 4.0)):
        yp = xp * t
        s += planche_(xp, yp, ang)
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        x0, y0 = xp + 0.55 * ux, yp + 0.55 * uy + 0.42
        s += f"\\draw[otNavy,line width=1.1pt,-{{Stealth[length=2.4mm]}}] ({x0:.2f},{y0:.2f}) -- ({x0 + v * ux:.2f},{y0 + v * uy:.2f});\n"
        s += lab(xp - 0.1, yp + 0.75, nom, L, "south")
    s += lab(3.0, -2.65, "flèches : vitesse de la planche", LN, "north")
    if corr:
        s += lab(3.0, -3.15, "en bas, la planche va plus vite :\\\\son énergie de mouvement est plus grande", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = skate()
FIGURES["a2_corrige"] = skate(True)


def arbre(x, y, k=1.0):
    return (f"\\filldraw[fill=brown!55,draw=otInk!70,line width=0.5pt] ({x - 0.07 * k:.2f},{y:.2f}) rectangle ({x + 0.07 * k:.2f},{y + 0.45 * k:.2f});\n"
            f"\\filldraw[fill=olive!55,draw=otInk!70,line width=0.5pt] ({x:.2f},{y + 0.75 * k:.2f}) circle ({0.36 * k:.2f});\n")


def wagonnet(x, y):
    s = f"\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.6pt] ({x - 0.55:.2f},{y + 0.18:.2f}) -- ({x + 0.55:.2f},{y + 0.18:.2f}) -- ({x + 0.65:.2f},{y + 0.7:.2f}) -- ({x - 0.65:.2f},{y + 0.7:.2f}) -- cycle;\n"
    s += "".join(f"\\filldraw[fill=otInk!60,draw=otInk!85] ({x + dx:.2f},{y + 0.12:.2f}) circle (0.1);\n" for dx in (-0.35, 0.35))
    s += "".join(f"\\filldraw[fill=yellow!45!otInk!40,draw=otInk!70,line width=0.4pt] ({x + dx:.2f},{y + 0.78:.2f}) circle (0.14);\n" for dx in (-0.3, 0.0, 0.3))
    return s + sol(x - 1.0, x + 1.0, y)


def mer(x, y):
    s = f"\\fill[cyan!20] ({x - 1.1:.2f},{y:.2f}) rectangle ({x + 1.1:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[blue!55!black,line width=0.7pt] ({x - 1.1:.2f},{y + 0.7:.2f}) " + " ".join(
        f"-- ({x - 1.1 + 0.11 * i:.2f},{y + 0.7 + 0.05 * math.sin(i * 1.3):.2f})" for i in range(1, 21)) + ";\n"
    s += f"\\draw[otInk!70,line width=0.9pt,{{Stealth[length=2mm]}}-{{Stealth[length=2mm]}}] ({x + 0.85:.2f},{y + 0.85:.2f}) -- ({x + 0.85:.2f},{y + 1.5:.2f});\n"
    return s + lab(x + 0.7, y + 1.18, "monte et\\\\descend", "legP", "east")


def bouteille_gaz(x, y):
    s = f"\\filldraw[fill=otOrange!45,draw=otInk!80,line width=0.7pt,rounded corners=6pt] ({x - 0.4:.2f},{y:.2f}) rectangle ({x + 0.4:.2f},{y + 1.15:.2f});\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!80,line width=0.6pt] ({x - 0.12:.2f},{y + 1.15:.2f}) rectangle ({x + 0.12:.2f},{y + 1.35:.2f});\n"
    return s + lab(x, y + 0.55, "gaz", "legP", "center")


A3_TUILES = [(lambda: "".join(arbre(0.6 + 0.65 * i, 0.3, 0.9) for i in range(3)), "bois d’une forêt\\\\bien gérée"),
             (lambda: wagonnet(1.3, 0.3), "uranium\\\\extrait d’une mine"),
             (lambda: mer(1.3, 0.25), "marées"),
             (lambda: bouteille_gaz(1.3, 0.25), "gaz naturel")]


def sources_a3():
    s = ""
    for k, (f, txt) in enumerate(A3_TUILES):
        x0, y0 = 2.9 * (k % 2), -3.0 * (k // 2)
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + f() + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + 2.6:.2f},{y0 + 2.0:.2f});\n" + lab(x0 + 1.3, y0 - 0.08, txt, L, "north")
    return tikz(s)


FIGURES["a3_enonce"] = sources_a3()
A3_TABLE = [("le bois", "renouvelable", "les arbres\\\\repoussent"), ("l’uranium", "non\\\\renouvelable", "stock\\\\limité"),
            ("les marées", "renouvelable", "chaque jour\\\\à nouveau"), ("le gaz\\\\naturel", "non\\\\renouvelable", "stock\\\\limité")]
FIGURES["a3_corrige"] = tableau_bilan([["source", "elle est…", "pourquoi ?"]] + [[a, b, c] for a, b, c in A3_TABLE], [1.9, 2.5, 2.3],
                                      "renouvelable : se reconstitue vite ;\\\\non renouvelable : stock limité")


def diag_numerote(cle):
    """Diagramme de l'énoncé : énergies numérotées 1 (reçue), 2 et 3 (fournies), statut écrit, forme cachée."""
    conv, e, s = DIAGS[cle]
    f = diag(conv, e, s, inconnues=True)
    f = f.replace("{énergie A}", "{énergie 1}")
    for i, (forme, st) in enumerate(s):
        f = f.replace(f"{{énergie {chr(66 + i)}}}", f"{{énergie {i + 2}\\\\({st})}}")
    return f


FIGURES["a4_enonce"] = diag_numerote("a4")
FIGURES["a4_corrige"] = avec(diag_("a4"), lab(0, -2.8, "énergie 2 : de mouvement (utile) ;\\\\le foret tourne", LV, "north"))


def grille_pain(corr=False):
    s = "\\filldraw[fill=otInk!15,draw=otInk!80,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (2.6,1.4);\n"
    for x in (0.7, 1.9):
        s += f"\\filldraw[fill=brown!35!yellow!60,draw=brown!70!black,line width=0.6pt,rounded corners=3pt] ({x - 0.35:.2f},1.0) rectangle ({x + 0.35:.2f},1.85);\n"
        s += f"\\draw[otInk!80,line width=1.2pt] ({x - 0.42:.2f},1.4) -- ({x + 0.42:.2f},1.4);\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!80,line width=0.6pt] (2.6,0.75) rectangle (2.85,0.9);\n"
    s += "\\draw[otInk!75,line width=1pt] (0.3,0.0) .. controls (-0.4,-0.2) and (-0.6,0.3) .. (-0.9,0.2);\n"
    s += rep(2.72, 0.83, 3.4, 1.2, "manette", "west") + rep(-0.6, 0.22, -0.9, 0.7, "prise", "east")
    if corr:
        s += "".join(f"\\draw[red!75!black,line width=0.8pt] ({x:.2f},0.3) -- ({x:.2f},1.05);\n" for x in (0.25, 1.15, 1.45, 2.35))
        s += rep(0.25, 0.5, -0.5, 1.4, "fils\\\\rougeoyants", "east", LR)
    return s


FIGURES["a5_enonce"] = tikz(grille_pain())
FIGURES["a5_corrige"] = avec(diag_("a5", w=2.8), lab(0, -2.8, "thermique : utile (griller le pain) ;\\\\lumineuse : perdue (fils rougeoyants)", LV, "north"))


# ====================================================================== quiz 2 : chaînes, rayonnement, puissance, erreurs
def bateau():
    s = "\\fill[cyan!18] (-0.6,-0.35) rectangle (4.4,0.05);\n"
    s += "\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] (0,0.35) -- (3.2,0.35) -- (2.8,-0.15) -- (0.3,-0.15) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.9pt] (1.6,0.35) -- (1.6,0.75);\n"
    s += "\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.7pt] (0.8,0.75) -- (2.5,0.75) -- (2.7,1.05) -- (1.0,1.05) -- cycle;\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!75,line width=0.6pt] (0.4,0.0) rectangle (0.75,0.3);\n"
    s += "\\draw[otInk!75,line width=0.8pt] (0.4,0.1) -- (-0.15,0.1);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.5pt] (-0.2,0.1) ellipse (0.06 and 0.22);\n"
    s += soleil_(3.7, 2.0, 0.28)
    s += rep(1.8, 1.05, 1.8, 1.6, "panneau solaire", "south") + rep(0.65, 0.05, 1.5, -0.75, "moteur", "north") + rep(-0.2, -0.1, -0.6, -0.75, "hélice", "north")
    return s


FIGURES["b1_enonce"] = tikz(bateau())
FIGURES["b1_corrige"] = avec(chaine_v(["panneau solaire", "moteur"], ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")]),
                             f"\\draw[{COUL['lumineuse']},line width=1.6pt,-{{Stealth[length=2.8mm]}}] (0,1.35) -- (0,0.45);\n",
                             lab(0, 1.4, "énergie lumineuse (Soleil)", L, "south").replace("[leg,", f"[leg,text={COUL['lumineuse']},"),
                             lab(0, -4.75, "le panneau fournit de l’énergie électrique,\\\\que reçoit le moteur", LV, "north"))
T_B2 = {"début": (22, 22), "après 1 h au soleil": (36, 27)}           # (bouteille noire, bouteille brillante) en °C
TMIN, TMAX = 10, 45


def bouteilles(etat):
    tn, tb = T_B2[etat]
    s = soleil_(2.1, 3.3, 0.3)
    for x in (0.9, 3.3):
        s += f"\\draw[orange!85!black,line width=0.9pt,-{{Stealth[length=2.2mm]}}] ({2.1 + (x - 2.1) * 0.3:.2f},2.85) -- ({x:.2f},1.85);\n"
    for (x, fill, nom), t in zip(((0.9, "otInk!85", "papier\\\\noir"), (3.3, "otInk!8", "papier\\\\d’aluminium")), (tn, tb)):
        s += f"\\filldraw[fill={fill},draw=otInk!80,line width=0.8pt,rounded corners=4pt] ({x - 0.35:.2f},0) rectangle ({x + 0.35:.2f},1.4);\n"
        s += f"\\filldraw[fill={fill},draw=otInk!80,line width=0.7pt] ({x - 0.13:.2f},1.4) rectangle ({x + 0.13:.2f},1.65);\n"
        s += thermometre(x + 0.72, 0.15, 1.4, (t - TMIN) / (TMAX - TMIN))
        s += lab(x + 0.9, 0.85, f"${t}$ °C", "legP", "west")
        s += lab(x, -0.12, nom, L, "north")
    return s + lab(2.1, -1.05, etat, LN, "north")


FIGURES["b2_enonce"] = tikz(bouteilles("début"))
FIGURES["b2_corrige"] = tikz(bouteilles("après 1 h au soleil"),
                             lab(2.1, -1.55, "la bouteille noire absorbe davantage la lumière :\\\\son eau chauffe plus", LV, "north"))
B3_KW = 1.5
FIGURES["b3_enonce"] = tikz(carte([("PLAQUE DE CUISSON", "legN"), ("$230$ V $\\sim$ $50$ Hz", "leg"), (f"${fmt(B3_KW)}$ kW", "legR")], larg=4.4))
FIGURES["b3_corrige"] = tikz(carte([("PLAQUE DE CUISSON", "legN"), ("$230$ V $\\sim$ $50$ Hz", "leg"), (f"${fmt(B3_KW)}$ kW", "legR")], larg=4.4),
                             lab(0, -0.2, f"$1$ kW $= 1~000$ W, donc\\\\${fmt(B3_KW)}$ kW $= {fmt(B3_KW)} \\times 1~000$ W $= {fmt(B3_KW * 1000)}$ W", LV, "north"))
PUISS_B4 = [("micro-ondes", 0.9, "kW"), ("radio", 15, "W"), ("lave-linge", 2.2, "kW"), ("réfrigérateur", 150, "W")]


def en_w(v, u):
    return v * 1000 if u == "kW" else v


B4_RANG = [n for n, v, u in sorted(PUISS_B4, key=lambda r: en_w(r[1], r[2]))]


def etiquettes_b4():
    s = ""
    for k, (n, v, u) in enumerate(PUISS_B4):
        x, y = 3.4 * (k % 2), -1.7 * (k // 2)
        s += carte([(n, "legN"), (f"${fmt(v)}$ {u}", "legR")], larg=3.1, h_l=0.55, x=x, y=y)
    return tikz(s)


FIGURES["b4_enonce"] = etiquettes_b4()
FIGURES["b4_corrige"] = avec(barres_p([(n, en_w(v, u)) for n, v, u in sorted(PUISS_B4, key=lambda r: en_w(r[1], r[2]))], 0.0016,
                                      "puissances en watts, de la plus petite à la plus grande"),
                             lab(2.0, -3.15, "on convertit d’abord en watts :\\\\$0{,}9$ kW $= 900$ W ; $2{,}2$ kW $= 2~200$ W", LV, "north"))
FIGURES["b5_enonce"] = avec(diag_("b5_paul"), lab(0, 2.45, "diagramme de Paul", LG, "south"))
FIGURES["b5_corrige"] = avec(diag_("b5"), lab(0, 2.45, "diagramme corrigé", LG, "south"),
                             lab(0, -2.8, "pour un radiateur, l’énergie thermique\\\\est l’énergie utile", LV, "north"))

# ====================================================================== épreuve : le refuge de montagne
REFUGE = {"pompe": (0.6, "kW"), "réfrigérateur": (120, "W"), "lampe LED": (5, "W")}
SOURCES_REFUGE = [("le Soleil", "panneaux solaires", True), ("le bois", "poêle", True), ("le gaz", "réchaud", False)]
X6_RAPPORT = en_w(*REFUGE["pompe"]) / en_w(*REFUGE["réfrigérateur"])
X7_LAMPES = {"halogène": 40, "LED": 5}


def chalet():
    s = sol(-0.4, 7.0, 0.0)
    s += "\\filldraw[fill=brown!25,draw=otInk!80,line width=0.8pt] (0.3,0) rectangle (2.9,1.5);\n"
    s += "\\filldraw[fill=brown!45,draw=otInk!80,line width=0.8pt] (0.0,1.5) -- (1.6,2.6) -- (3.2,1.5) -- cycle;\n"
    s += "\\filldraw[fill=blue!50!black!70,draw=otInk!80,line width=0.6pt] (0.55,1.72) -- (1.35,2.27) -- (1.75,2.0) -- (0.95,1.45) -- cycle;\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!80,line width=0.6pt] (2.4,1.9) rectangle (2.65,2.55);\n"
    s += "".join(f"\\draw[otInk!35,line width=0.8pt] ({2.52 + dx:.2f},2.65) .. controls ({2.62 + dx:.2f},2.85) and ({2.42 + dx:.2f},3.0) .. ({2.55 + dx:.2f},3.2);\n" for dx in (-0.08, 0.1))
    s += "\\filldraw[fill=white,draw=otInk!75,line width=0.6pt] (1.3,0) rectangle (1.9,0.95);\n"
    s += soleil_(-0.3, 2.4, 0.3)
    s += "\\draw[otInk!60,line width=0.8pt] (2.9,0) .. controls (4.3,0.0) and (4.6,1.25) .. (5.4,1.25) -- (7.0,1.25);\n"
    s += "\\filldraw[fill=cyan!25,draw=otInk!75,line width=0.7pt] (5.5,1.25) rectangle (6.3,1.95);\n"
    s += "\\draw[blue!55!black,line width=1.1pt] (3.25,0.4) -- (3.25,1.6) -- (5.5,1.6);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!80,line width=0.6pt] (3.0,0.0) rectangle (3.5,0.4);\n"
    s += rep(1.15, 1.95, 0.7, 3.55, "panneaux\\\\solaires", "south") + rep(2.52, 2.4, 3.2, 3.2, "cheminée\\\\du poêle", "west")
    s += rep(3.45, 0.3, 4.2, 2.1, "pompe", "south") + rep(5.9, 1.95, 5.9, 2.4, "réservoir", "south")
    return s


FIGURES["x_contexte"] = tikz(chalet(), "\\begin{scope}[shift={(3.3,-1.55)}]\n",
                             carte([("appareils électriques du refuge", "legN"), ("pompe : $0{,}6$ kW", "leg"), ("réfrigérateur : $120$ W", "leg"),
                                    ("lampes LED : $5$ W chacune", "leg")], larg=5.4, h_l=0.5, y=-1.0), "\\end{scope}\n")
FIGURES["x1_corrige"] = tikz("\\filldraw[fill=otInk!25,draw=otInk!80,line width=0.8pt,rounded corners=3pt] (-0.8,0) rectangle (0.8,1.5);\n"
                             "\\fill[otInk!80] (-0.55,0.15) rectangle (0.55,1.2);\n",
                             flamme_(0.0, 0.25, 0.85, 0.32),
                             "".join(f"\\draw[red!60,line width=0.8pt] ({x:.2f},1.65) .. controls ({x + 0.12:.2f},1.8) and ({x - 0.12:.2f},1.95) .. ({x:.2f},2.1);\n" for x in (-0.4, 0.0, 0.4)),
                             lab(1.0, 1.8, "la pièce\\\\se réchauffe", LR, "west"),
                             lab(0.0, -0.15, "le poêle à bois fournit\\\\de l’énergie thermique", LV, "north"))
FIGURES["x2_corrige"] = tableau_bilan([["source", "utilisée\\\\par…", "renouvelable ?"]] +
                                      [[a, b.replace(" ", "\\\\", 1), "oui" if c else "non"] for a, b, c in SOURCES_REFUGE], [1.9, 2.1, 2.8],
                                      "le gaz a un stock limité :\\\\toutes les sources ne sont\\\\pas renouvelables")
FIGURES["x3_corrige"] = avec(diag_("x3"), lab(0, -2.8, "la pompe reçoit de l’énergie électrique ;\\\\elle fournit surtout du mouvement (utile)", LV, "north"))
FIGURES["x4_corrige"] = avec(chaine_v(["panneaux solaires", "pompe"], ["électrique"], [("de mouvement", "utile"), ("thermique", "perdue")], w=3.5),
                             f"\\draw[{COUL['lumineuse']},line width=1.6pt,-{{Stealth[length=2.8mm]}}] (0,1.35) -- (0,0.45);\n",
                             lab(0, 1.4, "énergie lumineuse (Soleil)", L, "south").replace("[leg,", f"[leg,text={COUL['lumineuse']},"),
                             lab(0, -4.75, "Soleil, panneaux, pompe, eau qui monte :\\\\chaque maillon reçoit l’énergie\\\\fournie par le précédent", LV, "north"))
FIGURES["x5_corrige"] = avec(diag_("x5", w=2.8), lab(0, -2.85, "l’eau est chauffée par rayonnement : la poche\\\\sombre absorbe beaucoup de lumière", LV, "north"))
FIGURES["x6_corrige"] = avec(barres_p([("réfrigérateur", en_w(*REFUGE["réfrigérateur"])), ("pompe", en_w(*REFUGE["pompe"]))], 0.006,
                                      "puissances en watts"),
                             lab(2.0, -1.8, f"$0{{,}}6$ kW $= 600$ W ; $600 \\div 120 = {fmt(X6_RAPPORT)}$", LV, "north"))
FIGURES["x7_corrige"] = tableau_bilan([["", "halogène", "LED"], ["puissance", f"${X7_LAMPES['halogène']}$ W", f"${X7_LAMPES['LED']}$ W"],
                                       ["éclairage", "le même", "le même"], ["chaleur\\\\perdue", "beaucoup", "peu"]], [2.2, 2.2, 2.0],
                                      "plus puissante ne veut pas dire meilleure :\\\\la LED gaspille moins d’énergie")
FIGURES["x8_corrige"] = tableau_bilan([["source d’énergie", "convertisseur"], ["le Soleil", "les panneaux\\\\solaires"]], [3.2, 3.2],
                                      "le Soleil est la source ; les panneaux\\\\convertissent sa lumière en électricité")
