# -*- coding: utf-8 -*-
r"""Figures du quiz « Couleurs et vision » (physique-chimie Première, notion 496).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Lumières décomposées en composantes R, V, B (une flèche par composante, de la couleur de la composante) ; filtres et
objets calculés composante par composante (TRANSMET, intersections d'ensembles) : les couleurs dessinées sont
celles du modèle du cours. Énoncés sans vert « réponse » (otGreenDark) ; corrigés complétés en vert foncé ; jamais de
texte posé sur une couleur ni sur un trait.
"""
from math import cos, radians, sin

PREAMBULE_EXTRA = r"""
\definecolor{cR}{RGB}{230,30,30}
\definecolor{cV}{RGB}{40,170,60}
\definecolor{cB}{RGB}{40,80,230}
\definecolor{cJ}{RGB}{245,215,30}
\definecolor{cC}{RGB}{40,200,215}
\definecolor{cM}{RGB}{215,50,190}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
COUL = {"R": "cR", "V": "cV", "B": "cB", "J": "cJ", "C": "cC", "M": "cM", "W": "white", "N": "black"}
NOM = {"R": "rouge", "V": "vert", "B": "bleu", "J": "jaune", "C": "cyan", "M": "magenta", "W": "blanc", "N": "noir"}
TRANSMET = {"R": "R", "V": "V", "B": "B", "J": "RV", "C": "VB", "M": "RB", "W": "RVB"}
RVB_NOM = {"N": (0, 0, 0), "R": (230, 30, 30), "V": (40, 170, 60), "B": (40, 80, 230), "J": (245, 215, 30),
           "C": (40, 200, 215), "M": (215, 50, 190), "W": (255, 255, 255)}


def compo_vers_nom(c):
    table = {frozenset(): "N", frozenset("R"): "R", frozenset("V"): "V", frozenset("B"): "B", frozenset("RV"): "J",
             frozenset("RB"): "M", frozenset("VB"): "C", frozenset("RVB"): "W"}
    return table[frozenset(c)]


def lettres(c):
    """Composantes dans l'ordre R, V, B : « R, V » ; ensemble vide : « aucune »."""
    t = [x for x in "RVB" if x in c]
    return ", ".join(t) if t else "aucune"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", CV
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32):
    s, y = "", 0.0
    for i, (t, v, h) in enumerate(items):
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    return s


def fl(x0, y0, x1, y1, style):
    return f"\\draw[{style}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def tableau(x0, y0, larg, h, lignes, styles=None, entete=True):
    styles = styles or {}
    s = ""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    if entete:
        s += f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            if t is None:
                continue
            st = styles.get((i, j), "cel,text=otNavy" if entete and i == 0 else "cel")
            t = "\\strut " + t.replace("\\\\", "\\\\\\strut ")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s, xs


_NCOUL = [0]


def teinte(rgb):
    """Définit une couleur RVB locale et renvoie son nom."""
    _NCOUL[0] += 1
    nom = f"k{_NCOUL[0]}"
    return nom, f"\\definecolor{{{nom}}}{{RGB}}{{{rgb[0]},{rgb[1]},{rgb[2]}}}\n"


def pastille(x0, y0, x1, y1, rgb):
    """Rectangle peint d'une couleur RVB, bordé de gris."""
    nom, d = teinte(rgb)
    return (d + f"\\fill[{nom}] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
            f"\\draw[otInk!50,line width=0.5pt] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n")


def code(rgb):
    return f"$({rgb[0]},\\ {rgb[1]},\\ {rgb[2]})$"


# ---------------------------------------------------------------- lumières, filtres, objets
def faisceau(x0, x1, y, compo, ecart=0.18, ep=None):
    """Une flèche par composante présente, de la couleur de la composante (ep : épaisseurs particulières)."""
    s = ""
    ordre = [c for c in "RVB" if c in compo]
    n = len(ordre)
    for k, c in enumerate(ordre):
        yy = y + ((n - 1) / 2 - k) * ecart
        e = (ep or {}).get(c, 1.2)
        s += f"\\draw[vec,line width={e}pt,{COUL[c]}] ({f(x0)},{f(yy)}) -- ({f(x1)},{f(yy)});\n"
    return s


