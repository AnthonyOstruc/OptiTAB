# -*- coding: utf-8 -*-
r"""Figures du quiz « Les actions mécaniques » (physique-chimie 5e, notion 557).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils repris du cours (../../figures/figures.py) : diagramme objet-interactions doi() (trait plein = contact,
pointillés = à distance), aimants droits, personnage, livre, main, sol, trait de mouvement mvt() (pointillés fléchés :
sens du déplacement, jamais une action), tableaux, cartes.
Rigueur (niveau 5e) : on parle d'action mécanique, jamais de force ; aucune flèche ne représente une action ; chaque
diagramme est tracé depuis son relevé DOI (objet étudié, voisins, contact ou non) relu par verif_quiz.py ; actions des
vignettes (A3), effets (A4), pôles des aimants (B2) et métaux attirés (METAUX) relevés puis recalculés. Énoncés et
contexte : pas de vert, pas la réponse.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig557_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
tikz, lab, rep, carte, tableau_fig, hauteur_tableau = _c.tikz, _c.lab, _c.rep, _c.carte, _c.tableau_fig, _c.hauteur_tableau
doi, sol, mvt, aimant_barre, personnage, livre, main_ = _c.doi, _c.sol, _c.mvt, _c.aimant_barre, _c.personnage, _c.livre, _c.main_
PEAU = _c.PEAU
LV = "leg,text=otGreenDark"
L, LP, LN, LG, LR = "leg", "legP", "legN", "legG", "legR"


def interieur(fig):
    return fig.replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", "")


def avec(fig, *extra):
    return fig.replace("\\end{tikzpicture}", "".join(extra) + "\\end{tikzpicture}")


def tableau_bilan(lignes, largeurs, bilan):
    """Tableau puis phrase-bilan placée sous sa dernière ligne."""
    return tikz(tableau_fig(lignes, largeurs), lab(sum(largeurs) / 2, -hauteur_tableau(lignes) - 0.2, bilan, LV, "north"))


# ---------------------------------------------------------------- relevés (relus par la vérification)
DOI = {
    "b3": ("luge", {"neige": True, "air": True, "Tom": True, "Terre": False}),
    "b4_romane": ("cerf-volant", {"fil": True, "Terre": False}),
    "b4": ("cerf-volant", {"fil": True, "air": True, "Terre": False}),
    "x6": ("canard", {"air": True, "aimant": False, "eau": True, "Terre": False}),
    "x7": ("bassine", {"eau": True, "air": True, "table": True, "Terre": False}),
}
PLACES = [(-2.0, 0.9), (2.0, 0.9), (-2.0, -0.9), (2.0, -0.9)]


def doi_(cle, legende=True):
    centre, voisins = DOI[cle]
    places = PLACES if len(voisins) > 2 else [(-1.9, 0.9), (1.9, 0.9)]
    objets = {centre: (0.0, 0.0)}
    objets.update({v: p for v, p in zip(voisins, places)})
    return doi(objets, [(centre, v, c) for v, c in voisins.items()], legende=legende)


A3 = [("l’air soufflé", "le moulinet", True), ("la Terre", "la goutte de pluie", False), ("la pointe du compas", "la feuille", True),
      ("l’aimant", "l’agrafe en acier", False), ("l’eau de la piscine", "le matelas", True)]
A3_DISTANCE = sum(1 for *_, c in A3 if not c)
A4 = [("La main de Zoé sur la balançoire immobile", "met en mouvement"), ("La Terre sur la trottinette dans la descente", "augmente la vitesse"),
      ("Le bord de la piste sur la balle de mini-golf", "modifie la trajectoire"), ("Le dictionnaire posé sur le coussin", "déforme")]
B2 = ("NS", "SN")                                    # pôles des aimants, de gauche à droite
METAUX = {"fer": True, "aluminium": False, "acier": True, "cuivre": False, "nickel": True}


# ====================================================================== quiz 1
def boule(x, y, r):
    s = f"\\filldraw[fill=otInk!40,draw=otInk!85,line width=0.7pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    return s + "".join(f"\\draw[otInk!70,line width=0.5pt] ({x:.3f},{y:.3f}) ++({a}:{r:.3f}) arc[start angle={a},end angle={a + 70},radius={r:.3f}];\n"
                       for a in ()) + f"\\draw[otInk!70,line width=0.5pt] ({x - r:.3f},{y:.3f}) .. controls ({x - 0.3 * r:.3f},{y + 0.35 * r:.3f}) and ({x + 0.3 * r:.3f},{y + 0.35 * r:.3f}) .. ({x + r:.3f},{y:.3f});\n"


def petanque(corr=False):
    s = sol(-0.6, 5.0, 0.0) + personnage(0.0, 0.0, 1.5)
    s += boule(2.0, 0.38, 0.38)
    s += "\\filldraw[fill=brown!55!orange!60,draw=brown!60!black,line width=0.6pt] (2.445,0.13) circle (0.13);\n"
    s += mvt(0.55, 0.95, 1.55, 0.95) + lab(1.25, 1.05, "la boule arrive", LP, "south")
    s += mvt(2.75, 0.45, 3.95, 0.45) + lab(3.65, 0.55, "il se met à rouler", LP, "south")
    s += lab(0.0, -0.28, "Gaspard", L, "north") + rep(1.8, 0.05, 1.3, -0.28, "boule", "north") + rep(2.5, 0.03, 3.3, -0.28, "cochonnet", "north")
    if corr:
        s += lab(2.2, -0.95, "acteur : la boule, qui touche le cochonnet ;\\\\receveur : le cochonnet", LV, "north")
    return tikz(s)


FIGURES["a1_enonce"] = petanque()
FIGURES["a1_corrige"] = petanque(True)


def riviere(corr=False):
    s = "\\fill[cyan!20] (0,0) rectangle (5.6,1.0);\n"
    s += "\\draw[blue!55!black,line width=0.7pt] (0,1.0) " + " ".join(f"-- ({0.14 * i:.2f},{1.0 + 0.04 * math.sin(i * 1.1):.3f})" for i in range(1, 41)) + ";\n"
    s += "\\draw[otInk!60,line width=0.7pt] (0,0) -- (5.6,0);\n"
    s += mvt(0.4, 0.35, 1.6, 0.35) + mvt(3.4, 0.6, 4.6, 0.6) + mvt(1.9, 0.55, 3.0, 0.55)
    s += "\\filldraw[fill=otOrange!65,draw=brown!60!black,line width=0.6pt] (2.6,1.06) ellipse (0.36 and 0.11);\n"
    s += "\\draw[brown!60!black,line width=0.5pt] (2.28,1.06) -- (2.92,1.06);\n"
    s += mvt(3.1, 1.4, 4.3, 1.4) + rep(2.45, 1.13, 1.8, 1.6, "feuille", "east")
    s += lab(2.8, -0.12, "l’eau de la rivière coule", L, "north") + lab(2.8, -0.62, "pointillés fléchés : sens du mouvement", LG, "north")
    if corr:
        s += lab(2.8, -1.15, "l’eau (acteur) touche et pousse la feuille (receveur) :\\\\une action mécanique sans personne", LV, "north")
    return tikz(s)


FIGURES["a2_enonce"] = riviere()
FIGURES["a2_corrige"] = riviere(True)


def secheur():
    s = "\\filldraw[fill=otNavy!45,draw=otInk!85,line width=0.6pt,rounded corners=3pt] (0.25,0.8) rectangle (1.15,1.2);\n"
    s += "\\filldraw[fill=otNavy!30,draw=otInk!85,line width=0.6pt] (1.15,0.88) rectangle (1.4,1.12);\n"
    s += "\\filldraw[fill=otNavy!45,draw=otInk!85,line width=0.6pt,rounded corners=2pt] (0.45,0.3) rectangle (0.72,0.8);\n"
    for yy in (0.9, 1.0, 1.1):
        s += f"\\draw[otInk!45,line width=0.7pt,-{{Stealth[length=1.5mm]}}] (1.5,{yy:.2f}) .. controls (1.7,{yy + 0.06:.2f}) and (1.9,{yy - 0.06:.2f}) .. (2.1,{yy:.2f});\n"
    s += "\\draw[otInk!70,line width=1pt] (2.5,1.0) -- (2.5,0.2);\n"
    for a in (0, 90, 180, 270):
        p = lambda r_, b: (2.5 + r_ * math.cos(math.radians(b)), 1.0 + r_ * math.sin(math.radians(b)))
        (x1, y1), (x2, y2) = p(0.32, a), p(0.32, a + 45)
        s += f"\\filldraw[fill=otOrange!60,draw=otInk!70,line width=0.5pt] (2.5,1.0) -- ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f}) -- cycle;\n"
    return s


def pluie():
    s = "".join(f"\\fill[otInk!25] ({x:.2f},{y:.2f}) circle ({r:.2f});\n" for x, y, r in ((1.1, 1.35, 0.22), (1.45, 1.42, 0.28), (1.85, 1.35, 0.22)))
    s += "\\filldraw[fill=cyan!50,draw=blue!55!black,line width=0.6pt] (1.45,0.95) .. controls (1.38,0.8) and (1.33,0.72) .. (1.33,0.66) arc[start angle=180,end angle=360,radius=0.12] .. controls (1.57,0.72) and (1.52,0.8) .. cycle;\n"
    return s + mvt(1.9, 0.95, 1.9, 0.45) + sol(0.4, 2.6, 0.15)


def compas():
    s = "\\filldraw[fill=white,draw=otInk!60,line width=0.6pt] (0.4,0.15) rectangle (2.6,0.3);\n"
    s += "\\draw[otInk!80,line width=1.6pt] (1.5,1.4) -- (1.15,0.3);\n\\draw[otInk!80,line width=1.6pt] (1.5,1.4) -- (1.85,0.42);\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!80,line width=0.5pt] (1.85,0.42) -- (1.8,0.55) -- (1.9,0.55) -- cycle;\n"
    return s + "\\filldraw[fill=otInk!60,draw=otInk!85] (1.5,1.45) circle (0.08);\n"


def agrafe(x, y):
    return f"\\draw[otInk!80,line width=1.1pt] ({x - 0.15:.2f},{y - 0.12:.2f}) -- ({x - 0.15:.2f},{y + 0.12:.2f}) -- ({x + 0.15:.2f},{y + 0.12:.2f}) -- ({x + 0.15:.2f},{y - 0.12:.2f});\n"


def piscine():
    s = "\\fill[cyan!25] (0.2,0.2) rectangle (2.8,0.8);\n\\draw[blue!55!black,line width=0.7pt] (0.2,0.8) -- (2.8,0.8);\n"
    return s + "\\filldraw[fill=otOrange!50,draw=otInk!75,line width=0.6pt,rounded corners=4pt] (0.7,0.72) rectangle (2.3,0.95);\n"


A3_DESSINS = [secheur, pluie, compas, lambda: aimant_barre(0.35, 0.75, "NS", 1.2, 0.32) + agrafe(2.3, 0.9) + mvt(2.1, 0.5, 1.75, 0.5), piscine]


def vignettes(dessins, legendes, larg=3.0, haut=1.6, pas_x=3.3, pas_y=2.55):
    s = ""
    n = len(dessins)
    for k, (f, t) in enumerate(zip(dessins, legendes)):
        ligne, col = divmod(k, 2)
        x0 = pas_x * col if not (k == n - 1 and n % 2) else pas_x / 2
        y0 = -pas_y * ligne
        s += f"\\begin{{scope}}[shift={{({x0:.2f},{y0:.2f})}}]\n" + f() + "\\end{scope}\n"
        s += f"\\draw[cadre] ({x0:.2f},{y0:.2f}) rectangle ({x0 + larg:.2f},{y0 + haut:.2f});\n" + lab(x0 + larg / 2, y0 - 0.08, t, LP, "north")
    return s


FIGURES["a3_enonce"] = tikz(vignettes(A3_DESSINS, [f"{k + 1}. {a}\\\\sur {r.replace('l’', 'l’', 1)}" for k, (a, r, _) in enumerate(A3)]))
FIGURES["a3_corrige"] = tableau_bilan([["action", "contact ?", "type"]] +
                                      [[f"{k + 1}. {n}", "oui" if c else "non", "contact" if c else "à distance"] for k, ((a, r, c), n) in enumerate(zip(A3, ["air", "Terre", "compas", "aimant", "eau"]))],
                                      [2.4, 1.8, 2.3], f"${A3_DISTANCE}$ actions à distance :\\\\la Terre et l’aimant")


def balancoire():
    s = "\\draw[otInk!75,line width=1.2pt] (0.6,0.1) -- (0.9,1.5) -- (2.5,1.5) -- (2.8,0.1);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (1.5,1.5) -- (1.35,0.55);\n\\draw[otInk!60,line width=0.6pt] (2.1,1.5) -- (1.95,0.55);\n"
    s += "\\filldraw[fill=brown!45!orange!50,draw=brown!60!black,line width=0.6pt] (1.25,0.47) rectangle (2.05,0.57);\n"
    return s + main_(1.23, 0.52, 1, 0.6) + mvt(1.75, 0.3, 2.45, 0.3)


def trottinette():
    ang = math.degrees(math.atan2(-1.1, 2.6))
    s = "\\draw[otInk!60,line width=0.8pt] (0.2,1.35) -- (2.8,0.25);\n"
    s += f"\\begin{{scope}}[shift={{(1.4,0.84)}},rotate={ang:.1f}]\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!80,line width=0.6pt] (-0.4,0.1) rectangle (0.35,0.16);\n"
    s += "\\filldraw[fill=otInk!70] (-0.33,0.06) circle (0.06);\n\\filldraw[fill=otInk!70] (0.4,0.06) circle (0.06);\n"
    s += "\\draw[otInk!80,line width=1pt] (0.38,0.12) -- (0.3,0.75) -- (0.15,0.75);\n\\end{scope}\n"
    u = (2.6 / math.hypot(2.6, 1.1), -1.1 / math.hypot(2.6, 1.1))
    return s + mvt(1.75 - 0.25 * u[1], 1.0 + 0.3, 1.75 + 0.8 * u[0] - 0.25 * u[1], 1.3 + 0.8 * u[1])


def minigolf():
    s = "\\filldraw[fill=otInk!8,draw=brown!60!black,line width=1.6pt] (0.3,0.2) rectangle (2.7,1.45);\n"
    s += mvt(0.65, 0.42, 1.5, 1.38) + mvt(1.5, 1.38, 2.35, 0.42)
    return s + "\\filldraw[fill=white,draw=otInk!80,line width=0.6pt] (0.6,0.38) circle (0.08);\n"


def coussin():
    s = "\\filldraw[fill=red!25,draw=otInk!75,line width=0.7pt] (0.5,0.25) -- (2.5,0.25) -- (2.5,0.75) .. controls (2.3,0.95) .. (2.0,0.62) -- (1.0,0.62) .. controls (0.7,0.95) .. (0.5,0.75) -- cycle;\n"
    return s + livre(1.0, 0.62, 1.0, 0.3)


FIGURES["a4_enonce"] = tikz(vignettes([balancoire, trottinette, minigolf, coussin],
                                      ["la balançoire de Zoé", "la trottinette\\\\dans la descente", "la balle de mini-golf\\\\(vue de dessus)", "le dictionnaire\\\\sur le coussin"]))
A4_COURT = ["main de Zoé\\\\→ balançoire", "Terre\\\\→ trottinette", "bord de la piste\\\\→ balle", "dictionnaire\\\\→ coussin"]
FIGURES["a4_corrige"] = tableau_bilan([["action", "effet"]] + [[a, e.replace(" ", "\\\\", 1)] for a, (_, e) in zip(A4_COURT, A4)], [3.2, 3.0],
                                      "avant / après : mouvement qui apparaît, vitesse,\\\\direction ou forme qui change")


def trampoline(x0, creux, y_lea, corr=False):
    s = f"\\draw[otInk!75,line width=1.2pt] ({x0 + 0.2:.2f},0) -- ({x0 + 0.3:.2f},0.7) ({x0 + 2.4:.2f},0) -- ({x0 + 2.3:.2f},0.7);\n"
    yb = 0.7 - creux
    s += f"\\draw[otNavy,line width=1.6pt] ({x0 + 0.3:.2f},0.7) .. controls ({x0 + 0.9:.2f},{yb:.2f}) and ({x0 + 1.7:.2f},{yb:.2f}) .. ({x0 + 2.3:.2f},0.7);\n"
    return s + personnage(x0 + 1.3, y_lea, 1.1)


def trampolines(corr=False):
    s = sol(-0.2, 6.2, 0.0)
    s += trampoline(0.0, 0.45, 0.36) + lab(1.3, -0.28, "la toile s’enfonce", LP, "north")
    s += trampoline(3.4, 0.0, 1.35) + mvt(5.25, 1.2, 5.25, 2.2) + lab(4.7, -0.28, "Léa repart vers le haut", LP, "north")
    if corr:
        s += lab(3.0, -0.85, "Léa déforme la toile ; la toile, élastique,\\\\reprend sa forme et modifie la vitesse de Léa", LV, "north")
    return tikz(s)


FIGURES["a5_enonce"] = trampolines()
FIGURES["a5_corrige"] = trampolines(True)


# ====================================================================== quiz 2
JET = [(0.8 + 0.25 * i, 1.4 - 0.12 * (0.25 * i) ** 2) for i in range(14) if 1.4 - 0.12 * (0.25 * i) ** 2 > 0.02]


def arrosage(corr=False):
    s = sol(-0.6, 5.0, 0.0)
    s += "\\draw[otInk!75,line width=2.4pt] (0.3,1.4) .. controls (-0.2,1.4) and (-0.3,0.6) .. (-0.5,0.05);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!85,line width=0.6pt] (0.3,1.32) rectangle (0.8,1.48);\n"
    s += "\\draw[cyan!60!blue,line width=1.6pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in JET) + ";\n"
    s += rep(2.0, 1.4 - 0.12 * 1.2 ** 2, 2.6, 1.85, "jet d’eau", "west") + rep(0.55, 1.32, 0.9, 0.55, "tuyau", "west")
    if corr:
        s += "\\draw[otMuted,line width=0.8pt,dotted] (0.8,1.4) -- (4.2,1.4);\n" + lab(4.3, 1.4, "sans la Terre :\\\\tout droit", LG, "west")
        s += lab(2.2, -0.3, "la Terre attire l’eau vers le sol, à distance :\\\\la trajectoire du jet se courbe", LV, "north")
    return tikz(s)


FIGURES["b1_enonce"] = arrosage()
FIGURES["b1_corrige"] = arrosage(True)


def aimants_b2(corr=False):
    g, d = B2
    s = aimant_barre(0.0, 0.0, g, 1.6, 0.4) + aimant_barre(2.4, 0.0, d, 1.6, 0.4)
    if corr:
        s += mvt(1.2, 0.75, 0.3, 0.75) + mvt(2.8, 0.75, 3.7, 0.75) + lab(2.0, 0.95, "ils s’écartent", LP, "south")
        s += lab(2.0, -0.15, f"{g[-1]} face à {d[0]} : pôles identiques,\\\\les aimants se repoussent sans se toucher", LV, "north")
    else:
        s += mvt(0.3, 0.75, 1.2, 0.75) + mvt(3.7, 0.75, 2.8, 0.75) + lab(2.0, -0.15, "Inès approche les deux aimants", LN, "north")
    return tikz(s)


FIGURES["b2_enonce"] = aimants_b2()
FIGURES["b2_corrige"] = aimants_b2(True)


def luge_scene():
    ang = math.degrees(math.atan2(-1.4, 5.0))
    s = "\\fill[cyan!6] (0,1.6) -- (5.0,0.2) -- (5.0,0) -- (0,0) -- cycle;\n\\draw[otInk!60,line width=0.8pt] (0,1.6) -- (5.0,0.2);\n"
    s += f"\\begin{{scope}}[shift={{(2.5,0.9)}},rotate={ang:.1f}]\n"
    s += "\\draw[otInk!80,line width=1pt] (-0.6,0.02) -- (0.45,0.02) .. controls (0.6,0.02) and (0.65,0.12) .. (0.6,0.2);\n"
    s += "\\filldraw[fill=brown!45!orange!50,draw=brown!60!black,line width=0.6pt] (-0.55,0.1) rectangle (0.5,0.2);\n"
    s += "\\fill[otOrange!75,rounded corners=2pt] (-0.4,0.2) rectangle (-0.12,0.68);\n"
    s += f"\\fill[{PEAU}] (-0.26,0.8) circle (0.11);\n\\draw[blue!45!black,line width=3pt,line cap=round] (-0.15,0.3) -- (0.38,0.3);\n\\end{{scope}}\n"
    s += mvt(3.2, 1.25, 4.3, 0.94)
    return s + rep(1.6, 0.6, 1.0, -0.3, "neige", "north") + rep(2.3, 1.15, 1.8, 1.85, "Tom sur sa luge", "south")


FIGURES["b3_enonce"] = tikz(luge_scene())
FIGURES["b3_corrige"] = avec(doi_("b3"), lab(0, -2.3, "neige, air, Tom : contact (traits pleins) ;\\\\Terre : à distance (pointillés)", LV, "north"))


def cerf_volant(y0):
    s = sol(0.0, 6.0, y0) + personnage(0.6, y0, 1.2)
    s += f"\\draw[otInk!55,line width=0.5pt] (0.78,{y0 + 0.62:.2f}) .. controls (2.5,{y0 + 0.9:.2f}) and (3.8,{y0 + 1.6:.2f}) .. (4.55,{y0 + 2.0:.2f});\n"
    s += f"\\filldraw[fill=red!45,draw=otInk!80,line width=0.6pt] (4.55,{y0 + 2.0:.2f}) -- (4.95,{y0 + 2.55:.2f}) -- (4.75,{y0 + 3.0:.2f}) -- (4.35,{y0 + 2.45:.2f}) -- cycle;\n"
    for yy in (2.3, 2.7):
        s += f"\\draw[otInk!45,line width=0.7pt,-{{Stealth[length=1.6mm]}}] (2.4,{y0 + yy:.2f}) .. controls (2.8,{y0 + yy + 0.1:.2f}) and (3.2,{y0 + yy - 0.1:.2f}) .. (3.6,{y0 + yy:.2f});\n"
    return s + lab(2.35, y0 + 2.5, "vent", LG, "east") + lab(0.6, y0 - 0.12, "Romane", L, "north")


FIGURES["b4_enonce"] = avec(doi_("b4_romane", legende=True), lab(0, 0.85 + 0.55, "diagramme de Romane", LG, "south"),
                            f"\\begin{{scope}}[shift={{(-2.9,2.75)}}]\n" + cerf_volant(0.0) + "\\end{scope}\n")
FIGURES["b4_corrige"] = avec(doi_("b4"), lab(0, 1.5, "diagramme corrigé", LG, "south"),
                             lab(0, -2.3, "il manquait l’air (le vent) : il touche la toile,\\\\donc un trait plein", LV, "north"))


def porte(x0, metal, tient, corr=False):
    s = f"\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.8pt,rounded corners=2pt] ({x0:.2f},0) rectangle ({x0 + 2.0:.2f},3.0);\n"
    s += f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.6pt,rounded corners=2pt] ({x0 + 1.7:.2f},1.2) rectangle ({x0 + 1.82:.2f},2.0);\n"
    y = 1.4 if tient else 0.3
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.6pt] ({x0 + 0.4:.2f},{y:.2f}) rectangle ({x0 + 1.4:.2f},{y + 0.75:.2f});\n"
    s += f"\\filldraw[fill=red!40,draw=otInk!80,line width=0.6pt] ({x0 + 0.7:.2f},{y + 0.6:.2f}) rectangle ({x0 + 1.1:.2f},{y + 0.85:.2f});\n"
    if not tient:
        s += mvt(x0 + 0.25, 1.9, x0 + 0.25, 1.1)
    return s + lab(x0 + 1.0, -0.12, f"porte en {metal}", L, "north")


FIGURES["b5_enonce"] = tikz(porte(0.0, "acier", True), rep(1.1, 2.4, 2.6, 2.6, "aimant", "west"), rep(1.3, 1.6, 2.6, 1.5, "carte postale", "west"))
FIGURES["b5_corrige"] = tikz(porte(0.0, "acier", True), porte(3.6, "aluminium", False),
                             lab(1.0, 3.1, "l’aimant tient", LV, "south"), lab(4.6, 3.1, "l’aimant tombe", LR, "south"),
                             lab(2.8, -0.65, "la porte et l’aimant sont en interaction ;\\\\l’aluminium et le bois ne sont pas attirés", LV, "north"))


# ====================================================================== épreuve : la pêche aux canards
def canard(x, y, anneau=True):
    s = f"\\filldraw[fill=otOrange!55,draw=otInk!80,line width=0.6pt] ({x:.3f},{y + 0.08:.3f}) ellipse (0.3 and 0.14);\n"
    s += f"\\filldraw[fill=otOrange!55,draw=otInk!80,line width=0.6pt] ({x + 0.18:.3f},{y + 0.3:.3f}) circle (0.1);\n"
    s += f"\\filldraw[fill=red!60,draw=otInk!80,line width=0.4pt] ({x + 0.27:.3f},{y + 0.32:.3f}) -- ({x + 0.38:.3f},{y + 0.29:.3f}) -- ({x + 0.27:.3f},{y + 0.26:.3f}) -- cycle;\n"
    if anneau:
        s += f"\\draw[otInk!70,line width=0.9pt] ({x + 0.18:.3f},{y + 0.46:.3f}) ellipse (0.07 and 0.04);\n"
    return s


def bassine(x0=0.0, eau=0.9, w=5.0):
    """Bassine vue de côté : fond de x0 + 0,5 à x0 + w − 0,5, bord de x0 + 0,2 à x0 + w − 0,2 (hauteur 1,2)."""
    k = 0.25 * eau
    s = f"\\fill[cyan!22] ({x0 + 0.5:.2f},0.04) -- ({x0 + w - 0.5:.2f},0.04) -- ({x0 + w - 0.5 + k:.2f},{eau:.2f}) -- ({x0 + 0.5 - k:.2f},{eau:.2f}) -- cycle;\n"
    s += f"\\draw[blue!55!black,line width=0.6pt] ({x0 + 0.5 - k:.2f},{eau:.2f}) -- ({x0 + w - 0.5 + k:.2f},{eau:.2f});\n"
    return s + f"\\draw[otInk!80,line width=1.1pt] ({x0 + 0.2:.2f},1.2) -- ({x0 + 0.5:.2f},0) -- ({x0 + w - 0.5:.2f},0) -- ({x0 + w - 0.2:.2f},1.2);\n"


def peche():
    s = _c.table_(-0.2, 0.0, 5.4, 0.7) + bassine()
    s += canard(1.2, 0.86) + canard(2.25, 0.86) + canard(3.45, 0.86)
    s += mvt(1.0, 0.4, 2.1, 0.4) + mvt(2.9, 0.4, 4.0, 0.4)
    s += personnage(6.0, -0.7, 2.0)
    s += "\\draw[brown!60!black,line width=1.4pt] (5.72,0.32) -- (3.63,2.4);\n\\draw[otInk!70,line width=0.5pt] (3.63,2.4) -- (3.63,1.72);\n"
    s += "\\filldraw[fill=red!45,draw=otInk!80,line width=0.6pt] (3.53,1.55) rectangle (3.73,1.72);\n"
    s += rep(3.53, 1.63, 2.9, 1.63, "aimant", "east") + rep(1.3, 1.2, 0.9, 1.9, "canard", "south")
    s += lab(2.5, -0.85, "l’eau tourne dans la bassine", LG, "north") + lab(6.0, -0.82, "Sami", L, "north")
    return s


FIGURES["x_contexte"] = tikz(peche())


def soulevement(corr=True):
    s = bassine() + canard(1.2, 0.86) + canard(3.45, 0.86)
    s += "\\draw[otInk!70,line width=0.5pt] (2.07,3.0) -- (2.07,2.35);\n\\filldraw[fill=red!45,draw=otInk!80,line width=0.6pt] (1.97,2.18) rectangle (2.17,2.35);\n"
    s += canard(1.89, 1.66)
    s += rep(2.17, 2.27, 2.8, 2.6, "acteur : l’aimant", "west", LV) + rep(1.6, 1.74, 0.4, 2.3, "receveur :\\\\le canard", "south", LV)
    return tikz(s, lab(2.5, -0.15, "l’aimant soulève le canard par son anneau de métal", LV, "north"))


FIGURES["x1_corrige"] = soulevement()
FIGURES["x2_corrige"] = tikz("\\fill[cyan!22] (0,0) rectangle (4.0,0.9);\n",
                             "\\filldraw[fill=otOrange!55,draw=otInk!80,line width=0.7pt] (2.0,0.94) ellipse (0.9 and 0.42);\n",
                             "\\filldraw[fill=otOrange!55,draw=otInk!80,line width=0.7pt] (2.55,1.55) circle (0.3);\n",
                             "\\filldraw[fill=red!60,draw=otInk!80,line width=0.5pt] (2.82,1.62) -- (3.15,1.53) -- (2.82,1.44) -- cycle;\n",
                             "\\draw[blue!55!black,line width=0.6pt] (0,0.9) -- (1.13,0.9) (2.87,0.9) -- (4.0,0.9);\n",
                             "\\draw[otGreenDark,line width=2.2pt] (1.13,0.9) arc[start angle=180,end angle=360,x radius=0.87,y radius=0.4];\n",
                             lab(2.0, -0.12, "l’eau touche tout le dessous du canard :\\\\action de contact répartie", LV, "north"))


def vue_dessus():
    s = "\\filldraw[fill=cyan!18,draw=otInk!80,line width=1.1pt] (0,0) circle (1.4);\n"
    s += mvt(-0.9, -0.5, 0.0, 0.95) + mvt(0.15, 1.0, 1.05, 0.2)
    s += "\\filldraw[fill=otOrange!55,draw=otInk!80,line width=0.5pt] (0.02,1.12) circle (0.11);\n"
    return s + lab(1.6, 1.0, "le canard heurte\\\\le bord", LP, "west") + lab(1.6, -0.2, "et repart dans\\\\une autre direction", LP, "west")


FIGURES["x3_corrige"] = tikz(vue_dessus(), lab(1.2, -1.6, "bassine vue de dessus : le bord modifie\\\\la trajectoire du canard", LV, "north"))
FIGURES["x4_corrige"] = tableau_bilan([["anneau en…", "attiré par l’aimant ?"]] + [[m, "oui" if a else "non"] for m, a in METAUX.items()], [2.6, 3.6],
                                      f"${sum(METAUX.values())}$ canards : fer, acier et nickel ;\\\\ni l’aluminium ni le cuivre")


def chute():
    s = bassine(0.0, 0.9, 2.5)
    s += "\\draw[otInk!70,line width=0.5pt] (1.07,4.3) -- (1.07,3.82);\n\\filldraw[fill=red!45,draw=otInk!80,line width=0.6pt] (0.97,3.65) rectangle (1.17,3.82);\n"
    s += canard(0.89, 3.13) + canard(0.89, 2.1) + mvt(0.55, 2.55, 0.55, 1.6) + canard(1.2, 0.86)
    txt = [(3.4, "1. l’aimant soulève le canard"), (2.6, "2. le canard se décroche"), (1.75, "3. la Terre l’attire :\\\\il tombe de plus en plus vite"),
           (0.9, "4. l’eau le freine ; il flotte")]
    return s + "".join(lab(2.5, y, t, LV, "west") for y, t in txt)


FIGURES["x5_corrige"] = tikz(chute())
FIGURES["x6_corrige"] = avec(doi_("x6"), lab(0, -2.3, "eau, air : contact ; aimant, Terre : à distance ;\\\\le canard ne touche pas la bassine", LV, "north"))
FIGURES["x7_corrige"] = avec(doi_("x7"), lab(0, -2.3, "trois traits pleins : l’eau, l’air et la table ;\\\\la Terre agit à distance", LV, "north"))
FIGURES["x8_corrige"] = tikz(aimant_barre(0.0, 1.6, "NS", 1.6, 0.4), aimant_barre(3.4, 1.6, "NS", 2.4, 0.5),
                             "\\draw[otInk!60,line width=1.6pt] (0.8,0.85) ellipse (0.25 and 0.12);\n\\draw[otInk!60,line width=1.6pt] (4.6,0.85) ellipse (0.25 and 0.12);\n",
                             lab(0.8, 0.55, "anneau en\\\\aluminium", LP, "north"), lab(4.6, 0.55, "anneau en\\\\aluminium", LP, "north"),
                             lab(0.8, 2.15, "petit aimant", LP, "south"), lab(4.6, 2.25, "gros aimant", LP, "south"),
                             lab(2.6, -0.45, "même avec un gros aimant, l’aluminium\\\\n’est pas attiré : il ne bouge pas", LV, "north"))
