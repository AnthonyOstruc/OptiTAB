# -*- coding: utf-8 -*-
"""Figures de la notion « Deuxième loi de Newton » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Fonction `vecteur` : flèche partant d'un point, étiquette placée au bout, décalée perpendiculairement
(jamais sur le trait). Fonction `pente` : plan incliné avec un solide et ses forces.
Couleurs : forces en orange, accélération en bleu ; corrigés en vert.
"""
from math import atan2, cos, pi, radians, sin

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  vecO/.style={otOrange!85!black,line width=1.2pt,-{Stealth[length=2.6mm]}},
  vecN/.style={otNavy,line width=1.2pt,-{Stealth[length=2.6mm]}},
  vecV/.style={otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}},
  axeF/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  solide/.style={draw=otNavy,fill=otNavy!12,line width=0.8pt,rounded corners=1pt},
  sol/.style={draw=otInk!70,line width=0.9pt},
  hachures/.style={pattern=north east lines,pattern color=otInk!35},
  pt/.style={circle,fill=otInk,inner sep=0pt,minimum size=3.6pt},
}
\usetikzlibrary{patterns}
"""

FIGURES = {}


def f(x):
    return f"{x:.3f}"


def vecteur(x, y, angle_deg, L, nom, style="vecO", leg="legO", cote=1, ecart=0.28, recul=0.0):
    """Flèche de (x, y), direction angle_deg, longueur L ; étiquette près du bout, décalée sur le côté."""
    a = radians(angle_deg)
    ux, uy = cos(a), sin(a)
    nx, ny = -uy * cote, ux * cote
    xe, ye = x + L * ux, y + L * uy
    xl, yl = x + (L - 0.25 - recul) * ux + ecart * nx, y + (L - 0.25 - recul) * uy + ecart * ny
    return (f"\\draw[{style}] ({f(x)},{f(y)}) -- ({f(xe)},{f(ye)});\n"
            f"\\node[{leg}] at ({f(xl)},{f(yl)}) {{{nom}}};\n")


# ====================================================================== centre de masse
def centre_masse(corrige=False, objets=("halt", "anneau"), marteau=False):
    echelle = 0.8 if marteau else 1.0
    st, lg = ("vecV", "legV") if corrige else ("", "leg")
    s = f"\\begin{{tikzpicture}}[scale={echelle}]\n"
    # haltère : grosse masse à gauche, petite à droite
    s += "\\draw[otInk!70,line width=2.2pt] (0.5,0) -- (3.3,0);\n"
    s += "\\filldraw[solide] (0,0) circle (0.55); \\filldraw[solide] (3.6,0) circle (0.3);\n"
    s += "\\node[leg,anchor=north] at (1.8,-0.75) {A};\n"
    if corrige:
        s += "\\fill[otGreenDark] (1.05,0) circle (2.4pt); \\node[legV,anchor=south] at (1.05,0.12) {$G$};\n"
        s += "\\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (1.8,-0.25) -- (1.8,0.25);\n"
        s += "\\node[legG,anchor=south] at (1.95,0.28) {milieu};\n"
    # anneau
    s += "\\draw[otNavy,line width=4pt] (5.6,0) circle (0.75);\n"
    s += "\\node[leg,anchor=north] at (5.6,-0.95) {B};\n"
    if corrige:
        s += "\\fill[otGreenDark] (5.6,0) circle (2.4pt); \\node[legV,anchor=south] at (5.6,0.08) {$G$};\n"
    if marteau:
        s += "\\fill[otOrange!35!brown!60] (7.4,-0.12) rectangle (9.9,0.12);\n"
        s += "\\draw[otInk!60,line width=0.5pt] (7.4,-0.12) rectangle (9.9,0.12);\n"
        s += "\\filldraw[draw=otInk!80,fill=otInk!55,line width=0.6pt] (9.9,-0.45) rectangle (10.45,0.45);\n"
        s += "\\node[leg,anchor=north] at (8.9,-0.75) {C};\n"
        if corrige:
            s += "\\fill[otGreenDark] (9.75,0) circle (2.4pt); \\node[legV,anchor=south] at (9.65,0.2) {$G$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_centre_masse"] = centre_masse(True)
FIGURES["ex1_objets"] = centre_masse(False, marteau=True)
FIGURES["ex1_cor"] = centre_masse(True, marteau=True)


# ====================================================================== plan incliné
def pente(alpha=20, forces=(), axes=True, vert=False, perche=False, extra=""):
    """Plan incliné d'angle alpha ; forces : (nom, angle relatif au sol en degrés, longueur, côté, recul)."""
    a = radians(alpha)
    L = 6.0
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!45] (0,0) -- ({f(L * cos(a))},0) -- ({f(L * cos(a))},{f(L * sin(a))}) -- cycle;\n"
    s += f"\\draw[sol] (0,0) -- ({f(L * cos(a))},{f(L * sin(a))}) -- ({f(L * cos(a))},0) -- cycle;\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (1.2,0) arc[start angle=0,end angle={alpha},radius=1.2];\n"
    s += f"\\node[legG,anchor=west] at ({f(1.25 * cos(a / 2))},{f(1.25 * sin(a / 2))}) {{$\\alpha$}};\n"
    # solide (skieur schématisé) centré à mi-pente
    d = 3.6
    cx, cy = d * cos(a), d * sin(a)
    s += (f"\\begin{{scope}}[shift={{({f(cx)},{f(cy)})}},rotate={alpha}]\n"
          "\\filldraw[solide] (-0.45,0) rectangle (0.45,0.7);\n\\end{scope}\n")
    gx, gy = cx - 0.35 * sin(a), cy + 0.35 * cos(a)
    s += f"\\node[pt] at ({f(gx)},{f(gy)}) {{}};\n"
    # étiquette G en dehors du solide, en amont le long de la pente (sauf si une force y passe)
    if not any("vec{f}" in fo[0] for fo in forces):
        s += f"\\node[legG] at ({f(gx - 0.75 * cos(a))},{f(gy - 0.75 * sin(a) + 0.12)}) {{$G$}};\n"
    if perche:
        b = radians(alpha + 30)
        # perche tracée un peu au-dessus de G pour ne pas se confondre avec la force T
        px, py = gx + 0.18 * cos(b + pi / 2), gy + 0.18 * sin(b + pi / 2)
        s += (f"\\draw[otInk!50,line width=1.1pt] ({f(px)},{f(py)}) -- "
              f"({f(px + 2.8 * cos(b))},{f(py + 2.8 * sin(b))});\n")
        s += f"\\node[legG,anchor=south] at ({f(px + 2.8 * cos(b))},{f(py + 2.8 * sin(b) + 0.05)}) {{perche}};\n"
    for nom, ang, Lf, cote, recul in forces:
        st = "vecV" if vert else "vecO"
        lg = "legV" if vert else "legO"
        s += vecteur(gx, gy, ang, Lf, nom, st, lg, cote, 0.3, recul)
    s += extra
    return s + "\\end{tikzpicture}"


