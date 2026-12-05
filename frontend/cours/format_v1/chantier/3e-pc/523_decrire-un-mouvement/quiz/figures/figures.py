# -*- coding: utf-8 -*-
r"""Figures du quiz « Décrire un mouvement » (physique-chimie 3e, notion 523).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Rigueur : chronophotographies calculées à partir de lois horaires (positions à intervalles de temps égaux),
graphiques v(t) et d(t) tracés à partir de leurs points (BUS, JOG, MONTEE), orbite géostationnaire à l'échelle
(rayon de la Terre / rayon de l'orbite = 6 371 / 42 000) ; tout est relu par verif_quiz.py.
Énoncés sans vert ; largeur ≤ 7 cm ; aucun texte posé sur un trait.
Vert foncé = réponses (corrigés seulement), orange = erreurs.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig523_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
personnage, graphe, ligne = _cours.personnage, _cours.graphe, _cours.ligne

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
  orbite/.style={otInk!45,line width=0.6pt},
}
"""
FIGURES = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = "legV"
LO = "legO"
LN = "legN"
LG = "legG"

# ---------------------------------------------------------------- données relues par verif_quiz.py
DAUPHIN = [(0.7 * i, 0.11 * i * (8 - i)) for i in range(9)]          # a4 : x uniforme, y parabolique (cm)
SKI = [0, 0.4, 1.2, 2.4, 4.0, 6.0]                                    # b1 : abscisses le long de la pente (cm, écarts +0,4)
SKI_DT = 0.5
BOWLING = {"ecart_m": 1.75, "dt_s": 0.25, "n": 5}                     # b2
SERVICE_MS = 40                                                       # b3
B4 = [("le rameur", 4, "m/s"), ("la coureuse", 5.7, "m/s"), ("la trottinette", 21, "km/h"),
      ("le scooter", 50, "km/h"), ("le cheval au galop", 15, "m/s")]  # b4, dans l'ordre croissant
B5 = {"d_km": 36, "h": 1, "min": 20}                                  # b5
BUS = [(0, 0), (12, 12), (30, 12), (39, 0)]                           # c1, c3 : v(t), s et m/s
JOG = [(0, 0), (20, 3), (25, 3), (45, 6)]                             # c2 : d(t), min et km
EOL = {"R_m": 45, "T_s": 5}                                           # c4
GEO = {"R_km": 42000, "T_h": 24, "R_terre_km": 6371}                  # c5
MONTEE = [(0, 0), (5, 3), (25, 3), (30, 0)]                           # épreuve : v(t) verticale, s et m/s
TRAJET = {"d_km": 6.4, "min": 8}                                      # x4
CERCLE = {"R_m": 20, "T_s": 25}                                       # x7


def altitude(t):
    """Hauteur (m) du drone à l'instant t, intégrée depuis le graphique MONTEE (phases linéaires)."""
    h, (t0, v0) = 0.0, MONTEE[0]
    for t1, v1 in MONTEE[1:]:
        if t <= t0:
            break
        tt = min(t, t1)
        vt = v0 + (v1 - v0) * (tt - t0) / (t1 - t0)
        h += (v0 + vt) / 2 * (tt - t0)
        t0, v0 = t1, v1
    return h


X3_T = list(range(8))                                                  # x3 : une position par seconde
X3_Y = [altitude(t) for t in X3_T]
X3_CM = 0.25                                                          # cm par mètre


def f(v):
    return f"{v:.3f}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.48):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite_t(x, y, t, w, h=0.6, vert=False):
    rem, cont, st = ("otGreen!18", VD, f"cel,text={VD}") if vert else ("otSky", "otNavy", "cel")
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def fleche(x0, y0, x1, y1, st="fl"):
    return f"\\draw[{st}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


FLV = f"{VD},line width=0.9pt,-{{Stealth[length=2.2mm]}}"


def rappel(x0, y0, x1, y1):
    return f"\\draw[rappel] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, r=0.07, col="otNavy"):
    return f"\\fill[{col}] ({f(x)},{f(y)}) circle ({r});\n"


def cote(x0, x1, y, t, st=LV, dessous=True):
    """Cote horizontale à double flèche, texte au-dessous (ou au-dessus)."""
    s = f"\\draw[{VD if st == LV else 'otNavy'},line width=0.6pt,<->,>={{Stealth[length=1.6mm]}}] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"
    return s + noeud((x0 + x1) / 2, y - 0.08 if dessous else y + 0.08, t, st, "north" if dessous else "south")


def tableau(lignes, larg, h=0.5, verts=()):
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


