# -*- coding: utf-8 -*-
"""Figures de la notion « Travail et énergie cinétique » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Forces dessinées depuis leur point d'application (poids en G, réaction et frottements au contact), une couleur par
force ; courbes Ec(v), v(h), d(v) et trajectoire calculées ; bilans d'énergie en cascade avec les valeurs du corrigé.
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
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}
G = 9.8
CP, CR, CFR, CT = "otNavy", "otGreenDark", "red!70!black", "otOrange!85!black"   # poids, réaction, frottements, traction
STY = {CP: "legN", CR: "legV", CFR: "legR", CT: "legO"}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fl(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}").replace("-", "-")


def force(x, y, L, ang, c, lab, anc, dx=0.0, dy=0.0):
    """Vecteur de longueur L (cm) et d'angle ang (degrés) depuis (x, y), étiqueté à son extrémité."""
    xe, ye = x + L * cos(radians(ang)), y + L * sin(radians(ang))
    return (f"\\draw[vec,{c}] ({x:.3f},{y:.3f}) -- ({xe:.3f},{ye:.3f});\n"
            f"\\node[{STY.get(c, 'leg')},anchor={anc}] at ({xe + dx:.3f},{ye + dy:.3f}) {{{lab}}};\n")


# ====================================================================== cours : travail d'une force constante
def travail(alpha=35, cor=True):
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.6,0) -- (7.4,0);\n"
    for x0, op in ((0.0, 45), (5.0, 100)):
        s += f"\\filldraw[fill=otOrange!{op // 4},draw=otInk!70,line width=0.7pt] ({x0:.2f},0) rectangle ({x0 + 1.2:.2f},0.8);\n"
    s += "\\fill[otInk] (0.6,0.4) circle (0.045) (5.6,0.4) circle (0.045);\n"
    s += "\\node[leg,anchor=north] at (0.6,-0.05) {$A$};\n\\node[leg,anchor=north] at (5.6,-0.05) {$B$};\n"
    s += "\\draw[dep] (0.6,-0.55) -- (5.6,-0.55);\n\\node[legG,anchor=north] at (3.1,-0.6) {déplacement $\\overrightarrow{AB}$};\n"
    L = 2.4
    xe, ye = 0.6 + L * cos(radians(alpha)), 0.4 + L * sin(radians(alpha))
    s += f"\\draw[vec,{CT}] (0.6,0.4) -- ({xe:.3f},{ye:.3f});\n\\node[legO,anchor=south] at ({xe:.3f},{ye + 0.02:.3f}) {{$\\vec F$}};\n"
    s += "\\draw[otMuted,line width=0.5pt] (0.6,0.4) -- (3.3,0.4);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (1.45,0.4) arc[start angle=0,end angle={alpha},radius=0.85];\n"
    s += f"\\node[leg,anchor=west] at ({0.6 + 0.92 * cos(radians(alpha / 2)):.3f},{0.4 + 0.92 * sin(radians(alpha / 2)):.3f}) {{$\\alpha$}};\n"
    if cor:
        s += f"\\draw[otOrange!70,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({xe:.3f},{ye:.3f}) -- ({xe:.3f},0.4);\n"
        s += f"\\draw[{CT},line width=2.2pt,opacity=0.45] (0.6,0.4) -- ({xe:.3f},0.4);\n"
        s += f"\\node[legO,anchor=north west] at ({xe + 0.05:.3f},0.38) {{$F\\cos\\alpha$}};\n"
        s += "\\node[leg,anchor=west,align=left] at (3.6,1.85) {$W_{AB}(\\vec F) = F \\times AB \\times \\cos\\alpha$\\\\seule la composante le long\\\\du déplacement travaille};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_travail"] = travail()


def signes():
    s = "\\begin{tikzpicture}\n"
    cas = [(40, "$0 \\leq \\alpha < 90°$", "travail moteur\\\\$W > 0$"),
           (90, "$\\alpha = 90°$", "travail nul\\\\$W = 0$"),
           (140, "$90° < \\alpha \\leq 180°$", "travail résistant\\\\$W < 0$")]
    for i, (a, titre, txt) in enumerate(cas):
        x = 4.2 * i
        s += f"\\draw[dep] ({x:.2f},0) -- ({x + 2.6:.2f},0);\n"
        s += f"\\fill[otInk] ({x + 0.8:.2f},0) circle (0.05);\n"
        xe, ye = x + 0.8 + 1.4 * cos(radians(a)), 1.4 * sin(radians(a))
        s += f"\\draw[vec,{CT}] ({x + 0.8:.2f},0) -- ({xe:.3f},{ye:.3f});\n"
        s += f"\\node[legO,anchor={'south' if a != 140 else 'south east'}] at ({xe:.3f},{ye:.3f}) {{$\\vec F$}};\n"
        s += f"\\draw[otInk!70,line width=0.6pt] ({x + 1.3:.2f},0) arc[start angle=0,end angle={a},radius=0.5];\n"
        s += f"\\node[leg,anchor=south west] at ({x + 0.8 + 0.55 * cos(radians(a / 2)):.3f},{0.55 * sin(radians(a / 2)):.3f}) {{$\\alpha$}};\n"
        s += f"\\node[legG,anchor=north] at ({x + 1.3:.2f},-0.15) {{{titre}}};\n"
        s += f"\\node[leg,anchor=north,align=center] at ({x + 1.3:.2f},-0.65) {{{txt}}};\n"
    s += "\\node[legG,anchor=south west] at (-0.1,1.75) {flèche en pointillés : sens du déplacement};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_signes"] = signes()


