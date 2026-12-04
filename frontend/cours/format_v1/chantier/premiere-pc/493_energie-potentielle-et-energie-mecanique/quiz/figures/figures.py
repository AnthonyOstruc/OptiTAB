# -*- coding: utf-8 -*-
r"""Figures du quiz « Énergie potentielle et énergie mécanique » (physique-chimie Première, notion 493).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Barres d'énergie empilées à l'échelle des valeurs calculées (énergie potentielle en bleu, énergie cinétique en orange,
énergie dissipée en rouge) ; altitudes et longueurs à l'échelle annoncée ; forces dessinées depuis leur point
d'application (poids en G), une couleur par force (poids bleu, réaction verte, frottements rouges, traction orange),
longueurs proportionnelles aux valeurs (POINTS, vérifiés par verif_quiz.py). Énoncés sans vert ; corrigés en vert
(otGreenDark) ; aucun texte posé sur un trait.
"""
from math import asin, atan, cos, degrees, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  vit/.style={line width=1.0pt,otInk!85,-{Stealth[length=2.2mm,width=1.7mm]}},
  dep/.style={otMuted,line width=0.9pt,dash pattern=on 4pt off 2pt,-{Stealth[length=2.2mm]}},
  sol/.style={otInk!60,line width=0.8pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
G = 9.8
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
CP, CR, CFR, CT = "otNavy", "otGreenDark", "red!70!black", "otOrange!85!black"   # poids, réaction, frottements, traction
C_EPP, C_EC, C_DIS = "otNavy!45", "otOrange!55", "red!45"


def f(v):
    return f"{v:.3f}"


def nb(v, d=0):
    """Nombre à la française : 1\\,470 ; 22{,}5 ; -1{,}47."""
    s = f"{abs(v):,.{d}f}".replace(",", "X").replace(".", "{,}").replace("X", "\\,")
    return ("-" if v < 0 else "") + s


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False, st=None, orange=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    elif orange:
        cadre, stc = "fill=otOrange!14,draw=otOrange!80!black", "cel,text=otOrange!80!black"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, lignes=None):
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fl(x0, y0, x1, y1, coul, style="vec"):
    return f"\\draw[{style},{coul}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def force(x, y, L, ang, c):
    xe, ye = x + L * cos(radians(ang)), y + L * sin(radians(ang))
    return fl(x, y, xe, ye, c), (xe, ye)


def point(x, y, coul="otInk", r=0.05):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_v(x, y0, y1, coul="otMuted"):
    return (f"\\draw[{coul},line width=0.6pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(x)},{f(y0)}) -- "
            f"({f(x)},{f(y1)});\n")


def arc(cx, cy, r, a0, a1, coul="otInk!70"):
    """Arc de centre (cx, cy) commencé sur le cercle (le cadre de la figure n'est pas agrandi)."""
    return (f"\\draw[{coul},line width=0.6pt] ({f(cx + r * cos(radians(a0)))},{f(cy + r * sin(radians(a0)))}) "
            f"arc[start angle={a0},end angle={a1},radius={r}];\n")


def tableau(x0, y0, larg, h, lignes, vertes=(), entete=True):
    """Grille de cellules ; lignes = liste de listes de textes ; vertes = {(i, j)} cellules en vert."""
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
            st = f"cel,text={VD}" if (i, j) in vertes else ("cel,text=otNavy" if entete and i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s


def cascade(titre, etapes, k, verts=(), pas=1.65, larg=1.1):
    """Bilan d'énergie : etapes = (nom, valeur, 'niv' | 'var', étiquette) ; hauteurs = valeur × k (cm).
    Énergies mécaniques en bleu, apports en vert, pertes (frottements) en rouge."""
    s, niveau, x, hmax = "", 0.0, 0.0, 0.0
    for i, (nom, v, t, lab) in enumerate(etapes):
        if i:
            s += tiret(x - pas + larg, niveau * k, x, niveau * k, "otMuted", 0.4)
        if t == "niv":
            bas, haut, c = 0.0, v, "otNavy!55"
            niveau = v
        else:
            bas, haut = (niveau, niveau + v) if v >= 0 else (niveau + v, niveau)
            c = "otGreenDark!55" if v >= 0 else "red!55"
            niveau += v
        if haut - bas > 1e-9:
            s += f"\\fill[{c}] ({f(x)},{f(bas * k)}) rectangle ({f(x + larg)},{f(haut * k)});\n"
        else:
            s += f"\\draw[otNavy!70,line width=1.2pt] ({f(x)},0) -- ({f(x + larg)},0);\n"
        s += noeud(x + larg / 2, max(haut, bas) * k + 0.08, lab, LV if i in verts else "leg", "south")
        s += noeud(x + larg / 2, -0.1, nom, "legG", "north")
        hmax = max(hmax, haut, bas)
        x += pas
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.25,0) -- ({f(x - pas + larg + 0.25)},0);\n"
    s += noeud(-0.25, hmax * k + 0.55, titre, "legN", "south west")
    return s


def barre(x, epp, ec, k, larg=0.9, dis=0.0):
    """Barre empilée : énergie potentielle (bleu) en bas, énergie cinétique (orange) au-dessus, énergie dissipée
    (rouge clair, bord tireté) en haut ; hauteurs = valeur × k (cm)."""
    s = ""
    if epp > 1e-12:
        s += f"\\fill[{C_EPP}] ({f(x)},0) rectangle ({f(x + larg)},{f(epp * k)});\n"
    if ec > 1e-12:
        s += f"\\fill[{C_EC}] ({f(x)},{f(epp * k)}) rectangle ({f(x + larg)},{f((epp + ec) * k)});\n"
    if dis > 1e-12:
        s += (f"\\filldraw[fill=red!12,draw=red!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(x)},{f((epp + ec) * k)}) "
              f"rectangle ({f(x + larg)},{f((epp + ec + dis) * k)});\n")
    return s


def legende(x, y, dis=False):
    s = f"\\fill[{C_EPP}] ({f(x)},{f(y - 0.13)}) rectangle ({f(x + 0.3)},{f(y + 0.13)});\n"
    s += noeud(x + 0.38, y, "$E_{pp}$", "legN", "west")
    s += f"\\fill[{C_EC}] ({f(x + 1.4)},{f(y - 0.13)}) rectangle ({f(x + 1.7)},{f(y + 0.13)});\n"
    s += noeud(x + 1.78, y, "$E_c$", "legO", "west")
    if dis:
        s += (f"\\filldraw[fill=red!12,draw=red!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(x + 2.6)},{f(y - 0.13)}) "
              f"rectangle ({f(x + 2.9)},{f(y + 0.13)});\n")
        s += noeud(x + 2.98, y, "dissipée", "legR", "west")
    return s


def bezier(p0, p1, p2, p3, t):
    return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                 for a, b, c, d in zip(p0, p1, p2, p3))


def courbe(p, style):
    return (f"\\draw[{style}] ({f(p[0][0])},{f(p[0][1])}) .. controls ({f(p[1][0])},{f(p[1][1])}) and "
            f"({f(p[2][0])},{f(p[2][1])}) .. ({f(p[3][0])},{f(p[3][1])});\n")


# ====================================================================== quiz 1 : énergie potentielle et mécanique
A1 = {"m": 350, "z": 24, "k": 0.15}
A1["Epp"] = A1["m"] * G * A1["z"]
POINTS["a1"] = A1