def accolade_v(x, y0, y1, t, st=LV):
    """Accolade verticale à droite d'une colonne de points, texte à droite."""
    s = (f"\\draw[{VD},line width=0.7pt,decorate,decoration={{brace,amplitude=4pt}}] ({f(x)},{f(y1)}) -- ({f(x)},{f(y0)});\n")
    return s + noeud(x + 0.22, (y0 + y1) / 2, t, st, "west")


# ====================================================================== quiz 1 : référentiel, trajectoire
def avion(siege="otInk!35"):
    s = ("\\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.8pt,rounded corners=12pt] (0,0) rectangle (4.3,0.95);\n"
         "\\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.8pt,line join=round] (0.25,0.9) -- (0.05,1.6) -- (0.55,1.6) -- (1.05,0.9);\n"
         "\\filldraw[fill=otNavy!15,draw=otInk!70,line width=0.7pt,line join=round] (1.7,0.3) -- (2.7,0.3) -- (2.15,-0.45) -- (1.65,-0.45) -- cycle;\n")
    for k in range(8):
        s += f"\\filldraw[fill=cyan!10,draw=otInk!40,line width=0.4pt] ({f(1.2 + 0.36 * k)},0.66) circle (0.09);\n"
    s += f"\\fill[{siege},rounded corners=1.5pt] (2.95,0.12) rectangle (3.05,0.5);\n"
    s += personnage(3.15, 0.2, 0.62, haut="otOrange!75", assis="plie")
    return s


def a1():
    s = avion(VD) + fleche(1.2, 2.0, 3.5, 2.0, "flN") + noeud(2.35, 2.08, "sens du vol", LN, "south")
    s += notes(-0.1, -0.7, [("immobile par rapport à son siège", LV), ("en mouvement par rapport au sol", LN)])
    return fig(s)


def a2():
    s = "\\fill[blue!8] (-0.5,0) rectangle (5.6,-0.3);\n\\draw[blue!45,line width=0.8pt] (-0.5,0) -- (5.6,0);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (-0.3,0) -- (0.3,0) -- (0.18,1.7) -- (-0.18,1.7) -- cycle;\n"
    for y0, y1 in ((0.35, 0.65), (0.95, 1.25)):
        w0, w1 = 0.3 - 0.12 * y0 / 1.7, 0.3 - 0.12 * y1 / 1.7
        s += f"\\fill[red!55] ({f(-w0)},{y0}) -- ({f(w0)},{y0}) -- ({f(w1)},{y1}) -- ({f(-w1)},{y1}) -- cycle;\n"
    s += "\\filldraw[fill=yellow!60,draw=otInk!70,line width=0.6pt] (-0.15,1.7) rectangle (0.15,1.95);\n"
    s += "\\filldraw[fill=red!55,draw=otInk!70,line width=0.6pt,line join=round] (-0.2,1.95) -- (0.2,1.95) -- (0,2.15) -- cycle;\n"
    s += "\\filldraw[fill=otInk!55,draw=otInk!70,line width=0.6pt,line join=round] (3.05,0.0) -- (4.25,0.0) -- (4.5,0.32) -- (2.8,0.32) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.8pt] (3.65,0.32) -- (3.65,1.35);\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt,line join=round] (3.7,1.3) -- (3.7,0.45) -- (4.35,0.45) -- cycle;\n"
    s += fleche(4.65, 0.6, 5.5, 0.6, "flN")
    s += cote(0.35, 2.75, -0.55, "distance qui augmente", LV)
    s += notes(-0.4, -1.1, [("par rapport au bateau : le phare bouge", LV), ("par rapport au sol : il est immobile", LN)])
    return fig(s)


