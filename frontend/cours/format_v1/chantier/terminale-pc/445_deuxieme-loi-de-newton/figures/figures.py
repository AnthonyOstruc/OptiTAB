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
FORCES_PENTE = [(r"$\vec{P}$", -90, 1.5, 1, 0.55), (r"$\vec{R}$", 90 + AL, round(1.5 * cos(radians(AL)), 3), 1, 0.0)]  # R = P cos(alpha)
FIGURES["c_pente"] = pente(AL, FORCES_PENTE, axes=False, extra=axes_pente(AL, 0.7, 2.6))
FIGURES["ex5_pente"] = pente(AL, (), axes=False)
FIGURES["ex5_cor"] = pente(AL, FORCES_PENTE, axes=False, vert=True, extra=axes_pente(AL, 0.7, 2.6))

AL2 = 15
FIGURES["ex12_teleski"] = pente(AL2, (), axes=False, perche=True)
_kT = 3.0 / 735.75    # cm par newton
FIGURES["ex12_cor"] = pente(AL2, [(r"$\vec{P}$", -90, 3.0, 1, 0.9), (r"$\vec{R}$", 90 + AL2, round(578 * _kT, 3), 1, 0.0),
                                  (r"$\vec{T}$", AL2 + 30, round(266 * _kT, 3), -1, -0.15), (r"$\vec{f}$", 180 + AL2, 0.8, -1, -0.15)],
                            axes=False, vert=True, perche=True,
                            extra=axes_pente(AL2, 0.7, 2.4, vers_le_bas=False)
                            + "\\node[legG,anchor=north] at (3.0,-1.95) {flèches à l’échelle, sauf $\\vec{f}$ agrandie ($40$ N)};\n")


# ====================================================================== ascenseur
FIGURES["ex4_ascenseur"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.9pt] (-1.4,0) rectangle (1.4,3.9);
\draw[otInk!70,line width=0.9pt] (0,3.9) -- (0,4.5);
\filldraw[fill=otRule!60,draw=otInk!70,line width=0.6pt] (-0.5,0) rectangle (0.5,0.15);
\filldraw[solide] (-0.3,0.15) rectangle (0.3,2.75);
\filldraw[solide] (0,3.1) circle (0.3);
\node[pt] at (0,1.45) {};
\node[leg,anchor=east] at (-0.4,1.45) {$G$};
\draw[vecV] (0,1.45) -- (0,0.3);
\node[legV,anchor=west] at (0.4,0.6) {$\vec{P}$};
\draw[vecO] (0,1.45) -- (0,2.776);
\node[legO,anchor=west] at (0.4,2.4) {$\vec{R}$};
\draw[vecN] (-1.0,1.9) -- (-1.0,2.8);
\node[legN,anchor=east] at (-1.05,2.4) {$\vec{a}$};
\node[legG,anchor=north,align=center] at (0,-0.15) {démarrage vers le haut : $R > P$\\flèches à l’échelle : $R \approx 1{,}15\,P$};
\end{tikzpicture}"""


# ====================================================================== fusée
# énoncé : la fusée seule (le bilan des forces est demandé à la question 1)
FIGURES["ex7_fusee"] = r"""\begin{tikzpicture}
\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (-0.35,0) -- (-0.35,3.2) -- (0,3.9) -- (0.35,3.2) -- (0.35,0) -- cycle;
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (-0.35,0) -- (-0.7,-0.3) -- (-0.7,0.6) -- (-0.35,1.0);
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (0.35,0) -- (0.7,-0.3) -- (0.7,0.6) -- (0.35,1.0);
\fill[otOrange!60] (-0.25,0) -- (0,-0.7) -- (0.25,0) -- cycle;
\node[pt] at (0,1.7) {};
\node[leg,anchor=east] at (-0.45,1.7) {$G$};
\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (-1.4,-0.3) -- (-1.4,3.5);
\node[legG,anchor=south] at (-1.4,3.55) {verticale};
\end{tikzpicture}"""

# corrigé de la question 1 : les deux forces appliquées en G, longueurs à l'échelle (F = 1,3e7 N ; P = 7,65e6 N ; F/P = 1,70)
FIGURES["ex7_forces_cor"] = r"""\begin{tikzpicture}
\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (-0.35,0) -- (-0.35,3.2) -- (0,3.9) -- (0.35,3.2) -- (0.35,0) -- cycle;
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (-0.35,0) -- (-0.7,-0.3) -- (-0.7,0.6) -- (-0.35,1.0);
\filldraw[fill=otRule!60,draw=otInk!75,line width=0.6pt] (0.35,0) -- (0.7,-0.3) -- (0.7,0.6) -- (0.35,1.0);
\fill[otOrange!60] (-0.25,0) -- (0,-0.7) -- (0.25,0) -- cycle;
\node[pt] at (0,1.7) {};
\node[leg,anchor=east] at (-0.45,1.7) {$G$};
\draw[vecO] (0,1.7) -- (0,3.6);
\node[legO,anchor=west] at (0.45,3.0) {$\vec{F}$ (poussée)};
\draw[vecV] (0,1.7) -- (0,0.582);
\node[legV,anchor=west] at (0.45,1.2) {$\vec{P}$ (poids)};
\node[legG,anchor=north] at (0,-0.8) {flèches à l’échelle : $F \approx 1{,}7\,P$};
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


