# -*- coding: utf-8 -*-
r"""Figures du quiz « Lentilles minces et vision » (physique-chimie Seconde, notion 514).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : lentille mince convergente de centre O, foyers F et F'
symétriques ; constructions à l'échelle annoncée, mêmes échelles horizontale et verticale ; position de l'image calculée
(relation de conjugaison, en interne seulement) pour que les rayons particuliers issus de B se coupent exactement en B' ;
schémas de l'œil « distances et tailles non respectées » quand l'échelle est impossible, mais rayon par O toujours
rectiligne (Thalès). Énoncés sans vert et sans réponse ; corrigés complétés en vert ; largeur ≤ 6,5 cm ; aucun texte
posé sur un trait. Valeurs relues par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig514_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
fr, lab, pt, image_de, lentille = _cours.fr, _cours.lab, _cours.pt, _cours.image_de, _cours.lentille
segment_prolonge = _cours.segment_prolonge

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  celV/.style={cel,text=otGreenDark},
  tabT/.style={otMuted,line width=0.6pt},
  rayB/.style={blue!65!black,line width=0.9pt},
  rayC/.style={orange!80!black,line width=0.9pt},
  rayX/.style={otMuted,line width=0.8pt,dash pattern=on 3pt off 2pt},
  rayV/.style={otGreenDark,line width=1.1pt},
  coteV/.style={otGreenDark,line width=0.7pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  ecran/.style={otInk!60,line width=2.2pt},
  ecranV/.style={otGreenDark,line width=2.2pt},
  tacheV/.style={otGreenDark,line width=3.2pt},
  retine/.style={red!60!black,line width=2.0pt},
  diaph/.style={otInk!85,line width=1.4pt},
  lentD/.style={otNavy,line width=1.4pt,{Stealth[length=2.4mm,reversed]}-{Stealth[length=2.4mm,reversed]}},
  carton/.style={fill=otInk!35,draw=otInk!70,line width=0.5pt},
  sens/.style={otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}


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


def seg(st, *pts):
    return f"\\draw[{st}] " + " -- ".join(f"({f3(x)},{f3(y)})" for x, y in pts) + ";\n"


def axe(x1, x2):
    return f"\\draw[axe] ({f3(x1)},0) -- ({f3(x2)},0);\n"


def nom_O():
    return pt(0, 0) + lab(-0.06, -0.1, "O", "leg", "north east")


def foyers(f, nomF="F", nomF2="F$'$", st="leg"):
    """Petits traits des foyers (figure) avec leurs noms, hors des rayons."""
    s = f"\\draw[otInk!80,line width=0.7pt] ({f3(-f)},-0.08) -- ({f3(-f)},0.08);\n" + lab(-f - 0.05, -0.1, nomF, st, "north east")
    s += f"\\draw[otInk!80,line width=0.7pt] ({f3(f)},-0.08) -- ({f3(f)},0.08);\n" + lab(f + 0.05, 0.1, nomF2, st, "south west")
    return s


def rayon1(xb, yb, xr, st="ray"):
    """Rayon issu de B qui passe par O : non dévié."""
    return seg(st, (xb, yb), segment_prolonge(xb, yb, 0, 0, xr))


def rayon2(xb, yb, f, xr, st="rayB"):
    """Rayon issu de B parallèle à l'axe : ressort par F'."""
    return seg(st, (xb, yb), (0, yb), segment_prolonge(0, yb, f, 0, xr))


def y_rayon3(xb, yb, f):
    return segment_prolonge(xb, yb, -f, 0, 0)[1]


def rayon3(xb, yb, f, xr, st="rayC"):
    """Rayon issu de B qui passe par F : ressort parallèle à l'axe."""
    y2 = y_rayon3(xb, yb, f)
    return seg(st, (xb, yb), (0, y2), (xr, y2))


def image_fig(f, xa, yb):
    """Position et hauteur de l'image sur la figure (mêmes unités que la figure)."""
    xi = 1 / (1 / f + 1 / xa)
    return xi, yb * xi / xa


def profil_lent(x, e, h=1.0, st="fill=otSky!25,draw=otNavy!70,line width=0.7pt"):
    """Profil d'une lentille aux bords minces ; e règle le bombé (demi-épaisseur au centre : 0,75 e)."""
    return (f"\\filldraw[{st}] ({f3(x)},{f3(h)}) .. controls ({f3(x + e)},{f3(h / 2)}) and ({f3(x + e)},{f3(-h / 2)}) .. ({f3(x)},{f3(-h)}) "
            f".. controls ({f3(x - e)},{f3(-h / 2)}) and ({f3(x - e)},{f3(h / 2)}) .. ({f3(x)},{f3(h)});\n")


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