def filtre(x, nom, y=0.0, h=0.55, titre=None, pale=False):
    rempl = f"{COUL[nom]}!35" if pale else f"{COUL[nom]},opacity=0.85"
    s = (f"\\fill[{rempl}] ({f(x - 0.09)},{f(y - h)}) rectangle ({f(x + 0.09)},{f(y + h)});\n"
         f"\\draw[otInk!60,line width=0.5pt] ({f(x - 0.09)},{f(y - h)}) rectangle ({f(x + 0.09)},{f(y + h)});\n")
    if titre is not False:
        s += noeud(x, y + h + 0.03, titre or f"filtre\\\\{NOM[nom]}", "leg", "south")
    return s


def chaine(filtres, lumiere="RVB", x0=0.0, y=0.0, nom_lumiere="lumière\\\\blanche", cor=True, pas=1.7,
           titres=True, fin=None, titre=None):
    """Lumière qui traverse des filtres : seules passent les composantes transmises par chacun."""
    s = noeud(x0 - 0.08, y, nom_lumiere, "legG", "east") if nom_lumiere else ""
    compo = set(lumiere)
    x = x0
    for nomf in filtres:
        xf = x + pas
        if compo:
            s += faisceau(x, xf - 0.12, y, compo)
        s += filtre(xf, nomf, y, titre=titre if titres else False)
        compo &= set(TRANSMET[nomf])
        x = xf + 0.12
    if compo:
        s += faisceau(x, x + 1.2, y, compo)
    t = fin or ("rien : " + NOM["N"] if not compo else NOM[compo_vers_nom(compo)])
    s += noeud(x + (1.3 if compo else 0.2), y, t, LV if cor else "leg", "west")
    return s, compo


def projecteur(allumees, cor=True, titre="diodes"):
    """Trois diodes (rouge, verte, bleue) ; les lumières allumées se superposent sur un mur blanc."""
    s = f"\\filldraw[fill=otInk!7,draw=otInk!50,line width=0.6pt,rounded corners=3pt] (-0.35,-1.0) rectangle (0.35,1.0);\n"
    s += noeud(0, 1.05, titre, "legG", "south")
    for k, (c, nom) in enumerate((("R", "rouge"), ("V", "verte"), ("B", "bleue"))):
        y = 0.6 - 0.6 * k
        if c in allumees:
            s += f"\\fill[{COUL[c]}] (0,{f(y)}) circle (0.19);\n"
            s += f"\\draw[vec,{COUL[c]}] (0.45,{f(y)}) -- (2.75,{f(0.25 * (0.6 - 0.6 * k) / 0.6)});\n"
        else:
            s += f"\\filldraw[fill=otInk!25,draw=otInk!55,line width=0.4pt] (0,{f(y)}) circle (0.19);\n"
            s += noeud(0.5, y, "éteinte", "legG", "west")
        s += noeud(-0.45, y, nom, "leg", "east")
    res = compo_vers_nom(set(allumees))
    s += f"\\draw[otInk!55,line width=1.4pt] (2.95,-1.1) -- (2.95,1.1);\n"
    s += f"\\fill[{COUL[res]}] (2.82,-0.45) rectangle (2.95,0.45);\n"
    s += noeud(2.95, -1.15, "mur blanc", "legG", "north")
    s += noeud(3.15, 0, f"lumière\\\\{NOM[res]}", LV if cor else "leg", "west")
    return s


def tshirt(x, y, coul, k=1.0):
    pts = [(-0.30, -0.45), (0.30, -0.45), (0.30, 0.15), (0.45, 0.05), (0.58, 0.25), (0.30, 0.45), (0.12, 0.45),
           (0.0, 0.36), (-0.12, 0.45), (-0.30, 0.45), (-0.58, 0.25), (-0.45, 0.05), (-0.30, 0.15)]
    chemin = " -- ".join(f"({f(x + k * a)},{f(y + k * b)})" for a, b in pts)
    return f"\\filldraw[fill={coul},draw=otInk!60,line width=0.5pt,line join=round] {chemin} -- cycle;\n"


