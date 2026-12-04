# -*- coding: utf-8 -*-
r"""Figures du quiz « Réfraction et dispersion » (physique-chimie Seconde, notion 513).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : angles mesurés à partir de la normale (en pointillés) ;
chaque rayon réfracté tracé avec l'angle donné par n1 sin i1 = n2 sin i2, chaque rayon réfléchi avec r = i1 ; barres
de vitesses proportionnelles ; graphiques sin i2 = f(sin i1) à l'échelle ; dispersion : angles exacts, écart entre
les couleurs agrandi d'un facteur écrit sur le schéma quand il serait invisible. Énoncés sans vert et sans réponse ;
corrigés complétés en vert ; largeur ≤ 6,5 cm ; aucun texte posé sur un trait. Valeurs relues par verif_quiz.py.
"""
import importlib.util
from math import cos, radians, sin, tan
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig513_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, lab, pt, refr, milieu, rayon_vers, angle_arc, dioptre, col = (_cours.fr, _cours.lab, _cours.pt, _cours.refr, _cours.milieu,
                                                                  _cours.rayon_vers, _cours.angle_arc, _cours.dioptre, _cours.col)

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  celV/.style={cel,text=otGreenDark},
  tabT/.style={otMuted,line width=0.6pt},
  arcV/.style={otGreenDark,line width=0.7pt},
  rayV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  rayM/.style={otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 1.5pt},
  boite/.style={draw=otInk!45,fill=otInk!4,line width=0.5pt,rounded corners=2pt},
}
"""
FIGURES = {}
POINTS = {}
C = 3.00e8


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def f3(v):
    return f"{v:.3f}"


def notes(x, y, lignes):
    s, yy = "", y
    for t, st, h in lignes:
        s += lab(x, yy, t, st, "north west")
        yy -= h
    return s


def arcP(cx, cy, a1, a2, r, texte, rl=None, st="leg", sta="arc"):
    """Arc centré en (cx, cy) entre deux directions (degrés), étiquette à mi-angle."""
    rl = rl or r + 0.32
    am = radians((a1 + a2) / 2)
    return (f"\\draw[{sta}] ({f3(cx + r * cos(radians(a1)))},{f3(cy + r * sin(radians(a1)))}) "
            f"arc[start angle={a1:.2f},end angle={a2:.2f},radius={r:.2f}];\n"
            + lab(cx + rl * cos(am), cy + rl * sin(am), texte, st, "center"))


def tableau(x0, y0, larg, lignes, h=0.55, verts=()):
    W, n = sum(larg), len(lignes)
    s = f"\\fill[otInk!6] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + W)},{f3(y0 - h)});\n"
    s += f"\\draw[tabT] ({f3(x0)},{f3(y0)}) rectangle ({f3(x0 + W)},{f3(y0 - n * h)});\n"
    for i in range(1, n):
        s += f"\\draw[tabT] ({f3(x0)},{f3(y0 - i * h)}) -- ({f3(x0 + W)},{f3(y0 - i * h)});\n"
    xx = x0
    for w in larg[:-1]:
        xx += w
        s += f"\\draw[tabT] ({f3(xx)},{f3(y0)}) -- ({f3(xx)},{f3(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        xx = x0
        for j, t in enumerate(ligne):
            st = "celV" if (i > 0 and j in verts) else "cel"
            s += f"\\node[{st}] at ({f3(xx + larg[j] / 2)},{f3(y0 - (i + 0.5) * h)}) {{{t}}};\n"
            xx += larg[j]
    return s


def hachures_h(x1, x2, y):
    s = f"\\draw[otInk!80,line width=1.6pt] ({f3(x1)},{f3(y)}) -- ({f3(x2)},{f3(y)});\n"
    x = x1 + 0.1
    while x < x2:
        s += f"\\draw[otInk!45,line width=0.4pt] ({f3(x)},{f3(y)}) -- ({f3(x - 0.15)},{f3(y - 0.15)});\n"
        x += 0.25
    return s


def hachures_v(x, y1, y2):
    s = f"\\draw[otInk!80,line width=1.6pt] ({f3(x)},{f3(y1)}) -- ({f3(x)},{f3(y2)});\n"
    y = y1 + 0.1
    while y < y2:
        s += f"\\draw[otInk!45,line width=0.4pt] ({f3(x)},{f3(y)}) -- ({f3(x + 0.15)},{f3(y - 0.15)});\n"
        y += 0.25
    return s


def barres(lignes, K, x0=1.9, h=0.32, pas=0.6):
    """Barres horizontales de vitesse (en 10^8 m/s), K cm par 10^8 m/s."""
    s = ""
    for k, (nom, v, couleur, st_val) in enumerate(lignes):
        y = -pas * k
        s += lab(x0 - 0.1, y, nom, "leg", "east")
        s += f"\\fill[{couleur}] ({f3(x0)},{f3(y - h / 2)}) rectangle ({f3(x0 + K * v)},{f3(y + h / 2)});\n"
        s += lab(x0 + K * v + 0.08, y, f"${fr(v, 2)}$", st_val, "west")
    return s


# ====================================================================== épreuve : diamant ou imitation ?
N_PIERRE, N_DIAM = 2.17, 2.42
MESURES = [(20, 9.1), (35, 15.3), (50, 20.7), (65, 24.7)]
I_EX = 35
L_EX = 2.4


def scene_ex(i1=I_EX, numeros=True, reflechi=True, refracte=True, noms=False):
    a = radians(i1)
    s = milieu(-3.1, 3.1, -2.2, 0, "otSky!22")
    s += "\\draw[otInk!70,line width=0.8pt] (-3.1,0) -- (3.1,0);\n\\draw[normale] (0,-2.1) -- (0,2.2);\n"
    x0, y0 = -L_EX * sin(a), L_EX * cos(a)
    s += (f"\\filldraw[fill=otInk!40,draw=otInk!75,line width=0.5pt,rotate around={{{-(90 - i1)}:({f3(x0)},{f3(y0)})}}] "
          f"({f3(x0 - 0.5)},{f3(y0 - 0.1)}) rectangle ({f3(x0)},{f3(y0 + 0.1)});\n")
    s += rayon_vers(x0, y0, 0, 0)
    if reflechi:
        s += f"\\draw[rayR] (0,0) -- ({f3(0.85 * L_EX * sin(a))},{f3(0.85 * L_EX * cos(a))});\n"
    b = radians(refr(1.0, N_PIERRE, i1))
    if refracte:
        s += f"\\draw[rayF] (0,0) -- ({f3(L_EX * sin(b))},{f3(-L_EX * cos(b))});\n"
    if numeros:
        st = "legV" if noms else "leg"
        m1 = (x0 / 2 - 0.3 * cos(a), y0 / 2 - 0.3 * sin(a))
        s += lab(m1[0], m1[1], "(1) incident" if noms else "(1)", st, "north east" if noms else "center")
        if reflechi:
            m2 = (0.425 * L_EX * sin(a) + 0.3 * cos(a), 0.425 * L_EX * cos(a) - 0.3 * sin(a))
            s += lab(m2[0], m2[1], "(2) réfléchi" if noms else "(2)", st, "north west" if noms else "center")
        if refracte:
            m3 = (0.5 * L_EX * sin(b) + 0.3 * cos(b), -0.5 * L_EX * cos(b) + 0.3 * sin(b))
            s += lab(m3[0], m3[1], "(3) réfracté" if noms else "(3)", st, "west" if noms else "center")
    s += lab(x0 - 0.55, y0 + 0.2, "laser vert", "legG", "east")
    s += lab(3.05, 2.15, "air", "legN", "north east") + lab(-3.05, -2.15, "pierre taillée", "legN", "south west")
    s += lab(-0.1, -0.08, "I", "leg", "north east")
    return s


def ex_enonce():
    return fig(scene_ex() + arcP(0, 0, 90, 90 + I_EX, 0.75, "$35°$", rl=1.1))


def x1_corrige():
    s = scene_ex(noms=True) + lab(0.08, 2.2, "normale", "legV", "north west")
    return fig(s)


def x2_corrige():
    s = scene_ex(numeros=False, refracte=False) + arcP(0, 0, 90, 90 + I_EX, 0.75, "$35°$", rl=1.1)
    s += arcP(0, 0, 90 - I_EX, 90, 0.75, "$35°$", rl=1.1, st="legV", sta="arcV")
    s += arcP(0, 0, 0, 90 - I_EX, 1.35, "$55°$", rl=1.62, st="legV", sta="arcV")
    s += notes(-3.05, -2.35, [("$r = i_1 = 35°$ (avec la normale)", "legV", 0.5), ("$90° - 35° = 55°$ (avec la surface)", "legV", 0)])
    return fig(s)


def x3_corrige():
    v = C / N_PIERRE / 1e8
    POINTS["x3"] = v
    s = barres([("vide", 3.00, "otInk!35", "leg"), ("zircone", v, "otGreenDark!55", "legV")], 1.4)
    s += lab(1.9, 0.45, "vitesse de la lumière ($10^{8}$ m/s)", "legG", "south west")
    s += notes(0, -1.05, [("$v = \\dfrac{c}{n} = \\dfrac{3{,}00 \\times 10^{8}}{2{,}17} \\approx 1{,}38 \\times 10^{8}$ m/s", "legV", 0.85),
                          ("environ $2{,}2$ fois plus lente que dans le vide", "legG", 0)])
    return fig(s)


def x4_corrige():
    i1 = 65
    a = radians(i1)
    b_d = refr(1.0, N_DIAM, i1)
    b_m = 24.7
    POINTS["x4"] = b_d
    s = milieu(-3.1, 3.1, -2.2, 0, "otSky!22")
    s += "\\draw[otInk!70,line width=0.8pt] (-3.1,0) -- (3.1,0);\n\\draw[normale] (0,-2.1) -- (0,1.5);\n"
    s += rayon_vers(-2.2 * sin(a), 2.2 * cos(a), 0, 0)
    s += f"\\draw[rayV] (0,0) -- ({f3(2.0 * sin(radians(b_d)))},{f3(-2.0 * cos(radians(b_d)))});\n"
    s += f"\\draw[rayM] (0,0) -- ({f3(2.0 * sin(radians(b_m)))},{f3(-2.0 * cos(radians(b_m)))});\n"
    s += arcP(0, 0, 90, 90 + i1, 0.6, "$65°$", rl=0.95)
    s += arcP(0, 0, 270, 270 + b_d, 1.1, "", st="legV", sta="arcV") + lab(-0.1, -1.15, "$i_2 = 22{,}0°$", "legV", "east")
    s += lab(0.95, -1.75, "diamant", "legV", "west") + lab(1.0, -1.25, "mesuré : $24{,}7°$", "legO", "west")
    s += lab(3.05, 1.45, "air", "legN", "north east") + lab(-3.05, -2.15, "pierre", "legN", "south west")
    s += notes(-3.05, -2.35, [("$\\sin i_2 = \\dfrac{\\sin 65°}{2{,}42} \\approx 0{,}375$ : $i_2 \\approx 22{,}0°$", "legV", 0.85),
                              ("$24{,}7° \\neq 22{,}0°$ : ce n’est pas un diamant", "legV", 0)])
    return fig(s)


ETAPES_X5 = ["mesurer des couples $(i_1 \\,;\\, i_2)$", "calculer $\\sin i_1$ et $\\sin i_2$", "placer les points $(\\sin i_1 \\,;\\, \\sin i_2)$",
             "vérifier l’alignement avec l’origine","indice : $n_2 = n_1 \\div \\text{pente}$"]


def x5_corrige():
    s, h, pas = "", 0.55, 0.82
    for k, t in enumerate(ETAPES_X5):
        y = -pas * k
        s += f"\\draw[boite] (0,{f3(y - h / 2)}) rectangle (6.45,{f3(y + h / 2)});\n"
        s += lab(0.12, y, f"{k + 1}.", "legV", "west") + lab(0.5, y, t, "leg", "west")
        if k < 4:
            s += f"\\draw[fleche] (3.1,{f3(y - h / 2 - 0.02)}) -- (3.1,{f3(y - pas + h / 2 + 0.02)});\n"
    return fig(s)


def fit_pente(pts):
    return sum(x * y for x, y in pts) / sum(x * x for x, _ in pts)


KX6, KY6 = 4.5, 5.0


def axes_sin(xmax, ymax, pasx, pasy, KX, KY):
    s = ""
    v = pasx
    while v <= xmax + 1e-9:
        s += f"\\draw[otInk!13,line width=0.35pt] ({f3(v * KX)},0) -- ({f3(v * KX)},{f3(ymax * KY)});\n" + lab(v * KX, -0.08, f"${fr(v)}$", "legG", "north")
        v += pasx
    v = pasy
    while v <= ymax + 1e-9:
        s += f"\\draw[otInk!13,line width=0.35pt] (0,{f3(v * KY)}) -- ({f3(xmax * KX)},{f3(v * KY)});\n" + lab(-0.08, v * KY, f"${fr(v)}$", "legG", "east")
        v += pasy
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f3(xmax * KX + 0.3)},0);\n"
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{f3(ymax * KY + 0.3)});\n"
    s += lab(xmax * KX + 0.3, -0.5, "$\\sin i_1$", "leg", "north east") + lab(0, ymax * KY + 0.35, "$\\sin i_2$", "leg", "south")
    return s


def croix(x, y, c="otNavy"):
    return (f"\\draw[{c},line width=1.0pt] ({f3(x - 0.08)},{f3(y - 0.08)}) -- ({f3(x + 0.08)},{f3(y + 0.08)}) "
            f"({f3(x - 0.08)},{f3(y + 0.08)}) -- ({f3(x + 0.08)},{f3(y - 0.08)});\n")


def x6_corrige():
    pts = [(sin(radians(a)), sin(radians(b))) for a, b in MESURES]
    p = fit_pente(pts)
    POINTS["x6"] = (pts, p)
    s = axes_sin(1.0, 0.5, 0.2, 0.1, KX6, KY6)
    s += f"\\draw[otInk!45,line width=0.8pt,dash pattern=on 3pt off 2pt] (0,0) -- ({f3(KX6)},{f3(KY6 / N_DIAM)});\n"
    s += f"\\draw[otGreenDark,line width=1.0pt] (0,0) -- ({f3(KX6)},{f3(KY6 * p)});\n"
    for x, y in pts:
        s += croix(x * KX6, y * KY6)
    s += lab(KX6 + 0.1, KY6 * p + 0.06, "pierre", "legV", "west") + lab(KX6 + 0.1, KY6 / N_DIAM - 0.1, "diamant", "legG", "west")
    s += notes(-0.3, -0.95, [("pente $\\approx 0{,}461$ ; $n = \\dfrac{1{,}00}{0{,}461} \\approx 2{,}17$", "legV", 0.85),
                             ("zircone cubique ; pointillés : diamant ($2{,}42$)", "legG", 0)])
    return fig(s)


E_DISP = 8                                      # facteur d'agrandissement de l'écart entre les couleurs


def dispersion_dioptre(i1, n_r, n_v, nom2, E=E_DISP, L=2.0):
    a = radians(i1)
    t_r, t_v = refr(1.0, n_r, i1), refr(1.0, n_v, i1)
    tm = (t_r + t_v) / 2
    d_r, d_v = tm + E * (t_r - tm), tm + E * (t_v - tm)
    s = milieu(-3.1, 3.1, -2.2, 0, "otSky!22")
    s += "\\draw[otInk!70,line width=0.8pt] (-3.1,0) -- (3.1,0);\n\\draw[normale] (0,-2.1) -- (0,1.7);\n"
    s += f"\\draw[otInk!55,line width=1.6pt,-{{Stealth[length=2.4mm]}}] ({f3(-2.0 * sin(a))},{f3(2.0 * cos(a))}) -- ({f3(-1.0 * sin(a))},{f3(1.0 * cos(a))});\n"
    s += f"\\draw[otInk!55,line width=1.6pt] ({f3(-1.0 * sin(a))},{f3(1.0 * cos(a))}) -- (0,0);\n"
    s += lab(-2.0 * sin(a) - 0.05, 2.0 * cos(a), "lumière\\\\blanche", "leg", "east")
    s += f"\\draw[draw={col(700)},line width=1.1pt] (0,0) -- ({f3(L * sin(radians(d_r)))},{f3(-L * cos(radians(d_r)))});\n"
    s += f"\\draw[draw={col(410)},line width=1.1pt] (0,0) -- ({f3(L * sin(radians(d_v)))},{f3(-L * cos(radians(d_v)))});\n"
    s += arcP(0, 0, 90, 90 + i1, 0.6, f"${fr(i1, 0)}°$", rl=0.95)
    s += lab(3.05, 1.65, "air", "legN", "north east") + lab(-3.05, -2.15, nom2, "legN", "south west")
    s += lab(L * sin(radians(d_r)) + 0.12, -L * cos(radians(d_r)) + 0.18, f"rouge : ${fr(t_r)}°$", "legR", "west")
    s += lab(L * sin(radians(d_v)) + 0.12, -L * cos(radians(d_v)) - 0.2, f"violet : ${fr(t_v)}°$", "legP", "west")
    return s, t_r, t_v


def x7_corrige():
    s, t_r, t_v = dispersion_dioptre(50, 2.15, 2.22, "pierre")
    POINTS["x7"] = (t_r, t_v)
    s += notes(-3.05, -2.35, [("le violet, plus près de la normale, est le plus dévié", "legV", 0.5),
                              (f"écart entre les couleurs agrandi {E_DISP} fois", "legG", 0)])
    return fig(s)


def x8_corrige():
    vals = []
    lignes = [["$i_1$ (°)", "$i_2$ (°)", "affiché"]]
    for a, b in MESURES:
        if a == 50:
            continue
        n = round(sin(radians(a)) / sin(radians(b)), 2)
        vals.append(n)
        lignes.append([f"${a}$", f"${fr(b)}$", f"${n:.2f}$"])
    POINTS["x8"] = vals
    s = tableau(0, 0, [1.5, 1.5, 1.8], lignes, verts=(2,))
    s += notes(0, -2.45, [("$n = \\sin i_1 \\div \\sin i_2 \\approx 2{,}17$", "legV", 0.5),
                          ("zircone cubique ; diamant : $2{,}42$", "legG", 0)])
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()
FIGURES["x8_corrige"] = x8_corrige()


# ====================================================================== quiz 1
def soleil(x, y, r=0.22):
    s = f"\\filldraw[fill=yellow!70!orange,draw=otOrange!80!black,line width=0.5pt] ({f3(x)},{f3(y)}) circle ({r});\n"
    for k in range(8):
        t = radians(45 * k)
        s += f"\\draw[otOrange!80!black,line width=0.6pt] ({f3(x + 1.4 * r * cos(t))},{f3(y + 1.4 * r * sin(t))}) -- ({f3(x + 1.9 * r * cos(t))},{f3(y + 1.9 * r * sin(t))});\n"
    return s


def a1_corrige():
    s = milieu(-2.6, 2.6, -1.6, 0, "otSky!30")
    s += "\\draw[otInk!70,line width=0.8pt] (-2.6,0) -- (2.6,0);\n\\draw[normale] (0,-1.5) -- (0,1.9);\n"
    s += soleil(0, 2.35)
    s += "\\draw[rayF] (0,1.85) -- (0,0.9);\n\\draw[ray] (0,0.9) -- (0,0);\n\\draw[rayF] (0,0) -- (0,-1.2);\n"
    s += lab(0.15, 1.0, "rayon confondu\\\\avec la normale", "legV", "west") + lab(-0.15, 0.9, "$i_1 = 0°$", "legV", "east")
    s += lab(2.55, -1.55, "lac", "legN", "south east") + lab(2.55, 0.08, "air", "legN", "south east")
    s += lab(0.15, -0.75, "pas de déviation", "legV", "west")
    return fig(s)


I_A2 = 70                                       # angle d'incidence (20° avec la surface)


def a2(cor=False):
    a = radians(I_A2)
    s = hachures_h(-3.0, 3.0, 0)
    s += rayon_vers(-2.8 * sin(a), 2.8 * cos(a), 0, 0)
    s += arcP(0, 0, 160, 180, 1.4, "$20°$", rl=1.85)
    s += lab(3.0, -0.25, "miroir plan", "legG", "north east") + lab(-0.1, -0.2, "I", "leg", "north east")
    if cor:
        s += "\\draw[normale] (0,0) -- (0,2.0);\n"
        s += f"\\draw[rayV] (0,0) -- ({f3(2.8 * sin(a))},{f3(2.8 * cos(a))});\n"
        s += arcP(0, 0, 90, 90 + I_A2, 0.65, "$70°$", rl=1.0, st="legV", sta="arcV")
        s += arcP(0, 0, 90 - I_A2, 90, 0.65, "$70°$", rl=1.0, st="legV", sta="arcV")
        s += arcP(0, 0, 0, 20, 1.4, "$20°$", rl=1.85, st="legG")
        s += lab(-0.08, 2.0, "normale", "legV", "north east")
        s += notes(-3.0, -0.75, [("$i_1 = 90° - 20° = 70°$ ; $r = i_1 = 70°$", "legV", 0)])
    POINTS["a2"] = 90 - 20
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_enonce"] = a2()
FIGURES["a2_corrige"] = a2(cor=True)


def a3_corrige():
    n = 3.00 / 2.04
    POINTS["a3"] = n
    s = barres([("vide", 3.00, "otInk!35", "leg"), ("glycérine", 2.04, "otGreenDark!55", "legV")], 1.4)
    s += lab(1.9, 0.45, "vitesse de la lumière ($10^{8}$ m/s)", "legG", "south west")
    s += notes(0, -1.05, [("$n = \\dfrac{c}{v} = \\dfrac{3{,}00}{2{,}04} \\approx 1{,}47$", "legV", 0.85), ("sans unité, supérieur à $1$", "legG", 0)])
    return fig(s)


A4 = [("air", 1.00), ("glace", 1.31), ("saphir", 1.77), ("moissanite", 2.65)]


def a4_corrige():
    vs = [3.00 / n for _, n in A4]
    POINTS["a4"] = vs
    s = barres([(f"{nom} ({fr(n, 2)})", v, "otGreenDark!45", "legV") for (nom, n), v in zip(A4, vs)], 1.2, x0=2.45, pas=0.55)
    s += lab(2.45, 0.45, "$v$ en $10^{8}$ m/s", "legG", "south west")
    s += notes(0, -2.1, [("$v = \\dfrac{c}{n}$ : plus l’indice est grand,\\\\plus la lumière est lente", "legV", 0)])
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_corrige"] = a4_corrige()

# a5 : deux miroirs en angle droit
I_A5 = 28
P_A5 = (1.6, 0.0)
X_MUR = 2.6


def a5(cor=False):
    a = radians(I_A5)
    d = (sin(a), -cos(a))
    src = (P_A5[0] - 2.4 * d[0], P_A5[1] - 2.4 * d[1])
    t = (X_MUR - P_A5[0]) / sin(a)
    Q = (X_MUR, t * cos(a))
    fin = (Q[0] - 1.6 * sin(a), Q[1] + 1.6 * cos(a))
    POINTS["a5"] = {"Q": Q, "d_retour": (-sin(a), cos(a)), "d_aller": d}
    s = hachures_h(-0.3, X_MUR, 0) + hachures_v(X_MUR, 0, 3.4)
    s += rayon_vers(src[0], src[1], P_A5[0], P_A5[1])
    s += f"\\draw[normale] ({f3(P_A5[0])},0) -- ({f3(P_A5[0])},1.6);\n"
    s += arcP(P_A5[0], 0, 90, 90 + I_A5, 0.75, "$28°$", rl=1.1)
    s += lab(-0.3, -0.25, "miroir horizontal", "legG", "north west") + lab(X_MUR + 0.25, 3.3, "miroir\\\\vertical", "legG", "north west")
    if cor:
        s += f"\\draw[rayV] ({f3(P_A5[0])},0) -- ({f3((P_A5[0] + Q[0]) / 2)},{f3(Q[1] / 2)});\n\\draw[otGreenDark,line width=1.1pt] ({f3((P_A5[0] + Q[0]) / 2)},{f3(Q[1] / 2)}) -- ({f3(Q[0])},{f3(Q[1])});\n"
        s += f"\\draw[rayV] ({f3(Q[0])},{f3(Q[1])}) -- ({f3(fin[0])},{f3(fin[1])});\n"
        s += f"\\draw[normale] ({f3(X_MUR - 1.1)},{f3(Q[1])}) -- ({f3(X_MUR)},{f3(Q[1])});\n"
        s += arcP(P_A5[0], 0, 90 - I_A5, 90, 0.75, "$28°$", rl=1.1, st="legV", sta="arcV")
        s += arcP(Q[0], Q[1], 180, 180 + 90 - I_A5, 0.45, "$62°$", rl=0.8, st="legV", sta="arcV")
        s += arcP(Q[0], Q[1], 90 + I_A5, 180, 0.45, "$62°$", rl=0.8, st="legV", sta="arcV")
        s += notes(-0.3, -0.75, [("retour parallèle au rayon incident,\\\\en sens inverse", "legV", 0)])
    return fig(s)


FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(cor=True)


# ====================================================================== quiz 2
def b1_corrige():
    s = dioptre(1.00, 1.54, 30, "air ($n_1 = 1{,}00$)", "quartz ($n_2 = 1{,}54$)", reflechi=False, valeurs=True)
    POINTS["b1"] = refr(1.00, 1.54, 30)
    s += notes(-3.1, -2.6, [("$i_2 < i_1$ : le rayon se rapproche de la normale", "legV", 0)])
    return fig(s)


def b2_corrige():
    s = dioptre(1.00, 1.33, 70, "air ($n_1 = 1{,}00$)", "eau ($n_2 = 1{,}33$)", reflechi=False, valeurs=True)
    faux = 70 / 1.33
    POINTS["b2"] = (refr(1.00, 1.33, 70), faux)
    s += f"\\draw[otInk!45,line width=0.9pt,dash pattern=on 2pt off 2pt] (0,0) -- ({f3(2.2 * sin(radians(faux)))},{f3(-2.2 * cos(radians(faux)))});\n"
    s += lab(2.2 * sin(radians(faux)) + 0.1, -2.2 * cos(radians(faux)) + 0.15, "$70 \\div 1{,}33$ : faux", "legG", "west")
    s += notes(-3.1, -2.6, [("$\\sin i_2 = \\dfrac{\\sin 70°}{1{,}33} \\approx 0{,}707$ : $i_2 \\approx 45{,}0°$", "legV", 0)])
    return fig(s)


def b3(cor=False):
    noms = ("$i_1$", "$r$", "$i_2$") if cor else ("$40°$", "", "")
    s = dioptre(1.52, 1.34, 40, "verre ($n_1 = 1{,}52$)", "eau de mer\\\\($n_2 = 1{,}34$)", fond1="otInk!7", fond2="otSky!30",
                reflechi=False, refracte=cor, valeurs=cor, noms_angles=noms)
    POINTS["b3"] = refr(1.52, 1.34, 40)
    if cor:
        s += notes(-3.1, -2.6, [("$i_2 > i_1$ : le rayon s’écarte de la normale", "legV", 0)])
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)


def b4_corrige():
    i1 = 35
    i2 = refr(1.33, 1.00, i1)
    POINTS["b4"] = i2
    a, b = radians(i1), radians(i2)
    s = milieu(-3.1, 3.1, -2.2, 0, "otSky!30")
    s += "\\draw[otInk!70,line width=0.8pt] (-3.1,0) -- (3.1,0);\n\\draw[normale] (0,-2.1) -- (0,2.1);\n"
    s += f"\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black,line width=0.5pt] ({f3(-2.3 * sin(a))},{f3(-2.3 * cos(a))}) circle (0.12);\n"
    s += rayon_vers(-2.15 * sin(a), -2.15 * cos(a), 0, 0)
    s += f"\\draw[rayV] (0,0) -- ({f3(2.4 * sin(b))},{f3(2.4 * cos(b))});\n"
    s += arcP(0, 0, 270 - i1, 270, 0.75, "$35°$", rl=1.1)
    s += arcP(0, 0, 90 - i2, 90, 0.75, "$49{,}7°$", rl=1.2, st="legV", sta="arcV")
    s += lab(-2.3 * sin(a) - 0.2, -2.3 * cos(a), "projecteur", "legO", "east")
    s += lab(-3.05, 2.05, "air ($n_2 = 1{,}00$)", "legN", "north west") + lab(3.05, -2.15, "eau ($n_1 = 1{,}33$)", "legN", "south east")
    s += notes(-3.05, -2.35, [("$\\sin i_2 = 1{,}33 \\times \\sin 35° \\approx 0{,}763$", "legV", 0.5),
                              ("$i_2 \\approx 49{,}7° > 35°$ : il s’écarte de la normale", "legV", 0)])
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()

# b5 : huile de silicone (n = 1,40)
N_SIL = 1.40
I_B5 = [15, 30, 45, 60, 75]
KX5, KY5 = 5.0, 5.0


def b5(cor=False):
    pts = [(sin(radians(i)), sin(radians(i)) / N_SIL) for i in I_B5]
    POINTS["b5"] = pts
    s = axes_sin(1.0, 0.8, 0.2, 0.2, KX5, KY5)
    s += f"\\draw[otOrange!85!black,line width=1.0pt] (0,0) -- ({f3(KX5)},{f3(KY5 / N_SIL)});\n"
    for x, y in pts:
        s += croix(x * KX5, y * KY5)
    xm, ym = 0.70 * KX5, 0.50 * KY5
    s += f"\\draw[rappel] ({f3(xm)},0) -- ({f3(xm)},{f3(ym)}) -- (0,{f3(ym)});\n"
    s += f"\\fill[otOrange!85!black] ({f3(xm)},{f3(ym)}) circle (0.07);\n"
    if cor:
        s += f"\\draw[otGreenDark,line width=0.9pt] (0,0) -- ({f3(xm)},0) -- ({f3(xm)},{f3(ym)});\n"
        s += lab(xm + 0.1, ym / 2, "$0{,}50$", "legV", "west") + lab(xm / 2, 0.08, "$0{,}70$", "legV", "south")
        s += notes(-0.3, -0.95, [("pente $= \\dfrac{0{,}50}{0{,}70} \\approx 0{,}71 = \\dfrac{n_1}{n_2}$", "legV", 0.85),
                                 ("$n_2 = \\dfrac{0{,}70}{0{,}50} = 1{,}40$", "legV", 0)])
    return fig(s)


FIGURES["b5_enonce"] = b5()
FIGURES["b5_corrige"] = b5(cor=True)


# ====================================================================== quiz 3
# verre crown : loi de Cauchy n = A + B / λ² ajustée sur 1,514 (rouge, 700 nm) et 1,532 (violet, 400 nm)
B_CR = (1.532 - 1.514) / (1 / 400 ** 2 - 1 / 700 ** 2)
A_CR = 1.514 - B_CR / 700 ** 2


def n_crown(l):
    return A_CR + B_CR / l ** 2


KL1, KN1, N0 = 0.014, 120.0, 1.510


def c1_corrige():
    s = ""
    l = 400
    while l < 750:
        s += f"\\fill[fill={col(l + 1)}] ({f3((l - 400) * KL1)},-0.32) rectangle ({f3((l + 2 - 400) * KL1 + 0.004)},-0.12);\n"
        l += 2
    for v in (1.515, 1.520, 1.525, 1.530):
        y = (v - N0) * KN1
        s += f"\\draw[otInk!13,line width=0.35pt] (0,{f3(y)}) -- ({f3(350 * KL1)},{f3(y)});\n" + lab(-0.08, y, f"${v:.3f}$".replace(".", "{,}"), "legG", "east")
    for l in (400, 500, 600, 700):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f3((l - 400) * KL1)},0) -- ({f3((l - 400) * KL1)},-0.1);\n" + lab((l - 400) * KL1, -0.36, f"${l}$", "legG", "north")
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({f3(350 * KL1 + 0.3)},0);\n\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,3.0);\n"
    s += lab(350 * KL1 + 0.3, -0.75, "$\\lambda$ (nm)", "leg", "north east") + lab(0.1, 3.05, "indice du verre", "leg", "south west")
    pts = " ".join(f"({f3((l - 400) * KL1)},{f3((n_crown(l) - N0) * KN1)})" for l in range(400, 751, 10))
    s += f"\\draw[otNavy,line width=1.2pt] plot coordinates {{{pts}}};\n"
    yv, yr = (n_crown(400) - N0) * KN1, (n_crown(700) - N0) * KN1
    s += pt(0, yv, "violet!75!black", 0.07) + lab(0.2, yv + 0.02, "violet : le plus grand", "legV", "west")
    s += pt(300 * KL1, yr, "red!75!black", 0.07) + lab(300 * KL1, yr + 0.12, "rouge", "legR", "south")
    POINTS["c1"] = (n_crown(400), n_crown(700))
    return fig(s)


def c2_corrige():
    PB, PC, PD = _cours.PB, _cours.PC, _cours.PD
    e = (0.75, 0.75 * 3 ** 0.5)
    s = f"\\filldraw[fill=otSky!15,draw=otInk!70,line width=0.7pt] {PB} -- {PD} -- {PC} -- cycle;\n"
    d, *_ = _cours.trajet_prisme(600)
    a0 = (e[0] - 2.0 * d[0], e[1] - 2.0 * d[1])
    s += f"\\draw[otInk!80,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({f3(a0[0])},{f3(a0[1])}) -- ({f3((a0[0] + e[0]) / 2)},{f3((a0[1] + e[1]) / 2)});\n"
    s += f"\\draw[otInk!80,line width=1.6pt] ({f3((a0[0] + e[0]) / 2)},{f3((a0[1] + e[1]) / 2)}) -- ({f3(e[0])},{f3(e[1])});\n"
    s += f"\\draw[rappel] ({f3(e[0])},{f3(e[1])}) -- ({f3(e[0] + 3.6 * d[0])},{f3(e[1] + 3.6 * d[1])});\n"
    s += lab(a0[0] - 0.05, a0[1], "lumière\\\\blanche", "leg", "east")
    dev = {}
    for l, st, nom, dy in ((700, "legR", "rouge", 0.05), (410, "legP", "violet", -0.05)):
        _, t1, p2, t2, p3 = _cours.trajet_prisme(l, longueur_sortie=2.0)
        s += f"\\draw[draw={col(l)},line width=1.1pt] ({f3(e[0])},{f3(e[1])}) -- ({f3(p2[0])},{f3(p2[1])}) -- ({f3(p3[0])},{f3(p3[1])});\n"
        s += lab(p3[0] + 0.08, p3[1] + dy, nom, st, "west" if l == 700 else "north west")
        from math import atan2, degrees
        dev[l] = degrees(atan2(d[1], d[0]) - atan2(t2[1], t2[0]))
    POINTS["c2"] = dev
    s += lab(1.5, -0.12, "prisme de verre", "legG", "north")
    s += notes(-1.3, -0.65, [("pointillés : direction incidente", "legG", 0.5),
                             ("le violet s’en écarte le plus :\\\\il est le plus dévié", "legV", 0)])
    return fig(s)


def c3_corrige():
    s, t_r, t_v = dispersion_dioptre(60, 1.514, 1.532, "verre crown")
    POINTS["c3"] = (t_r, t_v)
    s += notes(-3.05, -2.35, [("violet : $\\sin i_2 = \\dfrac{\\sin 60°}{1{,}532} \\approx 0{,}565$", "legV", 0.85),
                              (f"écart entre les couleurs agrandi {E_DISP} fois", "legG", 0)])
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_corrige"] = c3_corrige()

FIGURES["c4_corrige"] = fig(tableau(0, 0, [2.6, 3.7], [["observation", "explication"],
                                                    ["lustre en cristal", "prismes taillés :\\\\dispersion"],
                                                    ["jet d’arrosage", "gouttelettes :\\\\dispersion"],
                                                    ["route brûlante", "indice de l’air\\\\variable : mirage"],
                                                    ["spectroscope", "réseau de traits\\\\fins et serrés"]], h=0.85, verts=(1,)))

# c5 : plaque de verre à faces parallèles (crown), incidence 50°
I_C5, H_C5, XI_C5 = 50, 1.4, 1.0
E_C5 = 15


def c5(cor=False):
    a = radians(I_C5)
    s = f"\\filldraw[fill=otSky!15,draw=otInk!70,line width=0.7pt] (-0.4,0) rectangle (5.2,{f3(-H_C5)});\n"
    src = (XI_C5 - 2.0 * sin(a), 2.0 * cos(a))
    s += f"\\draw[otInk!55,line width=1.6pt,-{{Stealth[length=2.4mm]}}] ({f3(src[0])},{f3(src[1])}) -- ({f3(XI_C5 - sin(a))},{f3(cos(a))});\n"
    s += f"\\draw[otInk!55,line width=1.6pt] ({f3(XI_C5 - sin(a))},{f3(cos(a))}) -- ({f3(XI_C5)},0);\n"
    s += lab(src[0] + 0.3, src[1] + 0.1, "lumière blanche", "leg", "south")
    s += lab(5.15, 0.05, "plaque de verre", "legG", "south east")
    sorties = {}
    if cor:
        t_r, t_v = refr(1.0, 1.514, I_C5), refr(1.0, 1.532, I_C5)
        tm = (t_r + t_v) / 2
        for l, t in ((700, t_r), (410, t_v)):
            td = tm + E_C5 * (t - tm)
            xs = XI_C5 + H_C5 * tan(radians(td))
            sorties[l] = (t, xs)
            fin = (xs + 1.5 * sin(a), -H_C5 - 1.5 * cos(a))
            s += f"\\draw[draw={col(l)},line width=1.1pt] ({f3(XI_C5)},0) -- ({f3(xs)},{f3(-H_C5)}) -- ({f3(fin[0])},{f3(fin[1])});\n"
        xr = sorties[700][1]
        s += lab(xr + 1.5 * sin(a) + 0.1, -H_C5 - 1.5 * cos(a), "rouge et violet\\\\parallèles à l’incident", "legV", "west")
        s += notes(-0.4, -2.75, [("les couleurs, presque superposées,\\\\redonnent de la lumière blanche", "legV", 0.9),
                                 (f"écart entre les couleurs agrandi {E_C5} fois", "legG", 0)])
    POINTS["c5"] = sorties
    return fig(s)


FIGURES["c5_enonce"] = c5()
FIGURES["c5_corrige"] = c5(cor=True)