def a3():
    s = ""
    cases = [(0, 0, "une pomme\\\\qui tombe", "rectiligne"), (3.3, 0, "l’extrémité de\\\\l’aiguille des minutes", "circulaire"),
             (0, -2.85, "une balle\\\\lancée en lob", "curviligne"), (3.3, -2.85, "la valise,\\\\par rapport au train", "un point :\\\\immobile")]
    for x, y0, obj, typ in cases:
        cx = x + 1.5
        s += noeud(cx, y0, obj, LN, "north")
        y = y0 - 0.35
        if typ == "rectiligne":
            s += f"\\draw[{VD},dashed,line width=0.6pt] ({f(cx)},{f(y - 0.6)}) -- ({f(cx)},{f(y - 1.65)});\n"
            for k, d in enumerate((0, 0.18, 0.38, 0.62, 0.9)):
                s += point(cx, y - 0.7 - d, 0.09 if k == 0 else 0.07, "red!60" if k == 0 else "otNavy")
        elif typ == "circulaire":
            s += f"\\draw[{VD},dashed,line width=0.6pt] ({f(cx)},{f(y - 1.25)}) circle (0.45);\n"
            s += f"\\draw[otInk!70,line width=1.0pt] ({f(cx)},{f(y - 1.25)}) -- ({f(cx + 0.32)},{f(y - 0.93)});\n"
            s += point(cx, y - 1.25, 0.05, "otInk!70") + point(cx + 0.318, y - 0.932, 0.06)
        elif typ == "curviligne":
            pts = [(cx - 1.1 + 0.275 * i, y - 1.55 + 0.055 * i * (8 - i)) for i in range(9)]
            s += f"\\draw[{VD},dashed,line width=0.6pt] plot[smooth] coordinates {{{' '.join(f'({f(a)},{f(b)})' for a, b in pts)}}};\n"
            s += "".join(point(a, b, 0.06) for a, b in pts)
        else:
            s += f"\\filldraw[fill=brown!45,draw=otInk!70,line width=0.6pt,rounded corners=1.5pt] ({f(cx - 0.3)},{f(y - 1.45)}) rectangle ({f(cx + 0.3)},{f(y - 1.0)});\n"
            s += f"\\draw[otInk!70,line width=0.7pt] ({f(cx - 0.1)},{f(y - 1.0)}) -- ({f(cx - 0.1)},{f(y - 0.92)}) -- ({f(cx + 0.1)},{f(y - 0.92)}) -- ({f(cx + 0.1)},{f(y - 1.0)});\n"
            s += point(cx, y - 1.225, 0.06, VD)
        s += noeud(cx, y - 1.75 if typ != "un point :\\\\immobile" else y - 1.6, typ, LV, "north")
    return fig(s)


def dauphin(cor):
    s = "\\fill[blue!8] (-0.4,0) rectangle (6.0,-0.35);\n\\draw[blue!45,line width=0.8pt] (-0.4,0) -- (6.0,0);\n"
    if cor:
        s += (f"\\draw[{VD},dashed,line width=0.7pt] plot[smooth] coordinates "
              f"{{{' '.join(f'({f(a)},{f(b)})' for a, b in DAUPHIN)}}};\n")
    s += "".join(point(a, b) for a, b in DAUPHIN)
    s += noeud(2.8, -0.45, "positions à intervalles de temps égaux", LG, "north")
    if cor:
        s += noeud(2.8, max(b for _, b in DAUPHIN) + 0.15, "positions sur une courbe : curviligne", LV, "south")
    return fig(s)


def a5():
    s = "\\filldraw[fill=otSky,draw=otNavy,line width=0.8pt] (0,0) circle (1.2);\n"
    s += point(0, 0, 0.06, "otInk!70")
    s += f"\\draw[{VD},dashed,line width=0.8pt] (0,0) circle (0.8);\n"
    s += point(0.8, 0, 0.09, "orange!85!black") + rappel(0.86, 0.05, 1.5, 0.55) + noeud(1.52, 0.55, "gommette", "leg", "west")
    s += point(-0.3, 0.25, 0.13, "otOrange!75") + rappel(-0.36, 0.36, -0.95, 1.3) + noeud(-0.95, 1.3, "Lucas", LN, "south")
    s += "\\draw[otNavy,line width=0.9pt,-{Stealth[length=2.2mm]}] (-1.25,-0.72) arc[start angle=210,end angle=250,radius=1.45];\n"
    s += point(2.35, -0.95, 0.13, "blue!45") + noeud(2.35, -1.1, "sa mère (au sol)", LN, "north")
    s += notes(-1.3, -1.75, [("pour la mère : trajectoire circulaire", LV), ("pour Lucas : gommette immobile", LV),
                             ("Lucas bouge par rapport à sa mère,", LV), ("et sa mère par rapport à Lucas", LV)])
    return fig(s)


FIGURES["a1_corrige"] = a1()
FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = a3()
FIGURES["a4_enonce"] = dauphin(False)
FIGURES["a4_corrige"] = dauphin(True)
FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2 : évolution de la vitesse, vitesse moyenne
ANG = math.radians(20)
U, NRM = (math.cos(ANG), -math.sin(ANG)), (math.sin(ANG), math.cos(ANG))
SKI_CM = 1.0


def ski(cor):
    p = lambda s, d=0.0: (s * U[0] + d * NRM[0], s * U[1] + d * NRM[1])
    a, b = p(-0.3), p(6.4)
    s = (f"\\fill[otSky!60] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])}) -- ({f(b[0])},{f(b[1] - 0.3)}) -- ({f(a[0])},{f(b[1] - 0.3)}) -- cycle;\n"
         f"\\draw[otInk!60,line width=0.8pt] ({f(a[0])},{f(a[1])}) -- ({f(b[0])},{f(b[1])});\n")
    if cor:
        c0, c1 = p(SKI[0] * SKI_CM, 0.14), p(SKI[-1] * SKI_CM, 0.14)
        s += f"\\draw[{VD},dashed,line width=0.7pt] ({f(c0[0])},{f(c0[1])}) -- ({f(c1[0])},{f(c1[1])});\n"
    for x in SKI:
        q = p(x * SKI_CM, 0.14)
        s += point(*q)
    s += noeud(6.3, 0.3, f"une position toutes les ${fr(SKI_DT)}$ s", LG, "north east")
    if cor:
        e = [SKI[i + 1] - SKI[i] for i in range(len(SKI) - 1)]
        s += notes(-0.3, b[1] - 0.45, [("écarts : " + " ; ".join(f"${fr(v * SKI_CM)}$" for v in e) + " cm", LV),
                                      ("positions alignées : rectiligne", LV), ("écarts de plus en plus grands : accéléré", LV)])
    return fig(s)