def objet(x, nom_obj, coul_obj, diffuse, eclairage, titre, cor=True):
    """Objet éclairé : flèches incidentes (composantes de l'éclairage), flèches renvoyées (présentes ET diffusées)."""
    s = tshirt(x, 0, coul_obj)
    s += noeud(x, -0.52, nom_obj, "leg", "north")
    ordre = [c for c in "RVB" if c in eclairage]
    for k, c in enumerate(ordre):
        dx = (k - (len(ordre) - 1) / 2) * 0.17
        s += f"\\draw[vec,{COUL[c]}] ({f(x - 1.45 + dx)},1.45) -- ({f(x - 0.45 + dx)},0.6);\n"
    rendu = [c for c in ordre if c in diffuse]
    for k, c in enumerate(rendu):
        dx = (k - (len(rendu) - 1) / 2) * 0.17
        s += f"\\draw[vec,{COUL[c]}] ({f(x + 0.45 + dx)},0.6) -- ({f(x + 1.45 + dx)},1.45);\n"
    nom = compo_vers_nom(set(rendu))
    s += noeud(x - 1.45, 1.52, titre, "legG", "south")
    s += noeud(x + 1.45, 1.52, f"paraît\\\\{NOM[nom]}", LV if cor else "leg", "south")
    absorbe = [NOM[c] for c in ordre if c not in diffuse]
    if absorbe:
        s += noeud(x, -0.95, f"{' et '.join(absorbe)} absorbé{'s' if len(absorbe) > 1 else ''}", "legG", "north")
    else:
        s += noeud(x, -0.95, "rien d'absorbé", "legG", "north")
    return s


# ================================================================ quiz 1
def a1_corrige():
    s = boite(0, 0, "vidéo-\\\\projecteur", 1.9, 1.0)
    for k, (c, t) in enumerate((("R", "cônes du rouge"), ("V", "cônes du vert"), ("B", "cônes du bleu"))):
        y = 0.8 - 0.8 * k
        s += f"\\draw[vec,{COUL[c]}] (1.02,{f(0.25 - 0.25 * k)}) -- (2.0,{f(y)});\n"
        s += boite(3.4, y, t, 2.7, 0.52)
        s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (4.85,{f(y)}) -- (5.55,{f(0.2 - 0.2 * k)});\n"
    s += boite(6.75, 0, "couleur\\\\perçue", 2.2, 0.9, verte=True)
    s += noeud(3.4, -1.2, "trois lumières dosées → trois types de cônes stimulés", "legG", "north")
    return fig(s)


def a2_corrige():
    return fig(projecteur("RB", titre="ampoule") + noeud(1.5, -1.6, "rouge + bleu = magenta", LV, "north"))


def a3_corrige():
    s = ""
    niveaux = ["éteinte", "25 \\%", "50 \\%", "75 \\%", "100 \\%"]
    for j, (c, t) in enumerate((("R", "rouge"), ("V", "verte"), ("B", "bleue"))):
        x0 = 1.9 * j
        s += noeud(x0 + 0.6, 0.12, f"\\strut {t}", "leg", "south")
        for i, p in enumerate((0, 25, 50, 75, 100)):
            y = -0.45 * i
            s += f"\\fill[{COUL[c]}!{p}!black] ({f(x0)},{f(y - 0.36)}) rectangle ({f(x0 + 1.2)},{f(y)});\n"
            s += f"\\draw[otInk!45,line width=0.4pt] ({f(x0)},{f(y - 0.36)}) rectangle ({f(x0 + 1.2)},{f(y)});\n"
            if j == 0:
                s += noeud(-0.12, y - 0.18, niveaux[i], "legG", "east")
        if j < 2:
            s += noeud(x0 + 1.55, -1.08, "$\\times$", "leg")
    s += noeud(1.9 + 0.6, 0.75, "diodes", "legG", "south")
    s += noeud(1.9 + 0.6, -2.4, "$5 \\times 5 \\times 5 = 125$ réglages", LV, "north")
    return fig(s)


def a4_corrige():
    lignes = [
        ["observation", "explication"],
        ["jardin au clair de lune", "bâtonnets seuls :\\\\aucune couleur"],
        ["diode jaune et\\\\rouge + vert", "même stimulation\\\\des trois cônes"],
        ["confusion\\\\rouge-vert", "un type de cônes\\\\manque"],
        ["magenta absent\\\\de l'arc-en-ciel", "sensation créée\\\\par le cerveau"],
    ]
    st = {(i, 1): CV for i in range(1, 5)}
    s, _ = tableau(0, 0, [3.9, 3.9], 0.85, lignes, st)
    return fig(s)