def axes_pente(alpha, ox, oy, vers_le_bas=True):
    a = radians(alpha)
    sx = -1 if vers_le_bas else 1
    xx, xy = ox + sx * 0.9 * cos(a), oy + sx * 0.9 * sin(a)
    yx, yy = ox - 0.9 * sin(a), oy + 0.9 * cos(a)
    return (f"\\draw[axeF] ({f(ox)},{f(oy)}) -- ({f(xx)},{f(xy)}) node[legG,anchor={'east' if sx < 0 else 'west'}] {{$x$}};\n"
            f"\\draw[axeF] ({f(ox)},{f(oy)}) -- ({f(yx)},{f(yy)}) node[legG,anchor=south] {{$y$}};\n")


AL = 20
FORCES_PENTE = [(r"$\vec{P}$", -90, 1.5, 1, 0.55), (r"$\vec{R}$", 90 + AL, 1.35, 1, 0.0)]
FIGURES["c_pente"] = pente(AL, FORCES_PENTE, axes=False, extra=axes_pente(AL, 0.7, 2.6))
FIGURES["ex5_pente"] = pente(AL, (), axes=False)
FIGURES["ex5_cor"] = pente(AL, FORCES_PENTE, axes=False, vert=True, extra=axes_pente(AL, 0.7, 2.6))

AL2 = 15
FIGURES["ex12_teleski"] = pente(AL2, (), axes=False, perche=True)
FIGURES["ex12_cor"] = pente(AL2, [(r"$\vec{P}$", -90, 1.6, 1, 0.6), (r"$\vec{R}$", 90 + AL2, 1.2, 1, 0.0),
                                  (r"$\vec{T}$", AL2 + 30, 1.5, -1, 0.0), (r"$\vec{f}$", 180 + AL2, 1.4, -1, 0.0)],
                            axes=False, vert=True, perche=True, extra=axes_pente(AL2, 0.7, 2.4, vers_le_bas=False))