def oeil_lointain(xa, h, xr, nom, cote_g, cote_d, diaphragme=True):
    """Œil réduit, distances non respectées : le rayon issu de B passe par O sans être dévié (Thalès)."""
    yi = -h * xr / (-xa)
    xim = xr - 0.12
    s = axe(xa - 0.2, xr + 0.3)
    s += seg("objet", (xa, 0), (xa, h)) + lab(xa, h + 0.05, nom, "legO", "south")
    if diaphragme:
        s += "\\draw[diaph] (-0.25,0.3) -- (-0.25,0.6) (-0.25,-0.3) -- (-0.25,-0.6);\n"
    s += lentille(0.6) + pt(0, 0) + seg("retine", (xr, -0.8), (xr, 0.8)) + lab(xr, 0.85, "rétine", "legR", "south")
    s += seg("ray", (xa, h), (xr, yi)) + seg("image", (xim, 0), (xim, yi * xim / xr)) + lab(xr + 0.1, yi - 0.05, "B$'$", "legP", "west")
    s += f"\\draw[cote] ({f3(xa)},-1.05) -- (0,-1.05);\n\\draw[cote] (0,-1.05) -- ({f3(xr)},-1.05);\n"
    s += lab(xa / 2, -1.13, cote_g, "leg", "north") + lab(xr / 2, -1.13, cote_d, "leg", "north")
    return s


# ====================================================================== épreuve : une maquette d'œil
ECRAN, D_OBJ, H_OBJ, F1, F2 = 14.0, 35.0, 9.5, 14.0, 10.0      # cm
K_EX = 12.5                                                    # contexte : 1 cm pour 12,5 cm (non annoncé, cotes écrites)
K_X = 10.0                                                     # constructions : 1 cm pour 10 cm
POINTS["L1"] = image_de(F1, -D_OBJ, H_OBJ)                     # image avec L1 : derrière l'écran
POINTS["L2"] = image_de(F2, -D_OBJ, H_OBJ)                     # image avec L2 : sur l'écran


def ex_enonce():
    k = K_EX
    xa, yb, xe = -D_OBJ / k, H_OBJ / k, ECRAN / k
    s = axe(xa - 0.35, xe + 0.3)
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa, yb + 0.05, "B", "leg", "south") + lab(xa - 0.04, -0.1, "A", "leg", "north east")
    s += lab(xa + 0.12, yb / 2, "objet\\\\lumineux", "legO", "west")
    s += "\\draw[diaph] (-0.2,0.32) -- (-0.2,0.72) (-0.2,-0.32) -- (-0.2,-0.72);\n" + lentille(0.72) + pt(0, 0)
    s += seg("ecran", (xe, -0.85), (xe, 0.85))
    s += lab(-0.25, -0.78, "diaphragme", "leg", "north east") + lab(0, 0.8, "lentille", "legN", "south")
    s += lab(xe + 0.12, 0.45, "écran\\\\(« rétine »)", "legG", "west")
    s += f"\\draw[cote] ({f3(xa)},-1.35) -- (0,-1.35);\n\\draw[cote] (0,-1.35) -- ({f3(xe)},-1.35);\n"
    s += lab(xa / 2, -1.43, "$35$ cm", "leg", "north") + lab(xe / 2, -1.43, "$14$ cm", "leg", "north")
    return fig(s)


def x1_corrige():
    s = profil_lent(0, 0.3) + profil_lent(2.4, 0.6)
    s += lab(0, -1.08, "$L_1$", "legN", "north") + lab(2.4, -1.08, "$L_2$, plus bombée", "legN", "north")
    s += lab(2.4, 1.05, "bord mince", "legV", "south") + lab(2.95, 0.0, "centre épais", "legV", "west")
    s += notes(-0.9, -1.6, [("bords plus minces que le centre :", "legV", 0.42), ("lentilles convergentes", "legV", 0)])
    return fig(s)