# ====================================================================== cours : travail du poids
def chemins(zA=3.2, zB=0.8, notes=True, h_lab="$z_A - z_B$"):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-0.8,-0.2) -- (-0.8,4.2);\n\\node[leg,anchor=south] at (-0.8,4.2) {$z$};\n"
    s += "\\draw[sol] (-0.8,0) -- (6.2,0);\n"
    s += f"\\fill[otInk] (0.4,{zA}) circle (0.06) (5.2,{zB}) circle (0.06);\n"
    s += f"\\node[leg,anchor=south east] at (0.34,{zA + 0.04}) {{$A$}};\n\\node[leg,anchor=south west] at (5.25,{zB + 0.02}) {{$B$}};\n"
    s += f"\\draw[otNavy!60,line width=1.0pt] (0.4,{zA}) .. controls (2.0,{zA + 0.9}) and (2.6,{zB - 0.6}) .. (5.2,{zB});\n"
    s += f"\\draw[otOrange!80,line width=1.0pt] (0.4,{zA}) .. controls (1.2,{zB - 0.4}) and (3.6,{zA - 0.3}) .. (5.2,{zB});\n"
    for z, n in ((zA, "A"), (zB, "B")):
        s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.8,{z}) -- ({0.4 if n == 'A' else 5.2},{z});\n"
        s += f"\\node[leg,anchor=east] at (-0.85,{z}) {{$z_{n}$}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (6.0,{zB}) -- (6.0,{zA});\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (5.2,{zB}) -- (6.0,{zB}) (0.4,{zA}) -- (6.0,{zA});\n"
    s += f"\\node[leg,anchor=west] at (6.05,{(zA + zB) / 2}) {{{h_lab}}};\n"
    if notes:
        # système posé sur le chemin orange (point de la courbe de Bézier pour t = 0,25)
        t = 0.25
        bx = (1 - t) ** 3 * 0.4 + 3 * (1 - t) ** 2 * t * 1.2 + 3 * (1 - t) * t * t * 3.6 + t ** 3 * 5.2
        by = (1 - t) ** 3 * zA + 3 * (1 - t) ** 2 * t * (zB - 0.4) + 3 * (1 - t) * t * t * (zA - 0.3) + t ** 3 * zB
        s += f"\\shade[ball color=otMuted!40] ({bx:.3f},{by:.3f}) circle (0.11);\n\\node[leg,anchor=west] at ({bx + 0.14:.3f},{by + 0.1:.3f}) {{$G$}};\n"
        s += force(bx, by - 0.11, 0.85, -90, CP, "$\\vec P$", "east", -0.05, 0.25)
        s += "\\node[leg,anchor=north,align=center] at (2.7,-0.15) {quel que soit le chemin suivi :\\\\$W_{AB}(\\vec P) = m g (z_A - z_B)$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_poids"] = chemins()


# ====================================================================== bilans en cascade
def cascade(titre, etapes, unite, k, d=0):
    """etapes : liste (nom, valeur, type) avec type 'niv' (barre depuis 0) ou 'var' (variation empilée)."""
    s = "\\begin{tikzpicture}\n"
    niveau, x = 0.0, 0.0
    hmax = 0.0
    for nom, v, t in etapes:
        if t == "niv":
            bas, haut, c = 0.0, v, "otNavy!55"
            niveau = v
        else:
            bas, haut = (niveau, niveau + v) if v >= 0 else (niveau + v, niveau)
            c = "otGreenDark!60" if v >= 0 else "red!55"
            s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({x - 0.55:.2f},{niveau * k:.3f}) -- ({x:.2f},{niveau * k:.3f});\n"
            niveau += v
        if haut - bas > 1e-9:
            s += f"\\fill[{c}] ({x:.2f},{bas * k:.3f}) rectangle ({x + 1.1:.2f},{haut * k:.3f});\n"
        else:
            s += f"\\draw[otNavy!70,line width=1.2pt] ({x:.2f},0) -- ({x + 1.1:.2f},0);\n"
        val = f"${'+' if (t == 'var' and v > 0) else ''}{fl(v, d)}$ {unite}".replace("$-", "$-")
        s += f"\\node[leg,anchor=south] at ({x + 0.55:.2f},{max(haut, bas) * k + 0.04:.3f}) {{{val}}};\n"
        s += f"\\node[legG,anchor=north,align=center] at ({x + 0.55:.2f},-0.1) {{{nom}}};\n"
        hmax = max(hmax, haut, bas)
        x += 1.65
    s += f"\\draw[otInk!60,line width=0.6pt] (-0.25,0) -- ({x - 0.3:.2f},0);\n"
    s += f"\\node[legN,anchor=south west] at (-0.25,{hmax * k + 0.5:.3f}) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_bilan"] = cascade("toboggan : $E_c(B) = E_c(A) + W(\\vec P) + W(\\vec f)$",
                             [("$E_c(A)$", 0, "niv"), ("$W(\\vec P)$", 735, "var"), ("$W(\\vec f)$", -360, "var"),
                              ("$E_c(B)$", 375, "niv")], "J", 0.0034)