# ====================================================================== cours : référentiels héliocentrique et géocentrique
def _referentiels():
    th = radians(28)
    E = (2.2 * cos(th), 2.2 * sin(th))
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,0) circle (2.2);\n"
    s += "\\shade[ball color=otOrange!70] (0,0) circle (0.36);\n"
    s += "\\node[legO,anchor=north] at (0,-0.42) {Soleil};\n"
    s += "\\draw[axeF,line width=0.8pt] (0,0) -- (1.15,0);\n\\draw[axeF,line width=0.8pt] (0,0) -- (0,1.15);\n"
    s += f"\\fill[otNavy] ({f(E[0])},{f(E[1])}) circle (0.17);\n"
    s += f"\\draw[axeF,line width=0.8pt] ({f(E[0])},{f(E[1])}) -- ({f(E[0] + 0.75)},{f(E[1])});\n"
    s += f"\\draw[axeF,line width=0.8pt] ({f(E[0])},{f(E[1])}) -- ({f(E[0])},{f(E[1] + 0.75)});\n"
    s += f"\\node[legN,anchor=north east] at ({f(E[0] - 0.12)},{f(E[1] - 0.12)}) {{Terre}};\n"
    s += "\\node[legG,anchor=north,align=center] at (0,-2.45) {orbite de la Terre (non à l’échelle)};\n"
    s += "\\node[legO,anchor=north,align=left] at (0,-2.95) {héliocentrique : centre du Soleil, axes vers\\\\des étoiles lointaines, considérées comme fixes};\n"
    s += "\\node[legN,anchor=north,align=left] at (0,-3.9) {géocentrique : centre de la Terre,\\\\axes parallèles aux précédents};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_referentiels"] = _referentiels()

# ====================================================================== cours : pousser une caisse (forces à l'échelle)
_k = 0.006          # cm par newton
FIGURES["c_caisse"] = ("\\begin{tikzpicture}\n"
    "\\fill[hachures] (-2.6,-0.22) rectangle (2.8,0);\n\\draw[sol] (-2.6,0) -- (2.8,0);\n"
    "\\filldraw[solide] (-0.8,0) rectangle (0.8,1.2);\n\\node[pt] at (0,0.6) {};\n"
    + vecteur(0, 0.6, 90, 392 * _k, r"$\vec{R}$", cote=-1)
    + vecteur(0, 0.6, -90, 392 * _k, r"$\vec{P}$", cote=1, recul=0.7)
    + vecteur(0, 0.6, 0, 200 * _k, r"$\vec{F}$ ($200$ N)", cote=1, ecart=0.32, recul=-0.75)
    + vecteur(0, 0.6, 180, 120 * _k, r"$\vec{f}$", cote=-1, ecart=0.32)
    + "\\draw[vecV] (1.5,2.45) -- ({:.3f},2.45);\n".format(1.5 + 80 * _k)
    + "\\node[legV,anchor=west] at ({:.3f},2.45) {{somme : $80$ N}};\n".format(1.6 + 80 * _k)
    + "\\node[legG,anchor=north] at (0.1,-1.95) {longueurs proportionnelles aux forces};\n"
    + "\\end{tikzpicture}")