def a5(cor=False):
    s = ""
    if not cor:
        for g, (titre, hb) in enumerate((("mode normal", 1.0), ("mode nuit", 0.27))):
            x0 = 3.9 * g
            s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=1.8mm]}}] ({f(x0)},0) -- ({f(x0)},1.95);\n"
            s += f"\\draw[otInk!60,line width=0.6pt] ({f(x0)},0) -- ({f(x0 + 3.0)},0);\n"
            s += noeud(x0 - 0.08, 1.95, "intensité", "legG", "south west")
            for k, (c, h) in enumerate((("R", 1.0), ("V", 1.0), ("B", hb))):
                xb = x0 + 0.35 + 0.9 * k
                s += f"\\fill[{COUL[c]}] ({f(xb)},0) rectangle ({f(xb + 0.6)},{f(1.5 * h)});\n"
                s += noeud(xb + 0.3, -0.08, c, "leg", "north")
            s += noeud(x0 + 1.5, -0.55, titre, "legN", "north")
        s += noeud(3.45, -1.1, "R, V, B : les trois sous-pixels d'un pixel", "legG", "north")
        return fig(s)
    zones = [("blanc", (255, 255, 255), "blanc jaunâtre"), ("rouge", (235, 25, 0), "inchangé"),
             ("bleu", (20, 40, 255), "plus sombre"), ("cyan", (0, 230, 255), "vert-cyan")]
    s += noeud(2.0, 0.45, "normal", "legN", "south") + noeud(4.1, 0.45, "mode nuit", "legN", "south")
    for i, (nom, rgb, res) in enumerate(zones):
        y = -0.75 * i
        nuit = (rgb[0], rgb[1], round(rgb[2] * 0.27))
        s += noeud(1.25, y, nom, "leg", "east")
        s += pastille(1.45, y - 0.28, 2.55, y + 0.28, rgb)
        s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (2.7,{f(y)}) -- (3.4,{f(y)});\n"
        s += pastille(3.55, y - 0.28, 4.65, y + 0.28, nuit)
        s += noeud(4.85, y, res, LV, "west")
        POINTS.setdefault("a5", []).append((rgb, nuit))
    s += noeud(3.05, -2.65, "le bleu de chaque pixel est divisé par $4$ environ", "legG", "north")
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)


# ================================================================ quiz 2
def b1_corrige():
    s = noeud(-0.08, 0, "lumière\\\\des tubes", "legG", "east")
    s += faisceau(0, 1.75, 0, "RVB", ecart=0.22, ep={"V": 2.8})
    s += filtre(1.9, "M", 0, h=0.6, titre="filtre\\\\magenta pâle", pale=True)
    s += faisceau(2.05, 3.8, 0, "RVB", ecart=0.22, ep={"V": 1.2})
    s += noeud(1.6, -0.38, "trop de vert", "legG", "north east")
    s += noeud(2.2, -0.38, "vert réduit", "legG", "north west")
    s += noeud(3.95, 0, "R, V, B\\\\équilibrés", LV, "west")
    return fig(s)


def b2_corrige():
    s = ""
    for g, (titre, fond, encre) in enumerate((("en lumière blanche", "white", "cR"),
                                               ("en lumière rouge", "cR", "cR!93!black"))):
        x0 = 4.2 * g
        s += noeud(x0 + 1.7, 0.75, "\\strut " + titre, "leg", "south")
        s += f"\\filldraw[fill={fond},draw=otInk!55,line width=0.6pt,rounded corners=2pt] ({f(x0)},-0.6) rectangle ({f(x0 + 3.4)},0.6);\n"
        s += f"\\node[font=\\otRegular\\fontsize{{14}}{{16}}\\selectfont,text={encre}] at ({f(x0 + 1.7)},0) {{FIXATEUR}};\n"
    s += noeud(1.7, -0.75, "\\strut lettres rouges\\\\sur fond blanc", "legG", "north")
    s += noeud(5.9, -0.75, "\\strut lettres et fond rouges :\\\\illisible", LV, "north")
    return fig(s)