def b2():
    k = 0.8
    s = "\\fill[brown!12] (-0.3,-0.25) rectangle (6.2,0.25);\n\\draw[otInk!50,line width=0.6pt] (-0.3,-0.25) -- (6.2,-0.25);\n"
    s += "\\draw[otInk!50,line width=0.6pt] (-0.3,0.25) -- (6.2,0.25);\n"
    for i in range(BOWLING["n"]):
        s += point(i * BOWLING["ecart_m"] * k, 0, 0.13, "otInk!65")
    s += cote(0, BOWLING["ecart_m"] * k, -0.5, f"${fr(BOWLING['ecart_m'], 2)}$ m en ${fr(BOWLING['dt_s'], 2)}$ s", LV)
    v = BOWLING["ecart_m"] / BOWLING["dt_s"]
    s += notes(-0.3, -1.15, [("écarts égaux, positions alignées :", LV), ("rectiligne uniforme", LV),
                             (f"$v = {fr(BOWLING['ecart_m'], 2)} \\div {fr(BOWLING['dt_s'], 2)} = {fr(v)}$ m/s", LV)])
    return fig(s)


def b3():
    s = boite_t(0, 0, f"${SERVICE_MS}$ m/s", 1.7) + boite_t(4.0, 0, f"${round(SERVICE_MS * 3.6)}$ km/h", 2.0, vert=True)
    s += fleche(0.95, 0, 2.9, 0, FLV) + noeud(1.92, 0.1, "$\\times 3{,}6$", LV, "south")
    s += notes(-0.85, -0.6, [("$1$ m/s $= 3\\,600$ m/h $= 3{,}6$ km/h", LN), (f"${SERVICE_MS} \\times 3{{,}}6 = {round(SERVICE_MS * 3.6)}$ km/h", LV)])
    return fig(s)


def kmh(v, u):
    return v * 3.6 if u == "m/s" else v


def num(v):
    return fr(v) if v % 1 else str(int(v))


def b4():
    lignes = [["", "vitesse", "km/h"]]
    for k, (nom, v, u) in enumerate(B4):
        w = kmh(v, u)
        lignes.append([f"{k + 1}. {nom}", f"${num(v)}$ {u}", f"${num(round(w, 1))}$"])
    s, w, bas = tableau(lignes, [3.6, 1.6, 1.3], h=0.48, verts={(i, 2) for i in range(1, 6)})
    s += notes(0, bas - 0.1, [("on convertit tout en km/h : m/s $\\times 3{,}6$", LN)])
    return fig(s)


def b5():
    k = 3.6
    tot = B5["h"] + B5["min"] / 60
    s = f"\\fill[otSky] (0,0) rectangle ({f(k)},0.35);\n\\fill[otGreen!25] ({f(k)},0) rectangle ({f(tot * k)},0.35);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,0) rectangle ({f(tot * k)},0.35);\n\\draw[otInk!70,line width=0.6pt] ({f(k)},0) -- ({f(k)},0.35);\n"
    s += f"\\draw[{VD},line width=0.9pt] ({f(k)},0) rectangle ({f(tot * k)},0.35);\n"
    s += noeud(k / 2, 0.42, "$60$ min $= 1$ h", LN, "south") + noeud((k + tot * k) / 2, 0.42, f"${B5['min']}$ min", LV, "south")
    s += noeud(0, -0.05, "$0$", "leg", "north") + noeud(k, -0.05, "$1$ h", "leg", "north")
    s += noeud(tot * k, -0.05, f"${B5['h']}$ h ${B5['min']}$", "leg", "north")
    s += notes(-0.2, -0.65, [(f"${B5['min']}$ min $= \\dfrac{{{B5['min']}}}{{60}}$ h $= \\dfrac{{1}}{{3}}$ h", LV),
                             ("$t = \\dfrac{4}{3}$ h $\\approx 1{,}33$ h (et non $1{,}20$ h)", LV),
                             (f"$v = {B5['d_km']} \\div \\dfrac{{4}}{{3}} = {round(B5['d_km'] / tot)}$ km/h", LV)], pas=0.72)
    return fig(s)