# ====================================================================== cours et exercice 6 : choisir le système (voiture et remorque)
def _attelage():
    s = "\\begin{tikzpicture}\n"
    for y0, seule in ((2.0, False), (0.0, True)):
        s += f"\\filldraw[solide] (-3.2,{y0}) rectangle (-1.2,{y0 + 0.75});\n"
        s += f"\\node[leg] at (-2.2,{y0 + 0.375}) {{remorque}};\n"
        if not seule:
            s += f"\\draw[otInk!70,line width=1.2pt] (-1.2,{y0 + 0.3}) -- (-0.6,{y0 + 0.3});\n"
            s += f"\\filldraw[solide] (-0.6,{y0}) rectangle (1.4,{y0 + 0.75});\n"
            s += f"\\node[leg] at (0.4,{y0 + 0.375}) {{voiture}};\n"
            s += f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (-3.4,{y0 - 0.18}) rectangle (1.6,{y0 + 0.93});\n"
            s += f"\\draw[vecO] (1.4,{y0 + 0.375}) -- (3.2,{y0 + 0.375});\n"
            s += f"\\node[legO,anchor=south] at (2.75,{y0 + 0.45}) {{$\\vec{{F}}$}};\n"
            s += f"\\node[legV,anchor=south west] at (-3.4,{y0 + 1.0}) {{système \\{{voiture + remorque\\}} : $F = (m_1 + m_2)\\,a$}};\n"
        else:
            s += f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (-3.4,{y0 - 0.18}) rectangle (-1.0,{y0 + 0.93});\n"
            s += f"\\draw[vecO] (-1.0,{y0 + 0.375}) -- (-0.25,{y0 + 0.375});\n"
            s += f"\\node[legO,anchor=west] at (-0.2,{y0 + 0.375}) {{$\\vec{{T}}$ (attelage)}};\n"
            s += f"\\node[legV,anchor=south west] at (-3.4,{y0 + 1.0}) {{système \\{{remorque\\}} : $T = m_2\\,a$}};\n"
    s += "\\draw[vecN] (2.1,0.0) -- (3.1,0.0);\n\\node[legN,anchor=west] at (3.15,0.0) {$\\vec{a}$};\n"
    s += "\\node[legG,anchor=north,align=center] at (-0.9,-0.35) {frottements négligés ; forces verticales\\\\(qui se compensent) non représentées};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_attelage"] = _attelage()


# ====================================================================== cours : méthode d'Euler pour la bille (k/m = 2,0 s^-1)
def _euler_bille():
    v, pts = 0.0, [(0.0, 0.0)]
    for i in range(25):
        v = v + (9.81 - 2.0 * v) * 0.1
        pts.append(((i + 1) * 0.1, v))
    return pts


_pb = " ".join(f"({t:.2f},{v:.4f})" for t, v in _euler_bille())
FIGURES["c_euler"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.8cm, xmin=0, xmax=2.6, ymin=0, ymax=7,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,0.5,...,2.5}, ytick={0,1,...,6}, xticklabel style={/pgf/number format/fixed,/pgf/number format/use comma},
  xlabel={$t$ (s)}, ylabel={$v$ (m/s)}, clip=false]