def b3_corrige():
    s = noeud(-0.08, 0, "lumière\\\\blanche", "legG", "east")
    s += faisceau(0, 1.65, 0, "RVB")
    s += filtre(1.8, "C")
    s += faisceau(1.95, 3.95, 0, "VB")
    s += filtre(4.1, "M")
    s += faisceau(4.25, 5.4, 0, "B")
    s += noeud(0.82, -0.3, "$4{,}5$ W", "legG", "north")
    s += noeud(2.95, -0.3, "$3{,}0$ W", "legG", "north")
    s += noeud(1.8, -0.7, "\\strut rouge\\\\absorbé\\\\$1{,}5$ W", "legG", "north")
    s += noeud(4.1, -0.7, "\\strut vert\\\\absorbé\\\\$1{,}5$ W", "legG", "north")
    s += noeud(5.5, 0, "bleu :\\\\$1{,}5$ W", LV, "west")
    return fig(s)


def b4_corrige():
    s = objet(0, "pull magenta", "cM", "RB", "RVB", "lumière\\\\blanche")
    s += objet(4.75, "pull magenta", "cM", "RB", "RV", "lumière\\\\jaune")
    s += noeud(4.75, -1.4, "bleu : absent\\\\de l'éclairage", "legG", "north")
    return fig(s)


def maison(x, y, coul, ep=2.2):
    return (f"\\draw[{coul},line width={ep}pt,line join=round] ({f(x - 0.5)},{f(y - 0.5)}) -- ({f(x + 0.5)},{f(y - 0.5)}) -- "
            f"({f(x + 0.5)},{f(y + 0.2)}) -- ({f(x)},{f(y + 0.65)}) -- ({f(x - 0.5)},{f(y + 0.2)}) -- cycle;\n")


def b5(cor=False):
    s = ""
    if not cor:
        s += "\\filldraw[fill=white,draw=otInk!50,line width=0.6pt] (0,-0.8) rectangle (3.4,1.2);\n"
        s += maison(1.55, 0.1, "cR") + maison(1.9, 0.1, "cC")
        s += noeud(1.7, -0.9, "papier blanc : dessin rouge\\\\et dessin cyan décalés", "legG", "north")
        for x, c, t in ((4.75, "cR", "filtre\\\\rouge"), (6.45, "cC", "filtre\\\\cyan")):
            s += f"\\fill[{c},opacity=0.8] ({f(x)},0.2) circle (0.62);\n"
            s += f"\\draw[otInk!75,line width=1.3pt] ({f(x)},0.2) circle (0.62);\n"
            s += noeud(x, -0.5, t, "leg", "north")
        s += "\\draw[otInk!75,line width=1.3pt] (5.37,0.35) to[out=60,in=120] (5.83,0.35);\n"
        s += "\\draw[otInk!75,line width=1.3pt] (4.13,0.35) -- (3.85,0.75);\n\\draw[otInk!75,line width=1.3pt] (7.07,0.35) -- (7.35,0.75);\n"
        s += noeud(5.6, 1.0, "lunettes 3D", "legG", "south")
        return fig(s)
    for g, (titre, fond, invisible, noir, res) in enumerate((
            ("à travers le verre rouge", "cR", "cR!93!black", "C", "dessin cyan : noir\\\\dessin rouge : invisible"),
            ("à travers le verre cyan", "cC", "cC!93!black", "R", "dessin rouge : noir\\\\dessin cyan : invisible"))):
        x0 = 4.0 * g
        s += noeud(x0 + 1.7, 1.3, titre, "leg", "south")
        s += f"\\filldraw[fill={fond},draw=otInk!50,line width=0.6pt] ({f(x0)},-0.8) rectangle ({f(x0 + 3.4)},1.2);\n"
        rouge, cyan = (invisible, "black") if noir == "C" else ("black", invisible)
        s += maison(x0 + 1.55, 0.1, rouge) + maison(x0 + 1.9, 0.1, cyan)
        s += noeud(x0 + 1.7, -0.9, res, LV, "north")
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================ quiz 3
def c1_corrige():
    s = objet(0, "tee-shirt cyan", "cC", "VB", "RVB", "lumière\\\\blanche")
    s += objet(4.75, "tee-shirt cyan", "cC", "VB", "B", "lumière\\\\bleue")
    s += noeud(4.75, -1.4, "rouge et vert : absents\\\\de l'éclairage", "legG", "north")
    return fig(s)