FIGURES["ex8_cor"] = cascade("bilan sur le toboggan, de $A$ à $B$",
                             [("$E_c(A)$", 0, "niv"), ("$W(\\vec P)$", 735, "var"), ("$W(\\vec f)$", -360, "var"),
                              ("$E_c(B)$", 375, "niv")], "J", 0.0034)
FIGURES["ex5_cor"] = cascade("bilan du freinage (en kJ)",
                             [("$E_c(A)$", 375, "niv"), ("$W(\\vec f)$", -375, "var"), ("$E_c(B)$", 0, "niv")], "kJ", 0.0068)
FIGURES["ex11_cor"] = cascade("du lâcher $L$ à l’impact $S$",
                              [("$E_c(L)$", 613, "niv"), ("$W(\\vec P)$", 142, "var"), ("$E_c(S)$", 756, "niv")], "J", 0.0034)


# ====================================================================== courbes calculées
def courbe(expr, dom, xmax, ymax, xt, yt, xl, yl, pts, notes="", w="7cm", h="4.8cm", xtl=None):
    corps = f"\\addplot[otNavy,line width=1.1pt,domain={dom},samples=80] {{{expr}}};\n"
    for (px, py, lab, anc) in pts:
        corps += f"\\fill[otOrange] (axis cs:{px},{py}) circle (2.2pt);\n"
        corps += f"\\node[legO,anchor={anc},fill=white,inner sep=1pt] at (axis cs:{px},{py}) {{{lab}}};\n"
        corps += f"\\draw[otOrange!70,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:{px},0) -- (axis cs:{px},{py}) -- (axis cs:0,{py});\n"
    corps += notes
    xtl = f"xticklabels={{{xtl}}}, " if xtl else ""
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        f"width={w}, height={h}, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, xtick={{{xt}}}, ytick={{{yt}}}, {xtl}"
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        f"xlabel={{{xl}}}, ylabel={{{yl}}}]\n" + corps + "\\end{axis}\n")


def ec_kj(kmh, m=1200):
    return 0.5 * m * (kmh / 3.6) ** 2 / 1000


FIGURES["ex1_cor"] = courbe("0.5*1200*(x/3.6)^2/1000", "0:140", 145, 900, "0,20,...,140", "0,200,...,800",
                            "$v$ ($\\mathrm{km\\cdot h^{-1}}$)", "$E_c$ (kJ)",
                            [(50, round(ec_kj(50), 1), "$116$ kJ", "south east"), (90, round(ec_kj(90), 1), "$375$ kJ", "south east"),
                             (130, round(ec_kj(130), 1), "$782$ kJ", "south east")],
                            "\\node[legN,anchor=north west,align=left,fill=white,inner sep=1pt] at (axis cs:4,720) {$E_c = \\frac{1}{2} m v^2$ :\\\\vitesse $\\times 2{,}6$,\\\\énergie $\\times 6{,}8$};\n")
FIGURES["ex6_cor"] = courbe("sqrt(2*9.8*x)", "0:15", 15.5, 19, "0,2,...,14", "0,4,...,16", "$h$ (m)", "$v$ ($\\mathrm{m\\cdot s^{-1}}$)",
                            [(3.2, round(sqrt(2 * G * 3.2), 2), "$7{,}9$", "south east"), (12.8, round(sqrt(2 * G * 12.8), 2), "$15{,}8$", "south east")],
                            "\\node[legN,anchor=north west,align=left,fill=white,inner sep=1pt] at (axis cs:4.6,6.5) {$v = \\sqrt{2 g h}$ :\\\\hauteur $\\times 4$,\\\\vitesse $\\times 2$};\n")


def d_frein(kmh, m=1200, f=7200):
    return 0.5 * m * (kmh / 3.6) ** 2 / f