def x2_corrige():
    k = 5.0
    f = F1 / k
    s = axe(-2.8, f + 0.5) + lentille(0.95) + pt(0, 0)
    for y in (-0.7, -0.35, 0.35, 0.7):
        s += f"\\draw[rayF] (-2.7,{y:.2f}) -- (-1.8,{y:.2f});\n" + seg("ray", (-1.8, y), (0, y), (f, 0))
    s += seg("ecranV", (f, -0.95), (f, 0.95)) + lab(f + 0.1, 0.12, "$F'_1$", "legV", "south west")
    s += lab(f, 1.0, "écran", "legV", "south") + lab(-2.8, 0.82, "rayons venus\\\\de l’immeuble", "legR", "south west")
    s += f"\\draw[coteV] (0,-1.25) -- ({f3(f)},-1.25);\n" + lab(f / 2, -1.33, "$f'_1 = 14$ cm", "legV", "north")
    s += lab(-2.8, -1.95, "échelle : $1$ cm pour $5$ cm", "legG", "north west")
    POINTS["x2"] = f * k
    return fig(s)


def x3_corrige():
    k, f = K_X, F1 / K_X
    xa, yb, xe = -D_OBJ / k, H_OBJ / k, ECRAN / k
    xi, yi = image_fig(f, xa, yb)
    xr = xi + 0.25
    s = axe(xa - 0.2, xr + 0.05) + lentille(1.05) + pt(0, 0) + foyers(f, "$F_1$", "$F'_1$")
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa, yb + 0.05, "B", "leg", "south")
    s += seg("ecran", (xe, -1.0), (xe, 1.0)) + lab(xe, 1.05, "écran", "legG", "south") + lab(0, 1.1, "$L_1$", "legN", "south")
    y_haut = segment_prolonge(0, yb, f, 0, xe)[1]
    y_bas = y_rayon3(xa, yb, f)
    s += seg("tacheV", (xe, y_haut), (xe, y_bas))
    s += rayon1(xa, yb, xr) + rayon2(xa, yb, f, xr) + rayon3(xa, yb, f, xr)
    s += pt(xi, yi, "violet!75!black", 0.06) + lab(xi - 0.05, yi - 0.08, "$B'_1$", "legP", "north east")
    s += notes(xa - 0.2, -1.25, [("les rayons issus de B se rejoignent", "legV", 0.42),
                                 ("en $B'_1$, derrière l’écran : sur l’écran,", "legV", 0.42),
                                 ("une tache (en vert), image floue", "legV", 0.42),
                                 ("échelle : $1$ cm pour $10$ cm", "legG", 0)])
    POINTS["x3"] = (xi * k, yi * k, y_haut * k, y_bas * k)
    return fig(s)


def x4_corrige():
    return fig(tableau(0, 0, [3.0, 3.1], [["maquette", "œil"], ["diaphragme", "iris"], ["lentille", "cornée\\\\et cristallin"],
                                          ["écran", "rétine"], ["$L_1$ remplacée\\\\par $L_2$", "accommodation"]], h=0.72, verts=(1,)))


def x5_corrige():
    k, f = K_X, F2 / K_X
    xa, yb, xe = -D_OBJ / k, H_OBJ / k, ECRAN / k
    xi, yi = image_fig(f, xa, yb)
    xr = xi + 0.15
    s = axe(xa - 0.2, xr + 0.1) + lentille(1.1) + pt(0, 0) + foyers(f, "$F_2$", "$F'_2$")
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa, yb + 0.05, "B", "leg", "south")
    s += seg("ecran", (xe, -0.75), (xe, 0.05)) + lab(xe + 0.08, -0.75, "écran", "legG", "west")
    s += rayon1(xa, yb, xr) + rayon2(xa, yb, f, xr) + rayon3(xa, yb, f, xr)
    s += seg("image", (xi, 0), (xi, yi)) + lab(xi - 0.1, yi - 0.08, "B$'$", "legP", "north east")
    s += lab(0, 1.15, "$L_2$", "legN", "south")
    s += f"\\draw[coteV] ({f3(xa)},-1.25) -- (0,-1.25);\n\\draw[coteV] (0,-1.25) -- ({f3(xi)},-1.25);\n"
    s += lab(xa / 2, -1.33, "$\\overline{OA} = -35$ cm", "legV", "north") + lab(xi / 2 + 0.1, -1.33, "$\\overline{OA'} = 14$ cm", "legV", "north")
    s += notes(xa - 0.2, -1.95, [("$\\gamma = \\dfrac{14}{-35} = -0{,}4$", "legV", 0.8),
                                 ("$A'B' = 0{,}4 \\times 9{,}5 = 3{,}8$ cm, renversée", "legV", 0.45),
                                 ("échelle : $1$ cm pour $10$ cm", "legG", 0)])
    POINTS["x5"] = (xi * k, yi * k)
    return fig(s)