def a1():
    yt = A1["z"] * A1["k"]
    s = "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.7,-0.1) -- (-0.7,4.5);\n"
    s += noeud(-0.7, 4.5, "$z$", "leg", "south")
    s += "\\draw[sol] (-0.7,0) -- (3.0,0);\n"
    s += f"\\filldraw[fill=otInk!8,draw=otInk!60,line width=0.7pt] (0,0) rectangle (2.4,{f(yt)});\n"
    for i in range(4):
        for j in range(3):
            x0, y0 = 0.3 + 0.7 * j, 0.45 + 0.78 * i
            s += f"\\fill[otSky!45] ({f(x0)},{f(y0)}) rectangle ({f(x0 + 0.4)},{f(y0 + 0.42)});\n"
    s += f"\\filldraw[fill=otOrange!40,draw=otInk!70,line width=0.6pt] (0.8,{f(yt)}) rectangle (1.6,{f(yt + 0.3)});\n"
    s += noeud(-0.75, 0, "$0$", "leg", "east")
    s += tiret(-0.7, yt, 0, yt)
    s += noeud(-0.75, yt, "$24$ m", "leg", "east")
    s += noeud(1.2, yt + 0.32, "palette", "legG", "south")
    s += notes(2.9, 4.0, [("origine au sol", "legG"), (r"$E_{pp} = m g z$", "legN"),
                          (r"$E_{pp} = 350 \times 9{,}8 \times 24$", "leg"), (r"$E_{pp} = 82\,320$ J", "leg"),
                          (r"$E_{pp} \approx 8{,}2 \times 10^{4}$ J", LV), (r"$z > 0$ : $E_{pp} > 0$", "legG")], 0.58)
    return fig(s)


FIGURES["a1_corrige"] = a1()

A2 = {"z": -120, "k": 0.025}
POINTS["a2"] = A2


def a2():
    yf = A2["z"] * A2["k"]
    s = f"\\fill[otInk!12] (-1.6,{f(yf - 0.85)}) rectangle (1.6,0);\n"
    s += f"\\fill[white] (-0.35,{f(yf + 0.3)}) rectangle (0.35,0);\n"
    s += f"\\fill[white] (-0.9,{f(yf - 0.6)}) rectangle (0.9,{f(yf + 0.3)});\n"
    s += f"\\draw[otInk!60,line width=0.7pt] (-1.6,0) -- (-0.35,0) -- (-0.35,{f(yf + 0.3)}) -- (-0.9,{f(yf + 0.3)}) -- "
    s += f"(-0.9,{f(yf - 0.6)}) -- (0.9,{f(yf - 0.6)}) -- (0.9,{f(yf + 0.3)}) -- (0.35,{f(yf + 0.3)}) -- (0.35,0) -- (1.6,0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (-2.2,{f(yf - 0.95)}) -- (-2.2,1.1);\n"
    s += noeud(-2.2, 1.1, "$z$", "leg", "south")
    s += tiret(-2.2, 0, -1.6, 0)
    s += noeud(-2.25, 0, "$0$", "leg", "east")
    s += tiret(-2.2, yf, -0.9, yf)
    s += noeud(-2.25, yf, "$-120$ m", "leg", "east")
    s += point(0, 0, CP, 0.07) + noeud(0, 0.08, "entrée", "legG", "south")
    s += point(0, yf, CP, 0.07) + noeud(0, yf - 0.08, "fond", "legG", "north")
    s += notes(1.8, 0.6, [(r"entrée : $z = 0$, $E_{pp} = 0$", "leg"), (r"fond : $z = -120$ m", "leg"),
                          (r"$E_{pp} = m g z < 0$", LV), ("sous l'origine :", "legG"), ("altitude négative", "legG")], 0.58)
    return fig(s)


FIGURES["a2_corrige"] = a2()

A3 = {"m": 6000, "L": 300, "alpha": 20, "ech": 50}
A3["h"] = A3["L"] * sin(radians(A3["alpha"]))
A3["dE"] = A3["m"] * G * A3["h"]
POINTS["a3"] = A3


def funiculaire(cor):
    b = radians(A3["alpha"])
    Lc = A3["L"] / A3["ech"]
    ux, uy, nx, ny = cos(b), sin(b), -sin(b), cos(b)
    T = (Lc * ux, Lc * uy)
    A3["T"] = T
    s = f"\\fill[otInk!6] (0,0) -- ({f(T[0])},{f(T[1])}) -- ({f(T[0])},0) -- cycle;\n"
    s += f"\\draw[sol] (-0.6,0) -- ({f(T[0] + 0.5)},0);\n"
    s += f"\\draw[otInk!70,line width=1.6pt] (0,0) -- ({f(T[0])},{f(T[1])});\n"

    def p(su, sn):
        return su * ux + sn * nx, su * uy + sn * ny
    coins = [p(2.7, 0.08), p(3.9, 0.08), p(3.9, 0.62), p(2.7, 0.62)]
    s += ("\\filldraw[fill=otNavy!20,draw=otInk!70,line width=0.8pt,rounded corners=2pt] "
          + " -- ".join(f"({f(x)},{f(y)})" for x, y in coins) + " -- cycle;\n")
    for su in (2.95, 3.65):
        x, y = p(su, 0.06)
        s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.6pt] ({f(x)},{f(y)}) circle (0.06);\n"
    d0, d1 = p(2.6, 0.95), p(4.2, 0.95)
    s += f"\\draw[dep] ({f(d0[0])},{f(d0[1])}) -- ({f(d1[0])},{f(d1[1])});\n"
    s += arc(0, 0, 1.0, 0, A3["alpha"])
    s += noeud(1.25 * cos(b / 2), 1.25 * sin(b / 2), f"${A3['alpha']}°$", "leg", "west")
    lx, ly = p(3.7, -0.1)
    s += f"\\node[legO,rotate={A3['alpha']},anchor=north] at ({f(lx)},{f(ly)}) {{$300$ m de voie}};\n"
    s += point(0, 0, "otInk", 0.06) + point(*T, "otInk", 0.06)
    s += noeud(0, -0.1, "départ", "legG", "north")
    s += noeud(T[0] - 0.05, T[1] + 0.08, "arrivée", "legG", "south east")
    if not cor:
        return fig(s)
    s += tiret(T[0], T[1], T[0] + 0.6, T[1]) + tiret(T[0], 0, T[0] + 0.6, 0)
    s += cote_v(T[0] + 0.6, 0, T[1], VD)
    s += noeud(T[0] + 0.7, T[1] / 2, r"$h \approx 103$ m", LV, "west")
    s += notes(-0.6, -0.55, [(r"$h = 300 \times \sin 20° \approx 103$ m", LV),
                             (r"$\Delta E_{pp} = m g h = 6{,}0 \times 10^{3} \times 9{,}8 \times 103$", "leg"),
                             (r"$\Delta E_{pp} \approx 6{,}0 \times 10^{6}$ J $= 6{,}0$ MJ", LV),
                             (r"avec $300$ m au lieu de $h$ : $17{,}6$ MJ, faux", "legO")])
    return fig(s)


FIGURES["a3_enonce"] = funiculaire(False)
FIGURES["a3_corrige"] = funiculaire(True)

A4 = {"m": 1.5, "z": [15, 12, 7.5, 0], "k": 0.22, "kb": 2.6 / 220.5}
A4["Em"] = A4["m"] * G * 15
A4["Epp"] = [A4["m"] * G * z for z in A4["z"]]
A4["Ec"] = [A4["Em"] - e for e in A4["Epp"]]
POINTS["a4"] = A4


