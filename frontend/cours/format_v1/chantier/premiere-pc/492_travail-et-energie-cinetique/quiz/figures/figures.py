# -*- coding: utf-8 -*-
r"""Figures du quiz « Travail et énergie cinétique » (physique-chimie Première, notion 492).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Forces dessinées depuis leur point d'application (poids en G, réaction au contact, traction au point d'attache),
une couleur par force (poids bleu, réaction verte, frottements rouges, traction orange), longueurs à l'échelle
indiquée ; bilans d'énergie en cascade et barres à l'échelle des valeurs calculées (POINTS, vérifiés par
verif_quiz.py). Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
"""
from math import cos, sin, radians, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  dep/.style={otMuted,line width=0.9pt,dash pattern=on 4pt off 2pt,-{Stealth[length=2.2mm]}},
  sol/.style={otInk!60,line width=0.8pt},
  fil/.style={otInk!80,line width=0.9pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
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
NV = "otNavy"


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
    Niveaux (énergies cinétiques) en bleu, travaux moteurs en vert, travaux résistants en rouge."""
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


# ====================================================================== quiz 1 : énergie cinétique et travail
FIGURES["a1_corrige"] = fig(pile([(r"$v = \dfrac{54}{3{,}6} = 15\ \mathrm{m \cdot s^{-1}}$", False, 0.95),
                                  (r"$v^2 = 15^2 = 225\ \mathrm{m^2 \cdot s^{-2}}$", False),
                                  (r"$E_c = \dfrac{1}{2} \times 150 \times 225 \approx 1{,}7 \times 10^{4}$ J", True, 0.95)], 6.0,
                                 lignes=[(r"avec $54$ au lieu de $15$ : $3{,}6^2 \approx 13$ fois trop", "legO")]))


def a2():
    s = "\\draw[otInk!60,line width=0.6pt] (-0.3,0) -- (4.0,0);\n"
    s += "\\fill[otNavy!45] (0,0) rectangle (1.2,3.2);\n"
    for i in (1, 2, 3):
        s += f"\\draw[white,line width=0.9pt] (0,{0.8 * i}) -- (1.2,{0.8 * i});\n"
    s += "\\fill[otGreenDark!55] (2.4,0) rectangle (3.6,0.8);\n"
    s += noeud(0.6, 3.25, "$E_c$", "leg", "south")
    s += noeud(3.0, 0.85, r"$\dfrac{E_c}{4}$", LV, "south")
    s += noeud(0.6, -0.1, "vitesse $v$", "legG", "north")
    s += noeud(3.0, -0.1, r"vitesse $\dfrac{v}{2}$", "legG", "north")
    s += notes(4.3, 3.2, [(r"$E_c = \frac{1}{2} m v^2$", "legN"), ("vitesse divisée par $2$", "leg"),
                          (r"énergie divisée par $2^2 = 4$", LV), ("(un quart de la barre)", "legG")], 0.62)
    return fig(s)


FIGURES["a2_corrige"] = a2()

A3 = {"F": 50, "AB": 40, "alpha": 25, "ech": 50 / 1.7, "H": (0.0, 2.3)}
POINTS["a3"] = A3


def poussette(cor):
    hx, hy = A3["H"]
    L = A3["F"] / A3["ech"]
    s = "\\draw[sol] (-0.7,0) -- (6.4,0);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.95,0.17) -- (1.25,0.5) (2.15,0.17) -- (1.85,0.5);\n"
    s += "\\filldraw[fill=white,draw=otInk!80,line width=0.8pt] (0.95,0.17) circle (0.17) (2.15,0.17) circle (0.17);\n"
    s += "\\filldraw[fill=otNavy!15,draw=otInk!70,line width=0.8pt,rounded corners=4pt] (0.75,0.5) rectangle (2.35,1.15);\n"
    s += f"\\draw[otInk!80,line width=1.4pt] (0.82,1.15) -- ({f(hx)},{f(hy)});\n"
    s += point(hx, hy, "otInk", 0.06)
    s += f"\\draw[otMuted,line width=0.5pt] ({f(hx)},{f(hy)}) -- ({f(hx + 1.95)},{f(hy)});\n"
    s += arc(hx, hy, 0.9, 0, -A3["alpha"])
    s += noeud(hx + 1.0 * cos(radians(12)), hy - 1.0 * sin(radians(12)), f"${A3['alpha']}°$", "leg", "west")
    tr, (xe, ye) = force(hx, hy, L, -A3["alpha"], CT)
    A3["fin"] = (xe, ye)
    s += tr
    s += "\\draw[dep] (0.75,-0.45) -- (5.6,-0.45);\n"
    s += noeud(3.2, -0.5, "déplacement : $AB = 40$ m", "legG", "north")
    if not cor:
        s += noeud(xe + 0.06, ye - 0.03, r"$\vec F$ ($F = 50$ N)", "legO", "west")
        return fig(s)
    s += noeud(xe + 0.06, ye - 0.03, r"$\vec F$", "legO", "west")
    s += tiret(xe, ye, xe, hy, "otOrange!70", 0.6)
    s += f"\\draw[{CT},line width=2.4pt,opacity=0.45] ({f(hx)},{f(hy)}) -- ({f(xe)},{f(hy)});\n"
    s += noeud((hx + xe) / 2, hy + 0.1, r"$F\cos 25° \approx 45$ N", "legO", "south")
    s += noeud(xe + 0.08, (ye + hy) / 2 + 0.03, r"$F\sin 25° \approx 21$ N", "legG", "west")
    s += notes(-0.7, -1.0, [(r"$W = F \times AB \times \cos 25° = 50 \times 40 \times \cos 25°$", "leg"),
                            (r"$W \approx 1\,813$ J $\approx 1{,}8$ kJ : travail moteur ($\alpha < 90°$)", LV),
                            (r"seule $F\cos 25°$, parallèle au déplacement, travaille", "legG")])
    return fig(s)


FIGURES["a3_enonce"] = poussette(False)
FIGURES["a3_corrige"] = poussette(True)


def a4():
    s = noeud(-1.5, 1.95, r"flèches en pointillés : sens du déplacement $\overrightarrow{AB}$", "legG", "south west")
    cas = [(0, 0.0, 0.0, r"$\alpha = 0°$ : $\cos\alpha = 1$", r"$W = F \times AB$ : moteur maximal"),
           (60, 4.6, 0.0, r"$\alpha = 60°$ : $\cos\alpha = 0{,}5$", r"$W = 0{,}5 \times F \times AB$ : moteur"),
           (90, 0.0, -3.6, r"$\alpha = 90°$ : $\cos\alpha = 0$", r"$W = 0$ : travail nul"),
           (180, 4.6, -3.6, r"$\alpha = 180°$ : $\cos\alpha = -1$", r"$W = -F \times AB$ : résistant")]
    for a, cx, cy, l1, l2 in cas:
        my = cy + 0.4
        s += f"\\draw[dep] ({f(cx - 0.6)},{f(cy)}) -- ({f(cx + 1.6)},{f(cy)});\n"
        if a:
            s += f"\\draw[otMuted,line width=0.5pt] ({f(cx)},{f(my)}) -- ({f(cx + 0.95)},{f(my)});\n"
        tr, (xe, ye) = force(cx, my, 1.2, a, CT)
        s += tr + point(cx, my)
        if a == 0:
            s += noeud(xe + 0.05, ye, r"$\vec F$", "legO", "west")
        elif a == 60:
            s += arc(cx, my, 0.55, 0, 60)
            s += noeud(cx + 0.75 * cos(radians(30)), my + 0.75 * sin(radians(30)), "$60°$", "leg", "west")
            s += noeud(xe, ye + 0.03, r"$\vec F$", "legO", "south")
        elif a == 90:
            s += f"\\draw[otInk!70,line width=0.6pt] ({f(cx + 0.2)},{f(my)}) -- ({f(cx + 0.2)},{f(my + 0.2)}) -- ({f(cx)},{f(my + 0.2)});\n"
            s += noeud(cx + 0.25, my + 0.25, "$90°$", "leg", "south west")
            s += noeud(xe, ye + 0.03, r"$\vec F$", "legO", "south")
        else:
            s += arc(cx, my, 0.45, 0, 180)
            s += noeud(cx, my + 0.5, "$180°$", "leg", "south")
            s += noeud(xe - 0.05, ye, r"$\vec F$", "legO", "east")
        s += noeud(cx + 0.5, cy - 0.3, l1, "leg", "north")
        s += noeud(cx + 0.5, cy - 0.8, l2, LV, "north")
    return fig(s)


FIGURES["a4_corrige"] = a4()

A5 = {"T": 1500, "f": 1300, "alpha": 20, "ech": 1250, "bow": (3.6, 1.1), "G": (2.2, 1.1)}
POINTS["a5"] = A5


def peniche(cor):
    bx, by = A5["bow"]
    gx, gy = A5["G"]
    s = "\\fill[otSky!25] (-0.8,0) rectangle (7.9,2.2);\n"
    s += "\\fill[otOrange!10] (-0.8,2.2) rectangle (7.9,2.8);\n"
    s += "\\draw[sol] (-0.8,0) -- (7.9,0) (-0.8,2.2) -- (7.9,2.2);\n"
    s += "\\draw[otInk!40,line width=0.5pt] (-0.8,2.8) -- (7.9,2.8);\n"
    s += noeud(-0.7, 2.5, "chemin de halage", "legG", "west")
    s += noeud(6.7, 0.45, "canal", "legG")
    s += noeud(-0.8, 2.85, "vue de dessus", "legN", "south west")
    s += ("\\filldraw[fill=otNavy!12,draw=otInk!70,line width=0.8pt] (1.2,0.7) -- (3.1,0.7) -- "
          f"({f(bx)},{f(by)}) -- (3.1,1.5) -- (1.2,1.5) -- cycle;\n")
    s += point(gx, gy) + noeud(gx + 0.05, gy - 0.03, "$G$", "leg", "north west")
    lt, lf = A5["T"] / A5["ech"], A5["f"] / A5["ech"]
    a = A5["alpha"]
    tr, (xe, ye) = force(bx, by, lt, a, CT)
    A5["fin_T"] = (xe, ye)
    t = (2.5 - ye) / sin(radians(a))
    hx = xe + t * cos(radians(a))
    s += f"\\draw[otInk!60,line width=0.7pt] ({f(xe)},{f(ye)}) -- ({f(hx)},2.5);\n"
    s += f"\\filldraw[fill=otInk!45,draw=otInk!70] ({f(hx)},2.5) circle (0.12);\n"
    s += noeud(hx, 2.85, "cheval", "legG", "south")
    s += tiret(bx, by, bx + 2.3, by, "otMuted", 0.5)
    s += arc(bx, by, 1.5, 0, a)
    s += noeud(bx + 1.72 * cos(radians(10)), by + 1.72 * sin(radians(10)), f"${a}°$", "leg", "west")
    s += tr
    trf, (fx, fy) = force(gx, gy, lf, 180, CFR)
    s += trf
    s += "\\draw[dep] (1.2,0.35) -- (4.4,0.35);\n"
    s += noeud(2.8, -0.05, "déplacement : $AB = 40$ m", "legG", "north")
    if not cor:
        s += noeud(xe - 0.05, ye + 0.12, r"$\vec T$ ($1\,500$ N)", "legO", "south east")
        s += noeud(fx - 0.05, fy, r"$\vec f$ ($1\,300$ N)", "legR", "east")
        return fig(s)
    s += noeud(xe - 0.05, ye + 0.12, r"$\vec T$", "legO", "south east")
    s += noeud(fx - 0.05, fy, r"$\vec f$", "legR", "east")
    s += tiret(xe, ye, xe, by, "otOrange!70", 0.6)
    s += f"\\draw[{CT},line width=2.4pt,opacity=0.45] ({f(bx)},{f(by)}) -- ({f(xe)},{f(by)});\n"
    s += noeud(bx + 0.1, by - 0.07, r"$T\cos 20° \approx 1\,410$ N", "legO", "north west")
    s += notes(-0.8, -0.5, [(r"$W(\vec T) = 1\,500 \times 40 \times \cos 20° \approx 5{,}6 \times 10^{4}$ J", LV),
                            (r"$W(\vec f) = -1\,300 \times 40 = -5{,}2 \times 10^{4}$ J", LV),
                            (r"poids perpendiculaire au déplacement : $W(\vec P) = 0$", "legG"),
                            (r"somme des travaux : $\approx 4{,}4 \times 10^{3}$ J", LV),
                            (r"échelle des forces : $1$ cm pour $1\,250$ N", "legG")])
    return fig(s)


FIGURES["a5_enonce"] = peniche(False)
FIGURES["a5_corrige"] = peniche(True)


# ====================================================================== quiz 2 : travail du poids et théorème
def bezier(p0, p1, p2, p3, t):
    return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                 for a, b, c, d in zip(p0, p1, p2, p3))


B1 = {"m": 1.2, "zA": 1.8, "zB": 0.60, "ech": 2.0}
POINTS["b1"] = B1


def b1():
    yA, yB = B1["zA"] * B1["ech"], B1["zB"] * B1["ech"]
    s = "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.6,-0.1) -- (-0.6,4.3);\n"
    s += noeud(-0.6, 4.3, "$z$", "leg", "south")
    s += "\\draw[sol] (-0.6,0) -- (3.6,0);\n\\draw[otInk!60,line width=0.9pt] (0,0) -- (0,4.1);\n"
    s += noeud(-0.65, 0, "$0$", "leg", "east")
    s += noeud(-0.65, yA, r"$z_A = 1{,}8$ m", "leg", "east")
    s += noeud(-0.65, yB, r"$z_B = 0{,}60$ m", "leg", "east")
    s += f"\\fill[otInk!40] (0,{f(yA - 0.25)}) rectangle (1.3,{f(yA - 0.15)});\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.6pt] (0.6,{f(yA - 0.15)}) rectangle (1.05,{f(yA + 0.15)});\n"
    s += "\\fill[otOrange!40] (1.6,0.95) rectangle (3.0,1.05);\n"
    s += "\\draw[otInk!70,line width=0.9pt] (1.7,0) -- (1.7,0.95) (2.9,0) -- (2.9,0.95);\n"
    s += f"\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.6pt] (1.9,{f(yB - 0.15)}) rectangle (2.35,{f(yB + 0.15)});\n"
    s += point(0.825, yA) + point(2.125, yB)
    s += noeud(0.825, yA + 0.18, "$A$", "leg", "south")
    s += noeud(2.2, yB + 0.18, "$B$", "leg", "south west")
    s += tiret(-0.6, yA, 0.6, yA) + tiret(-0.6, yB, 1.9, yB)
    p = [(1.05, yA - 0.15), (1.6, yA - 0.15), (1.88, 2.4), (1.95, yB + 0.22)]
    s += (f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,-{{Stealth[length=2mm]}}] ({f(p[0][0])},{f(p[0][1])}) "
          f".. controls ({f(p[1][0])},{f(p[1][1])}) and ({f(p[2][0])},{f(p[2][1])}) .. ({f(p[3][0])},{f(p[3][1])});\n")
    mx, my = bezier(*p, 0.3)
    s += point(mx, my, CP)
    tr, (xe, ye) = force(mx, my, 0.7, -90, CP)
    s += tr + noeud(xe - 0.05, ye + 0.15, r"$\vec P$", "legN", "east")
    s += tiret(1.15, yA, 3.4, yA) + tiret(2.45, yB, 3.4, yB)
    s += cote_v(3.4, yB, yA)
    s += noeud(3.5, (yA + yB) / 2, r"$z_A - z_B$\\$= 1{,}2$ m", "leg", "west")
    s += notes(-2.3, -0.35, [(r"$W(\vec P) = m g (z_A - z_B) = 1{,}2 \times 9{,}8 \times 1{,}2$", LV),
                             (r"$W(\vec P) \approx +14$ J : travail moteur, le livre descend", LV)])
    return fig(s)


FIGURES["b1_corrige"] = b1()


def b2():
    s = "\\draw[otInk!70,line width=0.8pt] (-0.5,0) rectangle (3.4,5.2);\n"
    for k in range(1, 6):
        s += f"\\draw[otMuted,line width=0.5pt] (-0.5,{f(0.9 * k)}) -- (3.4,{f(0.9 * k)});\n"
    s += "\\draw[otMuted,line width=0.5pt] (2.45,0) -- (2.45,5.2) (3.15,0) -- (3.15,5.2);\n"
    pts = [(0.3 if k % 2 == 0 else 1.9, 0.9 * k + 0.12) for k in range(6)]
    s += (f"\\draw[{NV},line width=1.2pt,{FLECHE}] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in pts) + ";\n")
    s += f"\\draw[{CT},line width=1.2pt,{FLECHE}] (0.3,0.12) -- (2.8,0.12) -- (2.8,4.62) -- (1.95,4.62);\n"
    s += point(0.3, 0.12) + point(1.9, 4.62)
    s += noeud(0.22, 0.3, "$A$", "leg", "east")
    s += noeud(1.9, 4.67, "$B$", "leg", "south")
    s += noeud(-0.6, 0.3, r"rez-de-\\chaussée", "legG", "east")
    s += noeud(-0.6, 4.62, "5e étage", "legG", "east")
    s += tiret(3.4, 0.12, 3.8, 0.12) + tiret(3.4, 4.62, 3.8, 4.62)
    s += cote_v(3.8, 0.12, 4.62)
    s += noeud(3.9, 2.37, r"même\\dénivelé $h$", "leg", "west")
    s += notes(-0.5, -0.25, [("escalier : trajet long", "legN"), ("ascenseur : trajet court", "legO"),
                             (r"même $z_A$, même $z_B$ : même travail du poids", LV),
                             (r"$W(\vec P) = m g (z_A - z_B) = -m g h$ dans les deux cas", LV)])
    return fig(s)


FIGURES["b2_corrige"] = b2()


def b3():
    s = "\\fill[otSky!35] (-0.6,-1.1) rectangle (3.0,0);\n"
    s += "\\draw[otSky!80!black,line width=0.8pt] (-0.6,0) -- (3.0,0);\n\\draw[sol] (-1.4,0) -- (-0.6,0);\n"
    s += "\\draw[otInk!55,line width=2.2pt] (-0.9,0) -- (-0.9,4.0);\n\\draw[otInk!70,line width=2.2pt] (-1.0,4.0) -- (1.0,4.0);\n"
    s += point(1.15, 4.0, CP, 0.07) + noeud(1.15, 4.08, "$A$", "leg", "south")
    s += f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,{FLECHE}] (1.15,3.88) -- (1.15,0.1);\n"
    s += point(1.15, 0.0, CP, 0.07) + noeud(1.24, 0.04, "$B$", "leg", "south west")
    s += fl(1.15, 0.0, 1.15, -0.85, VD)
    s += noeud(1.25, -0.62, r"$v = 14\ \mathrm{m \cdot s^{-1}}$", LV, "west")
    s += tiret(1.3, 4.0, 2.0, 4.0)
    s += cote_v(2.0, 0.0, 4.0)
    s += noeud(2.1, 2.0, "$h = 10$ m", "leg", "west")
    s += notes(3.6, 3.75, [("seul le poids travaille :", "leg"), (r"$\frac{1}{2} m v^2 - 0 = m g h$", "leg"),
                           (r"$v = \sqrt{2 g h} = \sqrt{196}$", "leg"), (r"$v = 14\ \mathrm{m \cdot s^{-1}}$", LV),
                           ("(la masse se simplifie)", "legG")], 0.58)
    return fig(s)


FIGURES["b3_corrige"] = b3()

FIGURES["b4_corrige"] = fig(pile([("1. bilan des forces, sur un schéma", True),
                                  ("2. travail de chaque force, avec son signe", True),
                                  (r"3. $E_c(B) - E_c(A) = \sum W_{AB}(\vec F_i)$", True),
                                  (r"4. isoler $v_B$, vérifier l'unité", True)], 7.4,
                                 lignes=[("une force oubliée fausse tout le bilan", "legO")]))


def rampe(cor):
    s = "\\draw[sol] (-1.3,0) -- (5.4,0);\n"
    s += "\\filldraw[fill=otNavy!12,draw=otInk!70,line width=0.9pt] (0,0) -- (0,3) arc[start angle=180,end angle=270,radius=3] -- cycle;\n"
    s += "\\draw[otInk!70,line width=1.6pt] (-0.9,3) -- (0,3);\n\\draw[otInk!55,line width=0.9pt] (-0.9,0) -- (-0.9,3);\n"
    s += point(0, 3, CP, 0.07) + noeud(0, 3.06, "$A$", "leg", "south")
    s += point(3, 0, CP, 0.07) + noeud(3.05, 0.05, "$B$", "leg", "south west")
    s += tiret(-1.2, 3, -0.9, 3)
    s += cote_v(-1.2, 0, 3)
    s += noeud(-1.3, 1.5, r"$3{,}0$ m", "leg", "east")
    if not cor:
        s += notes(-2.1, -0.3, [(r"skateur : $m = 40$ kg ; départ sans vitesse en $A$", "leg"),
                                (r"arrivée en $B$ : $v_B = 7{,}0\ \mathrm{m \cdot s^{-1}}$", "leg")])
    return s


FIGURES["b5_enonce"] = fig(rampe(False))
B5 = {"m": 40, "WP": 40 * G * 3.0, "EcB": 0.5 * 40 * 7.0 ** 2, "k": 2.8 / 1176}
B5["Wf"] = B5["EcB"] - B5["WP"]
POINTS["b5"] = B5
FIGURES["b5_corrige"] = fig(cascade("bilan de $A$ à $B$ (en J)",
                                    [("$E_c(A)$", 0, "niv", "$0$"), (r"$W(\vec P)$", B5["WP"], "var", f"$+{nb(B5['WP'])}$"),
                                     (r"$W(\vec f)$", B5["Wf"], "var", f"${nb(B5['Wf'])}$"),
                                     ("$E_c(B)$", B5["EcB"], "niv", f"${nb(B5['EcB'])}$")], B5["k"], verts=(1, 2, 3))
                            + notes(-0.25, -0.75, [(r"$E_c(B) = E_c(A) + W(\vec P) + W(\vec f)$ : $W(\vec f) = -196$ J", LV),
                                                   (r"$W(\vec R) = 0$ : réaction perpendiculaire à la rampe", "legG"),
                                                   (r"sans frottements : $v_B = \sqrt{2 g h} \approx 7{,}7\ \mathrm{m \cdot s^{-1}}$", LV)]))


# ====================================================================== quiz 3 : théorème et programmes
def c1():
    opt = ("otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt}, width=6.0cm, height=4.8cm, "
           "xmin=0, xmax=70, ymin=0, ymax=30, xtick={0,30,60}, ytick={0,6,12,18,24}, grid=both, "
           "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
           "xlabel={$v$ ($\\mathrm{km \\cdot h^{-1}}$)}, ylabel={$d$ (m)}")
    c = "\\addplot[otNavy,line width=1.1pt,domain=0:66,samples=60] {6*(x/30)^2};\n"
    c += "\\draw[otOrange!80!black,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:30,0) -- (axis cs:30,6) -- (axis cs:0,6);\n"
    c += f"\\draw[{VD},line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:60,0) -- (axis cs:60,24) -- (axis cs:0,24);\n"
    c += "\\addplot[only marks,mark=*,mark size=2.2pt,otOrange!85!black] coordinates {(30,6)};\n"
    c += f"\\addplot[only marks,mark=*,mark size=2.4pt,{VD}] coordinates {{(60,24)}};\n"
    apres = notes(-0.3, -1.05, [(r"$d = \frac{m v^2}{2 f}$ : proportionnelle à $v^2$", "legN"),
                                (r"vitesse doublée : $d = 4 \times 6{,}0 = 24$ m", LV)], 0.6)
    return fig(f"\\begin{{axis}}[{opt}]\n" + c + "\\end{axis}\n" + apres)


FIGURES["c1_corrige"] = c1()

FIGURES["c2_corrige"] = fig(noeud(0, 0.75, r"$E_c(B) - E_c(A) = \sum W_{AB}(\vec F_i)$", "legN", "south")
                            + boite(0, 0, r"il relie les vitesses en $A$ et en $B$\\aux travaux des forces", 7.4, 1.0, verte=True)
                            + f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,-0.5) -- (0,-0.85);\n"
                            + boite(0, -1.4, r"il ne donne ni la durée du mouvement\\ni la forme de la trajectoire", 7.4, 1.0, orange=True)
                            + notes(-3.7, -2.1, [("on en tire une vitesse, une force ou une distance", LV),
                                                 ("mais jamais une durée", "legO")]))

C3 = {"m": 20, "v": 2.4, "d": 28.8}
C3["Ec"] = 0.5 * C3["m"] * C3["v"] ** 2
C3["k"] = 2.4 / C3["Ec"]
POINTS["c3"] = C3
FIGURES["c3_corrige"] = fig(cascade("bilan du glissement (en J)",
                                    [("$E_c(A)$", C3["Ec"], "niv", f"${nb(C3['Ec'], 1)}$"),
                                     (r"$W(\vec f)$", -C3["Ec"], "var", f"${nb(-C3['Ec'], 1)}$"),
                                     ("$E_c(B)$", 0, "niv", "$0$")], C3["k"], verts=(1,))
                            + notes(-0.25, -0.75, [(r"$W(\vec P) = W(\vec R) = 0$ : forces verticales", "legG"),
                                                   (r"$-f \times 28{,}8 = -57{,}6$ J", "leg"),
                                                   (r"$f = \dfrac{57{,}6}{28{,}8} = 2{,}0$ N", LV)], 0.55))

C4 = {"v": [4, 8, 16], "k": 0.28}
C4["h"] = [v ** 2 / (2 * G) for v in C4["v"]]
POINTS["c4"] = C4


def c4():
    s = "\\draw[otInk!60,line width=0.6pt] (-0.3,0) -- (3.8,0);\n"
    for i, (v, h) in enumerate(zip(C4["v"], C4["h"])):
        x = 1.4 * i
        s += f"\\filldraw[fill=otNavy!28,draw=otNavy!60,line width=0.5pt] ({f(x)},0) rectangle ({f(x + 0.7)},{f(h * C4['k'])});\n"
        s += noeud(x + 0.35, h * C4["k"] + 0.06, f"${nb(h, 1)}$ m", LV, "south")
        s += noeud(x + 0.35, -0.1, f"$v = {v}$", "legG", "north")
    s += noeud(-0.3, -0.6, r"vitesses de sortie en $\mathrm{m \cdot s^{-1}}$", "legG", "north west")
    s += notes(4.1, 3.6, [(r"$h = \frac{v^2}{2 g}$", "legN"), (r"vitesse $\times 2$", "leg"), (r"hauteur $\times 4$", LV),
                          ("affichage :", "legG"), (r"\texttt{4 0.8} ; \texttt{8 3.3}", "leg"), (r"\texttt{16 13.1}", "leg")], 0.58)
    return fig(s)


FIGURES["c4_corrige"] = c4()

C5 = {"m": 60, "h": 25, "L": 250, "f": [0, 20, 40, 60]}
C5["Ec"] = [C5["m"] * G * C5["h"] - f_ * C5["L"] for f_ in C5["f"]]
POINTS["c5"] = C5


def c5():
    lignes = [[r"$f$ (N)", r"$E_c$ en bas (J)", r"$v$ ($\mathrm{m \cdot s^{-1}}$)"]]
    for f_, ec in zip(C5["f"], C5["Ec"]):
        v = r"{\color{red!70!black}erreur}" if ec < 0 else f"${nb(sqrt(2 * ec / C5['m']), 1)}$"
        lignes.append([f"${f_}$", f"${nb(ec)}$", v])
    s = tableau(0, 0, [1.5, 2.6, 2.4], 0.62, lignes, vertes={(1, 2), (2, 2), (3, 2)})
    s += notes(0, -3.3, [(r"énergie perdue $f \times L$ : $0$ ; $5\,000$ ; $10\,000$ ; $15\,000$ J", "leg"),
                         (r"$f = 60$ N : $E_c < 0$, racine impossible : arrêt avant l'arrivée", "legO"),
                         (r"frottements doublés : $18{,}0 \to 12{,}5$, pas divisée par $2$", LV)])
    return fig(s)


FIGURES["c5_corrige"] = c5()


# ====================================================================== épreuve : montagnes russes
EX = {"m": 500, "vA": 2.0, "zB": 30, "AB": 60, "zC": 2.0, "BC": 80, "CD": 25, "f": 150, "zE": 28, "CE": 40, "ech": 1 / 15}
EX["EcA"] = 0.5 * EX["m"] * EX["vA"] ** 2
EX["WP_AB"] = EX["m"] * G * (0 - EX["zB"])
EX["Wf_AB"] = -EX["f"] * EX["AB"]
EX["WT"] = -(EX["WP_AB"] + EX["Wf_AB"])
EX["WP_BC"] = EX["m"] * G * (EX["zB"] - EX["zC"])
EX["Wf_BC"] = -EX["f"] * EX["BC"]
EX["EcC"] = EX["EcA"] + EX["WP_BC"] + EX["Wf_BC"]
EX["besoin"] = EX["m"] * G * (EX["zE"] - EX["zC"]) + EX["f"] * EX["CE"]
POINTS["ex"] = EX


def profil():
    k = EX["ech"]
    A = (0.0, 0.0)
    B = (sqrt(EX["AB"] ** 2 - EX["zB"] ** 2) * k, EX["zB"] * k)
    Cp = (B[0] + 3.0, EX["zC"] * k)
    D = (Cp[0] + EX["CD"] * k, Cp[1])
    EX["profil"] = {"A": A, "B": B, "C": Cp, "D": D}
    s = f"\\draw[{CT},line width=1.6pt] ({f(A[0])},{f(A[1])}) -- ({f(B[0])},{f(B[1])});\n"
    s += (f"\\draw[{NV},line width=1.6pt] ({f(B[0])},{f(B[1])}) .. controls ({f(B[0] + 0.7)},{f(B[1] + 0.12)}) and "
          f"({f(Cp[0] - 1.6)},{f(Cp[1])}) .. ({f(Cp[0])},{f(Cp[1])}) -- ({f(D[0])},{f(D[1])});\n")
    for p in (A, B, Cp, D):
        s += point(*p, "otInk", 0.07)
    s += noeud(A[0] - 0.15, A[1] - 0.08, r"$A$ (gare) : $z_A = 0$", "leg", "north west")
    s += noeud(B[0] - 0.05, B[1] + 0.1, r"$B$ : $z_B = 30$ m", "leg", "south east")
    s += noeud(Cp[0], Cp[1] - 0.08, r"$C$ : $z_C = 2{,}0$ m", "leg", "north")
    s += noeud(D[0], D[1] - 0.08, "$D$", "leg", "north")
    mx, my = B[0] / 2, B[1] / 2
    s += noeud(mx + 0.08, my - 0.13, r"chaîne :\\$60$ m de rails", "legO", "north west")
    s += noeud(Cp[0] - 1.05, 1.2, r"descente libre :\\$80$ m de rails", "legN", "south west")
    s += noeud((Cp[0] + D[0]) / 2 + 0.1, Cp[1] + 0.12, r"freinage : $25$ m", "leg", "south")
    return s


FIGURES["ex_enonce"] = fig(profil() + noeud(-0.15, 2.75, "profil vu de côté, à l'échelle", "legG", "south west"))

FIGURES["x1_corrige"] = fig(pile([(r"$v_A = \dfrac{7{,}2}{3{,}6} = 2{,}0\ \mathrm{m \cdot s^{-1}}$", False, 0.95),
                                  (r"$E_c(A) = \dfrac{1}{2} \times 500 \times 2{,}0^2$", False, 0.95),
                                  (r"$E_c(A) = 1{,}0 \times 10^{3}$ J", True)], 5.6,
                                 lignes=[(r"montée à vitesse constante : $E_c(B) = E_c(A)$", "legN")]))

X2 = {"P": EX["m"] * G, "beta": 30, "ech": 2500}
X2["R"] = X2["P"] * cos(radians(X2["beta"]))
X2["T"] = X2["P"] * sin(radians(X2["beta"])) + EX["f"]
POINTS["x2"] = X2


def x2():
    b = radians(X2["beta"])
    ux, uy, nx, ny = cos(b), sin(b), -sin(b), cos(b)
    s = f"\\fill[otInk!6] (0,0) -- ({f(5.8 * ux)},{f(5.8 * uy)}) -- ({f(5.8 * ux)},0) -- cycle;\n"
    s += f"\\draw[sol] (-0.4,0) -- ({f(5.8 * ux + 0.3)},0);\n"
    s += f"\\draw[otInk!65,line width=1.6pt] (0,0) -- ({f(5.8 * ux)},{f(5.8 * uy)});\n"
    s += arc(0, 0, 0.8, 0, X2["beta"])
    s += noeud(1.0 * cos(b / 2), 1.0 * sin(b / 2), f"${X2['beta']}°$", "leg", "west")
    cx, cy = 3.6 * ux, 3.6 * uy

    def p(su, sn):
        return cx + su * ux + sn * nx, cy + su * uy + sn * ny
    coins = [p(-0.7, 0.18), p(0.7, 0.18), p(0.7, 0.82), p(-0.7, 0.82)]
    s += ("\\filldraw[fill=otNavy!15,draw=otInk!70,line width=0.8pt,rounded corners=2pt] "
          + " -- ".join(f"({f(x)},{f(y)})" for x, y in coins) + " -- cycle;\n")
    for su in (-0.45, 0.45):
        x, y = p(su, 0.09)
        s += f"\\filldraw[fill=white,draw=otInk!80,line width=0.7pt] ({f(x)},{f(y)}) circle (0.09);\n"
    gx, gy = p(0, 0.5)
    X2["G"], X2["C"] = (gx, gy), (cx, cy)
    trP, (pex, pey) = force(gx, gy, X2["P"] / X2["ech"], -90, CP)
    trR, (rex, rey) = force(cx, cy, X2["R"] / X2["ech"], 90 + X2["beta"], CR)
    hx, hy = p(0.7, 0.3)
    trT, (tex, tey) = force(hx, hy, X2["T"] / X2["ech"], X2["beta"], CT)
    X2["fins"] = {"P": (pex, pey), "R": (rex, rey), "T": (tex, tey)}
    s += trR + trP + trT + point(gx, gy)
    s += noeud(gx + 0.1, gy + 0.08, "$G$", "leg", "west")
    s += noeud(pex + 0.08, pey + 0.15, r"$\vec P$ : $W < 0$", "legN", "west")
    s += noeud(rex - 0.02, rey + 0.03, r"$\vec R$ : $W = 0$", LV, "south east")
    s += noeud(tex + 0.05, tey + 0.02, r"$\vec T$ : $W > 0$", "legO", "south west")
    d0, d1 = p(-1.6, -0.35), p(1.0, -0.35)
    s += f"\\draw[dep] ({f(d0[0])},{f(d0[1])}) -- ({f(d1[0])},{f(d1[1])});\n"
    s += notes(-0.4, -0.35, [(r"$\vec R$, perpendiculaire aux rails : $W(\vec R) = 0$", LV),
                             (r"échelle : $1$ cm pour $2\,500$ N", "legG"),
                             (r"frottements ($150$ N) : trop petits pour cette échelle", "legG")])
    return fig(s)


FIGURES["x2_corrige"] = x2()


def x3():
    k = 0.1
    B = (sqrt(EX["AB"] ** 2 - EX["zB"] ** 2) * k, EX["zB"] * k)
    s = f"\\draw[{CT},line width=1.6pt] (0,0) -- ({f(B[0])},{f(B[1])});\n"
    s += point(0, 0, "otInk", 0.07) + point(*B, "otInk", 0.07)
    s += noeud(0, -0.06, "$A$", "leg", "north")
    s += noeud(B[0] - 0.05, B[1] + 0.06, "$B$", "leg", "south east")
    s += tiret(0.1, 0, 5.9, 0) + tiret(B[0] + 0.1, B[1], 5.9, B[1])
    s += cote_v(5.9, 0, B[1])
    s += noeud(6.0, B[1] / 2, r"$z_B - z_A$\\$= 30$ m", "leg", "west")
    s += noeud(B[0] / 2 + 0.08, B[1] / 2 - 0.14, r"$60$ m de rails", "legO", "north west")
    s += notes(-0.3, -0.45, [(r"$W_{AB}(\vec P) = m g (z_A - z_B) = 500 \times 9{,}8 \times (0 - 30)$", LV),
                             (r"$W_{AB}(\vec P) = -1{,}47 \times 10^{5}$ J : travail résistant", LV),
                             (r"les $60$ m de rails n'interviennent pas", "legG")])
    return fig(s)


FIGURES["x3_corrige"] = x3()

X4 = {"k": 2.7 / 157}
POINTS["x4"] = X4
FIGURES["x4_corrige"] = fig(cascade("théorème de $A$ à $B$ (en kJ)",
                                    [("$E_c(A)$", EX["EcA"] / 1000, "niv", "$1{,}0$"),
                                     (r"$W(\vec T)$", EX["WT"] / 1000, "var", f"$+{nb(EX['WT'] / 1000)}$"),
                                     (r"$W(\vec P)$", EX["WP_AB"] / 1000, "var", f"${nb(EX['WP_AB'] / 1000)}$"),
                                     (r"$W(\vec f)$", EX["Wf_AB"] / 1000, "var", f"${nb(EX['Wf_AB'] / 1000, 1)}$"),
                                     ("$E_c(B)$", EX["EcA"] / 1000, "niv", "$1{,}0$")], X4["k"], verts=(1,))
                            + notes(-0.25, -0.75, [(r"vitesse constante : $E_c(B) - E_c(A) = 0$", "leg"),
                                                   (r"donc $W(\vec T) = 147 + 9{,}0 = 156$ kJ $= 1{,}56 \times 10^{5}$ J", LV)]))

X5 = {"k": 2.7 / 138.2}
POINTS["x5"] = X5
FIGURES["x5_corrige"] = fig(cascade("théorème de $B$ à $C$ (en kJ)",
                                    [("$E_c(B)$", EX["EcA"] / 1000, "niv", "$1{,}0$"),
                                     (r"$W(\vec P)$", EX["WP_BC"] / 1000, "var", f"$+{nb(EX['WP_BC'] / 1000, 1)}$"),
                                     (r"$W(\vec f)$", EX["Wf_BC"] / 1000, "var", f"${nb(EX['Wf_BC'] / 1000, 1)}$"),
                                     ("$E_c(C)$", EX["EcC"] / 1000, "niv", f"${nb(EX['EcC'] / 1000, 1)}$")], X5["k"], verts=(3,))
                            + notes(-0.25, -0.75, [(r"$E_c(C) = 1\,000 + 137\,200 - 12\,000 = 126\,200$ J", "leg"),
                                                   (r"$v_C = \sqrt{\dfrac{2 \times 126\,200}{500}} \approx 22{,}5\ \mathrm{m \cdot s^{-1}}$", LV)], 0.6))

X6 = {"k": 2.4 / 126.2}
POINTS["x6"] = X6
FIGURES["x6_corrige"] = fig(cascade("zone de freinage, de $C$ à $D$ (en kJ)",
                                    [("$E_c(C)$", EX["EcC"] / 1000, "niv", f"${nb(EX['EcC'] / 1000, 1)}$"),
                                     (r"$W(\vec F)$", -EX["EcC"] / 1000, "var", f"${nb(-EX['EcC'] / 1000, 1)}$"),
                                     ("$E_c(D)$", 0, "niv", "$0$")], X6["k"], verts=(1,))
                            + notes(-0.25, -0.75, [(r"$W(\vec P) = 0$ (zone horizontale) ; $W(\vec F) = -E_c(C)$", "leg"),
                                                   (r"$F = \frac{126\,200}{25} \approx 5{,}0 \times 10^{3}$ N", LV),
                                                   (r"vitesse $\times 2$ : $E_c \times 4$, donc $4 \times 25 = 100$ m", "legO")], 0.6))

X7 = {"k": 0.045}
POINTS["x7"] = X7


def x7():
    k = X7["k"]
    dispo, poids, frot = EX["EcC"] / 1000, EX["m"] * G * (EX["zE"] - EX["zC"]) / 1000, EX["f"] * EX["CE"] / 1000
    s = f"\\fill[otNavy!45] (0,1.3) rectangle ({f(dispo * k)},1.8);\n"
    s += noeud(0, 1.85, "énergie cinétique en $C$", "legN", "south west")
    s += noeud(dispo * k + 0.08, 1.55, f"${nb(dispo, 1)}$ kJ", "leg", "west")
    s += f"\\fill[otOrange!55] (0,0) rectangle ({f(poids * k)},0.5);\n"
    s += f"\\fill[red!55] ({f(poids * k)},0) rectangle ({f((poids + frot) * k)},0.5);\n"
    s += noeud(0, 0.55, "nécessaire pour atteindre $E$", "legN", "south west")
    s += noeud((poids + frot) * k + 0.08, 0.25, f"${nb(poids + frot, 1)}$ kJ", "leg", "west")
    s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({f(dispo * k)},-0.1) -- ({f(dispo * k)},1.3);\n"
    s += noeud(dispo * k, -0.12, r"il manque $7{,}2$ kJ", LV, "north")
    s += f"\\draw[otInk!60,line width=0.6pt] (0,-0.1) -- (0,1.9);\n"
    s += notes(-0.1, -0.65, [(r"orange : $m g (z_E - z_C) = 127{,}4$ kJ ; rouge : $f \times 40 = 6{,}0$ kJ", "legG"),
                             (r"$E_c(C) < 133{,}4$ kJ : le wagon n'atteint pas $E$", LV)])
    return fig(s)


FIGURES["x7_corrige"] = x7()


def x8():
    lignes = [[r"$z$ (m)", r"$L$ (m)", r"$E_c$ (J)", r"$v$ ($\mathrm{m \cdot s^{-1}}$)"]]
    EX["x8"] = []
    for z, L in ((20, 25), (10, 50), (2, 80)):
        ec = EX["EcA"] + EX["m"] * G * (EX["zB"] - z) - EX["f"] * L
        v = sqrt(2 * ec / EX["m"])
        EX["x8"].append((z, L, ec, v))
        lignes.append([f"${z}$", f"${L}$", f"${nb(ec)}$", f"${nb(v, 1)}$"])
    s = tableau(0, 0, [1.3, 1.3, 2.0, 2.0], 0.62, lignes, vertes={(3, 0), (3, 1), (3, 2), (3, 3)})
    s += notes(0, -2.7, [(r"$E_c = E_c(B) + m g (30 - z) - f \times L$", "legN"),
                         (r"$z$ : altitude du point ; $L$ : longueur de rails depuis $B$", LV),
                         (r"dernière ligne : le point $C$ ($z = 2$ m, $L = 80$ m)", "legG")])
    return fig(s)


FIGURES["x8_corrige"] = x8()