def c2_corrige():
    k = 0.03
    s = f"\\shade[left color=black,right color=white] (0,0) rectangle ({f(255 * k)},0.45);\n"
    s += f"\\draw[otInk!50,line width=0.5pt] (0,0) rectangle ({f(255 * k)},0.45);\n"
    for v in (0, 100, 200, 255):
        s += f"\\draw[otInk!70,line width=0.6pt] ({f(v * k)},0) -- ({f(v * k)},-0.1);\n"
        s += noeud(v * k, -0.12, f"${v}$", "legG", "north")
    for v in (100, 200):
        s += pastille(v * k - 0.4, 0.75, v * k + 0.4, 1.45, (v, v, v))
        s += noeud(v * k, 1.5, code((v, v, v)), "leg", "south")
    s += noeud(255 * k / 2, -0.6, "$200 > 100$ : plus de lumière, gris plus clair", LV, "north")
    return fig(s)


def c3_corrige():
    s = pastille(0, 0, 1.2, 0.9, (250, 120, 40)) + noeud(0.6, -0.05, code((250, 120, 40)), "leg", "north")
    s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (1.35,0.45) -- (2.15,0.45);\n"
    s += pastille(2.3, 0, 3.5, 0.9, (150, 150, 150)) + noeud(2.9, -0.05, code((150, 150, 150)), "leg", "north")
    s += notes(4.1, 1.05, [("$0{,}30 \\times 250 = 75$", "leg"), ("$0{,}59 \\times 120 = 70{,}8$", "leg"),
                           ("$0{,}11 \\times 40 = 4{,}4$", "leg"), ("$g = 150{,}2$ ; affiché : $150$", LV)])
    return fig(s)


def c4_corrige():
    o = "RB"
    lampes = [("blanche", "RVB"), ("jaune", "RV"), ("cyan", "VB"), ("verte", "V")]
    lignes = [["lampe", "liste $L$", "affiché", "écharpe", None]]
    for nom, L in lampes:
        vu = [c for c in "RVB" if c in L and c in o]
        lst = lambda e: "$[" + ",\\,".join("1" if c in e else "0" for c in "RVB") + "]$"
        lignes.append([nom, lst(L), lst(vu), NOM[compo_vers_nom(vu)], None])
    st = {(i, 3): CV for i in range(1, 5)}
    s, xs = tableau(0, 0, [1.6, 1.9, 1.9, 1.7, 0.9], 0.62, lignes, st)
    for i, (nom, L) in enumerate(lampes):
        vu = [c for c in "RVB" if c in L and c in o]
        y = -(i + 1.5) * 0.62
        s += pastille(xs[4] + 0.2, y - 0.2, xs[5] - 0.2, y + 0.2, RVB_NOM[compo_vers_nom(vu)])
    return fig(s)


def c5_corrige():
    pix = [(230, 0, 0), (0, 200, 0), (240, 240, 0), (60, 60, 60)]
    noms = ["cyan", "magenta", "bleu", "gris clair"]
    lignes = [[None, "pixel", "négatif", None, "couleur"]]
    for p, n in zip(pix, noms):
        neg = tuple(255 - v for v in p)
        lignes.append([None, code(p), code(neg), None, n])
    st = {(i, 4): CV for i in range(1, 5)}
    s, xs = tableau(0, 0, [0.9, 2.3, 2.3, 0.9, 1.9], 0.62, lignes, st)
    for i, p in enumerate(pix):
        neg = tuple(255 - v for v in p)
        y = -(i + 1.5) * 0.62
        s += pastille(xs[0] + 0.18, y - 0.2, xs[1] - 0.18, y + 0.2, p)
        s += pastille(xs[3] + 0.18, y - 0.2, xs[4] - 0.18, y + 0.2, neg)
        POINTS.setdefault("c5", []).append((p, neg))
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()