FIGURES["b1_enonce"] = ski(False)
FIGURES["b1_corrige"] = ski(True)
FIGURES["b2_corrige"] = b2()
FIGURES["b3_corrige"] = b3()
FIGURES["b4_corrige"] = b4()
FIGURES["b5_corrige"] = b5()


# ====================================================================== quiz 3 : graphiques, mouvement circulaire
KT_BUS, KV_BUS = 0.12, 0.2


def bus(mode):
    kt, kv = KT_BUS, KV_BUS
    s = graphe(45, 14, kt, kv, 5, 2, "$t$ (s)", "$v$ (m/s)")
    (t1, v1), (t2, _) = BUS[1], BUS[2]
    if mode == "c3":
        s += f"\\fill[otGreen!18] ({f(t1 * kt)},0) rectangle ({f(t2 * kt)},{f(v1 * kv)});\n"
    s += ligne(BUS, kt, kv)
    if mode == "c1":
        s += f"\\draw[{VD},line width=2.2pt] ({f(t1 * kt)},{f(v1 * kv)}) -- ({f(t2 * kt)},{f(v1 * kv)});\n"
        s += noeud((t1 + t2) / 2 * kt, v1 * kv + 0.1, "palier : vitesse constante", LV, "south")
        s += notes(-0.4, -0.65, [(f"de ${t1}$ s à ${t2}$ s : $v = {v1}$ m/s", LV), ("vitesse constante : mouvement uniforme", LV)])
    elif mode == "c3":
        s += f"\\draw[{VD},line width=2.2pt] ({f(t1 * kt)},{f(v1 * kv)}) -- ({f(t2 * kt)},{f(v1 * kv)});\n"
        s += rappel(t1 * kt, 0, t1 * kt, v1 * kv) + rappel(t2 * kt, 0, t2 * kt, v1 * kv)
        s += notes(-0.4, -0.65, [(f"palier : ${v1}$ m/s pendant ${t2} - {t1} = {t2 - t1}$ s", LV),
                                 (f"$d = {v1} \\times {t2 - t1} = {v1 * (t2 - t1)}$ m", LV)])
    return fig(s)


KT_JOG, KD_JOG = 0.1, 0.38


def jog(cor):
    kt, kd = KT_JOG, KD_JOG
    s = graphe(50, 7, kt, kd, 10, 1, "$t$ (min)", "$d$ (km)") + ligne(JOG, kt, kd)
    if cor:
        (ta, da), (tb, _) = JOG[1], JOG[2]
        s += f"\\draw[{VD},line width=2.2pt] ({f(ta * kt)},{f(da * kd)}) -- ({f(tb * kt)},{f(da * kd)});\n"
        s += rappel(ta * kt, 0, ta * kt, da * kd) + rappel(tb * kt, 0, tb * kt, da * kd)
        s += notes(-0.4, -0.65, [(f"de ${ta}$ à ${tb}$ min : $d$ reste égale à ${da}$ km", LV),
                                 ("elle est arrêtée (pas à vitesse constante)", LV)])
    return fig(s)


def c4():
    R = 1.3
    s = "\\filldraw[fill=otInk!12,draw=otInk!60,line width=0.6pt] (-0.09,-2.1) -- (0.09,-2.1) -- (0.05,0) -- (-0.05,0) -- cycle;\n"
    s += f"\\draw[{VD},dashed,line width=0.8pt] (0,0) circle ({R});\n"
    for a in (90, 210, 330):
        r = math.radians(a)
        x, y = R * math.cos(r), R * math.sin(r)
        px, py = -math.sin(r) * 0.07, math.cos(r) * 0.07
        s += (f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt,line join=round] (0,0) -- ({f(px + 0.3 * x)},{f(py + 0.3 * y)}) "
              f"-- ({f(x)},{f(y)}) -- ({f(-px + 0.3 * x)},{f(-py + 0.3 * y)}) -- cycle;\n")
    s += point(0, 0, 0.1, "otInk!70")
    a = math.radians(150)
    s += f"\\draw[{VD},line width=0.6pt,<->,>={{Stealth[length=1.6mm]}}] ({f(0.12 * math.cos(a))},{f(0.12 * math.sin(a))}) -- ({f((R - 0.03) * math.cos(a))},{f((R - 0.03) * math.sin(a))});\n"
    m = math.radians(172)
    s += noeud(0.62 * R * math.cos(m), 0.62 * R * math.sin(m), "$R$", LV)
    d = 2 * math.pi * EOL["R_m"]
    s += notes(1.65, 1.0, [(f"$R = {EOL['R_m']}$ m ; un tour : ${EOL['T_s']}$ s", LN), (f"$d = 2 \\times \\pi \\times {EOL['R_m']}$", LV),
                           (f"$d \\approx {round(d)}$ m", LV), (f"$v = {round(d)} \\div {EOL['T_s']} \\approx {round(d / EOL['T_s'])}$ m/s", LV)], pas=0.55)
    return fig(s)