def a4_enonce():
    k = A4["k"]
    yt = 15 * k
    s = "\\draw[sol] (-1.4,0) -- (4.6,0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (-1.4,-0.1) -- (-1.4,{f(yt + 0.9)});\n"
    s += noeud(-1.4, yt + 0.9, "$z$", "leg", "south")
    s += f"\\draw[otOrange!45!black,line width=3pt] (0,0) .. controls (0.05,1.4) and (0.35,2.4) .. (0.42,{f(yt - 0.05)});\n"
    tete = (0.42, yt)
    for ang, L in ((160, 1.05), (125, 0.9), (55, 0.9), (20, 1.05), (-15, 0.8), (195, 0.8)):
        xe, ye = tete[0] + L * cos(radians(ang)), tete[1] + L * sin(radians(ang))
        cx, cy = tete[0] + 0.55 * L * cos(radians(ang)) , tete[1] + 0.55 * L * sin(radians(ang)) + 0.22
        s += f"\\draw[otInk!50,line width=1.1pt] ({f(tete[0])},{f(tete[1])}) .. controls ({f(cx)},{f(cy)}) .. ({f(xe)},{f(ye)});\n"
    s += f"\\filldraw[fill=otOrange!50!black,draw=otInk!80,line width=0.5pt] (0.62,{f(yt - 0.2)}) circle (0.1);\n"
    x = 1.5
    s += f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,{FLECHE}] ({f(x)},{f(yt - 0.12)}) -- ({f(x)},0.1);\n"
    for z, t in zip(A4["z"], ("départ : $z = 15$ m", "$z = 12$ m", "mi-hauteur : $z = 7{,}5$ m", "sol : $z = 0$")):
        y = z * k
        s += point(x, y, "otOrange!50!black", 0.08)
        s += noeud(x + 0.18, max(y, 0.24), t, "leg", "west")
    s += tiret(0.72, yt - 0.2, x - 0.1, yt - 0.2, "otMuted", 0.4)
    return fig(s)


FIGURES["a4_enonce"] = a4_enonce()


def a4_corrige():
    k = A4["kb"]
    s = ""
    for i, (z, epp, ec) in enumerate(zip(A4["z"], A4["Epp"], A4["Ec"])):
        x = 2.0 * i
        s += barre(x, epp, ec, k)
        s += noeud(x + 0.45, -0.1, f"$z = {nb(z, 1 if z == 7.5 else 0)}$ m" if z else "$z = 0$", "legG", "north")
        ec_t = "$E_c = 0$" if ec < 1e-9 else f"$E_c \\approx {nb(round(ec / 2) * 2 if ec > 200 else ec)}$ J"
        ep_t = "$E_{pp} = 0$" if epp < 1e-9 else f"$E_{{pp}} \\approx {nb(round(epp / 2) * 2 if epp > 200 else epp)}$ J"
        s += noeud(x + 0.45, -0.55, ec_t, "legO", "north")
        s += noeud(x + 0.45, -1.0, ep_t, "legN", "north")
    ym = A4["Em"] * k
    s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 3pt off 2pt] (-0.4,{f(ym)}) -- (7.3,{f(ym)});\n"
    s += noeud(-0.4, ym + 0.08, r"$E_m = E_c + E_{pp} \approx 220$ J, constante (sans frottements)", LV, "south west")
    s += "\\draw[otInk!60,line width=0.6pt] (-0.4,0) -- (7.3,0);\n"
    s += legende(-0.4, -1.75)
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = {"m": 30, "zA": 8.0, "vA": 1.0, "k": 0.38, "kb": 3.0 / 2367}
A5["EcA"] = 0.5 * A5["m"] * A5["vA"] ** 2
A5["EppA"] = A5["m"] * G * A5["zA"]
A5["Em"] = A5["EcA"] + A5["EppA"]
A5["vB"] = sqrt(2 * A5["Em"] / A5["m"])
POINTS["a5"] = A5


def a5_enonce():
    yA = A5["zA"] * A5["k"]
    s = "\\fill[otSky!35] (4.2,-0.55) rectangle (6.6,0);\n"
    s += "\\draw[otSky!80!black,line width=0.8pt] (4.2,0) -- (6.6,0);\n"
    s += "\\draw[sol] (-1.6,0) -- (4.2,0);\n"
    s += f"\\draw[otInk!55,line width=1.2pt] (-0.55,0) -- (-0.55,{f(yA)}) (-0.05,0) -- (-0.05,{f(yA)});\n"
    for y in (0.6, 1.3, 2.0, 2.7):
        s += f"\\draw[otInk!45,line width=0.6pt] (-0.55,{f(y)}) -- (-0.05,{f(y)});\n"
    s += f"\\draw[otInk!70,line width=1.6pt] (-0.7,{f(yA)}) -- (0,{f(yA)});\n"
    p = [(0, yA), (1.7, yA), (2.6, 0.0), (4.2, 0.0)]
    s += courbe(p, "otOrange!70!black,line width=1.8pt")
    s += point(0, yA, "otInk", 0.07) + noeud(-0.08, yA + 0.06, "$A$", "leg", "south east")
    s += point(4.2, 0, "otInk", 0.07) + noeud(4.25, 0.06, "$B$", "leg", "south west")
    s += fl(0.12, yA + 0.28, 1.02, yA + 0.28, "otInk!85", "vit")
    s += noeud(1.07, yA + 0.28, r"$\vec v_A$", "leg", "west")
    s += tiret(-1.3, yA, -0.7, yA)
    s += cote_v(-1.3, 0, yA)
    s += noeud(-1.38, yA / 2, r"$8{,}0$ m", "leg", "east")
    s += noeud(5.4, -0.6, "bassin", "legG", "north")
    return fig(s)


FIGURES["a5_enonce"] = a5_enonce()


def a5_corrige():
    k = A5["kb"]
    s = barre(0, A5["EppA"], A5["EcA"], k) + barre(2.0, 0, A5["Em"], k)
    ym = A5["Em"] * k
    s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 3pt off 2pt] (-0.3,{f(ym)}) -- (3.2,{f(ym)});\n"
    s += noeud(-0.3, ym + 0.08, r"$E_m = 2\,367$ J conservée", LV, "south west")
    s += "\\draw[otInk!60,line width=0.6pt] (-0.3,0) -- (3.2,0);\n"
    s += noeud(0.45, -0.1, "en $A$", "legG", "north") + noeud(2.45, -0.1, "en $B$", "legG", "north")
    s += notes(3.3, 3.0, [(r"$E_c(A) = 15$ J (invisible ici)", "legO"), (r"$E_{pp}(A) = 2\,352$ J", "legN"),
                          (r"$E_m(A) = 2\,367$ J", "leg"), (r"en $B$ : $z = 0$, $E_c = 2\,367$ J", "leg"),
                          (r"$v_B = \sqrt{2 \times 2\,367 / 30} \approx 12{,}6\ \mathrm{m \cdot s^{-1}}$", LV),
                          (r"$\vec R$ perpendiculaire : $W(\vec R) = 0$", "legG")], 0.6)
    s += legende(-0.3, -0.75)
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()


# ====================================================================== quiz 2 : conservation ou non
B1 = {"v": 11, "k": 0.5}
B1["h"] = B1["v"] ** 2 / (2 * G)
POINTS["b1"] = B1