\addplot[otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt,domain=0:2.6] {4.905};
\addplot[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt,domain=0:0.62] {9.81*x};
\addplot[otNavy,line width=1.1pt,mark=*,mark size=1.4pt] coordinates {""" + _pb + r"""};
\node[legV,anchor=south east] at (axis cs:2.55,5.1) {$v_{\lim} = \dfrac{m\,g}{k} \approx 4{,}9$ m/s};
\node[legO,anchor=west] at (axis cs:0.66,6.4) {pente $g$ au départ};
\node[legN,anchor=north west,align=left] at (axis cs:1.0,3.6) {un point par pas\\$\Delta t = 0{,}10$ s};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== exercice 3 : la pierre de curling (corrigé)
FIGURES["ex3_curling_cor"] = ("\\begin{tikzpicture}\n"
    "\\fill[otNavy!8] (-2.6,-0.2) rectangle (2.8,0);\n\\draw[sol] (-2.6,0) -- (2.8,0);\n"
    "\\node[legG,anchor=north east] at (2.8,-0.25) {glace};\n"
    "\\filldraw[draw=otInk!70,fill=otRule!70,line width=0.8pt,rounded corners=4pt] (-0.75,0) rectangle (0.75,0.6);\n"
    "\\filldraw[solide] (-0.2,0.6) rectangle (0.2,0.85);\n\\node[pt] at (0,0.3) {};\n"
    + vecteur(0, 0.3, 90, 1.5, r"$\vec{R}$", style="vecV", leg="legV", cote=-1)
    + vecteur(0, 0.3, -90, 1.5, r"$\vec{P}$", style="vecV", leg="legV", cote=1, recul=0.5)
    + vecteur(0, 0.3, 180, 1.2, r"$\vec{f}$", style="vecV", leg="legV", cote=-1, ecart=0.32)
    + "\\draw[vecN] (1.0,1.35) -- (2.2,1.35); \\node[legN,anchor=west] at (2.25,1.35) {$\\vec{v}$};\n"
    + "\\draw[vecN] (2.2,0.85) -- (1.6,0.85); \\node[legN,anchor=west] at (2.25,0.85) {$\\vec{a}_G$};\n"
    + "\\node[legG,anchor=north] at (0.1,-1.45) {$\\vec{f}$ agrandie : en réalité $3{,}8$ N contre $186$ N pour le poids};\n"
    + "\\end{tikzpicture}")