# ====================================================================== ascenseur
FIGURES["ex4_ascenseur"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.9pt] (-1.4,0) rectangle (1.4,3.6);
\draw[otInk!70,line width=0.9pt] (0,3.6) -- (0,4.3);
\filldraw[fill=otRule!60,draw=otInk!70,line width=0.6pt] (-0.5,0) rectangle (0.5,0.15);
\filldraw[solide] (-0.3,0.15) rectangle (0.3,2.3);
\filldraw[solide] (0,2.6) circle (0.3);
\node[pt] at (0,1.25) {};
\draw[vecV] (0,1.25) -- (0,-0.1);
\node[legV,anchor=east] at (-0.38,0.5) {$\vec{P}$};
\draw[vecV] (0.55,0.15) -- (0.55,1.75);
\node[legV,anchor=west] at (0.62,1.5) {$\vec{R}$};
\draw[vecN] (-1.0,1.6) -- (-1.0,2.5);
\node[legN,anchor=east] at (-1.05,2.1) {$\vec{a}$};
\node[legG,anchor=north] at (0,-0.45) {démarrage vers le haut : $R > P$};
\end{tikzpicture}"""


# ====================================================================== fusée
FIGURES["ex7_fusee"] = r"""\begin{tikzpicture}
\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (-0.35,0) -- (-0.35,3.2) -- (0,3.9) -- (0.35,3.2) -- (0.35,0) -- cycle;
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (-0.35,0) -- (-0.7,-0.3) -- (-0.7,0.6) -- (-0.35,1.0);
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (0.35,0) -- (0.7,-0.3) -- (0.7,0.6) -- (0.35,1.0);
\fill[otOrange!60] (-0.25,0) -- (0,-0.7) -- (0.25,0) -- cycle;
\node[pt] at (0,1.7) {};
\draw[vecO] (0,1.7) -- (0,3.6);
\node[legO,anchor=west] at (0.45,3.1) {$\vec{F}$ (poussée)};
\draw[vecO] (0.12,1.7) -- (0.12,0.6);
\node[legO,anchor=west] at (0.8,0.9) {$\vec{P}$};
\node[legG,anchor=north west] at (-1.6,-0.4) {(longueurs non à l’échelle)};
\end{tikzpicture}"""




# ====================================================================== virage (vue de dessus)
FIGURES["ex9_virage"] = r"""\begin{tikzpicture}
\fill[otRule!70] (200:2.75) arc[start angle=200,end angle=340,radius=2.75] -- (340:3.25) arc[start angle=340,end angle=200,radius=3.25] -- cycle;
\fill[otInk] (0,0) circle (1.6pt); \node[legG,anchor=south] at (0,0.08) {centre};
\filldraw[solide] (-0.45,-3.2) rectangle (0.45,-2.8);
\node[pt] at (0,-3) {};
\draw[vecV] (0,-3) -- (0,-1.6);
\node[legV,anchor=south] at (0,-1.5) {$\vec{F}$ (frottement latéral)};
\draw[vecN] (0.6,-3.0) -- (1.6,-3.0);
\node[legN,anchor=west] at (1.65,-3.45) {$\vec{v}$};
\node[legG,anchor=north] at (0,-3.5) {vue de dessus};
\end{tikzpicture}"""


# ====================================================================== patineurs
FIGURES["ex10_patineurs"] = r"""\begin{tikzpicture}
\draw[otInk!50,line width=0.6pt] (-3.6,0) -- (3.6,0);
\filldraw[solide] (-1.3,0) rectangle (-0.7,1.6); \filldraw[solide] (-1.0,1.9) circle (0.28);
\filldraw[solide] (0.6,0) rectangle (1.4,1.9); \filldraw[solide] (1.0,2.25) circle (0.32);
\node[leg,anchor=north] at (-1.0,-0.1) {Léa, 50 kg};
\node[leg,anchor=north] at (1.0,-0.1) {Tom, 75 kg};
\draw[otInk!70,line width=1pt] (-0.7,1.2) -- (0.6,1.2);
\draw[vecO] (1.4,0.8) -- (2.6,0.8); \node[legO,anchor=south] at (2.3,0.9) {$\vec{F}_{\text{Léa/Tom}}$};
\draw[vecO] (-1.3,0.8) -- (-2.5,0.8); \node[legO,anchor=south] at (-2.2,0.9) {$\vec{F}_{\text{Tom/Léa}}$};
\end{tikzpicture}"""


# ====================================================================== caisse immobile sur une rampe (cours)
AL3 = 30
FIGURES["c_caisse_pente"] = pente(AL3, [(r"$\vec{P}$", -90, 1.7, 1, 0.6), (r"$\vec{R}$", 90 + AL3, 1.47, 1, 0.0),
                                        (r"$\vec{f}$", AL3, 0.85, 1, -0.15)],
                                  axes=False, extra=axes_pente(AL3, 0.75, 2.9))


# ====================================================================== courbes v(t)
def repere(xmax, ymax, ex, ey, lx, ly, gx, gy):
    """Axes, graduations gx (abscisses) et gy (ordonnées) ; ex, ey : cm par unité."""
    s = (f"\\draw[axeF] (0,0) -- ({f(xmax * ex + 0.4)},0) node[legG,anchor=west] {{{lx}}};\n"
         f"\\draw[axeF] (0,0) -- (0,{f(ymax * ey + 0.4)}) node[legG,anchor=west] {{{ly}}};\n")
    for x in gx:
        s += (f"\\draw[otMuted,line width=0.5pt] ({f(x * ex)},0) -- ({f(x * ex)},-0.08);\n"
              f"\\node[legG,anchor=north] at ({f(x * ex)},-0.1) {{{x}}};\n")
    for y in gy:
        s += (f"\\draw[otMuted,line width=0.5pt] (0,{f(y * ey)}) -- (-0.08,{f(y * ey)});\n"
              f"\\node[legG,anchor=east] at (-0.1,{f(y * ey)}) {{{y}}};\n")
    return s


def euler_parachutiste():
    m, k, g, dt, v = 80, 0.25, 9.81, 0.5, 0.0
    pts = [(0.0, 0.0)]
    for i in range(60):
        a = g - k * v ** 2 / m
        v = v + a * dt
        pts.append(((i + 1) * dt, v))
    return pts


EX8, EY8 = 0.2, 0.06
_pts8 = " ".join(f"({f(t * EX8)},{f(v * EY8)})" for t, v in euler_parachutiste())
FIGURES["ex8_vt_cor"] = ("\\begin{tikzpicture}\n"
    + repere(30, 60, EX8, EY8, "$t$ (s)", "$v$ ($\\mathrm{m\\cdot s^{-1}}$)", (10, 20, 30), (20, 40, 56))
    + f"\\draw[otGreenDark,line width=0.6pt,dash pattern=on 4pt off 2.5pt] (0,{f(56.0 * EY8)}) -- ({f(30 * EX8)},{f(56.0 * EY8)});\n"
    + f"\\node[legV,anchor=south east] at ({f(30 * EX8)},{f(56.0 * EY8 + 0.08)}) {{vitesse limite}};\n"
    + f"\\draw[otNavy,line width=1.2pt] plot coordinates {{{_pts8}}};\n"
    + f"\\node[legN,anchor=north west] at ({f(9 * EX8)},{f(30 * EY8)}) {{simulation d’Euler}};\n"
    + "\\end{tikzpicture}")


EX11, EY11 = 0.06, 0.009
_vmax, _tmax, _g11 = 377, 50, 9.7
_p11 = _g11 * _tmax / _vmax  # exposant : pente initiale égale à g


def _v11(t):
    if t <= _tmax:
        return _vmax * (1 - (1 - t / _tmax) ** _p11)
    return _vmax - 227 * (1 - cos(pi * (t - _tmax) / 100))


_pts11 = " ".join(f"({f(t * EX11)},{f(_v11(t) * EY11)})" for t in [i * 2.0 for i in range(51)])
FIGURES["ex11_vt_cor"] = ("\\begin{tikzpicture}\n"
    + repere(100, 400, EX11, EY11, "$t$ (s)", "$v$ ($\\mathrm{m\\cdot s^{-1}}$)", (39, 50, 100), (377,))
    + f"\\draw[otMuted,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] (0,{f(377 * EY11)}) -- ({f(50 * EX11)},{f(377 * EY11)});\n"
    + f"\\draw[otMuted,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] ({f(39 * EX11)},0) -- ({f(39 * EX11)},{f(377 * EY11)});\n"
    + f"\\draw[otMuted,line width=0.5pt,dash pattern=on 1.5pt off 1.5pt] ({f(50 * EX11)},0) -- ({f(50 * EX11)},{f(377 * EY11)});\n"
    + f"\\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (0,0) -- ({f(39 * EX11)},{f(377 * EY11)});\n"
    + "\\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (3.4,1.1) -- (3.95,1.1);\n"
    + "\\node[legO,anchor=west] at (4.05,1.1) {chute libre};\n"
    + "\\draw[otNavy,line width=1.2pt] (3.4,0.65) -- (3.95,0.65);\n"
    + f"\\draw[otNavy,line width=1.2pt] plot coordinates {{{_pts11}}};\n"
    + f"\\fill[otNavy] ({f(50 * EX11)},{f(377 * EY11)}) circle (2pt);\n"
    + f"\\node[legN,anchor=south] at ({f(55 * EX11)},{f(377 * EY11 + 0.12)}) {{maximum : $a = 0$}};\n"
    + "\\node[legN,anchor=west] at (4.05,0.65) {saut réel (allure)};\n"
    + "\\end{tikzpicture}")