FIGURES["ex10_cor"] = courbe("0.5*1200*(x/3.6)^2/7200", "0:140", 145, 125, "0,20,...,140", "0,20,...,120",
                             "$v$ ($\\mathrm{km\\cdot h^{-1}}$)", "$d$ (m)",
                             [(50, round(d_frein(50), 1), "$16$ m", "south east"), (90, round(d_frein(90), 1), "$52$ m", "south east"),
                              (130, round(d_frein(130), 1), "$109$ m", "south east")],
                             "\\node[legN,anchor=north west,align=left,fill=white,inner sep=1pt] at (axis cs:4,98) {distance de freinage\\\\proportionnelle à $v^2$};\n")


# ====================================================================== exercice 1 : voiture
def voiture(x, y=0.0, k=1.0):
    s = f"\\filldraw[fill=otNavy!35,draw=otInk!70,line width=0.7pt] ({x - 0.75 * k:.2f},{y + 0.14 * k:.2f}) rectangle ({x + 0.75 * k:.2f},{y + 0.52 * k:.2f});\n"
    s += (f"\\filldraw[fill=otNavy!20,draw=otInk!70,line width=0.7pt] ({x - 0.42 * k:.2f},{y + 0.52 * k:.2f}) -- ({x - 0.26 * k:.2f},{y + 0.82 * k:.2f}) -- "
          f"({x + 0.32 * k:.2f},{y + 0.82 * k:.2f}) -- ({x + 0.48 * k:.2f},{y + 0.52 * k:.2f}) -- cycle;\n")
    s += f"\\fill[otInk!80] ({x - 0.42 * k:.2f},{y + 0.14 * k:.2f}) circle ({0.14 * k:.2f}) ({x + 0.42 * k:.2f},{y + 0.14 * k:.2f}) circle ({0.14 * k:.2f});\n"
    return s


def en_voiture():
    s = "\\begin{tikzpicture}\n\\draw[sol] (-1.2,0) -- (6.0,0);\n" + voiture(0)
    s += "\\node[legG,anchor=north] at (0,-0.1) {$m = 1\\,200$ kg};\n"
    s = s.replace("(6.0,0);", "(7.0,0);")
    for i, v in enumerate((50, 90, 130)):
        s += f"\\node[boite,minimum width=1.3cm] at ({2.2 + 1.75 * i:.2f},0.8) {{${v}$\\\\$\\mathrm{{km\\cdot h^{{-1}}}}$}};\n"
    s += "\\node[legG,anchor=north] at (3.95,-0.1) {trois vitesses étudiées};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_voiture"] = en_voiture()


# ====================================================================== exercice 2 : valise tirée
def valise(cor=False, alpha=30):
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.8,0) -- (6.4,0);\n"
    s += "\\filldraw[fill=otOrange!35,draw=otInk!70,line width=0.8pt,rounded corners=2pt] (0,0.12) rectangle (1.1,0.95);\n"
    s += "\\fill[otInk!80] (0.2,0.06) circle (0.06) (0.9,0.06) circle (0.06);\n"
    s += "\\fill[otInk] (0.55,0.53) circle (0.045);\n\\node[leg,anchor=north east] at (0.55,0.5) {$G$};\n"
    ax, ay = 1.1, 0.95
    L = 2.6
    xe, ye = ax + L * cos(radians(alpha)), ay + L * sin(radians(alpha))
    s += f"\\draw[otInk!70,line width=1.4pt] ({ax},{ay}) -- ({ax + 0.5 * cos(radians(alpha)):.3f},{ay + 0.5 * sin(radians(alpha)):.3f});\n"
    s += f"\\draw[vec,{CT}] ({ax},{ay}) -- ({xe:.3f},{ye:.3f});\n\\node[legO,anchor=south] at ({xe:.3f},{ye + 0.02:.3f}) {{$\\vec F$}};\n"
    s += f"\\draw[otMuted,line width=0.5pt] ({ax},{ay}) -- ({ax + 2.6:.2f},{ay});\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({ax + 0.9:.2f},{ay}) arc[start angle=0,end angle={alpha},radius=0.9];\n"
    s += f"\\node[leg,anchor=west] at ({ax + 0.95 * cos(radians(alpha / 2)):.3f},{ay + 0.95 * sin(radians(alpha / 2)):.3f}) {{${alpha}°$}};\n"
    s += "\\draw[dep] (0.55,-0.45) -- (5.6,-0.45);\n\\node[legG,anchor=north] at (3.1,-0.5) {déplacement : $AB = 20$ m};\n"
    if cor:
        s += f"\\draw[otOrange!70,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({xe:.3f},{ye:.3f}) -- ({xe:.3f},{ay});\n"
        s += f"\\draw[{CT},line width=2.2pt,opacity=0.45] ({ax},{ay}) -- ({xe:.3f},{ay});\n"
        s += f"\\node[legO,anchor=north west,fill=white,inner sep=1pt] at ({xe + 0.05:.3f},{ay - 0.03:.3f}) {{$F\\cos 30° = 43$ N}};\n"
        s += f"\\node[legO,anchor=west] at ({xe + 0.08:.3f},{(ay + ye) / 2:.3f}) {{$F\\sin 30° = 25$ N}};\n"
    else:
        s += "\\node[legO,anchor=west] at (3.5,2.1) {$F = 50$ N};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_valise"] = valise()