def b1():
    yS = B1["h"] * B1["k"]
    s = "\\fill[otSky!35] (-1.4,-0.7) rectangle (2.0,0);\n\\draw[otSky!80!black,line width=0.8pt] (-1.4,0) -- (2.0,0);\n"
    s += point(0, 0, CP, 0.07) + noeud(-0.08, -0.08, "$G$", "leg", "north east")
    s += fl(0, 0.08, 0, 1.25, "otInk!85", "vit")
    s += noeud(-0.1, 0.75, r"$v = 11\ \mathrm{m \cdot s^{-1}}$", "leg", "east")
    s += f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,{FLECHE}] (0,1.4) -- (0,{f(yS - 0.1)});\n"
    s += point(0, yS, CP, 0.07) + noeud(-0.1, yS, r"sommet : $v = 0$", "leg", "east")
    s += tiret(0.1, yS, 0.9, yS) + tiret(0.1, 0, 0.9, 0)
    s += cote_v(0.9, 0, yS, VD)
    s += noeud(1.0, yS / 2, r"$h \approx 6{,}2$ m", LV, "west")
    s += notes(2.6, 3.2, [("seul le poids travaille :", "legG"), (r"$\frac{1}{2} m v^2 = m g h$", "leg"),
                          (r"$h = \frac{v^2}{2 g} = \frac{11^2}{2 \times 9{,}8}$", "leg"), (r"$h \approx 6{,}2$ m", LV),
                          ("(la masse se simplifie)", "legG")], 0.62)
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    A, B = (0.0, 2.7), (3.0, 0.9)
    s = "\\draw[sol] (-0.5,0) -- (3.8,0);\n"
    s += f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(A[0])},{f(A[1])}) -- ({f(B[0])},{f(B[1])});\n"
    d = (B[0] - A[0], B[1] - A[1])
    n = sqrt(d[0] ** 2 + d[1] ** 2)
    u = (d[0] / n, d[1] / n)
    for P_, lab in ((A, "$A$"), (B, "$B$")):
        s += point(*P_, CP, 0.07)
        s += fl(P_[0], P_[1], P_[0] + 0.9 * u[0], P_[1] + 0.9 * u[1], "otInk!85", "vit")
        s += noeud(P_[0] - 0.08, P_[1] + 0.05, lab, "leg", "south east")
        s += noeud(P_[0] + 0.9 * u[0] + 0.05, P_[1] + 0.9 * u[1] + 0.05, r"$\vec v$", "leg", "south west")
    s += noeud(1.4, 0.12, r"même vitesse en $A$ et en $B$", "legG", "south")
    k, x0 = 1.0, 4.1
    s += barre(x0, 2.7, 0.6, k, 0.8) + barre(x0 + 1.5, 0.9, 0.6, k, 0.8)
    s += f"\\draw[otInk!60,line width=0.6pt] ({f(x0 - 0.2)},0) -- ({f(x0 + 2.5)},0);\n"
    s += noeud(x0 + 0.4, -0.1, "en $A$", "legG", "north") + noeud(x0 + 1.9, -0.1, "en $B$", "legG", "north")
    s += tiret(x0 + 0.8, 3.3, x0 + 2.5, 3.3, "red!70!black", 0.6)
    s += cote_v(x0 + 2.5, 1.5, 3.3, "red!70!black")
    s += noeud(x0 + 2.6, 2.4, r"$E_m$\\diminue", LV, "west")
    s += legende(x0 - 0.2, -0.8)
    s += notes(-0.5, -0.75, [(r"$E_c$ constante, $E_{pp}$ diminue :", "leg"), (r"$E_m = E_c + E_{pp}$ diminue", LV),
                             ("l'air dissipe l'énergie", "legG")])
    return fig(s)


FIGURES["b2_corrige"] = b2()

B3 = {"m": 80, "vA": 5.0, "vB": 15, "h": 24, "L": 400}
B3["EmA"] = 0.5 * B3["m"] * B3["vA"] ** 2 + B3["m"] * G * B3["h"]
B3["EmB"] = 0.5 * B3["m"] * B3["vB"] ** 2
B3["f"] = (B3["EmA"] - B3["EmB"]) / B3["L"]
B3["kv"] = 0.11
B3["k"] = 2.6 / B3["EmA"]
POINTS["b3"] = B3


def b3_enonce():
    A, B = (0.0, 2.0), (5.6, 0.0)
    p = [A, (2.0, 2.0), (3.6, 0.0), B]
    s = (f"\\fill[otInk!6] ({f(A[0])},0) -- ({f(A[0])},{f(A[1])}) .. controls ({f(p[1][0])},{f(p[1][1])}) and "
         f"({f(p[2][0])},{f(p[2][1])}) .. ({f(B[0])},{f(B[1])}) -- cycle;\n")
    s += "\\draw[sol] (-0.9,0) -- (7.4,0);\n"
    s += courbe(p, "otInk!75,line width=1.6pt")
    s += point(*A, "otInk", 0.07) + point(*B, "otInk", 0.07)
    s += noeud(A[0] - 0.05, A[1] + 0.06, "$A$", "leg", "south east")
    s += noeud(B[0] - 0.05, B[1] + 0.06, "$B$", "leg", "south east")
    LA, LB = B3["vA"] * B3["kv"], B3["vB"] * B3["kv"]
    s += fl(A[0], A[1] + 0.2, A[0] + LA, A[1] + 0.2, "otInk!85", "vit")
    s += noeud(A[0] + LA + 0.05, A[1] + 0.2, r"$v_A = 5{,}0\ \mathrm{m \cdot s^{-1}}$", "leg", "west")
    s += fl(B[0], B[1] + 0.2, B[0] + LB, B[1] + 0.2, "otInk!85", "vit")
    s += noeud(B[0] + LB / 2, B[1] + 0.3, r"$v_B = 15\ \mathrm{m \cdot s^{-1}}$", "leg", "south")
    s += tiret(-0.6, A[1], -0.1, A[1])
    s += cote_v(-0.6, 0, A[1])
    s += noeud(-0.68, A[1] / 2, "$24$ m", "leg", "east")
    mx, my = bezier(*p, 0.55)
    s += noeud(mx + 0.15, my + 0.1, r"$400$ m de route", "legG", "south west")
    s += noeud(-0.9, -0.12, "profil de la route (hauteurs agrandies)", "legG", "north west")
    return fig(s)


FIGURES["b3_enonce"] = b3_enonce()
FIGURES["b3_corrige"] = fig(cascade("bilan de $A$ à $B$ (en J, origine en $B$)",
                                    [("$E_m(A)$", B3["EmA"], "niv", f"${nb(B3['EmA'])}$"),
                                     (r"$W(\vec f)$", B3["EmB"] - B3["EmA"], "var", f"${nb(B3['EmB'] - B3['EmA'])}$"),
                                     ("$E_m(B)$", B3["EmB"], "niv", f"${nb(B3['EmB'])}$")], B3["k"], verts=(1,))
                            + notes(-0.25, -0.75, [(r"$E_m(A) = 1\,000 + 18\,816 = 19\,816$ J", "leg"),
                                                   (r"$\Delta E_m = W(\vec f) = -f \times 400 = -10\,816$ J", "leg"),
                                                   (r"$f = \frac{10\,816}{400} \approx 27$ N", LV)], 0.58))

FIGURES["b4_corrige"] = fig(pile([("1. bilan des forces, forces non conservatives", True),
                                  ("2. une seule origine des altitudes", True),
                                  (r"3. $E_m(A)$ et $E_m(B)$, avec $E_m = \frac{1}{2} m v^2 + m g z$", True),
                                  (r"4. $\Delta E_m = -f \times L$, puis $f$", True)], 7.4,
                                 lignes=[(r"le poids n'apparaît pas dans $\Delta E_m = W(\vec F_{nc})$", "legO")]))