def x6_corrige():
    k = 5.0
    xe = ECRAN / k
    s = ""
    for j, (fr_, nom, nomF) in enumerate([(F1, "$L_1$ : $f'_1 = 14$ cm", "$F'_1$"), (F2, "$L_2$ : $f'_2 = 10$ cm", "$F'_2$")]):
        y0 = -2.35 * j
        f = fr_ / k
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + axe(-1.6, xe + 0.3) + lentille(0.8) + seg("ecran", (xe, -0.85), (xe, 0.85))
        for y in (-0.5, 0.5):
            s += seg("ray", (-1.5, y), (0, y), segment_prolonge(0, y, f, 0, xe))
        s += f"\\draw[otInk!80,line width=0.7pt] ({f3(f)},-0.08) -- ({f3(f)},0.08);\n"
        s += lab(-1.6, 0.85, nom, "legN", "south west")
        if j == 0:
            s += lab(xe + 0.1, 0.12, nomF, "legV", "south west")
        else:
            s += lab(f, 0.15, nomF, "legV", "south")
            s += lab(xe + 0.18, -0.1, "tache", "legV", "west")
            s += f"\\draw[coteV] (0,-1.05) -- ({f3(f)},-1.05);\n" + lab(f / 2, -1.13, "$10$ cm, avant l’écran", "legV", "north")
        s += "\\end{scope}\n"
    s += lab(-1.6, -3.95, "échelle : $1$ cm pour $5$ cm", "legG", "north west")
    return fig(s)


def x7_corrige():
    s = tableau(0, 0, [1.9, 1.7, 2.3], [["$\\overline{OA}$ (cm)", "$\\gamma$", "$A'B'$ (cm)"], ["$-35$", "$-0{,}4$", "$3{,}8$"],
                                         ["$-70$", "$-0{,}2$", "$1{,}9$"], ["$-140$", "$-0{,}1$", "$0{,}95$"]], verts=(1, 2))
    tailles = [H_OBJ * abs(14 / oa) for oa in (-35, -70, -140)]
    for j, (t, d) in enumerate(zip(tailles, ("$35$ cm", "$70$ cm", "$140$ cm"))):
        x = 0.9 + 2.0 * j
        s += f"\\draw[otInk!50,line width=0.5pt] ({f3(x - 0.5)},-2.75) -- ({f3(x + 0.5)},-2.75);\n"
        s += seg("image", (x, -2.75), (x, -2.75 - t / 4)) + lab(x, -2.65, d, "leg", "south")
    s += lab(0, -4.0, "images renversées ($1$ cm pour $4$ cm) :", "legV", "north west")
    s += lab(0, -4.42, "la distance double, la taille est divisée par $2$", "legV", "north west")
    POINTS["x7"] = tailles
    return fig(s)


def x8_corrige():
    s = oeil_lointain(-3.6, 1.0, 1.5, "B", "$350$ mm", "$17$ mm")
    s += notes(-3.8, -1.65, [("$A'B' = 95 \\times \\dfrac{17}{350} \\approx 4{,}6$ mm, renversée", "legV", 0.8),
                             ("distances et tailles non respectées", "legG", 0)])
    POINTS["x8"] = 95 * 17 / 350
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


# ====================================================================== quiz 1 : lentilles convergentes et foyers
def a1_corrige():
    s = profil_lent(0, 0.5)
    s += lab(0.45, 0.0, "centre\\\\épais", "legV", "west") + lab(0, 1.05, "bord mince", "legV", "south")
    s += lentille(0.9, 2.6) + lab(2.6, -0.95, "symbole", "legN", "north")
    s += notes(-0.9, -1.45, [("texte vu agrandi :", "legV", 0.42), ("lentille convergente", "legV", 0)])
    return fig(s)