FIGURES["ex2_cor"] = valise(cor=True)


# ====================================================================== pentes (skieur, téléski)
def pente(beta, Lp, cor="", perche=False):
    """Pente d'angle beta (degrés) qui monte vers la droite, longueur Lp ; un skieur (bloc) en son milieu."""
    b = radians(beta)
    ux, uy = cos(b), sin(b)          # vers le haut de la pente
    nx, ny = -sin(b), cos(b)         # normale sortante
    s = "\\begin{tikzpicture}\n"
    X, Y = Lp * ux, Lp * uy
    s += f"\\fill[otSky!25] (0,0) -- ({X:.3f},{Y:.3f}) -- ({X:.3f},0) -- cycle;\n\\draw[sol] (0,0) -- ({X:.3f},{Y:.3f}) ({X:.3f},0) -- (-0.4,0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (1.0,0) arc[start angle=0,end angle={beta},radius=1.0];\n"
    s += f"\\node[leg,anchor=west] at ({1.05 * cos(b / 2):.3f},{1.05 * sin(b / 2):.3f}) {{${beta}°$}};\n"
    c0 = Lp * 0.5
    cx, cy = c0 * ux, c0 * uy        # contact
    w, hgt = 0.7, 0.9
    pts = [(cx - w / 2 * ux, cy - w / 2 * uy), (cx + w / 2 * ux, cy + w / 2 * uy)]
    p3 = (pts[1][0] + hgt * nx, pts[1][1] + hgt * ny)
    p4 = (pts[0][0] + hgt * nx, pts[0][1] + hgt * ny)
    s += f"\\filldraw[fill=otOrange!30,draw=otInk!70,line width=0.7pt] ({pts[0][0]:.3f},{pts[0][1]:.3f}) -- ({pts[1][0]:.3f},{pts[1][1]:.3f}) -- ({p3[0]:.3f},{p3[1]:.3f}) -- ({p4[0]:.3f},{p4[1]:.3f}) -- cycle;\n"
    gx, gy = cx + hgt / 2 * nx, cy + hgt / 2 * ny
    s += f"\\fill[otInk] ({gx:.3f},{gy:.3f}) circle (0.045);\n\\node[leg,anchor=north east] at ({gx - 0.05:.3f},{gy - 0.03:.3f}) {{$G$}};\n"
    return s, (ux, uy, nx, ny, cx, cy, gx, gy, b)


def skieur(cor=False):
    s, (ux, uy, nx, ny, cx, cy, gx, gy, b) = pente(20, 7.0)
    # mouvement : descente, flèche le long de la pente, du côté aval, juste au-dessus de la neige
    d0, d1, off = -0.85, -2.5, 0.3
    s += f"\\draw[dep] ({cx + d0 * ux + off * nx:.3f},{cy + d0 * uy + off * ny:.3f}) -- ({cx + d1 * ux + off * nx:.3f},{cy + d1 * uy + off * ny:.3f});\n"
    s += f"\\node[legG,anchor=south east] at ({cx + d1 * ux + 0.5 * nx:.3f},{cy + d1 * uy + 0.5 * ny:.3f}) {{sens du\\\\mouvement}};\n"
    s += "\\node[legG,anchor=south east] at (6.6,2.55) {skieur : $m = 80$ kg};\n"
    if cor:
        s += force(gx, gy, 1.2, -90, CP, "$\\vec P$ : $W > 0$", "west", 0.06, 0.15)
        s += force(cx, cy, 1.55, 110, CR, "$\\vec R$ : $W = 0$", "east", -0.04)
        f0x, f0y = cx + 0.06 * nx, cy + 0.06 * ny
        s += force(f0x, f0y, 1.0, 20, CFR, "", "west")
        s += f"\\node[legR,anchor=north west] at ({f0x + 1.0 * ux + 0.05:.3f},{f0y + 1.0 * uy - 0.12:.3f}) {{$\\vec f$ : $W < 0$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_skieur"] = skieur()
FIGURES["ex3_cor"] = skieur(cor=True)


