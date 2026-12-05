# -*- coding: utf-8 -*-
r"""Figures du quiz « Les formes et les conversions d'énergie » (physique-chimie 3e, notion 526).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : dans chaque diagramme de conversion, énergie reçue = somme des énergies cédées (constantes ci-dessous,
relues par verif_quiz.py) ; la sortie thermique perdue figure toujours ; barres d'énergie à l'échelle ;
Epp = m g h recalculée. Une couleur par forme d'énergie (jamais de vert : le vert foncé est réservé aux réponses).
Énoncés sans vert ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig525_cours", Path(__file__).resolve().parents[3] / "525_gravitation-et-poids" / "figures" / "figures.py")
_c525 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c525)
personnage = _c525.personnage

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  rappel/.style={otMuted,line width=0.45pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.8cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""
FIGURES = {}
VD = "otGreenDark"
LV, LO, LN, LG, LR = "legV", "legO", "legN", "legG", "legR"
G = 9.8
COUL = {"électrique": "blue!65!black", "thermique": "red!70!black", "lumineuse": "orange!85!black",
        "cinétique": "cyan!55!black", "chimique": "violet!70!black", "de position": "brown!70!black"}

# ---------------------------------------------------------------- données relues par verif_quiz.py
A4 = {"kwh": 0.9}
B3 = {"recu": 750, "utile": 525}
B4 = {"recu": 160000, "utile": 148800}
B5 = {"recu": 2400, "utile": 600}
C2 = [("Le pot de 2 kg à 3 m", 2, 3, "pot, 2 kg, 3 m"), ("Le livre de 0,5 kg à 10 m", 0.5, 10, "livre, 0,5 kg, 10 m"),
      ("Le seau de 8 kg à 0,5 m", 8, 0.5, "seau, 8 kg, 0,5 m"), ("Le sac de 3 kg à 1 m", 3, 1, "sac, 3 kg, 1 m")]
C3 = {"m": 55, "h": 5.0}
C5 = {"V": 1.3, "h": 45, "prof": 18, "eta": 0.82}
X = {"m": 92, "h": 120, "recu": 96000, "utile": 72000, "h_c": 250, "eta_c": 0.88, "m_eau": 1000}


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def mill(n):
    s = str(int(round(n)))
    out = ""
    while len(s) > 3:
        out = "\\," + s[-3:] + out
        s = s[:-3]
    return s + out


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="leg", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def coche(x, y):
    return f"\\draw[{VD},line width=1.3pt,line cap=round,line join=round] ({f(x)},{f(y + 0.12)}) -- ({f(x + 0.1)},{f(y)}) -- ({f(x + 0.3)},{f(y + 0.28)});\n"


def notes_coche(x, y, lignes, pas=0.48):
    n = len(lignes)
    return notes(x + 0.42, y, lignes, pas) + coche(x, y - pas * (n - 1) - 0.36)


def tableau(lignes, larg, h=0.5, verts=(), oranges=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif (i, j) in oranges:
                s += f"\\fill[otOrange!14] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otOrange!80!black"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            if t:
                s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, w, t, vert=False, h=0.56):
    st, cad = (f"cel,text={VD}", f"fill=otGreen!16,draw={VD}") if vert else ("cel", "fill=otSky,draw=otInk!45")
    return (f"\\filldraw[{cad},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle ({f(x + w / 2)},{f(y + h / 2)});\n"
            + noeud(x, y, t, st))


def chaine(x, y, items, ops, fl=1.3):
    s, xc = "", x
    for i, (t, w, v) in enumerate(items):
        s += boite(xc + w / 2, y, w, t, v)
        xc += w
        if i < len(ops):
            s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] ({f(xc + 0.08)},{f(y)}) -- ({f(xc + fl - 0.08)},{f(y)});\n"
            s += noeud(xc + fl / 2, y + 0.1, ops[i], LN, "south")
            xc += fl
    return s


def diag(conv, entree, sorties, x0=0.0, y0=0.0, cor=True, haut=None, bas=None, ent=2.85):
    """Diagramme de conversion. entree : forme ou None (énoncé). sorties : [(forme, utile, valeur, texte_énoncé)].
    cor=False : flèches grises, aucune forme écrite (énoncé à compléter) ; haut / bas : textes sur la flèche d'entrée."""
    xc = x0 + ent
    s = f"\\node[conv] (C) at ({f(xc)},{f(y0)}) {{{conv}}};\n"
    col = COUL[entree] if (cor and entree) else "otInk!55"
    s += f"\\draw[flE,{col}] ({f(x0)},{f(y0)}) -- (C.west);\n"
    xm = x0 + 0.75
    if haut:
        s += noeud(xm, y0 + 0.16, haut, f"leg,text={col}" if cor else LN, "south")
    if bas:
        s += noeud(xm, y0 - 0.16, bas, "leg", "north")
    for i, (forme, utile, val, txt) in enumerate(sorties):
        dy = (0.75 - 1.5 * i) if any(v for _, _, v, _ in sorties) else (0.6 - 1.2 * i)
        col = COUL[forme] if cor else "otInk!55"
        s += f"\\draw[flE,{col}] ($(C.east)+(0,{f(dy * 0.35)})$) -- ($(C.east)+(0.45,{f(dy)})$) -- ($(C.east)+(1.1,{f(dy)})$);\n"
        if cor:
            mot = f"{{\\color{{{VD}}}(utile)}}" if utile else "(perdue)"
            lab = f"{forme}\\\\{mot}" + (f"\\\\{val}" if val else "")
            s += f"\\node[leg,anchor=west,text={col}] at ($(C.east)+(1.15,{f(dy)})$) {{{lab}}};\n"
        else:
            s += f"\\node[leg,anchor=west] at ($(C.east)+(1.15,{f(dy)})$) {{{txt}}};\n"
    return s