# ====================================================================== exercice 7 : accélération de la fusée quand elle s'allège (corrigé)
FIGURES["ex7_acc_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=3.5, xmax=8.2, ymin=0, ymax=28, x dir=reverse,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={4,5,6,7,8}, ytick={0,5,...,25}, xlabel={$m$ ($10^5$ kg)}, ylabel={$a$ (m/s$^2$)}, clip=false]
\addplot[otNavy,line width=1.3pt,domain=3.9:7.8,samples=60] {130/x - 9.81};
\addplot[only marks,mark=*,mark size=2.2pt,otGreenDark] coordinates {(7.8,6.857) (3.9,23.52)};
\node[legV,anchor=north west] at (axis cs:7.75,5.6) {décollage : $6{,}9$ m/s$^2$};
\node[legV,anchor=north east] at (axis cs:4.05,26.8) {$23{,}5$ m/s$^2$};
\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (axis cs:6.6,19) -- (axis cs:5.2,19);
\node[legG,anchor=south] at (axis cs:5.9,19.4) {la fusée s’allège};
\end{axis}
\end{tikzpicture}"""


# ====================================================================== exercice 10 : vitesses des patineurs après la poussée (corrigé)
FIGURES["ex10_vitesses_cor"] = (FIGURES["ex10_patineurs"]
    .replace("\\draw[otInk!70,line width=1pt] (-0.7,1.2) -- (0.6,1.2);\n", "")
    .replace(r"\draw[vecO] (1.4,0.8) -- (2.6,0.8); \node[legO,anchor=south] at (2.3,0.9) {$\vec{F}_{\text{Léa/Tom}}$};",
             r"\draw[vecV] (1.4,0.8) -- (2.6,0.8); \node[legV,anchor=south west] at (1.55,0.9) {$v_2 = 0{,}80$ m/s};")
    .replace(r"\draw[vecO] (-1.3,0.8) -- (-2.5,0.8); \node[legO,anchor=south] at (-2.2,0.9) {$\vec{F}_{\text{Tom/Léa}}$};",
             r"\draw[vecV] (-1.3,0.8) -- (-3.1,0.8); \node[legV,anchor=south] at (-2.3,0.9) {$v_1 = 1{,}2$ m/s};")
    .replace("\\end{tikzpicture}", "\\node[legG,anchor=north] at (0,-0.55) {$m_1 v_1 = m_2 v_2 = 60$ kg$\\cdot$m/s, vitesses opposées};\n\\end{tikzpicture}"))
assert FIGURES["ex10_vitesses_cor"].count("vecV") == 2


# ====================================================================== exercice 9 : le virage relevé (corrigé, coupe verticale)
def _releve():
    th = radians(39.2)
    L = 4.0
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otRule!45] (0,0) -- ({f(L * cos(th))},{f(L * sin(th))}) -- ({f(L * cos(th))},0) -- cycle;\n"
    s += f"\\draw[sol] (0,0) -- ({f(L * cos(th))},{f(L * sin(th))});\n"
    s += f"\\draw[otInk!50,line width=0.5pt] (0,0) -- ({f(L * cos(th))},0);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0.9,0) arc[start angle=0,end angle=39.2,radius=0.9];\n"
    s += f"\\node[legG,anchor=west] at ({f(0.95 * cos(th / 2))},{f(0.95 * sin(th / 2))}) {{$\\theta$}};\n"
    d = 2.2
    cx, cy = d * cos(th), d * sin(th)
    s += (f"\\begin{{scope}}[shift={{({f(cx)},{f(cy)})}},rotate=39.2]\n"
          "\\filldraw[solide] (-0.5,0) rectangle (0.5,0.5);\n\\end{scope}\n")
    gx, gy = cx - 0.25 * sin(th), cy + 0.25 * cos(th)
    s += f"\\node[pt] at ({f(gx)},{f(gy)}) {{}};\n"
    P = 1.5
    N = P / cos(th)
    nx, ny = gx - N * sin(th), gy + N * cos(th)
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({f(nx)},{f(ny)}) -- ({f(nx)},{f(gy)});\n"
    s += f"\\draw[vecV] ({f(gx)},{f(gy)}) -- ({f(gx)},{f(gy - P)});\n"
    s += f"\\node[legV,anchor=west] at ({f(gx + 0.1)},{f(gy - P + 0.25)}) {{$\\vec{{P}}$}};\n"
    s += f"\\draw[vecV] ({f(gx)},{f(gy)}) -- ({f(nx)},{f(ny)});\n"
    s += f"\\node[legV,anchor=south east] at ({f(nx - 0.02)},{f(ny + 0.02)}) {{$\\vec{{N}}$}};\n"
    s += f"\\draw[vecN,line width=1.4pt] ({f(gx)},{f(gy)}) -- ({f(nx)},{f(gy)});\n"
    s += f"\\node[legN,anchor=north east,align=right] at ({f(nx - 0.05)},{f(gy - 0.1)}) {{$\\vec{{P}} + \\vec{{N}}$ :\\\\vers le centre}};\n"
    s += f"\\node[legG,anchor=north] at ({f(L * cos(th) / 2)},-0.15) {{coupe du virage ; le centre est à gauche}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_releve_cor"] = _releve()


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 7, question 6 : l'astronaute (modélisé par un point) au décollage ; échelle 1 cm pour 785 N
P7 = 80 * 9.81
A7 = 1.3e7 / 7.8e5 - 9.81
R7 = 80 * (9.81 + A7)
FIGURES["ex7_astronaute_cor"] = ("\\begin{tikzpicture}\n"
    + "\\node[pt] at (0,0) {}; \\node[leg,anchor=east] at (-0.15,0) {$G$};\n"
    + vecteur(0, 0, 90, R7 / P7 * 1.2, r"$\vec{R}$ siège : $1{,}3 \times 10^{3}$ N", style="vecV", leg="legV", cote=-1, ecart=0.25)
    .replace("\\node[legV]", "\\node[legV,anchor=west]")
    + vecteur(0, 0, -90, 1.2, r"$\vec{P}$ : $785$ N", style="vecV", leg="legV", cote=1, ecart=0.25)
    .replace("\\node[legV]", "\\node[legV,anchor=west]")
    + "\\draw[vecN] (-1.6,0.2) -- (-1.6,1.3); \\node[legN,anchor=east] at (-1.7,0.75) {$\\vec{a}$};\n"
    + "\\node[legG,anchor=north] at (0,-1.45) {même échelle pour les deux forces : $R \\approx 1{,}7\\,P$};\n"
    + "\\end{tikzpicture}")


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé (sans les forces demandées)
FIGURES["en3_curling"] = (r"""\begin{tikzpicture}
\fill[otNavy!8] (-2.6,-0.2) rectangle (2.8,0);
\draw[sol] (-2.6,0) -- (2.8,0);
\node[legG,anchor=north east] at (2.8,-0.25) {glace};
\filldraw[draw=otInk!70,fill=otRule!70,line width=0.8pt,rounded corners=4pt] (-0.75,0) rectangle (0.75,0.6);
\filldraw[solide] (-0.2,0.6) rectangle (0.2,0.85);
\draw[vecN] (1.0,1.2) -- (2.2,1.2); \node[legN,anchor=west] at (2.25,1.2) {sens du mouvement};
\node[leg,anchor=east] at (-0.9,0.7) {pierre, $m = 19$ kg};
\end{tikzpicture}""")

FIGURES["en4_ascenseur"] = (r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.9pt] (-1.3,0) rectangle (1.3,3.2);
\draw[otInk!60,line width=0.6pt] (0,3.2) -- (0,3.9);
\node[legG,anchor=west] at (0.1,3.7) {câble};
\filldraw[draw=otInk!70,fill=otRule!70,line width=0.6pt] (-0.5,0) rectangle (0.5,0.14);
\node[legG,anchor=north] at (0,-0.08) {pèse-personne};
\filldraw[solide] (-0.25,0.14) rectangle (0.25,1.55);
\filldraw[solide] (0,1.82) circle (0.25);
\node[leg,anchor=east] at (-1.45,1.0) {personne, $60$ kg};
\draw[vecN] (1.75,1.0) -- (1.75,2.3); \node[legN,anchor=west] at (1.85,1.65) {montée};
\end{tikzpicture}""")