def teleski(cor=False):
    s, (ux, uy, nx, ny, cx, cy, gx, gy, b) = pente(15, 7.6)
    a = radians(15 + 25)
    px, py = gx + 0.15 * ux, gy + 0.15 * uy
    s += f"\\draw[otInk!70,line width=1.2pt] ({px:.3f},{py:.3f}) -- ({px + 2.4 * cos(a):.3f},{py + 2.4 * sin(a):.3f});\n"
    s += f"\\node[legG,anchor=south] at ({px + 2.4 * cos(a):.3f},{py + 2.4 * sin(a) + 0.05:.3f}) {{perche}};\n"
    s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] ({px:.3f},{py:.3f}) -- ({px + 1.9 * ux:.3f},{py + 1.9 * uy:.3f});\n"
    s += f"\\draw[otInk!70,line width=0.6pt] ({px + 1.1 * ux:.3f},{py + 1.1 * uy:.3f}) arc[start angle=15,end angle=40,radius=1.1];\n"
    s += f"\\node[leg,anchor=west] at ({px + 1.18 * cos(radians(27.5)):.3f},{py + 1.18 * sin(radians(27.5)):.3f}) {{$25°$}};\n"
    s += f"\\node[legG,anchor=west,align=left] at (4.5,0.4) {{remontée à vitesse\\\\constante sur $500$ m}};\n"
    if cor:
        s += force(px, py, 1.55, 40, CT, "$\\vec T$", "south east", -0.05, 0.02)
        s += force(gx, gy, 1.15, -90, CP, "$\\vec P$", "west", 0.03, 0.22)
        s += force(cx, cy, 1.25, 105, CR, "$\\vec R$", "east", -0.02)
        s += force(cx - 0.05 * ux, cy - 0.05 * uy, 0.55, 195, CFR, "$\\vec f$", "north", 0.0, -0.05)
    return s + "\\end{tikzpicture}"


FIGURES["en9_teleski"] = teleski()
FIGURES["ex9_cor"] = teleski(cor=True)


# ====================================================================== exercice 4 : randonnée
def montagne(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otGreenDark!18] (0,0) -- (0,1.2) .. controls (1.5,1.4) and (2.4,3.0) .. (3.6,3.5) .. controls (4.6,3.9) and (5.8,2.4) .. (7.0,1.6) -- (7.0,0) -- cycle;\n"
    s += "\\draw[otGreenDark!60,line width=0.7pt] (0,1.2) .. controls (1.5,1.4) and (2.4,3.0) .. (3.6,3.5) .. controls (4.6,3.9) and (5.8,2.4) .. (7.0,1.6);\n"
    s += "\\fill[otInk] (0.5,1.24) circle (0.06) (3.6,3.5) circle (0.06);\n"
    s += "\\node[leg,anchor=north] at (0.5,1.15) {$A$ : $1\\,200$ m};\n\\node[leg,anchor=south] at (3.6,3.58) {$B$ : $2\\,000$ m};\n"
    s += "\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] (0.5,1.24) .. controls (1.6,1.5) and (2.5,2.9) .. (3.6,3.5);\n"
    s += "\\draw[otNavy,line width=1.0pt,dash pattern=on 1pt off 1.5pt] (0.5,1.24) .. controls (2.4,1.1) and (1.4,2.5) .. (2.6,2.35) .. controls (3.4,2.25) and (2.9,3.2) .. (3.6,3.5);\n"
    # légende et note dans la partie basse du massif, où ne passe aucun trait
    s += "\\node[legO,anchor=west] at (2.0,0.72) {sentier direct};\n\\node[legN,anchor=west] at (2.0,0.32) {sentier en lacets};\n"
    s += "\\draw[otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt] (1.5,0.72) -- (1.95,0.72);\n\\draw[otNavy,line width=1.0pt,dash pattern=on 1pt off 1.5pt] (1.5,0.32) -- (1.95,0.32);\n"
    if cor:
        s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.4,1.24) -- (-0.4,3.5);\n"
        s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.4,1.24) -- (0.5,1.24) (-0.4,3.5) -- (3.6,3.5);\n"
        s += "\\node[leg,anchor=east] at (-0.45,2.37) {$800$ m};\n"
        s += "\\node[legN,anchor=north west,align=left] at (4.6,1.5) {même travail du poids :\\\\$W = -5{,}5 \\times 10^{5}$ J};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_montagne"] = montagne()
FIGURES["ex4_cor"] = montagne(cor=True)


# ====================================================================== exercice 5 : freinage
def freinage():
    s = "\\begin{tikzpicture}\n\\draw[sol] (-1.2,0) -- (7.4,0);\n" + voiture(0) + voiture(6.0)
    s += "\\draw[otNavy,vec] (0,1.15) -- (1.6,1.15);\n\\node[legN,anchor=south] at (0.8,1.2) {$v_A = 90\\ \\mathrm{km\\cdot h^{-1}}$};\n"
    s += "\\node[legN,anchor=south] at (6.0,1.0) {$v_B = 0$};\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.62) -- (6.0,-0.62);\n"
    s += "\\draw[otMuted,line width=0.4pt] (0,-0.5) -- (0,-0.74) (6.0,-0.5) -- (6.0,-0.74);\n"
    s += "\\node[leg,anchor=north] at (3.0,-0.68) {distance de freinage : $40$ m};\n"
    s += "\\node[legG,anchor=north east] at (-0.05,-0.04) {$A$};\n\\node[legG,anchor=north west] at (6.05,-0.04) {$B$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_freinage"] = freinage()