def b5_enonce():
    s = "\\fill[otInk!8] (-0.3,0) -- (1.2,0.15) -- (2.3,0.3) -- (3.0,0.45) -- (3.8,0.4) -- (4.8,1.3) -- (5.6,2.9) -- (6.6,3.0) -- (6.6,0) -- cycle;\n"
    s += "\\draw[sol] (-0.6,0) -- (6.8,0);\n"
    c0, c1 = (0.2, 0.35), (5.9, 3.15)
    s += f"\\draw[otInk!80,line width=0.9pt] ({f(c0[0])},{f(c0[1])}) -- ({f(c1[0])},{f(c1[1])});\n"
    s += "\\filldraw[fill=otNavy!20,draw=otInk!70,line width=0.6pt] (-0.4,0) rectangle (0.5,0.55);\n"
    s += "\\filldraw[fill=otNavy!20,draw=otInk!70,line width=0.6pt] (5.6,2.9) rectangle (6.5,3.45);\n"
    t = 0.5
    cx, cy = c0[0] + t * (c1[0] - c0[0]), c0[1] + t * (c1[1] - c0[1])
    s += f"\\filldraw[fill=otInk!70] ({f(cx - 0.12)},{f(cy - 0.02)}) rectangle ({f(cx + 0.12)},{f(cy + 0.08)});\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({f(cx)},{f(cy)}) -- ({f(cx)},{f(cy - 0.45)});\n"
    s += f"\\filldraw[fill=otOrange!35,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({f(cx - 0.3)},{f(cy - 0.95)}) rectangle ({f(cx + 0.3)},{f(cy - 0.45)});\n"
    a = (c1[1] - c0[1]) / (c1[0] - c0[0])
    n = sqrt(1 + a * a)
    ox, oy = -0.35 * a / n, 0.35 / n
    s += (f"\\draw[dep] ({f(cx + 0.4 + ox)},{f(cy + 0.4 * a + oy)}) -- ({f(cx + 1.6 + ox)},{f(cy + 1.6 * a + oy)});\n")
    s += noeud(0.05, -0.1, r"départ : $850$ m", "leg", "north")
    s += noeud(6.05, 3.5, r"arrivée : $1\,450$ m", "leg", "south")
    s += noeud(-0.6, 3.4, "(schéma sans échelle)", "legG", "north west")
    s += noeud(-0.6, 2.9, "vitesse constante", "legG", "north west")
    return fig(s)


FIGURES["b5_enonce"] = b5_enonce()

B5 = {"m": 2400, "dz": 600, "beta": 25, "P": 2.0}
B5["dE"] = B5["m"] * G * B5["dz"]
B5["T"] = B5["P"] * sin(radians(B5["beta"]))
B5["R"] = B5["P"] * cos(radians(B5["beta"]))
POINTS["b5"] = B5


def b5_corrige():
    b = radians(B5["beta"])
    ux, uy = cos(b), sin(b)
    C = (1.6, 1.6 * uy / ux)
    s = f"\\draw[otInk!75,line width=0.9pt] (-0.4,{f(-0.4 * uy / ux)}) -- (3.6,{f(3.6 * uy / ux)});\n"
    s += f"\\filldraw[fill=otInk!70] ({f(C[0] - 0.13)},{f(C[1] - 0.03)}) rectangle ({f(C[0] + 0.13)},{f(C[1] + 0.07)});\n"
    s += f"\\draw[otInk!70,line width=0.9pt] ({f(C[0])},{f(C[1] - 0.03)}) -- ({f(C[0])},{f(C[1] - 0.55)});\n"
    Gc = (C[0], C[1] - 0.85)
    s += f"\\filldraw[fill=otOrange!25,draw=otInk!75,line width=0.7pt,rounded corners=2pt] ({f(C[0] - 0.32)},{f(C[1] - 1.15)}) rectangle ({f(C[0] + 0.32)},{f(C[1] - 0.55)});\n"
    trP, eP = force(Gc[0], Gc[1], B5["P"], -90, CP)
    trR, eR = force(C[0], C[1], B5["R"], 90 + B5["beta"], CR)
    trT, eT = force(C[0], C[1], B5["T"], B5["beta"], CT)
    B5["G"], B5["C"], B5["fins"] = Gc, C, {"P": eP, "R": eR, "T": eT}
    s += trP + trR + trT + point(*Gc) + point(*C)
    s += noeud(Gc[0] + 0.36, Gc[1], "$G$", "leg", "west")
    s += noeud(eP[0] + 0.08, eP[1] + 0.2, r"$\vec P$", "legN", "west")
    s += noeud(eR[0] - 0.05, eR[1], r"$\vec R$", LV, "south east")
    s += noeud(eT[0] + 0.02, eT[1] - 0.06, r"$\vec T$", "legO", "north west")
    s += noeud(-0.4, -2.15, r"vitesse constante : $\vec P + \vec R + \vec T = \vec 0$", "legG", "north west")
    s += notes(4.0, 2.4, [(r"$\Delta E_c = 0$", "leg"), (r"$\Delta E_{pp} = m g (z_B - z_A)$", "leg"),
                          (r"$\Delta E_{pp} = 2{,}4 \times 10^{3} \times 9{,}8 \times 600$", "leg"),
                          (r"$\Delta E_{pp} \approx 1{,}4 \times 10^{7}$ J", LV),
                          (r"$W(\vec T) = \Delta E_m \approx +1{,}4 \times 10^{7}$ J", LV),
                          (r"$W(\vec P) = -\Delta E_{pp} < 0$ ; $W(\vec R) = 0$", "legN")], 0.6)
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ====================================================================== quiz 3 : frottements et programmes
C1 = {"m": 0.020, "z1": 0.060, "z2": 0.054, "R": 2.85, "k": 40}
C1["dE"] = C1["m"] * G * (C1["z2"] - C1["z1"])
POINTS["c1"] = C1


def saladier(cor):
    R, k = C1["R"], C1["k"]
    yA, yB = C1["z1"] * k, C1["z2"] * k
    tA = 180 + degrees(asin((R - yA) / R))
    tB = 360 - degrees(asin((R - yB) / R))
    tbord = 180 + degrees(asin((R - 2.7) / R))
    A = (R * cos(radians(tA)), R + R * sin(radians(tA)))
    B = (R * cos(radians(tB)), R + R * sin(radians(tB)))
    C1["A"], C1["B"] = A, B
    s = (f"\\draw[otInk!70,line width=1.6pt] ({f(R * cos(radians(tbord)))},{f(R + R * sin(radians(tbord)))}) "
         f"arc[start angle={tbord:.3f},end angle={540 - tbord:.3f},radius={R}];\n")
    s += point(*A, "otSky!70!black", 0.08) + point(*B, "otSky!70!black", 0.08)
    s += noeud(A[0] + 0.12, A[1], r"$A$ : départ", "leg", "west")
    s += noeud(B[0] - 0.12, B[1] + 0.05, r"$B$ : arrêt", "leg", "south east")
    s += tiret(-R - 0.45, 0, R + 0.45, 0)
    s += noeud(0, -0.08, "fond", "legG", "north")
    s += tiret(A[0] - 0.1, A[1], -R - 0.45, A[1]) + tiret(B[0] + 0.1, B[1], R + 0.45, B[1])
    s += cote_v(-R - 0.45, 0, A[1]) + cote_v(R + 0.45, 0, B[1])
    s += noeud(-R - 0.53, A[1] / 2, r"$6{,}0$ cm", "leg", "east")
    s += noeud(R + 0.53, B[1] / 2, r"$5{,}4$ cm", "leg", "west")
    p = [(A[0] + 0.15, A[1] - 0.3), (-1.3, -0.35), (1.3, -0.35), (B[0] - 0.15, B[1] - 0.3)]
    s += courbe(p, f"otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt,{FLECHE}")
    if not cor:
        return fig(s)
    s += notes(-R - 1.3, -0.6, [(r"aux sommets, $v = 0$ : $E_m = m g z$", "leg"),
                                (r"$\Delta E_m = 0{,}020 \times 9{,}8 \times (0{,}054 - 0{,}060)$", "leg"),
                                (r"$\Delta E_m \approx -1{,}2 \times 10^{-3}$ J : $10\ \%$ perdus", LV),
                                ("hauteurs en mètres, pas en centimètres", "legO")])
    return fig(s)