GEO_CM = 1.4


def c5():
    R = GEO_CM
    rt = GEO["R_terre_km"] / GEO["R_km"] * R
    s = f"\\draw[orbite,dashed] (0,0) circle ({f(R)});\n\\filldraw[fill=blue!35,draw=blue!60!black,line width=0.5pt] (0,0) circle ({f(rt)});\n"
    for a in (40, 160):
        r = math.radians(a)
        x, y = R * math.cos(r), R * math.sin(r)
        s += f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2.2mm]}}] ({f(x)},{f(y)}) -- ({f(x - 0.75 * math.sin(r))},{f(y + 0.75 * math.cos(r))});\n"
        s += f"\\fill[otInk!80] ({f(x - 0.07)},{f(y - 0.05)}) rectangle ({f(x + 0.07)},{f(y + 0.05)});\n"
    r = math.radians(40)
    s += rappel(rt * math.cos(r), rt * math.sin(r), R * math.cos(r) - 0.08, R * math.sin(r) - 0.07)
    s += point(rt * math.cos(r), rt * math.sin(r), 0.05, VD)
    a = math.radians(-100)
    s += f"\\draw[otNavy,line width=0.6pt,<->,>={{Stealth[length=1.6mm]}}] ({f(rt * math.cos(a))},{f(rt * math.sin(a))}) -- ({f((R - 0.03) * math.cos(a))},{f((R - 0.03) * math.sin(a))});\n"
    m = math.radians(-80)
    s += noeud(0.62 * R * math.cos(m) + 0.05, 0.62 * R * math.sin(m), "$R$", LN)
    s += notes(1.75, 0.9, [("$R = 42\\,000$ km", LN), ("un tour : $24$ h", LN), ("Terre et orbite", LG), ("à l’échelle", LG)])
    d = 2 * math.pi * GEO["R_km"]
    s += notes(-1.6, -R - 0.25, [(f"$d = 2 \\times \\pi \\times 42\\,000 \\approx {fr(d / 1e5)} \\times 10^{{5}}$ km", LV),
                                 (f"$v \\approx {fr(d / 1e5)} \\times 10^{{5}} \\div 24 \\approx 11\\,000$ km/h", LV),
                                 ("même valeur, directions différentes", LV),
                                 ("au-dessus du même point de la Terre :", LV), ("immobile par rapport au sol", LV)])
    return fig(s)


FIGURES["c1_enonce"] = bus(None)
FIGURES["c1_corrige"] = bus("c1")
FIGURES["c2_enonce"] = jog(False)
FIGURES["c2_corrige"] = jog(True)
FIGURES["c3_enonce"] = bus(None)
FIGURES["c3_corrige"] = bus("c3")
FIGURES["c4_corrige"] = c4()
FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : le drone de livraison
def drone(x, y, s_=1.0):
    k = s_
    s = (f"\\draw[otInk!70,line width=1.0pt] ({f(x - 0.9 * k)},{f(y + 0.3 * k)}) -- ({f(x + 0.9 * k)},{f(y + 0.3 * k)});\n"
         f"\\filldraw[fill=otNavy!30,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({f(x - 0.4 * k)},{f(y + 0.1 * k)}) rectangle ({f(x + 0.4 * k)},{f(y + 0.4 * k)});\n")
    for sx in (-1, 1):
        s += f"\\draw[otInk!70,line width=0.8pt] ({f(x + sx * 0.9 * k)},{f(y + 0.3 * k)}) -- ({f(x + sx * 0.9 * k)},{f(y + 0.45 * k)});\n"
        s += f"\\fill[otInk!35] ({f(x + sx * 0.9 * k)},{f(y + 0.47 * k)}) ellipse ({f(0.32 * k)} and {f(0.05 * k)});\n"
    return s


def colis(x, y, k=1.0):
    return (f"\\draw[otInk!60,line width=0.5pt] ({f(x)},{f(y + 0.1 * k)}) -- ({f(x)},{f(y - 0.3 * k)});\n"
            f"\\filldraw[fill=brown!40,draw=otInk!70,line width=0.6pt] ({f(x - 0.25 * k)},{f(y - 0.75 * k)}) rectangle ({f(x + 0.25 * k)},{f(y - 0.3 * k)});\n")


def maison(x, larg, h, lab, toit="red!45"):
    return (f"\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.6pt] ({f(x)},0) rectangle ({f(x + larg)},{f(h)});\n"
            f"\\filldraw[fill={toit},draw=otInk!70,line width=0.6pt,line join=round] ({f(x - 0.1)},{f(h)}) -- ({f(x + larg / 2)},{f(h + 0.4)}) -- ({f(x + larg + 0.1)},{f(h)}) -- cycle;\n"
            + noeud(x + larg / 2, -0.08, lab, "leg", "north"))