# ====================================================================== exercice 6 : balle lâchée
def balcon():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!60] (-1.4,0) rectangle (-0.4,3.0);\n\\draw[otInk!60,line width=0.8pt] (-0.4,2.5) -- (0.3,2.5) (0.3,2.5) -- (0.3,2.85);\n"
    s += "\\shade[ball color=otOrange!70] (0.0,2.65) circle (0.13);\n"
    s += "\\draw[sol] (-1.6,0) -- (2.4,0);\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.0,2.5) -- (0.0,0.05);\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (1.3,0) -- (1.3,2.65);\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.15,2.65) -- (1.3,2.65);\n"
    s += "\\node[leg,anchor=west] at (1.35,1.32) {$h = 3{,}2$ m};\n"
    s += "\\node[legG,anchor=north] at (0.4,-0.1) {balle : $m = 0{,}50$ kg, lâchée sans vitesse};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_balcon"] = balcon()


# ====================================================================== exercice 7 : arc
def arc_tir(cor=False):
    if cor:
        corps = "\\fill[otOrange!25] (axis cs:0,0) -- (axis cs:0.5,240) -- (axis cs:0.5,0) -- cycle;\n"
        corps += "\\addplot[otNavy,line width=1.1pt,domain=0:0.5] {480*x};\n"
        corps += "\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:0,120) -- (axis cs:0.5,120);\n"
        corps += "\\node[legO,anchor=south east,align=right,inner sep=1pt] at (axis cs:0.545,124) {force\\\\moyenne :\\\\$120$ N};\n"
        corps += "\\node[leg,anchor=north east,align=right,fill=white,inner sep=1pt] at (axis cs:0.48,95) {aire $= W$\\\\$= 60$ J};\n"
        corps += "\\node[legG,anchor=north west,align=left,inner sep=1pt] at (axis cs:0.01,262) {$x$ : allongement\\\\de la corde};\n"
        return tikz(
            "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            "width=7cm, height=4.8cm, xmin=0, xmax=0.55, ymin=0, ymax=270, xtick={0,0.1,...,0.5}, ytick={0,50,...,250}, "
            "xticklabels={$0$,$0{,}1$,$0{,}2$,$0{,}3$,$0{,}4$,$0{,}5$}, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
            "xlabel={$x$ (m)}, ylabel={$F$ (N)}]\n" + corps + "\\end{axis}\n")
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!80,line width=2.0pt] (0,1.8) .. controls (0.9,1.2) and (0.9,-1.2) .. (0,-1.8);\n"
    s += "\\draw[otInk!60,line width=0.6pt] (0,1.8) -- (-1.4,0) -- (0,-1.8);\n"
    s += "\\draw[otOrange!85!black,line width=1.6pt,-{Stealth[length=3mm,width=2.4mm]}] (-1.4,0) -- (2.6,0);\n"
    s += "\\fill[otOrange!85!black] (-1.4,0) -- (-1.6,0.12) -- (-1.55,0) -- (-1.6,-0.12) -- cycle;\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0,1.9) -- (0,-2.0) (-1.4,-0.2) -- (-1.4,-2.0);\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-1.4,-1.9) -- (0,-1.9);\n"
    s += "\\node[leg,anchor=north] at (-0.7,-1.95) {$0{,}50$ m};\n"
    s += "\\node[leg,anchor=west,align=left] at (2.8,0.0) {flèche :\\\\$m = 25$ g};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_arc"] = arc_tir()
FIGURES["ex7_cor"] = arc_tir(cor=True)


# ====================================================================== exercice 8 : toboggan
def toboggan():
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.6,0) -- (6.4,0);\n"
    s += "\\draw[otNavy!70,line width=1.6pt] (0.3,2.5) .. controls (1.6,2.4) and (3.0,0.4) .. (5.0,0.25) -- (5.6,0.25);\n"
    s += "\\draw[otInk!50,line width=0.8pt] (0.3,2.5) -- (0.3,0) (5.6,0.25) -- (5.6,0);\n"
    s += "\\fill[otInk] (0.5,2.5) circle (0.06) (5.4,0.25) circle (0.06);\n"
    s += "\\node[leg,anchor=south] at (0.5,2.56) {$A$};\n\\node[leg,anchor=south] at (5.4,0.31) {$B$};\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.3,0.25) -- (-0.3,2.5);\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (-0.3,2.5) -- (0.3,2.5) (-0.3,0.25) -- (5.4,0.25);\n"
    s += "\\node[leg,anchor=east] at (-0.35,1.37) {$2{,}5$ m};\n"
    s += "\\node[legG,anchor=west,align=left] at (2.9,2.1) {longueur de la glissière :\\\\$5{,}0$ m ; enfant de $30$ kg\\\\parti sans vitesse de $A$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_toboggan"] = toboggan()