# ================================================================ épreuve : la vitrine du fleuriste
VEG = [("roses", "R"), ("tulipes", "RV"), ("iris", "B"), ("lys", "RVB"), ("feuillage", "V")]


def seau(x):
    return (f"\\filldraw[fill=otInk!12,draw=otInk!50,line width=0.5pt] ({f(x - 0.38)},-0.1) -- ({f(x + 0.38)},-0.1) -- "
            f"({f(x + 0.3)},-0.85) -- ({f(x - 0.3)},-0.85) -- cycle;\n")


def tete(x, sorte, y=0.42):
    s = f"\\draw[otInk!45,line width=1pt] ({f(x)},-0.1) -- ({f(x)},{f(y - 0.15)});\n"
    if sorte == "roses":
        s += f"\\filldraw[fill=cR,draw=cR!60!black,line width=0.5pt] ({f(x)},{f(y)}) circle (0.3);\n"
        s += f"\\draw[cR!55!black,line width=0.5pt] ({f(x)},{f(y)}) circle (0.13);\n"
        s += f"\\draw[cR!55!black,line width=0.5pt] ({f(x - 0.21)},{f(y + 0.05)}) arc (170:20:0.21);\n"
    elif sorte == "tulipes":
        s += (f"\\filldraw[fill=cJ,draw=cJ!60!black,line width=0.5pt] ({f(x - 0.25)},{f(y + 0.3)}) -- ({f(x - 0.24)},{f(y)}) "
              f"to[out=-90,in=180] ({f(x)},{f(y - 0.27)}) to[out=0,in=-90] ({f(x + 0.24)},{f(y)}) -- ({f(x + 0.25)},{f(y + 0.3)}) -- "
              f"({f(x + 0.12)},{f(y + 0.14)}) -- ({f(x)},{f(y + 0.32)}) -- ({f(x - 0.12)},{f(y + 0.14)}) -- cycle;\n")
    elif sorte == "iris":
        for a in (90, 210, 330):
            cx, cy = x + 0.17 * cos(radians(a)), y + 0.17 * sin(radians(a))
            s += f"\\filldraw[fill=cB,draw=cB!60!black,line width=0.4pt,rotate around={{{a - 90}:({f(cx)},{f(cy)})}}] ({f(cx)},{f(cy)}) ellipse (0.12 and 0.2);\n"
    elif sorte == "lys":
        for a in range(0, 360, 60):
            cx, cy = x + 0.17 * cos(radians(a)), y + 0.17 * sin(radians(a))
            s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt,rotate around={{{a - 90}:({f(cx)},{f(cy)})}}] ({f(cx)},{f(cy)}) ellipse (0.09 and 0.19);\n"
        s += f"\\fill[otOrange!80!black] ({f(x)},{f(y)}) circle (0.05);\n"
    else:
        for a, (dx, dy) in ((35, (0.18, 0.12)), (-35, (-0.18, 0.12)), (0, (0.0, 0.38))):
            s += f"\\fill[cV,rotate around={{{a}:({f(x + dx)},{f(y + dy - 0.1)})}}] ({f(x + dx)},{f(y + dy - 0.1)}) ellipse (0.1 and 0.25);\n"
    return s


def ex_enonce():
    xs = [1.1, 2.6, 4.1, 5.6, 7.1]
    s = "\\draw[otInk!35,line width=1.5pt] (0.2,-1.55) rectangle (8.0,2.35);\n"
    s += "\\fill[otInk!5] (3.55,1.6) -- (4.65,1.6) -- (7.7,0.95) -- (0.5,0.95) -- cycle;\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!55,line width=0.6pt,rounded corners=3pt] (3.45,1.6) rectangle (4.75,2.05);\n"
    for k, c in enumerate("RVB"):
        s += f"\\fill[{COUL[c]}] ({f(3.75 + 0.35 * k)},1.825) circle (0.12);\n"
    s += noeud(4.85, 1.825, "projecteur", "legG", "west")
    for x, (nom, _) in zip(xs, VEG):
        s += tete(x, nom) + seau(x)
        s += noeud(x, -0.95, "\\strut " + nom, "leg", "north")
    return fig(s)