def x_contexte():
    s = "\\draw[otInk!70,line width=0.8pt] (-0.3,0) -- (6.5,0);\n"
    s += maison(0, 0.9, 0.6, "pharmacie", toit="otNavy!35") + maison(5.2, 0.9, 0.55, "ferme")
    s += "\\draw[otNavy,dashed,line width=0.9pt,-{Stealth[length=2.2mm]}] (0.45,1.15) -- (0.45,2.25);\n"
    s += "\\draw[otNavy,dashed,line width=0.9pt,-{Stealth[length=2.2mm]}] (0.55,2.4) -- (5.15,2.4);\n"
    s += "\\draw[otNavy,dashed,line width=0.8pt] (5.65,2.4) ellipse (0.5 and 0.16);\n"
    s += "\\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]}] (5.35,2.27) -- (5.5,2.25);\n"
    s += noeud(0.6, 1.7, "1. montée verticale", LN, "west")
    s += noeud(2.7, 2.48, "2. trajet en ligne droite", LN, "south")
    s += noeud(5.7, 2.68, "3. un tour", LN, "south")
    s += noeud(3.0, -0.55, "distances non respectées", LG, "north")
    return fig(s)


def x1():
    s = f"\\draw[{VD},dashed,line width=0.7pt,rounded corners=4pt] (-1.35,-0.78) rectangle (1.35,0.66);\n"
    s += drone(0, 0) + colis(0, 0.1) + fleche(1.9, 0.3, 3.0, 0.3, "flN") + noeud(2.45, 0.4, "sens du vol", LN, "south")
    s += notes(-1.35, -1.0, [("colis : immobile par rapport au drone", LV), ("en mouvement par rapport au sol", LN)])
    return fig(s)


def x2():
    s = "\\draw[otInk!70,line width=0.8pt] (-0.8,0) -- (0.8,0);\n"
    s += f"\\draw[{VD},dashed,line width=0.7pt] (0,0) -- (0,{f(X3_Y[-1] * X3_CM + 0.2)});\n"
    s += "".join(point(0, y * X3_CM, 0.055) for y in X3_Y)
    s += notes(0.35, X3_Y[-1] * X3_CM, [("positions alignées sur", LV), ("une droite verticale :", LV), ("trajectoire rectiligne", LV)])
    return fig(s)


def x3(cor):
    s = "\\draw[otInk!70,line width=0.8pt] (-0.8,0) -- (0.8,0);\n"
    s += "".join(point(0, y * X3_CM, 0.055) for y in X3_Y)
    s += noeud(-0.3, X3_Y[-1] * X3_CM, "une position\\\\par seconde", LG, "north east")
    s += noeud(-0.3, X3_Y[-1] * X3_CM - 1.0, "échelle :\\\\$1$ cm pour $4$ m", LG, "north east")
    if cor:
        i5 = X3_T.index(5)
        s += accolade_v(0.25, 0, X3_Y[i5] * X3_CM, "écarts de plus en\\\\plus grands : accéléré")
        s += accolade_v(0.25, X3_Y[i5] * X3_CM + 0.04, X3_Y[-1] * X3_CM, "écarts égaux :\\\\uniforme")
    return fig(s)


def x4():
    s = point(0, 0, 0.08, "otInk!70") + point(5.0, 0, 0.08, "otInk!70")
    s += f"\\draw[{VD},line width=0.9pt] (0.1,0) -- (4.9,0);\n"
    s += noeud(0, -0.12, "pharmacie", "leg", "north") + noeud(5.0, -0.12, "ferme", "leg", "north")
    s += noeud(2.5, 0.1, f"$d = {fr(TRAJET['d_km'])}$ km en ${TRAJET['min']}$ min", LN, "south")
    v = TRAJET["d_km"] / (TRAJET["min"] / 60)
    s += notes(0.2, -0.65, [(f"$t = {TRAJET['min']}$ min $= \\dfrac{{{TRAJET['min']}}}{{60}}$ h", LV),
                            (f"$v = {fr(TRAJET['d_km'])} \\div \\dfrac{{{TRAJET['min']}}}{{60}} = {round(v)}$ km/h", LV)], pas=0.75)
    return fig(s)


KT_M, KV_M = 0.15, 0.55