# ====================================================================== exercice 10 : route
def route():
    s = "\\begin{tikzpicture}\n\\draw[sol] (-1.2,0) -- (7.0,0);\n" + voiture(0)
    s += "\\filldraw[fill=red!60,draw=otInk!70] (6.2,0) rectangle (6.35,0.9);\n\\fill[red!70] (6.27,1.05) circle (0.18);\n"
    s += "\\node[legG,anchor=south] at (6.27,1.25) {obstacle};\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0.75,-0.4) -- (6.2,-0.4);\n"
    s += "\\node[leg,anchor=north] at (3.47,-0.45) {distance de freinage $d$ ?};\n"
    s += "\\node[legG,anchor=south] at (0,0.9) {$m = 1\\,200$ kg};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_route"] = route()


# ====================================================================== exercice 11 : lancer du poids
V0, A0, H0 = 13.0, 40, 2.0


def lancer():
    vx, vy = V0 * cos(radians(A0)), V0 * sin(radians(A0))
    tf = (vy + sqrt(vy ** 2 + 2 * G * H0)) / G
    k = 0.32
    pts = [(vx * t * k, (H0 + vy * t - 0.5 * G * t * t) * k) for t in [tf * i / 40 for i in range(41)]]
    s = "\\begin{tikzpicture}\n\\draw[sol] (-0.8,0) -- (6.8,0);\n"
    s += "\\draw[otNavy!60,line width=0.9pt,dash pattern=on 3pt off 2pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";\n"
    s += f"\\shade[ball color=otInk!40] (0,{H0 * k:.3f}) circle (0.1);\n"
    s += f"\\draw[vec,otInk!80] (0,{H0 * k:.3f}) -- ({1.1 * cos(radians(A0)):.3f},{H0 * k + 1.1 * sin(radians(A0)):.3f});\n"
    s += f"\\node[leg,anchor=south east] at ({1.1 * cos(radians(A0)):.3f},{H0 * k + 1.1 * sin(radians(A0)):.3f}) {{$\\vec v_L$ : $13{{,}}0\\ \\mathrm{{m\\cdot s^{{-1}}}}$}};\n"
    s += f"\\node[leg,anchor=north east] at (-0.1,{H0 * k:.3f}) {{$L$}};\n"
    s += f"\\fill[otInk] ({pts[-1][0]:.3f},0) circle (0.06);\n\\node[leg,anchor=north] at ({pts[-1][0]:.3f},-0.05) {{$S$}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (-0.5,0) -- (-0.5,{H0 * k:.3f});\n"
    s += f"\\node[leg,anchor=east] at (-0.55,{H0 * k / 2:.3f}) {{$2{{,}}0$ m}};\n"
    s += "\\node[legG,anchor=north west] at (0.2,-0.1) {poids : $m = 7{,}26$ kg};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_lancer"] = lancer()


# ====================================================================== exercice 12 : voiture électrique
def descente():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otSky!25] (0,2.0) -- (6.0,0) -- (0,0) -- cycle;\n\\draw[sol] (-0.6,2.0) -- (0,2.0) -- (6.0,0) -- (7.0,0);\n"
    s += "\\draw[otInk!35,line width=0.5pt] (-0.6,0) -- (6.0,0);\n"
    # voiture posée sur la route, à mi-pente, sous le niveau de départ
    s += "\\begin{scope}[shift={(3.0,1.0)},rotate=-18.43]\n" + voiture(0, 0, 0.9) + "\\end{scope}\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (6.6,0) -- (6.6,2.0);\n"
    s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0,2.0) -- (6.6,2.0);\n"
    s += "\\node[leg,anchor=west] at (6.65,1.0) {$60$ m};\n"
    s += ("\\node[legG,anchor=north west,align=left] at (-0.6,-0.12) {voiture électrique de $1\\,500$ kg à vitesse\\\\"
          "constante ($72\\ \\mathrm{km\\cdot h^{-1}}$) ; route de $1{,}2$ km\\\\pour $60$ m de dénivelé (pente exagérée)};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en12_descente"] = descente()
FIGURES["ex12_cor"] = cascade("descente à vitesse constante (en kJ)",
                              [("$E_c$\\\\en haut", 300, "niv"), ("$W(\\vec P)$", 882, "var"), ("$W$ des\\\\freins", -882, "var"),
                               ("$E_c$\\\\en bas", 300, "niv")], "kJ", 0.0022)