FIGURES["c1_enonce"] = saladier(False)
FIGURES["c1_corrige"] = saladier(True)

FIGURES["c2_corrige"] = fig(pile([(r"voiture lancée : $E_c = \frac{1}{2} m v^2$", False),
                                  (r"freinage : frottements des plaquettes\\sur les disques, travail négatif", False, 0.95),
                                  (r"énergie thermique : disques, plaquettes,\\pneus et air s'échauffent", True, 0.95)], 7.0,
                                 lignes=[(r"route horizontale : $E_{pp}$ ne change pas", "legG"),
                                         (r"$E_m$ diminue, l'énergie totale se conserve", LV)]))

C3 = {"m": 15, "vA": 2.0, "h": 4.0, "Q": 300, "k": 0.6}
C3["EmA"] = 0.5 * C3["m"] * C3["vA"] ** 2 + C3["m"] * G * C3["h"]
C3["EmB"] = C3["EmA"] - C3["Q"]
C3["vB"] = sqrt(2 * C3["EmB"] / C3["m"])
C3["kb"] = 2.6 / C3["EmA"]
POINTS["c3"] = C3


def c3_enonce():
    yA = C3["h"] * C3["k"]
    A, B = (0.0, yA), (3.6, 0.0)
    a = (B[1] - A[1]) / (B[0] - A[0])
    s = "\\draw[sol] (-1.2,-0.6) -- (6.0,-0.6);\n"
    for x in (0.5, 1.6, 2.7):
        s += f"\\draw[otInk!45,line width=0.8pt] ({f(x)},-0.6) -- ({f(x)},{f(A[1] + a * x - 0.04)});\n"
    s += "\\draw[otInk!45,line width=0.8pt] (4.4,-0.6) -- (4.4,-0.15) (5.4,-0.6) -- (5.4,-0.15);\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!60,line width=0.6pt] (3.6,-0.15) rectangle (5.8,0);\n"
    s += f"\\draw[otInk!75,line width=1.8pt] ({f(A[0])},{f(A[1])}) -- ({f(B[0])},{f(B[1])});\n"
    ang = degrees(atan(a))
    ux, uy = cos(radians(ang)), sin(radians(ang))
    nx, ny = -uy, ux
    cx, cy = 0.3 * ux, A[1] + 0.3 * uy
    coins = [(cx, cy), (cx + 0.45 * ux, cy + 0.45 * uy), (cx + 0.45 * ux + 0.4 * nx, cy + 0.45 * uy + 0.4 * ny),
             (cx + 0.4 * nx, cy + 0.4 * ny)]
    s += ("\\filldraw[fill=otOrange!40,draw=otInk!75,line width=0.7pt] "
          + " -- ".join(f"({f(x)},{f(y)})" for x, y in coins) + " -- cycle;\n")
    s += point(*A, "otInk", 0.06) + point(*B, "otInk", 0.06)
    s += noeud(A[0] - 0.1, A[1], "$A$", "leg", "east")
    s += noeud(B[0], B[1] - 0.17, "$B$", "leg", "north")
    e0 = (cx + 0.6 * ux + 0.3 * nx, cy + 0.6 * uy + 0.3 * ny)
    s += fl(e0[0], e0[1], e0[0] + 0.85 * ux, e0[1] + 0.85 * uy, "otInk!85", "vit")
    s += noeud(e0[0] + 0.9 * ux + 0.05, e0[1] + 0.9 * uy + 0.05, r"$\vec v_A$", "leg", "south west")
    s += tiret(-1.0, A[1], -0.4, A[1]) + tiret(-1.0, 0, 3.5, 0)
    s += cote_v(-1.0, 0, A[1])
    s += noeud(-1.08, A[1] / 2, r"$4{,}0$ m", "leg", "east")
    s += noeud(4.7, 0.08, "tapis de sortie", "legG", "south")
    return fig(s)


FIGURES["c3_enonce"] = c3_enonce()
FIGURES["c3_corrige"] = fig(cascade("bilan de $A$ à $B$ (en J, origine en $B$)",
                                    [("$E_m(A)$", C3["EmA"], "niv", f"${nb(C3['EmA'])}$"),
                                     ("frottements", -C3["Q"], "var", f"$-{nb(C3['Q'])}$"),
                                     ("$E_m(B)$", C3["EmB"], "niv", f"${nb(C3['EmB'])}$")], C3["kb"], verts=(2,))
                            + notes(-0.25, -0.75, [(r"$E_m(A) = 30 + 588 = 618$ J", "leg"),
                                                   (r"$E_m(B) = 618 - 300 = 318$ J $= E_c(B)$", "leg"),
                                                   (r"$v_B = \sqrt{\frac{2 \times 318}{15}} \approx 6{,}5\ \mathrm{m \cdot s^{-1}}$", LV)], 0.62))

C4 = {"m": 40, "h": 12, "L": 150, "v": [12, 10, 8]}
C4["EmA"] = C4["m"] * G * C4["h"]
C4["EmB"] = [0.5 * C4["m"] * v ** 2 for v in C4["v"]]
C4["f"] = [(C4["EmA"] - e) / C4["L"] for e in C4["EmB"]]
POINTS["c4"] = C4


def c4():
    lignes = [[r"$v$ ($\mathrm{m \cdot s^{-1}}$)", r"$E_m(A)$ (J)", r"$E_m(B)$ (J)", r"$f$ (N)"]]
    for v, eb, fr in zip(C4["v"], C4["EmB"], C4["f"]):
        lignes.append([f"${v}$", f"${nb(C4['EmA'])}$", f"${nb(eb)}$", f"${nb(fr, 1)}$"])
    s = tableau(0, 0, [1.7, 1.7, 1.7, 1.3], 0.62, lignes, vertes={(1, 3), (2, 3), (3, 3)})
    s += notes(0, -2.7, [(r"$f = \frac{E_m(A) - E_m(B)}{L}$, avec $L = 150$ m", "legN"),
                         (r"affichage : \texttt{12 12.2} ; \texttt{10 18.0} ; \texttt{8 22.8}", "leg"),
                         ("arrivée plus lente : frottements plus forts", LV)], 0.58)
    return fig(s)


FIGURES["c4_corrige"] = c4()

C5 = {"m": 0.004, "z": 300, "k": 0.0001, "kb": 3.0 / 11.76, "ech": 0.04 / 1.2}
C5["Em0"] = C5["m"] * G * C5["z"]
C5["vlim"] = sqrt(C5["m"] * G / C5["k"])
C5["Emf"] = 0.5 * C5["m"] * C5["vlim"] ** 2
POINTS["c5"] = C5