def a2_corrige():
    k = 2.0
    f = 4.5 / k
    s = axe(-f - 0.6, f + 0.7) + lentille(0.9) + nom_O() + foyers(f)
    s += f"\\draw[rayF] ({f3(-f - 0.5)},0.6) -- ({f3(-f + 0.4)},0.6);\n" + seg("ray", (-f + 0.4, 0.6), (0, 0.6), segment_prolonge(0, 0.6, f, 0, f + 0.6))
    s += f"\\draw[sens] ({f3(-f - 0.5)},1.15) -- ({f3(-f + 0.6)},1.15);\n" + lab(-f + 0.65, 1.15, "sens de la lumière", "legG", "west")
    s += f"\\draw[coteV] ({f3(-f)},-0.75) -- (0,-0.75);\n\\draw[coteV] (0,-0.75) -- ({f3(f)},-0.75);\n"
    s += lab(-f / 2, -0.83, "$4{,}5$ cm", "legV", "north") + lab(f / 2, -0.83, "$4{,}5$ cm", "legV", "north")
    s += notes(-f - 0.6, -1.4, [("F : côté d’où", "legV", 0.42), ("vient la lumière", "legV", 0)])
    s += notes(0.3, -1.4, [("F$'$ : côté où", "legV", 0.42), ("sort la lumière", "legV", 0)])
    return fig(s)


A3_FF = 4.6                                   # cm sur le schéma
A3_K = 4.0


def a3(cor=False):
    f = A3_FF / 2
    s = axe(-f - 0.35, f + 0.65) + lentille(1.0) + nom_O() + foyers(f)
    for y in (-0.6, 0.6):
        s += f"\\draw[rayF] ({f3(-f - 0.3)},{y}) -- ({f3(-f + 0.5)},{y});\n" + seg("ray", (-f + 0.5, y), (0, y), segment_prolonge(0, y, f, 0, f + 0.55))
    s += f"\\draw[cote] ({f3(-f)},-1.45) -- ({f3(f)},-1.45);\n" + lab(0, -1.53, "$4{,}6$ cm sur le schéma", "leg", "north")
    s += lab(-f - 0.35, 1.05, "échelle : $1$ cm pour $4$ cm", "legG", "south west")
    if cor:
        s += f"\\draw[coteV] (0,-0.85) -- ({f3(f)},-0.85);\n" + lab(f / 2, -0.93, "$f'$", "legV", "north")
        s += notes(-f - 0.35, -2.05, [("$FF' = 4{,}6 \\times 4 = 18{,}4$ cm", "legV", 0.45),
                                      ("$f' = OF' = \\dfrac{18{,}4}{2} = 9{,}2$ cm", "legV", 0)])
    POINTS["a3"] = A3_FF * A3_K / 2
    return fig(s)


def a4_corrige():
    s = axe(-1.9, 1.3) + lentille(0.85) + pt(0, 0) + lab(-0.06, -0.1, "O", "legV", "north east")
    s += lab(-1.25, 0.08, "axe\\\\optique", "legV", "south")
    s += lab(0, -0.95, "convergente :\\\\pointes vers\\\\l’extérieur", "legV", "north")
    x0 = 3.3
    s += f"\\draw[axe] ({f3(x0 - 1.0)},0) -- ({f3(x0 + 1.0)},0);\n" + f"\\draw[lentD] ({f3(x0)},-0.85) -- ({f3(x0)},0.85);\n" + pt(x0, 0)
    s += lab(x0, -0.95, "divergente :\\\\pointes vers\\\\l’intérieur", "legV", "north")
    return fig(s)


def a5_corrige():
    k = 4.0
    s = ""
    for j, (fr_, nom) in enumerate([(2.5, "loupe de bijoutier : $f' = 2{,}5$ cm"), (11.0, "loupe de lecture : $f' = 11$ cm")]):
        y0 = -2.0 * j
        f = fr_ / k
        s += f"\\begin{{scope}}[shift={{(0,{y0:.2f})}}]\n" + axe(-1.4, 3.4) + lentille(0.75) + pt(0, 0)
        for y in (-0.45, 0.45):
            s += seg("ray", (-1.3, y), (0, y), segment_prolonge(0, y, f, 0, min(3.3, 2 * f + 0.3)))
        s += f"\\draw[otInk!80,line width=0.7pt] ({f3(f)},-0.08) -- ({f3(f)},0.08);\n" + lab(f, -0.2, "F$'$", "legV", "north")
        s += lab(-1.4, 0.8, nom, "legN", "south west")
        s += "\\end{scope}\n"
    s += notes(-1.4, -3.05, [("foyer plus proche : lentille plus", "legV", 0.42),
                             ("convergente, aux faces plus bombées", "legV", 0.42),
                             ("échelle : $1$ cm pour $4$ cm", "legG", 0)])
    POINTS["a5"] = (2.5, 11.0)
    return fig(s)


FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_enonce"] = a3()
FIGURES["a3_corrige"] = a3(cor=True)
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()


# ====================================================================== quiz 2 : construire l'image d'un objet
B1_F, B1_XB, B1_YB = 1.2, -3.0, 0.7