def tableau_vitrine(eclairage, meme=False):
    """Végétaux sous un éclairage : composantes diffusées, renvoyées, couleur perçue (et comparaison au blanc)."""
    tete_ = ["végétal", "diffuse", "renvoie", "paraît", None] + (["inchangé ?"] if meme else [])
    lignes = [tete_]
    res = []
    for nom, d in VEG:
        r = [c for c in "RVB" if c in d and c in eclairage]
        n = compo_vers_nom(r)
        ligne = [nom, lettres(d), lettres(r), NOM[n], None]
        if meme:
            ligne.append("oui" if n == compo_vers_nom(d) else "non")
        lignes.append(ligne)
        res.append((nom, n))
    larg = [1.6, 1.45, 1.45, 1.75, 0.8] + ([1.95] if meme else [])
    st = {(i, 3): CV for i in range(1, 6)}
    if meme:
        st.update({(i, 5): CV for i in range(1, 6)})
    s, xs = tableau(0, 0, larg, 0.56, lignes, st)
    for i, (nom, n) in enumerate(res):
        y = -(i + 1.5) * 0.56
        s += pastille(xs[4] + 0.2, y - 0.18, xs[5] - 0.2, y + 0.18, RVB_NOM[n])
    POINTS.setdefault("vitrine", {})["".join(sorted(eclairage))] = res
    return s, xs[-1]


def x_tableau(eclairage, titre, meme=False):
    s, larg = tableau_vitrine(eclairage, meme)
    return fig(noeud(larg / 2, 0.1, titre, "legG", "south") + s)


def x1_corrige():
    corps = ""
    for nom, mu, sig, c in (("S", 440, 28, "cB"), ("M", 535, 42, "cV"), ("L", 565, 48, "cR")):
        corps += f"\\addplot[{c},line width=1.2pt,domain=380:720,samples=150] {{exp(-((x-{mu})/{sig})^2)}};\n"
    corps += "\\node[leg,text=cB,anchor=south] at (axis cs:440,1.03) {bleu};\n"
    corps += "\\node[leg,text=cV!80!black,anchor=south] at (axis cs:528,1.03) {vert};\n"
    corps += "\\node[leg,text=cR,anchor=south west] at (axis cs:578,1.03) {rouge};\n"
    axe = ("\\begin{axis}[otWeb, axis lines=left, clip=false, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
           "width=6.6cm, height=4.6cm, xmin=380, xmax=720, ymin=0, ymax=1.3, xtick={400,500,600,700}, ytick={0,0.5,1}, "
           "yticklabels={$0$,$0{,}5$,$1$}, ymajorgrids=true, xmajorgrids=false, "
           "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}, "
           "xlabel={$\\lambda$ (nm)}, ylabel={sensibilité des cônes}]\n" + corps + "\\end{axis}\n")
    s = axe + noeud(2.6, -1.15, "trois types de cônes : vision des couleurs", LV, "north")
    return fig(s)


def x7_corrige():
    s1, _ = chaine(["J"], "RVB", 0, 0.9, "lumière\\\\des lys", fin="lys : jaunes", titre="film jaune\\\\de la vitre")
    s2, _ = chaine(["J"], "B", 0, -0.9, "lumière\\\\des iris", titres=False, fin="iris : noirs")
    return fig(s1 + s2)


def x8_corrige():
    items = [
        ("rouge $[1,\\,0,\\,0]$ et vert $[0,\\,1,\\,0]$", False, 0.55),
        ("\\texttt{ajoute} (max) : $[1,\\,1,\\,0]$, jaune\\\\synthèse additive", False, 0.85),
        ("\\texttt{filtre} vert (produit) : $[0,\\,1,\\,0]$\\\\synthèse soustractive : il sort du vert", True, 0.85),
    ]
    return fig(pile(items, 6.6))


FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x2_corrige"] = fig(projecteur("RV", titre="projecteur") + noeud(1.5, -1.6, "rouge + vert = jaune", LV, "north"))
FIGURES["x3_corrige"] = x_tableau("RV", "en lumière jaune (R et V)", meme=True)
FIGURES["x4_corrige"] = fig(chaine(["C", "M"])[0])
FIGURES["x5_corrige"] = x_tableau("B", "en lumière bleue (B seul)")
FIGURES["x6_corrige"] = x_tableau("RB", "en lumière magenta (R et B)")
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()