FIGURES["en9_virage"] = (r"""\begin{tikzpicture}
\fill[otRule!45] (100:2.25) arc[start angle=100,end angle=10,radius=2.25] -- (10:2.85) arc[start angle=10,end angle=100,radius=2.85] -- cycle;
\draw[otInk!60,line width=0.6pt] (100:2.25) arc[start angle=100,end angle=10,radius=2.25];
\draw[otInk!60,line width=0.6pt] (100:2.85) arc[start angle=100,end angle=10,radius=2.85];
\fill[otInk] (0,0) circle (1.6pt); \node[legG,anchor=north] at (0,-0.1) {centre du virage};
\draw[otMuted,line width=0.5pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (0.06,0.06) -- ({2.5*cos(55)-0.08},{2.5*sin(55)-0.08});
\node[legG,anchor=south east] at ({1.25*cos(55)-0.08},{1.25*sin(55)+0.05}) {$R = 50$ m};
\filldraw[draw=otNavy,fill=otNavy!25,line width=0.7pt,rotate around={55:({2.55*cos(55)},{2.55*sin(55)})}] ({2.55*cos(55)-0.13},{2.55*sin(55)-0.26}) rectangle ({2.55*cos(55)+0.13},{2.55*sin(55)+0.26});
\draw[vecN] ({2.55*cos(30)},{2.55*sin(30)}) -- ({2.55*cos(30)-0.9*sin(30)},{2.55*sin(30)+0.9*cos(30)});
\node[legG,anchor=north,align=center] at (1.3,-0.55) {vue de dessus ; virage plat parcouru à $72$ km/h\\(la flèche bleue indique le sens de parcours)};
\end{tikzpicture}""")