def b1(cor=False):
    f, xb, yb = B1_F, B1_XB, B1_YB
    xi, yi = image_fig(f, xb, yb)
    xr = 2.55
    y3 = y_rayon3(xb, yb, f)
    faux = segment_prolonge(xb, yb, 0, y3, 2.2)               # rayon (3) tracé sans déviation : faux
    s = axe(xb - 0.3, xr + 0.15) + lentille(1.0) + pt(0, 0) + lab(0.06, 0.1, "O", "leg", "south west") + foyers(f)
    s += pt(xb, yb, "otOrange!85!black", 0.06) + lab(xb - 0.08, yb, "B", "legO", "east")
    s += rayon1(xb, yb, xr, "ray") + rayon2(xb, yb, f, xr, "rayB") + seg("rayC", (xb, yb), (0, y3))
    s += lab(-1.5, yb + 0.05, "(2)", "legB", "south") + lab(xr + 0.05, segment_prolonge(xb, yb, 0, 0, xr)[1] + 0.05, "(1)", "legR", "west")
    if cor:
        s += seg("rayX", (0, y3), faux) + lab(faux[0] + 0.05, faux[1], "faux", "legG", "west")
        s += seg("rayV", (0, y3), (xr - 0.15, y3)) + lab(-0.08, y3 - 0.05, "(3)", "legO", "north east")
        s += pt(xi, yi, "otGreenDark", 0.06) + lab(xi - 0.05, yi - 0.08, "B$'$", "legV", "north east")
        s += notes(xb - 0.3, -1.7, [("(3) passé par F : il ressort parallèle", "legV", 0.42),
                                    ("à l’axe et passe par B$'$, comme (1) et (2)", "legV", 0)])
    else:
        s += seg("rayC", (0, y3), faux) + lab(faux[0] + 0.05, faux[1], "(3)", "legO", "west")
    POINTS["b1"] = (xi, yi, y3)
    return fig(s)


def b2_corrige():
    f, xa, yb = 1.2, -2.2, 0.7
    xi, yi = image_fig(f, xa, yb)
    s = axe(xa - 0.3, xi + 0.4) + lentille(1.1) + pt(0, 0) + foyers(f)
    s += "\\filldraw[carton] (-0.14,0.05) rectangle (0.14,1.2);\n" + lab(-0.2, 1.1, "carton", "legG", "east")
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa - 0.08, yb, "B", "leg", "east") + lab(xa - 0.04, -0.1, "A", "leg", "north east")
    for y in (0.45, 0.85):
        s += seg("rayX", (xa, yb), (-0.14, y))
    for y in (0.0, -0.4, -0.8):
        s += seg("ray", (xa, yb), (0, y), (xi, yi))
    s += seg("image", (xi, 0), (xi, yi)) + lab(xi + 0.08, yi, "B$'$", "legP", "west") + lab(xi + 0.05, 0.1, "A$'$", "legP", "south west")
    s += notes(xa - 0.3, -1.3, [("sous le carton, les rayons suffisent :", "legV", 0.42),
                                ("image entière, moins lumineuse", "legV", 0)])
    POINTS["b2"] = (xi, yi)
    return fig(s)


B3_F, B3_OA, B3_AB, B3_K = 12.0, -28.0, 7.2, 10.0


def b3(cor=False):
    k, f = B3_K, B3_F / B3_K
    xa, yb = B3_OA / k, B3_AB / k
    xi, yi = image_fig(f, xa, yb)
    xr = xi + 0.4
    s = axe(xa - 0.3, xr + 0.15) + lentille(1.05) + nom_O() + foyers(f)
    if cor:
        s += seg("ecranV", (xi, -0.95), (xi, 0.95)) + lab(xi + 0.08, 0.6, "écran", "legV", "west")
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa - 0.08, yb, "B", "leg", "east") + lab(xa - 0.04, -0.1, "A", "leg", "north east")
    s += rayon1(xa, yb, xr, "ray") + rayon2(xa, yb, f, xr, "rayB")
    s += seg("image", (xi, 0), (xi, yi)) + lab(xi + 0.08, 0.1, "A$'$", "leg", "south west") + lab(xi - 0.1, yi - 0.06, "B$'$", "leg", "north east")
    s += f"\\draw[cote] (0,-1.15) -- ({f3(xi)},-1.15);\n" + lab(xi / 2, -1.23, "$2{,}1$ cm", "leg", "north")
    s += lab(xa - 0.3, -1.25, "échelle :\\\\$1$ cm pour $10$ cm", "legG", "north west")
    if cor:
        s += notes(xa - 0.3, -2.05, [("$OA' = 2{,}1 \\times 10 = 21$ cm : écran à $21$ cm", "legV", 0)])
    POINTS["b3"] = (xi * k, yi * k)
    return fig(s)