def barres(lignes, k, x_lab=0.0, h=0.32, pas=0.5):
    """Barres horizontales (étiquette, valeur, texte, couleur) ; la première en haut."""
    s = ""
    n = len(lignes)
    for i, (lab, v, tv, col) in enumerate(lignes):
        y = pas * (n - 1 - i)
        s += noeud(x_lab - 0.08, y, lab, "leg", "east")
        s += f"\\fill[{col}] ({f(x_lab)},{f(y - h / 2)}) rectangle ({f(x_lab + v * k)},{f(y + h / 2)});\n"
        s += noeud(x_lab + v * k + 0.08, y, tv, "leg", "west")
    s += f"\\draw[otInk!70,line width=0.6pt] ({f(x_lab)},{f(-0.3)}) -- ({f(x_lab)},{f(pas * (n - 1) + 0.3)});\n"
    return s


# ====================================================================== quiz 1 : formes et sources
def a1():
    s = "\\fill[brown!22] (-0.2,-0.25) rectangle (5.6,0);\n"
    s += "\\filldraw[fill=otOrange!60,draw=otInk!75,line width=0.6pt,rounded corners=3pt] (2.0,0.26) -- (2.1,0.34) -- (4.0,0.34) -- (4.1,0.26) -- (4.0,0.2) -- (2.1,0.2) -- cycle;\n"
    for x in (2.4, 3.7):
        s += f"\\fill[otInk!80] ({x},0.1) circle (0.1);\n\\fill[otInk!25] ({x},0.1) circle (0.035);\n"
    for k in range(3):
        y = 0.18 + 0.1 * k
        s += f"\\draw[otInk!50,line width=0.8pt] ({f(0.9 + 0.15 * k)},{f(y)}) -- ({f(1.75)},{f(y)});\n"
    s += "\\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] (4.3,0.6) -- (5.4,0.6);\n" + noeud(4.85, 0.68, "il roule", LN, "south")
    s += notes_coche(-0.2, -0.45, [("il est en mouvement :", LV), ("énergie cinétique", LV)])
    return fig(s)


def a2():
    lignes = [["source", "renouvelable ?"], ["gaz naturel", "non"], ["vent", "oui"], ["charbon", "non"]]
    t, L, bas = tableau(lignes, [2.6, 2.9], verts={(1, 0), (1, 1)})
    s = t + notes_coche(0.0, bas - 0.2, [("réserves formées en millions", LV), ("d’années : elles s’épuisent", LV)])
    return fig(s)