def c5():
    k = C5["kb"]
    s = barre(0, C5["Em0"], 0, k) + barre(1.6, 0, C5["Em0"], k) + barre(3.2, 0, C5["Emf"], k, dis=C5["Em0"] - C5["Emf"])
    s += "\\draw[otInk!60,line width=0.6pt] (-0.3,0) -- (4.4,0);\n"
    s += noeud(0.45, C5["Em0"] * k + 0.08, r"$11{,}8$ J", "leg", "south")
    s += noeud(2.05, C5["Em0"] * k + 0.08, r"$11{,}8$ J", LV, "south")
    s += noeud(3.65, C5["Em0"] * k + 0.08, r"$0{,}8$ J", LV, "south")
    s += noeud(0.45, -0.1, r"départ", "legG", "north")
    s += noeud(2.05, -0.1, r"sol,\\$k = 0$", "legG", "north")
    s += noeud(3.65, -0.1, r"sol, avec\\frottements", "legG", "north")
    s += legende(-0.3, -1.25, dis=True)
    gx, gy = 6.0, 1.6
    P = C5["m"] * G
    trP, eP = force(gx, gy, P / C5["ech"], -90, CP)
    trF, eF = force(gx, gy, P / C5["ech"], 90, CFR)
    C5["fins"] = {"P": eP, "f": eF}
    s += trP + trF
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] ({f(gx)},{f(gy)}) circle (0.14);\n" + point(gx, gy)
    s += noeud(eP[0] + 0.1, eP[1] + 0.25, r"$\vec P$", "legN", "west")
    s += noeud(eF[0] + 0.1, eF[1] - 0.25, r"$\vec f$", "legR", "west")
    s += noeud(gx + 0.2, gy, "$G$", "leg", "west")
    s += noeud(gx, eP[1] - 0.12, r"vitesse limite :\\$f = P$, $v \approx 20\ \mathrm{m \cdot s^{-1}}$", "leg", "north")
    s += notes(-0.3, -1.75, [(r"descente : \texttt{v} $< 0$, frottement vers le haut", "legR"),
                             (r"sans frottements : $v = \sqrt{2 g z} \approx 77\ \mathrm{m \cdot s^{-1}}$", "leg"),
                             (r"avec frottements : $93\ \%$ de l'énergie dissipée", LV)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : la fusée à eau
EX = {"m": 0.250, "z0": 2.0, "v0": 20.0, "zS": 20.6, "vsol": 4.0, "k": 0.19}
EX["Epp0"] = EX["m"] * G * EX["z0"]
EX["Ec0"] = 0.5 * EX["m"] * EX["v0"] ** 2
EX["Em0"] = EX["Ec0"] + EX["Epp0"]
EX["zmax"] = EX["Em0"] / (EX["m"] * G)
EX["EmS"] = EX["m"] * G * EX["zS"]
EX["dis"] = EX["Em0"] - EX["EmS"]
EX["f"] = EX["dis"] / (EX["zS"] - EX["z0"])
EX["Emsol"] = 0.5 * EX["m"] * EX["vsol"] ** 2
EX["dis2"] = EX["EmS"] - EX["Emsol"]
POINTS["ex"] = EX


def fusee(x, yc, h=0.62, w=0.16):
    """Petite fusée verticale centrée en (x, yc)."""
    yb, yh = yc - h / 2, yc + h / 2 - 0.16
    s = f"\\filldraw[fill=otOrange!30,draw=otInk!75,line width=0.6pt] ({f(x - w / 2)},{f(yb)}) rectangle ({f(x + w / 2)},{f(yh)});\n"
    s += f"\\filldraw[fill=otNavy!45,draw=otInk!75,line width=0.6pt] ({f(x - w / 2)},{f(yh)}) -- ({f(x)},{f(yh + 0.16)}) -- ({f(x + w / 2)},{f(yh)}) -- cycle;\n"
    s += f"\\filldraw[fill=otNavy!45,draw=otInk!75,line width=0.5pt] ({f(x - w / 2)},{f(yb)}) -- ({f(x - w / 2 - 0.1)},{f(yb - 0.06)}) -- ({f(x - w / 2)},{f(yb + 0.16)}) -- cycle;\n"
    s += f"\\filldraw[fill=otNavy!45,draw=otInk!75,line width=0.5pt] ({f(x + w / 2)},{f(yb)}) -- ({f(x + w / 2 + 0.1)},{f(yb - 0.06)}) -- ({f(x + w / 2)},{f(yb + 0.16)}) -- cycle;\n"
    return s


def ex_enonce():
    k = EX["k"]
    y0, yS = EX["z0"] * k, EX["zS"] * k
    s = "\\draw[sol] (-1.4,0) -- (3.4,0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (-1.4,-0.1) -- (-1.4,{f(yS + 0.7)});\n"
    s += noeud(-1.4, yS + 0.7, "$z$", "leg", "south")
    s += "\\filldraw[fill=otInk!25,draw=otInk!60,line width=0.6pt] (-0.35,0) -- (0.35,0) -- (0.05,0.12) -- (-0.05,0.12) -- cycle;\n"
    s += fusee(0, y0 + 0.05)
    s += point(0, y0, CP, 0.045)
    s += fl(0.42, y0 - 0.1, 0.42, y0 + 1.1, "otInk!85", "vit")
    s += noeud(0.5, y0 + 0.6, r"$v_0 = 20\ \mathrm{m \cdot s^{-1}}$", "leg", "west")
    s += f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,{FLECHE}] (0,{f(y0 + 0.5)}) -- (0,{f(yS - 0.1)});\n"
    s += point(0, yS, CP, 0.07)
    s += noeud(0.12, yS, r"$S$ : point le plus haut", "leg", "west")
    s += tiret(-1.4, y0, -0.2, y0) + tiret(-1.4, yS, -0.1, yS)
    s += noeud(-1.45, y0 + 0.02, r"$2{,}0$ m", "leg", "east")
    s += noeud(-1.45, yS, r"$20{,}6$ m", "leg", "east")
    s += noeud(-1.45, -0.08, "sol : $0$", "leg", "north east")
    s += noeud(0.7, 1.9, r"fusée vidée :\\$m = 250$ g", "legG", "west")
    return fig(s)


FIGURES["ex_enonce"] = ex_enonce()

FIGURES["x1_corrige"] = fig(pile([(r"$m = 250$ g $= 0{,}250$ kg ; $z_0 = 2{,}0$ m", False),
                                  (r"$E_{pp} = m g z_0 = 0{,}250 \times 9{,}8 \times 2{,}0$", False),
                                  (r"$E_{pp} = 4{,}9$ J", True)], 6.2,
                                 lignes=[(r"en grammes : $4\,900$, mille fois trop", "legO")]))

X2 = {"k": 3.0 / 54.9}
POINTS["x2"] = X2


def x2():
    k = X2["k"]
    s = barre(0, EX["Epp0"], EX["Ec0"], k) + barre(3.0, EX["Em0"], 0, k)
    ym = EX["Em0"] * k
    s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 3pt off 2pt] (-0.3,{f(ym)}) -- (4.2,{f(ym)});\n"
    s += noeud(-0.3, ym + 0.08, r"$E_m = 54{,}9$ J constante (sans frottements)", LV, "south west")
    s += "\\draw[otInk!60,line width=0.6pt] (-0.3,0) -- (4.2,0);\n"
    s += noeud(0.45, -0.1, r"départ\\$z = 2{,}0$ m", "legG", "north")
    s += noeud(3.45, -0.1, r"sommet\\$v = 0$", "legG", "north")
    s += noeud(1.0, EX["Epp0"] * k + EX["Ec0"] * k / 2, r"$E_c = 50$ J", "legO", "west")
    s += noeud(1.0, 0.32, r"$E_{pp} = 4{,}9$ J", "legN", "west")
    s += noeud(4.0, ym / 2, r"$E_{pp} = 54{,}9$ J", "legN", "west")
    s += legende(-0.3, -1.3)
    s += notes(-0.3, -1.65, [(r"$E_c$ perdue $=$ $E_{pp}$ gagnée", LV)])
    return fig(s)