def b4_corrige():
    f, xa, yb = 1.2, -2.5, 0.75
    xi, yi = image_fig(f, xa, yb)
    xr = xi + 0.4
    s = axe(xa - 0.3, xr + 0.15) + lentille(1.1) + nom_O() + foyers(f)
    s += seg("objet", (xa, 0), (xa, yb)) + lab(xa - 0.08, yb, "B", "leg", "east") + lab(xa - 0.04, -0.1, "A", "leg", "north east")
    s += rayon1(xa, yb, xr, "ray") + rayon2(xa, yb, f, xr, "rayB")
    s += f"\\draw[rappel] ({f3(xi)},{f3(yi)}) -- ({f3(xi)},0);\n"
    s += pt(xi, yi, "otGreenDark", 0.06) + lab(xi - 0.1, yi - 0.06, "B$'$", "legV", "north east")
    s += pt(xi, 0, "otGreenDark", 0.05) + lab(xi, 0.12, "A$'$", "legV", "south")
    s += notes(xa - 0.3, -1.3, [("1. échelle ; 2. lentille, foyers, AB ;", "legV", 0.42),
                                ("3. deux rayons issus de B ; 4. B$'$ ;", "legV", 0.42),
                                ("5. perpendiculaire depuis B$'$ : A$'$", "legV", 0)])
    POINTS["b4"] = (xi, yi)
    return fig(s)


def b5_corrige():
    s = tableau(0, 0, [2.6, 3.6], [["objet", "image ($f' = 7{,}0$ cm)"],
                                   ["la Lune\\\\(très loin)", "au foyer F$'$, à $7{,}0$ cm"],
                                   ["à $14$ cm ($2f'$)", "même taille, à $14$ cm"],
                                   ["à $10$ cm", "agrandie, plus loin"],
                                   ["à $5{,}0$ cm\\\\(entre F et O)", "pas d’image réelle"]], h=0.82, verts=(1,))
    s += lab(0, -4.2, "image sur un écran : toujours renversée", "legV", "north west")
    POINTS["b5"] = {d: image_de(7.0, -d, 1.0) for d in (14.0, 10.0)}
    return fig(s)


FIGURES["b1_enonce"] = b1()
FIGURES["b1_corrige"] = b1(cor=True)
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_enonce"] = b3()
FIGURES["b3_corrige"] = b3(cor=True)
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()


# ====================================================================== quiz 3 : grandissement et œil
def c1_corrige():
    k = 4.0
    ab, gam = 2.2, -2.5
    s = "\\draw[otInk!50,line width=0.5pt] (-0.2,0) -- (3.4,0);\n"
    s += seg("objet", (0.5, 0), (0.5, ab / k)) + lab(0.62, 0.1, "objet $2{,}2$ cm", "legO", "south west")
    s += seg("image", (3.0, 0), (3.0, gam * ab / k)) + lab(3.15, gam * ab / k / 2, "image\\\\$5{,}5$ cm", "legP", "west")
    s += notes(-0.2, gam * ab / k - 0.3, [("$\\gamma < 0$ : renversée ;", "legV", 0.45), ("$|\\gamma| = 2{,}5$ : $2{,}5$ fois plus grande", "legV", 0.45),
                             ("échelle : $1$ cm pour $4$ cm", "legG", 0)])
    POINTS["c1"] = gam * ab
    return fig(s)