def a3():
    lignes = [["objet", "forme d’énergie"], ["bûche de bois sec", "chimique"], ["rocher (falaise)", "de position"],
              ["bouillotte chaude", "thermique"], ["faisceau d’un phare", "lumineuse"]]
    t, L, bas = tableau(lignes, [3.5, 3.0], verts={(i, 1) for i in range(1, 5)})
    s = t + notes_coche(0.0, bas - 0.2, [("une forme par objet : celle qui domine", LV)])
    return fig(s)


def a4():
    J = A4["kwh"] * 3.6e6
    s = notes(0.0, 1.0, [("$1$ kWh $= 3{,}6 \\times 10^{6}$ J", LN)])
    s += chaine(0.0, -0.05, [("$0{,}9$ kWh", 1.5, False), ("$3{,}24 \\times 10^{6}$ J", 2.4, True)], ["$\\times 3{,}6 \\times 10^{6}$"], fl=2.1)
    s += notes_coche(0.0, -0.6, [(f"$0{{,}}9 \\times 3{{,}}6 = 3{{,}}24$", LV)])
    assert abs(J - 3.24e6) < 1
    return fig(s)


def a5():
    s = f"\\fill[otGreen!12] (0,0) rectangle (3.0,-2.4);\n\\fill[otOrange!12] (3.2,0) rectangle (6.2,-2.4);\n"
    s += noeud(1.5, -0.1, "renouvelables", LV, "north") + noeud(4.7, -0.1, "non renouvelables", LO, "north")
    s += notes(0.15, -0.65, [("géothermie", "leg"), ("bois replanté", "leg"), ("marées", "leg")])
    s += notes(3.35, -0.65, [("charbon", "leg"), ("uranium", "leg")])
    s += notes_coche(0.0, -2.6, [("se reconstitue vite à l’échelle humaine", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_corrige"] = a4()
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : diagrammes, conservation, rendement
def b1():
    s = diag("ventilateur", "électrique", [("cinétique", True, "", ""), ("thermique", False, "", "")], haut="électrique")
    s += notes_coche(0.0, -1.2, [("utile : ce pour quoi on l’utilise,", LV), ("brasser l’air (mouvement des pales)", LV)])
    return fig(s)


def b2():
    s = diag("grille-pain", "électrique", [("thermique", True, "", ""), ("lumineuse", False, "", "")], haut="électrique")
    s += notes_coche(0.0, -1.2, [("on veut chauffer le pain :", LV), ("ici, la thermique est utile", LV)])
    s += notes(0.0, -2.2, [("lumière des résistances rougies : perdue", LO)])
    return fig(s)


def b3():
    r, u = B3["recu"], B3["utile"]
    s = diag("perceuse", "électrique", [("cinétique", True, f"${u}$ J", ""), ("thermique", False, f"${r - u}$ J", "")], haut="électrique", bas=f"${r}$ J")
    s += notes_coche(0.0, -1.6, [(f"$E_{{\\text{{perdue}}}} = {r} - {u} = {r - u}$ J", LV)])
    return fig(s)


def b4():
    r, u = B4["recu"], B4["utile"]
    k = 4.0 / r
    s = barres([("reçue", r, f"${mill(r)}$ J", "blue!35"), ("utile", u, f"${mill(u)}$ J", "otGreen!45"), ("perdue", r - u, f"${mill(r - u)}$ J", "red!35")], k, x_lab=1.1)
    s += notes_coche(0.0, -0.6, [(f"$\\eta = \\dfrac{{{mill(u)}}}{{{mill(r)}}} = 0{{,}}93 = 93\\ \\%$", LV)], pas=0.6)
    return fig(s)


def b5(cor=False):
    r, u = B5["recu"], B5["utile"]
    if not cor:
        s = diag("moteur", None, [("cinétique", True, "", f"${mill(u)}$ J\\\\roue qui tourne"), ("thermique", False, "", f"${mill(r - u)}$ J\\\\moteur chaud")],
                 cor=False, haut="essence", bas=f"${mill(r)}$ J", ent=2.4)
        return fig(s)
    s = diag("moteur", "chimique", [("cinétique", True, f"${mill(u)}$ J", ""), ("thermique", False, f"${mill(r - u)}$ J", "")], haut="chimique", bas=f"${mill(r)}$ J", ent=2.4)
    s += notes(0.0, -1.6, [(f"conservation : ${mill(r)} = {mill(u)} + {mill(r - u)}$", LN)])
    s += notes_coche(0.0, -2.1, [(f"$\\eta = \\dfrac{{{mill(u)}}}{{{mill(r)}}} = 0{{,}}25 = 25\\ \\%$", LV)], pas=0.6)
    return fig(s)


FIGURES["b1_corrige"] = b1()
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ====================================================================== quiz 3 : position, cinétique, centrale hydraulique
def pomme_pin(x, y):
    s = f"\\fill[brown!60!black] ({f(x)},{f(y)}) ellipse (0.13 and 0.2);\n"
    for k in range(3):
        yy = y - 0.12 + 0.12 * k
        s += f"\\draw[brown!35,line width=0.5pt] ({f(x - 0.11)},{f(yy)}) -- ({f(x + 0.11)},{f(yy)});\n"
    return s


def c1():
    s = "\\fill[brown!50!black] (0,0) rectangle (0.35,3.4);\n\\fill[olive!55] (0.17,3.6) ellipse (0.9 and 0.5);\n"
    s += "\\fill[brown!22] (-0.3,-0.25) rectangle (6.2,0);\n"
    s += pomme_pin(1.15, 2.9) + pomme_pin(1.15, 0.45)
    s += f"\\draw[otInk!45,line width=0.6pt,dashed,-{{Stealth[length=2mm]}}] (1.15,2.62) -- (1.15,0.75);\n"
    s += noeud(1.32, 2.9, "A", "leg", "west") + noeud(1.32, 0.45, "B", "leg", "west")
    k = 1.6
    for y, ep, ec in ((2.9, 1.0, 0.0), (0.45, 0.1, 0.9)):
        x0 = 3.9
        s += noeud(x0 - 0.05, y + 0.17, "position", "leg,text=brown!70!black", "east") + noeud(x0 - 0.05, y - 0.17, "cinétique", "leg,text=cyan!55!black", "east")
        s += f"\\fill[brown!55] ({f(x0)},{f(y + 0.06)}) rectangle ({f(x0 + ep * k)},{f(y + 0.28)});\n"
        if ec:
            s += f"\\fill[cyan!45] ({f(x0)},{f(y - 0.28)}) rectangle ({f(x0 + ec * k)},{f(y - 0.06)});\n"
        s += f"\\draw[otInk!60,line width=0.5pt] ({f(x0)},{f(y - 0.32)}) -- ({f(x0)},{f(y + 0.32)});\n"
    s += notes(-0.3, -0.4, [("A : début de la chute ; B : fin", LN)])
    s += notes_coche(-0.3, -0.9, [("en tombant : l’énergie de position est", LV), ("convertie en énergie cinétique", LV)])
    return fig(s)


def c2():
    vals = [(lab, m * G * h) for _, m, h, lab in C2]
    vals.sort(key=lambda t: t[1])
    k = 0.055
    s = barres([(lab, v, f"${fr(v) if v % 1 else int(v)}$ J", "brown!45") for lab, v in vals], k, x_lab=2.6)
    s += notes(0.0, -0.6, [("$E_{pp} = m \\times g \\times h$ ($g$ commun) :", LN)])
    s += notes_coche(0.0, -1.1, [("$29{,}4 < 39{,}2 < 49 < 58{,}8$ (en J)", LV)])
    return fig(s)


def c3():
    m, h = C3["m"], C3["h"]
    s = "\\fill[blue!12] (-0.3,-0.6) rectangle (5.6,0);\n\\draw[blue!45,line width=0.7pt] (-0.3,0) -- (5.6,0);\n"
    s += "\\fill[otInk!35] (0.0,-0.6) rectangle (0.3,2.5);\n\\fill[otInk!55] (0.0,2.5) rectangle (1.6,2.62);\n"
    s += personnage(1.35, 2.62, 0.95, haut="red!55", bras=[(1.55, 3.4), (1.15, 3.4)])
    s += f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (2.1,0) -- (2.1,2.5);\n"
    s += noeud(2.2, 1.25, f"$h = {fr(h)}$ m", "leg", "west")
    s += notes(2.9, 3.4, [(f"$m = {m}$ kg", LN)])
    s += notes_coche(-0.3, -0.85, [(f"$E_{{pp}} = {m} \\times 9{{,}}8 \\times {fr(h)} = {mill(m * G * h)}$ J", LV)])
    return fig(s)


def c4():
    etapes = [("lac (en hauteur)", "de position"), ("conduite forcée", "cinétique"), ("turbine", "cinétique"), ("alternateur", "électrique")]
    s = ""
    for i, (lieu, forme) in enumerate(etapes):
        y = -0.9 * i
        vert = lieu == "alternateur"
        s += boite(1.4, y, 2.8, lieu, vert)
        if i:
            s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (1.4,{f(y + 0.62)}) -- (1.4,{f(y + 0.3)});\n"
        s += noeud(2.95, y, f"énergie {forme}", f"leg,text={COUL[forme]}", "west")
    s += notes_coche(0.0, -3.35, [("l’alternateur convertit l’énergie", LV), ("cinétique en énergie électrique", LV)])
    return fig(s)


def c5(cor=False):
    V, h, p = C5["V"], C5["h"], C5["prof"]
    k = 0.066   # cm par m (hauteur de chute 45 m → 2,97 cm)
    ys = h * k           # surface du lac
    yf = ys - p * k      # fond du lac
    s = f"\\fill[blue!14] (0,{f(yf)}) rectangle (1.9,{f(ys)});\n\\draw[blue!45,line width=0.7pt] (0,{f(ys)}) -- (1.9,{f(ys)});\n"
    s += f"\\fill[brown!30] (0,{f(yf - 0.15)}) rectangle (1.9,{f(yf)});\n"
    s += f"\\fill[otInk!40] (1.9,{f(yf - 0.15)}) -- (1.9,{f(ys + 0.25)}) -- (2.2,{f(ys + 0.25)}) -- (2.5,{f(yf - 0.15)}) -- cycle;\n"
    s += f"\\draw[otInk!70,line width=2.4pt] (2.0,{f(yf + 0.1)}) -- (4.2,0.25);\n"
    s += "\\filldraw[fill=otOrange!25,draw=otInk!70,line width=0.6pt] (3.85,-0.15) rectangle (5.25,0.55);\n"
    s += noeud(4.55, 0.2, "turbine", "leg", "center")
    s += "\\fill[brown!22] (-0.2,-0.4) rectangle (6.3,-0.15);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (5.7,0.2) -- (5.7,{f(ys)});\n"
    s += f"\\draw[rappel,dashed] (1.9,{f(ys)}) -- (5.8,{f(ys)});\n"
    s += noeud(5.62, (0.55 + ys) / 2 + 0.2, f"${h}$ m", "leg", "east")
    s += f"\\draw[otInk!70,line width=0.7pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] (0.35,{f(yf)}) -- (0.35,{f(ys)});\n"
    s += noeud(0.42, (yf + ys) / 2, f"${p}$ m", "leg", "west")
    s += noeud(0.95, ys + 0.1, "lac", LN, "south") + noeud(2.9, 0.75, "conduite", LG, "north east")
    s += notes(-0.2, -0.45, [(f"hauteur de chute : ${h}$ m", LG), (f"profondeur du lac : ${p}$ m", LG)])
    if cor:
        m = V * 1000
        E = m * G * h
        s += notes(-0.2, -1.5, [(f"$m = {mill(m)}$ kg", LN), (f"$E_{{pp}} = {mill(m)} \\times 9{{,}}8 \\times {h} = {mill(E)}$ J", LN),
                                (f"électrique : ${fr(C5['eta'], 2)} \\times {mill(E)} = {mill(E * C5['eta'])}$ J", LN)])
        s += notes_coche(-0.2, -2.94, [(f"perdue : ${mill(E)} - {mill(E * C5['eta'])} = {mill(E - E * C5['eta'])}$ J", LV)])
    return fig(s)


FIGURES["c1_corrige"] = c1()
FIGURES["c2_corrige"] = c2()
FIGURES["c3_corrige"] = c3()
FIGURES["c4_corrige"] = c4()
FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ====================================================================== épreuve : le vélo à assistance électrique
def velo(x, y, k=1.0):
    """VAE de profil, roue arrière au contact du sol en (x, y)."""
    r = 0.3 * k
    xa, xb = x, x + 1.05 * k
    s = ""
    for xx in (xa, xb):
        s += f"\\draw[otInk!80,line width=1.0pt] ({f(xx)},{f(y + r)}) circle ({f(r)});\n"
    yc = y + r
    s += f"\\draw[otNavy,line width=1.3pt,line join=round] ({f(xa)},{f(yc)}) -- ({f(x + 0.45 * k)},{f(yc)}) -- ({f(x + 0.3 * k)},{f(yc + 0.5 * k)}) -- ({f(xa)},{f(yc)}) ({f(x + 0.45 * k)},{f(yc)}) -- ({f(x + 0.9 * k)},{f(yc + 0.5 * k)}) -- ({f(x + 0.3 * k)},{f(yc + 0.5 * k)}) ({f(x + 0.9 * k)},{f(yc + 0.5 * k)}) -- ({f(xb)},{f(yc)});\n"
    s += f"\\filldraw[fill=otOrange!60,draw=otInk!70,line width=0.4pt] ({f(x + 0.55 * k)},{f(yc + 0.08 * k)}) rectangle ({f(x + 0.78 * k)},{f(yc + 0.3 * k)});\n"
    return s


def x_contexte():
    s = "\\fill[olive!25] (1.0,0) -- (4.8,1.98) -- (6.2,1.98) -- (6.2,0) -- cycle;\n"
    s += "\\draw[otInk!60,line width=1.0pt] (1.0,0) -- (4.8,1.98) -- (6.2,1.98);\n"
    s += "\\fill[brown!22] (-0.4,-0.25) rectangle (6.2,0);\n\\draw[otInk!60,line width=1.0pt] (-0.4,0) -- (1.0,0);\n"
    s += velo(-0.25, 0.0, 0.75)
    s += "\\draw[otInk!70,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (5.4,0.05) -- (5.4,1.93);\n"
    s += noeud(5.33, 1.0, "$120$ m", "leg", "east")
    s += noeud(2.6, 1.15, "la côte", LG, "south east")
    s += noeud(1.0, -0.35, "Malik et son vélo : $92$ kg", LN, "north west")
    return fig(s)


def x1():
    s = boite(1.0, 0.0, 2.0, "aliments") + boite(5.0, 0.0, 2.0, "muscles")
    s += f"\\draw[{COUL['chimique']},line width=1.6pt,-{{Stealth[length=2.6mm]}}] (2.08,0) -- (3.92,0);\n"
    s += noeud(3.0, 0.1, "chimique", f"leg,text={COUL['chimique']}", "south")
    s += notes_coche(0.0, -0.55, [("les aliments stockent", LV), ("de l’énergie chimique", LV)])
    s += notes(0.0, -1.6, [("muscles : chimique → cinétique (pédaler)", LN), ("+ thermique (Malik a chaud)", LN)])
    return fig(s)


def x2():
    lignes = [["source", "renouvelable ?"], ["eau du barrage", "oui"]]
    t, L, bas = tableau(lignes, [2.9, 2.9], verts={(1, 0), (1, 1)})
    s = t + notes_coche(0.0, bas - 0.2, [("la pluie et la neige remplissent", LV), ("le lac : l’eau se renouvelle", LV)])
    return fig(s)


def x3():
    s = diag("moteur", "électrique", [("cinétique", True, "", ""), ("thermique", False, "", "")], haut="électrique")
    s += notes_coche(0.0, -1.2, [("reçue : électrique (batterie) ;", LV), ("utile : cinétique (le vélo avance)", LV)])
    return fig(s)


def x4():
    r, u = X["recu"], X["utile"]
    k = 4.0 / r
    s = barres([("reçue", r, f"${mill(r)}$ J", "blue!35"), ("utile", u, f"${mill(u)}$ J", "otGreen!45"), ("perdue", r - u, f"${mill(r - u)}$ J", "red!35")], k, x_lab=1.1)
    s += notes_coche(0.0, -0.6, [(f"$\\eta = \\dfrac{{{mill(u)}}}{{{mill(r)}}} = 0{{,}}75 = 75\\ \\%$", LV)], pas=0.6)
    return fig(s)


def x5():
    m, h = X["m"], X["h"]
    s = "\\fill[olive!25] (0,0) -- (3.6,1.55) -- (3.6,0) -- cycle;\n\\draw[otInk!60,line width=1.0pt] (0,0) -- (3.6,1.55);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-0.2,0) -- (4.4,0);\n"
    s += "\\draw[otInk!70,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (4.0,0) -- (4.0,1.55);\n"
    s += noeud(4.08, 0.78, f"$h = {h}$ m", "leg", "west")
    s += notes(-0.2, -0.3, [(f"$E_{{pp}} = m \\times g \\times h$, avec $m = {m}$ kg", LN)])
    s += notes_coche(-0.2, -0.8, [(f"$E_{{pp}} = {m} \\times 9{{,}}8 \\times {h} = {mill(m * G * h)}$ J", LV)])
    return fig(s)


def x6():
    etapes = [("en haut : de position", "de position", False), ("descente : cinétique", "cinétique", False),
              ("freinage : thermique (freins)", "thermique", True)]
    s = ""
    for i, (t, forme, vert) in enumerate(etapes):
        y = -0.95 * i
        s += boite(2.6, y, 5.2, t, vert)
        if i:
            s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (2.6,{f(y + 0.67)}) -- (2.6,{f(y + 0.3)});\n"
    s += notes(0.0, -2.35, [("frottements de l’air : un peu", LO), ("d’énergie thermique dans la descente", LO)])
    s += notes_coche(0.0, -3.35, [("l’énergie se conserve :", LV), ("elle change de forme", LV)])
    return fig(s)


def x7():
    hc, eta, me = X["h_c"], X["eta_c"], X["m_eau"]
    Epp = me * G * hc
    Eel = Epp * eta
    s = notes(0.0, 0.0, [(f"$E_{{pp}} = \\dfrac{{E_{{\\text{{élec}}}}}}{{\\eta}} = \\dfrac{{{fr(Eel / 1e6, 3)} \\times 10^{{6}}}}{{{fr(eta, 2)}}} = {fr(Epp / 1e6, 2)} \\times 10^{{6}}$ J", LN),
                         (f"$m = \\dfrac{{E_{{pp}}}}{{g \\times h}} = \\dfrac{{{fr(Epp / 1e6, 2)} \\times 10^{{6}}}}{{9{{,}}8 \\times {hc}}}$", LN)], pas=0.95)
    s += notes_coche(0.0, -2.0, [(f"$m = {mill(me)}$ kg, soit $1$ m$^3$ d’eau", LV)])
    return fig(s)


def x8():
    etapes = [("eau du lac", "de position", ""), ("eau qui descend", "cinétique", "turbine, alternateur"), ("réseau, prise", "électrique", "recharge"),
              ("batterie", "chimique", "décharge"), ("moteur", "électrique", "moteur"), ("vélo qui avance", "cinétique", "")]
    s = ""
    for i, (lieu, forme, conv) in enumerate(etapes):
        y = -0.82 * i
        s += boite(1.3, y, 2.6, forme, i == len(etapes) - 1)
        s += noeud(2.75, y, lieu, LG, "west")
        if i:
            s += f"\\draw[otInk!70,line width=0.8pt,-{{Stealth[length=2mm]}}] (1.3,{f(y + 0.54)}) -- (1.3,{f(y + 0.28)});\n"
    s += notes_coche(0.0, -0.82 * len(etapes) + 0.2, [("de position → cinétique → électrique →", LV), ("chimique → électrique → cinétique", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = x3()
FIGURES["x4_corrige"] = x4()
FIGURES["x5_corrige"] = x5()
FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