FIGURES["x2_corrige"] = x2()

FIGURES["x3_corrige"] = fig(pile([(r"$E_c = \frac{1}{2} \times 0{,}250 \times 20^2 = 50$ J", False),
                                  (r"$E_{pp} = 4{,}9$ J (question 1)", False),
                                  (r"$E_m = E_c + E_{pp} = 54{,}9$ J", True)], 6.2,
                                 lignes=[(r"sans le $\frac{1}{2}$ : $105$ J, presque deux fois trop", "legO")]))

X4 = {"k": 0.17}
POINTS["x4"] = X4


def x4():
    k = X4["k"]
    y0, ym, yS = EX["z0"] * k, EX["zmax"] * k, EX["zS"] * k
    s = "\\draw[sol] (-0.6,0) -- (2.2,0);\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,-0.1) -- (0,{f(ym + 0.7)});\n"
    s += noeud(0, ym + 0.7, "$z$", "leg", "south")
    s += f"\\draw[{VD},line width=0.8pt,dash pattern=on 3pt off 2pt] (0,{f(ym)}) -- (2.2,{f(ym)});\n"
    s += f"\\draw[otNavy,line width=0.7pt,dash pattern=on 2pt off 1.5pt] (0,{f(yS)}) -- (2.2,{f(yS)});\n"
    s += tiret(0, y0, 2.2, y0)
    s += noeud(2.3, ym + 0.02, r"$z_{max} \approx 22{,}4$ m sans frottements", LV, "south west")
    s += noeud(2.3, yS - 0.02, r"$z_S = 20{,}6$ m mesuré", "legN", "north west")
    s += noeud(2.3, y0, r"$z_0 = 2{,}0$ m", "leg", "west")
    s += cote_v(1.2, y0, ym, VD)
    s += noeud(1.3, (y0 + ym) / 2, r"$\frac{v_0^2}{2 g} \approx 20{,}4$ m", LV, "west")
    s += notes(-0.6, -0.3, [(r"$m g z_{max} = E_m = 54{,}9$ J", "leg"), (r"$z_{max} = \frac{54{,}9}{0{,}250 \times 9{,}8}$", "leg"),
                          (r"$z_{max} = 2{,}0 + 20{,}4 = 22{,}4$ m", LV)], 0.62)
    return fig(s)


FIGURES["x4_corrige"] = x4()

X5 = {"k": 2.6 / 54.9}
POINTS["x5"] = X5
FIGURES["x5_corrige"] = fig(cascade("montée : du départ au sommet $S$ (en J)",
                                    [("$E_m$ départ", EX["Em0"], "niv", f"${nb(EX['Em0'], 1)}$"),
                                     (r"$W(\vec f)$", -EX["dis"], "var", f"${nb(-EX['dis'], 1)}$"),
                                     ("$E_m(S)$", EX["EmS"], "niv", f"${nb(EX['EmS'], 1)}$")], X5["k"], verts=(1,))
                            + notes(-0.25, -0.75, [(r"$E_m(S) = m g z_S = 0{,}250 \times 9{,}8 \times 20{,}6 \approx 50{,}5$ J", "leg"),
                                                   (r"énergie dissipée : $54{,}9 - 50{,}5 \approx 4{,}4$ J", LV),
                                                   ("transférée à l'air (énergie thermique)", "legG")]))

X6 = {"ech": 0.5}
POINTS["x6"] = X6


def x6():
    s = fusee(0, 0.8, h=1.5, w=0.36)
    Gc = (0, 0.7)
    trP, eP = force(Gc[0], Gc[1], EX["m"] * G / X6["ech"], -90, CP)
    fx = 0.45
    trF, eF = force(fx, Gc[1], EX["f"] / X6["ech"], -90, CFR)
    X6["G"], X6["fins"], X6["fx"] = Gc, {"P": eP, "f": eF}, fx
    s += trP + trF + point(*Gc) + tiret(0.05, Gc[1], fx, Gc[1], "red!60", 0.4)
    s += noeud(-0.25, Gc[1], "$G$", "leg", "east")
    s += noeud(eP[0] - 0.1, eP[1] + 0.25, r"$\vec P$ ($2{,}45$ N)", "legN", "east")
    s += noeud(eF[0] + 0.08, eF[1] + 0.05, r"$\vec f$ ($0{,}24$ N)", "legR", "west")
    s += fl(0, 1.7, 0, 2.55, "otInk!85", "vit")
    s += noeud(0.1, 2.3, r"$\vec v$ : montée", "leg", "west")
    s += notes(2.4, 1.1, [(r"$d = 20{,}6 - 2{,}0 = 18{,}6$ m", "leg"), (r"$f = \frac{4{,}43}{18{,}6} \approx 0{,}24$ N", LV),
                          (r"$P = m g \approx 2{,}45$ N : $f \approx \frac{P}{10}$", LV),
                          (r"$\vec f$ et $\vec P$ vers le bas", LV), (r"échelle : $1$ cm pour $0{,}5$ N", "legG"),
                          (r"$\vec f$ décalée pour la lisibilité", "legG")], 0.6)
    return fig(s)


FIGURES["x6_corrige"] = x6()

X7 = {"k": 2.6 / 50.5}
POINTS["x7"] = X7
FIGURES["x7_corrige"] = fig(cascade("descente sous parachute (en J)",
                                    [("$E_m(S)$", EX["EmS"], "niv", f"${nb(EX['EmS'], 1)}$"),
                                     ("frottements", -EX["dis2"], "var", f"${nb(-EX['dis2'], 1)}$"),
                                     ("au sol", EX["Emsol"], "niv", f"${nb(EX['Emsol'], 1)}$")], X7["k"], verts=(1,), pas=1.9)
                            + notes(-0.25, -0.75, [(r"au sol : $E_m = \frac{1}{2} \times 0{,}250 \times 4{,}0^2 = 2{,}0$ J", "leg"),
                                                   (r"dissipée : $50{,}5 - 2{,}0 \approx 48$ J, plus de $95\ \%$", LV)], 0.6))


def simule(k, dt=0.001):
    m, z, v = EX["m"], EX["z0"], EX["v0"]
    while v > 0:
        a = -G - k * v ** 2 / m
        v = v + a * dt
        z = z + v * dt
    return z


X8 = {"k": [0, 0.0008, 0.0012, 0.0016]}
X8["z"] = [simule(k_) for k_ in X8["k"]]
POINTS["x8"] = X8


def x8():
    lignes = [[r"$k$", r"$z$ au sommet (m)"]]
    for k_, z in zip(X8["k"], X8["z"]):
        lignes.append([f"${nb(k_, 4) if k_ else '0'}$", f"${nb(z, 1)}$"])
    s = tableau(0, 0, [1.8, 3.6], 0.62, lignes, vertes={(3, 0), (3, 1)})
    s += noeud(5.6, -2.17, r"$\leftarrow$ mesure : $20{,}6$ m", LV, "west")
    s += notes(0, -3.35, [(r"\texttt{while v > 0:} s'arrête au sommet ($v = 0$)", "leg"),
                          (r"montée : \texttt{v} $> 0$, frottement vers le bas : \texttt{- k * v**2}", "legR"),
                          (r"plus $k$ est grand, moins la fusée monte", "legN"),
                          (r"$k = 0{,}0012$ rend compte de la mesure", LV)])
    return fig(s)


FIGURES["x8_corrige"] = x8()