def c2_corrige():
    xr = 1.7
    s = "\\begin{scope}\n" + axe(-1.6, xr + 0.3) + profil_lent(0, 0.12, 0.7) + seg("retine", (xr, -0.8), (xr, 0.8))
    for y in (-0.45, 0.45):
        s += seg("ray", (-1.5, y), (-0.05, y), (xr, 0))
    s += lab(-1.6, 0.9, "au loin : cristallin au repos", "legN", "south west") + lab(xr + 0.1, 0.1, "F$'$ sur la rétine", "legV", "south west")
    s += "\\end{scope}\n"
    xp = -2.6
    fb = 1 / (1 / xr + 1 / -xp)                       # cristallin bombé : l'objet proche donne son image sur la rétine
    s += "\\begin{scope}[shift={(0,-2.3)}]\n" + axe(-2.8, xr + 0.3) + profil_lent(0, 0.3, 0.7) + seg("retine", (xr, -0.8), (xr, 0.8))
    s += pt(xp, 0, "otOrange!85!black", 0.06) + lab(xp, 0.1, "objet", "legO", "south")
    for y in (-0.5, 0.5):
        s += seg("ray", (xp, 0), (0, y), (xr, 0))
    s += f"\\draw[otGreenDark,line width=0.8pt] ({f3(fb)},-0.1) -- ({f3(fb)},0.1);\n"
    s += lab(-2.8, 0.9, "de près : cristallin bombé", "legN", "south west")
    s += f"\\draw[coteV] (0,-0.95) -- ({f3(fb)},-0.95);\n" + lab(fb / 2, -1.03, "$f'$ plus courte", "legV", "north")
    s += "\\end{scope}\n"
    s += lab(-2.8, -3.95, "distances non respectées", "legG", "north west")
    POINTS["c2"] = (xr, fb)
    return fig(s)


C3_OA, C3_OA2, C3_K = -55.0, 88.0, 25.0


def c3(cor=False):
    k = C3_K
    xa, xi = C3_OA / k, C3_OA2 / k
    s = axe(xa - 0.3, xi + 0.3) + lentille(0.75) + pt(0, 0) + lab(0.06, -0.1, "O", "leg", "north west")
    if cor:
        yb = 0.5
        yi = yb * xi / xa
        s += seg("objet", (xa, 0), (xa, yb)) + lab(xa - 0.08, yb, "B", "leg", "east")
        s += seg("ray", (xa, yb), (xi, yi)) + seg("image", (xi, 0), (xi, yi)) + lab(xi, yi - 0.05, "B$'$", "legP", "north")
        s += f"\\draw[coteV] (0,-0.4) -- ({f3(xa)},-0.4);\n" + lab(xa / 2 - 0.15, -0.48, "$\\overline{OA} = -55$ cm", "legV", "north")
        s += f"\\draw[coteV] (0,0.4) -- ({f3(xi)},0.4);\n" + lab(xi / 2, 0.48, "$\\overline{OA'} = +88$ cm", "legV", "south")
        s += f"\\draw[sens] ({f3(xa)},1.25) -- ({f3(xa + 1.0)},1.25);\n" + lab(xa + 1.05, 1.25, "sens positif", "legG", "west")
        s += lab(xa - 0.3, -1.3, "$\\gamma = \\dfrac{88}{-55} = -1{,}6$ : renversée, agrandie", "legV", "north west")
        s += lab(xa - 0.3, -2.15, "échelle : $1$ cm pour $25$ cm", "legG", "north west")
        POINTS["c3"] = yi / yb
    else:
        s += seg("objet", (xa, 0), (xa, 0.5)) + lab(xa, 0.55, "objet", "legO", "south")
        s += seg("ecran", (xi, -0.75), (xi, 0.75)) + lab(xi, 0.8, "écran", "legG", "south") + lab(0, 0.8, "lentille", "legN", "south")
        s += f"\\draw[cote] ({f3(xa)},-1.0) -- (0,-1.0);\n\\draw[cote] (0,-1.0) -- ({f3(xi)},-1.0);\n"
        s += lab(xa / 2, -1.08, "$55$ cm", "leg", "north") + lab(xi / 2, -1.08, "$88$ cm", "leg", "north")
    return fig(s)


def c4_corrige():
    return fig(tableau(0, 0, [2.7, 3.4], [["situation", "dans l’œil"], ["un avion\\\\lointain", "cristallin au repos"],
                                          ["enfiler\\\\une aiguille", "cristallin bombé"], ["plein soleil", "pupille rétrécie"],
                                          ["$60$ ans, lecture", "presbytie"]], h=0.75, verts=(1,)))


def c5_corrige():
    s = oeil_lointain(-3.6, 1.2, 1.5, "éolienne", "$2{,}0$ km $= 2\\,000$ m", "$0{,}017$ m", diaphragme=False)
    s += notes(-3.8, -1.7, [("$A'B' = 120 \\times \\dfrac{0{,}017}{2\\,000} \\approx 1{,}0 \\times 10^{-3}$ m", "legV", 0.8),
                            ("distances et tailles non respectées", "legG", 0)])
    POINTS["c5"] = 120 * 0.017 / 2000
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_enonce"] = c3()
FIGURES["c3_corrige"] = c3(cor=True)
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