def montee(mode):
    kt, kv = KT_M, KV_M
    s = graphe(35, 4, kt, kv, 5, 1, "$t$ (s)", "$v$ (m/s)")
    (t1, v1), (t2, _) = MONTEE[1], MONTEE[2]
    if mode == "x5":
        s += f"\\fill[otGreen!18] ({f(t1 * kt)},0) rectangle ({f(t2 * kt)},{f(v1 * kv)});\n"
    s += ligne(MONTEE, kt, kv)
    if mode == "x5":
        s += f"\\draw[{VD},line width=2.2pt] ({f(t1 * kt)},{f(v1 * kv)}) -- ({f(t2 * kt)},{f(v1 * kv)});\n"
        s += rappel(t1 * kt, 0, t1 * kt, v1 * kv) + rappel(t2 * kt, 0, t2 * kt, v1 * kv)
        s += notes(-0.4, -0.65, [(f"palier : ${v1}$ m/s de ${t1}$ s à ${t2}$ s", LV), (f"$h = {v1} \\times {t2 - t1} = {v1 * (t2 - t1)}$ m", LV)])
    elif mode == "x6":
        s += point(t1 * kt, v1 * kv, 0.07, VD) + point(t2 * kt, v1 * kv, 0.07, VD) + point(MONTEE[3][0] * kt, 0, 0.08, VD)
        s += noeud(1.2 * kt * 3, 0.9 * kv, "accéléré", LV, "west")
        s += noeud((t1 + t2) / 2 * kt, v1 * kv + 0.08, f"uniforme : ${v1}$ m/s", LV, "south")
        s += noeud(MONTEE[3][0] * kt - 0.75, 0.9 * kv, "ralenti", LV, "east")
        s += notes(-0.4, -0.65, [(f"${v1}$ m/s $= {v1} \\times 3{{,}}6 = {fr(v1 * 3.6)}$ km/h", LV),
                                 (f"à ${MONTEE[3][0]}$ s : $v = 0$, il s’arrête en l’air", LV),
                                 (f"après ${MONTEE[3][0]}$ s de montée : pas au sol", LV)])
    return fig(s)


def x7():
    R = 1.0
    s = f"\\draw[{VD},dashed,line width=0.8pt] (0,0) circle ({R});\n"
    s += "\\draw[otInk!70,line width=0.6pt] (-0.08,-0.08) -- (0.08,0.08);\n\\draw[otInk!70,line width=0.6pt] (-0.08,0.08) -- (0.08,-0.08);\n"
    a = math.radians(135)
    s += f"\\draw[otNavy,line width=0.6pt,<->,>={{Stealth[length=1.6mm]}}] ({f(0.13 * math.cos(a))},{f(0.13 * math.sin(a))}) -- ({f((R - 0.04) * math.cos(a))},{f((R - 0.04) * math.sin(a))});\n"
    m = math.radians(105)
    s += noeud(0.55 * R * math.cos(m), 0.55 * R * math.sin(m), "$R$", LN)
    s += point(0, -R, 0.09, "otInk!80") + f"\\draw[otNavy,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (0,{f(-R)}) -- (0.7,{f(-R)});\n"
    d = 2 * math.pi * CERCLE["R_m"]
    s += notes(1.45, 0.8, [(f"$R = {CERCLE['R_m']}$ m ; un tour : ${CERCLE['T_s']}$ s", LN), (f"$d = 2 \\times \\pi \\times {CERCLE['R_m']} \\approx {round(d)}$ m", LV),
                           (f"$v = {round(d)} \\div {CERCLE['T_s']} \\approx {fr(d / CERCLE['T_s'])}$ m/s", LV)], pas=0.55)
    return fig(s)


def x8():
    R = 1.0
    s = f"\\draw[orbite,dashed] (0,0) circle ({R});\n"
    for a in (0, 90, 180, 270):
        r = math.radians(a)
        x, y = R * math.cos(r), R * math.sin(r)
        s += point(x, y, 0.07, "otInk!80")
        s += f"\\draw[{VD},line width=1.0pt,-{{Stealth[length=2.2mm]}}] ({f(x)},{f(y)}) -- ({f(x - 0.7 * math.sin(r))},{f(y + 0.7 * math.cos(r))});\n"
    s += notes(1.45, 0.75, [("même longueur :", LV), ("valeur constante", LV), ("direction qui change", LV), ("à chaque instant", LV)])
    return fig(s)


FIGURES["x_contexte"] = x_contexte()
FIGURES["x1_corrige"] = x1()
FIGURES["x2_corrige"] = x2()
FIGURES["x3_enonce"] = x3(False)
FIGURES["x3_corrige"] = x3(True)
FIGURES["x4_corrige"] = x4()
FIGURES["x5_enonce"] = montee(None)
FIGURES["x5_corrige"] = montee("x5")
FIGURES["x6_enonce"] = montee(None)
FIGURES["x6_corrige"] = montee("x6")
FIGURES["x7_corrige"] = x7()
FIGURES["x8_corrige"] = x8()
