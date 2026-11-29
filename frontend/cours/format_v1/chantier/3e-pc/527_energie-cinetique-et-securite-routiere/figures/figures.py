# -*- coding: utf-8 -*-
"""Figures de la notion « Énergie cinétique et sécurité routière » (Troisième, physique-chimie, niveau brevet).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : Ec = ½ m v² recalculée pour chaque valeur affichée ; distances de réaction d_R = v × t_R et de freinage
d_F = v² / (2a) (a = 7 m/s² sur route sèche, 5 m/s² sur route mouillée), à l'échelle sur les schémas de route ;
courbe Ec(t) d'un freinage à décélération constante (Ec ∝ (1 − t/T)²). Valeurs relues par verif_527.py.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  rappel/.style={otMuted,line width=0.45pt},
  axe/.style={otInk!70,line width=0.6pt,-{Stealth[length=2mm]}},
  courbe/.style={otNavy,line width=1.2pt},
  flN/.style={otNavy,line width=1.0pt,-{Stealth[length=2.3mm]}},
  cote/.style={otInk!60,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  conv/.style={draw=otNavy,line width=0.9pt,fill=otNavy!6,rounded corners=2pt,minimum height=0.85cm,minimum width=1.6cm,leg,font=\otRegular\fontsize{10}{12}\selectfont},
  reserv/.style={draw=otOrange!80!black,line width=0.9pt,fill=otOrange!8,rounded corners=8pt,minimum height=0.85cm,minimum width=1.4cm,leg},
  flE/.style={line width=2.2pt,-{Stealth[length=3mm,width=3.2mm]}},
  num/.style={circle,draw,inner sep=0.8pt,minimum size=0.42cm,font=\otRegular\fontsize{8.5}{10}\selectfont},
}
"""

FIGURES = {}
COUL_E = {"électrique": "blue!65!black", "lumineuse": "yellow!70!orange", "thermique": "red!70!black",
          "cinétique": "green!50!black", "chimique": "violet!70!black", "de position": "brown!70!black"}
COUL_T = dict(COUL_E, lumineuse="orange!85!black")
A_SEC, A_MOUILLE, T_R = 7.0, 5.0, 1.0       # décélérations (m/s²), temps de réaction (s)


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def ec(m, v):
    return 0.5 * m * v * v


def kmh(v):
    return v / 3.6


def d_freinage(v, a=A_SEC):
    return v * v / (2 * a)


def diagramme(conv, entree, sorties, x0=0.0, y0=0.0, numeros=None, valeurs=None, reservoir=None, nom="C"):
    """Diagramme de conversion : [réservoir] → énergie reçue → (convertisseur) → énergies cédées.
    Les flèches s'accrochent aux bords du convertisseur ; étiquettes au-dessus des flèches ou au bout.
    numeros : énoncé à compléter (numéros à la place des noms) ; valeurs : textes chiffrés (J, %)."""
    s = ""
    xc = x0 + (4.7 if reservoir else 2.9)
    s += f"\\node[conv] ({nom}) at ({xc:.2f},{y0:.2f}) {{{conv}}};\n"
    if reservoir:
        s += f"\\node[reserv] ({nom}R) at ({x0 + 0.7:.2f},{y0:.2f}) {{{reservoir}}};\n"
        depart = f"({nom}R.east)"
    else:
        depart = f"($({nom}.west)+(-2.0,0)$)"
    col = COUL_E.get(entree, "otInk")
    s += f"\\draw[flE,{col}] {depart} -- ({nom}.west);\n"
    milieu = f"({nom}.west)+(-1.0,0)" if not reservoir else f"({nom}R.east)!0.5!({nom}.west)"
    if numeros:
        s += f"\\node[legN,num,anchor=south] at ($ {milieu}+(0,0.14) $) {{{numeros[0]}}};\n"
    else:
        s += f"\\node[leg,anchor=south,text={COUL_T.get(entree, 'otInk')}] at ($ {milieu}+(0,0.12) $) {{énergie\\\\{entree}}};\n"
    if valeurs:
        s += f"\\node[leg,anchor=north] at ($ {milieu}+(0,-0.14) $) {{{valeurs[0]}}};\n"
    n = len(sorties)
    for i, (forme, utile) in enumerate(sorties):
        dy = (0.8 - 1.6 * i if valeurs else 0.65 - 1.3 * i) if n == 2 else 0.0
        col = COUL_E.get(forme, "otInk")
        s += f"\\draw[flE,{col}] ($({nom}.east)+(0,{dy * 0.35:.3f})$) -- ($({nom}.east)+(0.55,{dy:.3f})$) -- ($({nom}.east)+(1.45,{dy:.3f})$);\n"
        bout = f"($({nom}.east)+(1.5,{dy:.3f})$)"
        if numeros:
            s += f"\\node[legN,num,anchor=west] at {bout} {{{numeros[i + 1]}}};\n"
        else:
            suffixe = ("\\\\(utile)" if utile else "\\\\(perdue)") if n > 1 else ""
            val = f"\\\\{valeurs[i + 1]}" if valeurs else ""
            s += f"\\node[leg,anchor=west,text={COUL_T.get(forme, 'otInk')}] at {bout} {{énergie\\\\{forme}{suffixe}{val}}};\n"
    return s

# ====================================================================== véhicules et personnages (formes pleines)
def voiture(x, y, s=1.0, col="red!55", sens=1):
    """Voiture vue de profil, roues posées sur y ; longueur 4,25 s ; sens = 1 avance vers la droite."""
    X = lambda u: x + sens * s * (u - 2.125)
    Y = lambda v: y + s * v
    pts = [(0, 0.35), (0, 0.85), (0.2, 0.98), (1.1, 1.02), (1.55, 1.5), (2.85, 1.5), (3.35, 1.02), (4.05, 0.92), (4.25, 0.7), (4.25, 0.35)]
    s_ = f"\\filldraw[fill={col},draw=otInk!75,line width=0.7pt,rounded corners={4 * s:.1f}pt] " + " -- ".join(f"({X(u):.3f},{Y(v):.3f})" for u, v in pts) + " -- cycle;\n"
    for vit in ([(1.62, 1.08), (1.78, 1.42), (2.12, 1.42), (2.12, 1.08)], [(2.28, 1.08), (2.28, 1.42), (2.78, 1.42), (3.1, 1.08)]):
        s_ += "\\filldraw[fill=cyan!15,draw=otInk!70,line width=0.5pt] " + " -- ".join(f"({X(u):.3f},{Y(v):.3f})" for u, v in vit) + " -- cycle;\n"
    for u in (0.95, 3.3):
        s_ += f"\\filldraw[fill=otInk!80,draw=otInk!90] ({X(u):.3f},{Y(0.33):.3f}) circle ({0.32 * s:.3f});\n\\fill[otInk!25] ({X(u):.3f},{Y(0.33):.3f}) circle ({0.13 * s:.3f});\n"
    s_ += f"\\fill[yellow!70] ({X(4.15):.3f},{Y(0.72):.3f}) circle ({0.06 * s:.3f});\n"
    return s_


def bus(x, y, s=1.0, sens=1):
    X = lambda u: x + sens * s * (u - 3.0)
    Y = lambda v: y + s * v
    s_ = f"\\filldraw[fill=yellow!70!orange,draw=otInk!75,line width=0.7pt,rounded corners={3 * s:.1f}pt] ({X(0):.3f},{Y(0.3):.3f}) rectangle ({X(6.0):.3f},{Y(2.0):.3f});\n"
    for k in range(5):
        u0 = 0.35 + 1.05 * k
        s_ += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.5pt] ({X(u0):.3f},{Y(1.15):.3f}) rectangle ({X(u0 + 0.85):.3f},{Y(1.8):.3f});\n"
    s_ += f"\\filldraw[fill=cyan!15,draw=otInk!60,line width=0.5pt] ({X(5.6):.3f},{Y(0.9):.3f}) rectangle ({X(5.95):.3f},{Y(1.8):.3f});\n"
    s_ += f"\\fill[otInk!75] ({X(0.2):.3f},{Y(0.82):.3f}) rectangle ({X(5.8):.3f},{Y(0.88):.3f});\n"
    s_ += f"\\fill[otInk!60,rounded corners=1pt] ({X(5.25):.3f},{Y(0.32):.3f}) rectangle ({X(5.55):.3f},{Y(0.75):.3f});\n"
    s_ += f"\\fill[yellow!60] ({X(5.88):.3f},{Y(0.45):.3f}) rectangle ({X(6.0):.3f},{Y(0.6):.3f});\n"
    for u in (1.1, 4.9):
        s_ += f"\\filldraw[fill=otInk!80,draw=otInk!90] ({X(u):.3f},{Y(0.33):.3f}) circle ({0.33 * s:.3f});\n\\fill[otInk!25] ({X(u):.3f},{Y(0.33):.3f}) circle ({0.13 * s:.3f});\n"
    return s_


PEAU = "orange!30!white"


def genou(hanche, pied, l=0.5):
    """Position du genou (vers l'avant) pour une cuisse et un tibia de longueur l."""
    dx, dy = pied[0] - hanche[0], pied[1] - hanche[1]
    d = min(math.hypot(dx, dy), 2 * l - 1e-3)
    h = math.sqrt(l * l - (d / 2) ** 2)
    mx, my = hanche[0] + dx / 2, hanche[1] + dy / 2
    nx, ny = -dy / math.hypot(dx, dy), dx / math.hypot(dx, dy)
    if nx < 0:
        nx, ny = -nx, -ny
    return mx + h * nx, my + h * ny


def cone(x, y, h=0.55):
    """Cône de chantier posé sur y (socle, corps orange, bande blanche réfléchissante)."""
    b, t = 0.15, 0.035
    lg = lambda z: b + (t - b) * z / h
    s_ = f"\\fill[otOrange!90!black] ({x - 0.22:.3f},{y:.3f}) rectangle ({x + 0.22:.3f},{y + 0.06:.3f});\n"
    s_ += f"\\fill[otOrange] ({x - b:.3f},{y + 0.06:.3f}) -- ({x - t:.3f},{y + h:.3f}) -- ({x + t:.3f},{y + h:.3f}) -- ({x + b:.3f},{y + 0.06:.3f}) -- cycle;\n"
    z1, z2 = 0.3 * h, 0.5 * h
    s_ += f"\\fill[white] ({x - lg(z1):.3f},{y + z1:.3f}) -- ({x - lg(z2):.3f},{y + z2:.3f}) -- ({x + lg(z2):.3f},{y + z2:.3f}) -- ({x + lg(z1):.3f},{y + z1:.3f}) -- cycle;\n"
    return s_


def velo(x, y, s=1.0, col_cadre="otNavy", col_haut="green!50!black!70", electrique=False):
    """Vélo et cycliste vus de profil, roues posées sur y (avance vers la droite)."""
    X = lambda u: x + s * u
    Y = lambda v: y + s * v
    r = 0.42
    s_ = ""
    for u in (0.0, 1.6):
        s_ += f"\\draw[otInk!85,line width={1.6 * s:.2f}pt] ({X(u):.3f},{Y(r):.3f}) circle ({r * s:.3f});\n\\fill[otInk!60] ({X(u):.3f},{Y(r):.3f}) circle ({0.04 * s:.3f});\n"
    pedale, selle, guidon = (0.7, 0.42), (0.55, 1.15), (1.38, 1.2)
    s_ += (f"\\draw[{col_cadre},line width={2.0 * s:.2f}pt,line join=round] ({X(0):.3f},{Y(r):.3f}) -- ({X(pedale[0]):.3f},{Y(pedale[1]):.3f}) -- ({X(1.3):.3f},{Y(1.0):.3f}) -- ({X(selle[0] + 0.05):.3f},{Y(1.0):.3f}) -- ({X(0):.3f},{Y(r):.3f});\n"
           f"\\draw[{col_cadre},line width={2.0 * s:.2f}pt] ({X(pedale[0]):.3f},{Y(pedale[1]):.3f}) -- ({X(selle[0]):.3f},{Y(selle[1] - 0.05):.3f});\n"
           f"\\draw[{col_cadre},line width={2.0 * s:.2f}pt] ({X(1.6):.3f},{Y(r):.3f}) -- ({X(guidon[0]):.3f},{Y(guidon[1]):.3f});\n")
    if electrique:
        s_ += f"\\fill[otInk!70,rounded corners=1pt] ({X(0.7):.3f},{Y(0.82):.3f}) rectangle ({X(1.1):.3f},{Y(0.98):.3f});\n"
    s_ += f"\\fill[black] ({X(selle[0] - 0.12):.3f},{Y(selle[1] - 0.04):.3f}) rectangle ({X(selle[0] + 0.12):.3f},{Y(selle[1] + 0.03):.3f});\n"
    s_ += f"\\draw[otInk!85,line width={1.6 * s:.2f}pt,line cap=round] ({X(guidon[0]):.3f},{Y(guidon[1]):.3f}) -- ({X(guidon[0] + 0.12):.3f},{Y(guidon[1] + 0.05):.3f});\n"
    # cycliste : deux jambes (genou calculé, cuisse et tibia de même longueur), pédalier, buste penché, bras, tête et casque
    hanche, epaule, tete = (selle[0] + 0.02, selle[1] + 0.08), (1.05, 1.82), (1.18, 2.05)
    pied_av, pied_ar = (pedale[0] + 0.17, pedale[1] + 0.02), (pedale[0] - 0.17, pedale[1] - 0.02)
    jambe = lambda pied, coul: (f"\\draw[{coul},line width={3.6 * s:.2f}pt,line cap=round,line join=round] ({X(hanche[0]):.3f},{Y(hanche[1]):.3f}) -- "
                                f"({X(genou(hanche, pied)[0]):.3f},{Y(genou(hanche, pied)[1]):.3f}) -- ({X(pied[0]):.3f},{Y(pied[1]):.3f});\n")
    s_ = jambe(pied_ar, "blue!30!black") + s_
    s_ += f"\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.5pt] ({X(pedale[0]):.3f},{Y(pedale[1]):.3f}) circle ({0.09 * s:.3f});\n"
    s_ += f"\\draw[otInk!80,line width={1.4 * s:.2f}pt] ({X(pied_ar[0]):.3f},{Y(pied_ar[1]):.3f}) -- ({X(pied_av[0]):.3f},{Y(pied_av[1]):.3f});\n"
    s_ += jambe(pied_av, "blue!45!black")
    s_ += f"\\draw[{col_haut},line width={6.0 * s:.2f}pt,line cap=round] ({X(hanche[0]):.3f},{Y(hanche[1] + 0.05):.3f}) -- ({X(epaule[0]):.3f},{Y(epaule[1]):.3f});\n"
    s_ += f"\\draw[{col_haut},line width={2.6 * s:.2f}pt,line cap=round] ({X(epaule[0]):.3f},{Y(epaule[1] - 0.02):.3f}) -- ({X(guidon[0] + 0.08):.3f},{Y(guidon[1] + 0.05):.3f});\n"
    s_ += f"\\fill[{PEAU}] ({X(tete[0]):.3f},{Y(tete[1]):.3f}) circle ({0.14 * s:.3f});\n"
    s_ += f"\\fill[red!60] ({X(tete[0] - 0.16):.3f},{Y(tete[1] + 0.02):.3f}) arc[start angle=180,end angle=0,radius={0.16 * s:.3f}] -- cycle;\n"
    return s_


def moto(x, y, s=1.0, col="red!60"):
    """Moto routière et pilote vus de profil, roues posées sur y (avance vers la droite)."""
    X = lambda u: x + s * u
    Y = lambda v: y + s * v
    P = lambda pts: " -- ".join(f"({X(u):.3f},{Y(v):.3f})" for u, v in pts)
    w = lambda e: f"{e * s:.2f}pt"
    s_ = ""
    # bras oscillant, pot d'échappement, bloc moteur
    s_ += f"\\draw[otInk!70,line width={w(3.2)},line cap=round] {P([(0.0, 0.4), (0.78, 0.55)])};\n"
    s_ += f"\\draw[otInk!45,line width={w(3.4)},line cap=round,line join=round] {P([(0.95, 0.36), (0.45, 0.33), (0.12, 0.55)])};\n"
    s_ += f"\\filldraw[fill=otInk!45,draw=otInk!60,line width=0.4pt,rounded corners=1.5pt] {P([(0.02, 0.5), (0.3, 0.46), (0.36, 0.62), (0.08, 0.68)])} -- cycle;\n"
    s_ += f"\\filldraw[fill=otInk!65,draw=otInk!80,line width=0.5pt,rounded corners=2pt] {P([(0.68, 0.36), (1.18, 0.36), (1.25, 0.78), (0.72, 0.82)])} -- cycle;\n"
    # roues : pneu, jante, disque de frein avant
    for u in (0.0, 1.75):
        s_ += (f"\\filldraw[fill=otInk!85,draw=otInk!95] ({X(u):.3f},{Y(0.4):.3f}) circle ({0.4 * s:.3f});\n"
               f"\\fill[otInk!35] ({X(u):.3f},{Y(0.4):.3f}) circle ({0.27 * s:.3f});\n\\fill[otInk!75] ({X(u):.3f},{Y(0.4):.3f}) circle ({0.07 * s:.3f});\n")
    s_ += f"\\draw[otInk!60,line width={w(1.0)}] ({X(1.75):.3f},{Y(0.4):.3f}) circle ({0.17 * s:.3f});\n"
    # garde-boue avant, fourche, guidon, phare
    s_ += f"\\draw[{col},line width={w(2.4)}] ({X(1.39):.3f},{Y(0.62):.3f}) arc[start angle=150,end angle=55,radius={0.44 * s:.3f}];\n"
    s_ += f"\\draw[otInk!55,line width={w(2.6)},line cap=round] {P([(1.75, 0.4), (1.5, 1.18)])};\n"
    s_ += f"\\draw[otInk!85,line width={w(1.8)},line cap=round] {P([(1.48, 1.22), (1.34, 1.3)])};\n"
    s_ += f"\\fill[yellow!60,draw=otInk!60,line width=0.4pt] ({X(1.62):.3f},{Y(1.02):.3f}) ellipse ({0.06 * s:.3f} and {0.09 * s:.3f});\n"
    # carénage arrière, réservoir, selle
    s_ += f"\\filldraw[fill={col},draw=otInk!70,line width=0.5pt,rounded corners=2pt] {P([(-0.08, 0.98), (0.4, 1.0), (0.62, 0.86), (0.2, 0.8)])} -- cycle;\n"
    s_ += f"\\filldraw[fill={col},draw=otInk!70,line width=0.5pt,rounded corners=3pt] {P([(0.92, 0.84), (0.98, 1.08), (1.22, 1.2), (1.5, 1.12), (1.55, 0.92), (1.25, 0.8)])} -- cycle;\n"
    s_ += f"\\fill[black,rounded corners=2pt] {P([(0.3, 0.98), (0.95, 0.98), (0.98, 1.08), (0.4, 1.1)])} -- cycle;\n"
    # pilote : jambe (botte sur le repose-pied), buste penché, bras vers le guidon, casque à visière
    hanche, epaule = (0.7, 1.16), (1.05, 1.66)
    pied = (0.9, 0.6)
    gx, gy = genou(hanche, pied, 0.4)
    s_ += f"\\draw[blue!40!black,line width={w(4.6)},line cap=round,line join=round] {P([hanche, (gx, gy), pied])};\n"
    s_ += f"\\fill[black,rounded corners=1pt] {P([(pied[0] - 0.07, pied[1] - 0.06), (pied[0] + 0.12, pied[1] - 0.06), (pied[0] + 0.1, pied[1] + 0.05), (pied[0] - 0.05, pied[1] + 0.06)])} -- cycle;\n"
    s_ += f"\\draw[otInk!80,line width={w(7.5)},line cap=round] {P([hanche, epaule])};\n"
    s_ += f"\\draw[otInk!80,line width={w(2.8)},line cap=round,line join=round] {P([(epaule[0], epaule[1] - 0.04), (1.26, 1.44), (1.43, 1.27)])};\n"
    s_ += f"\\filldraw[fill={col},draw=otInk!80,line width=0.6pt] ({X(1.14):.3f},{Y(1.9):.3f}) circle ({0.18 * s:.3f});\n"
    s_ += f"\\fill[otInk!80,rounded corners=1pt] {P([(1.17, 1.84), (1.31, 1.86), (1.3, 1.98), (1.17, 1.98)])} -- cycle;\n"
    return s_


def panneau(x, y, n, r=0.42, sol=None):
    """Panneau de limitation de vitesse : disque blanc à bord rouge, poteau jusqu'au sol (y - 1,1 par défaut)."""
    sol = y - 1.1 if sol is None else sol
    taille = (12 if len(str(n)) < 3 else 9.5) * r / 0.42
    return (f"\\fill[otInk!50] ({x - 0.03:.3f},{sol:.3f}) rectangle ({x + 0.03:.3f},{y - r:.3f});\n"
            f"\\filldraw[fill=white,draw=red!75!black,line width={3.2 * r / 0.42:.2f}pt] ({x:.3f},{y:.3f}) circle ({r - 0.04:.3f});\n"
            f"\\node[font=\\otRegular\\bfseries\\fontsize{{{taille:.1f}}}{{{taille + 1:.1f}}}\\selectfont,inner sep=0pt] at ({x:.3f},{y:.3f}) {{{n}}};\n")


def route(x0, x1, y=0.0, largeur=0.5):
    s_ = f"\\fill[otInk!20] ({x0:.3f},{y - largeur:.3f}) rectangle ({x1:.3f},{y:.3f});\n"
    s_ += f"\\draw[white,line width=1.2pt,dash pattern=on 6pt off 5pt] ({x0:.3f},{y - largeur / 2:.3f}) -- ({x1:.3f},{y - largeur / 2:.3f});\n"
    return s_


def graphe(xmax, ymax, kx, ky, xpas, ypas, xlab, ylab, fmtx=None, fmty=None):
    L, H = xmax * kx, ymax * ky
    s = f"\\draw[axe] (0,0) -- ({L + 0.35:.2f},0);\n\\draw[axe] (0,0) -- (0,{H + 0.35:.2f});\n"
    n = 0
    while n * xpas <= xmax + 1e-9:
        v = n * xpas
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * kx:.3f},0.06) -- ({v * kx:.3f},-0.06);\n\\node[leg,anchor=north] at ({v * kx:.3f},-0.08) {{${(fmtx or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    n = 1
    while n * ypas <= ymax + 1e-9:
        v = n * ypas
        s += f"\\draw[otInk!70,line width=0.5pt] (0.06,{v * ky:.3f}) -- (-0.06,{v * ky:.3f});\n\\node[leg,anchor=east] at (-0.08,{v * ky:.3f}) {{${(fmty or (lambda z: f'{z:g}'))(v)}$}};\n"
        n += 1
    s += f"\\node[leg,anchor=west] at ({L + 0.4:.2f},0) {{{xlab}}};\n\\node[leg,anchor=south] at (0,{H + 0.4:.2f}) {{{ylab}}};\n"
    return s


# ====================================================================== cours 1 : Ec en fonction de v (voiture de 1 000 kg)
M_C = 1000


def ec_v(points=((50, "50 km/h"), (100, "100 km/h")), m=M_C, vmax=32, ymax=500, kx=0.18, ky=0.0075, ypas=100, xpas=5):
    s = graphe(vmax, ymax, kx, ky, xpas, ypas, "$v$ (m/s)", "$E_c$ (kJ)")
    pts = [(v / 4, ec(m, v / 4) / 1000) for v in range(0, 4 * vmax + 1)]
    s += "\\draw[courbe] " + " -- ".join(f"({v * kx:.3f},{e * ky:.3f})" for v, e in pts if e <= ymax) + ";\n"
    for vk, lab in points:
        v = kmh(vk)
        e = ec(m, v) / 1000
        s += f"\\draw[rappel,dashed] ({v * kx:.3f},0) -- ({v * kx:.3f},{e * ky:.3f}) -- (0,{e * ky:.3f});\n\\fill[red!70!black] ({v * kx:.3f},{e * ky:.3f}) circle (0.06);\n"
        s += f"\\node[legR,anchor=south east,align=right] at ({v * kx - 0.05:.3f},{e * ky + 0.05:.3f}) {{{lab} :\\\\${fr(e, 0 if e >= 20 else 1)}$ kJ}};\n"
    return s


FIGURES["c_ec_v"] = tikz(ec_v(), "\\node[legG,anchor=north] at (2.9,-0.6) {voiture de $1\\,000$ kg :\\\\vitesse doublée, énergie cinétique $\\times 4$};\n")


# ====================================================================== cours 2 : le freinage convertit l'énergie cinétique
FIGURES["c_freinage"] = tikz(diagramme("freins", "cinétique", [("thermique", True)], reservoir="voiture"),
                             "\\node[legG,anchor=north] at (4.45,-0.75) {les disques de frein chauffent :\\\\l’énergie cinétique devient thermique};\n")


# ====================================================================== cours 3 : distance de réaction et distance de freinage (schéma de route)
def arret(v_kmh, a=A_SEC, t_r=T_R, k=0.09, symboles=False):
    """Route vue de côté, à l'échelle : voiture au moment où l'obstacle est vu (avant en x = 0),
    même voiture estompée à l'arrêt, cône juste après ; barres grise (réaction) et rouge (freinage)."""
    v = kmh(v_kmh)
    dr, dfr = v * t_r, d_freinage(v, a)
    xr, xf = dr * k, (dr + dfr) * k
    lg = 4.25 * 0.3
    s = route(-1.5, xf + 0.95)
    s += voiture(-lg / 2, 0.02, 0.3, "red!55")
    s += "\\begin{scope}[opacity=0.35]\n" + voiture(xf - lg / 2, 0.02, 0.3, "red!55") + "\\end{scope}\n"
    s += cone(xf + 0.5, 0.02)
    s += f"\\node[legG,anchor=south] at ({-lg / 2:.3f},0.6) {{le conducteur\\\\voit l’obstacle}};\n"
    s += f"\\node[legG,anchor=south] at ({xf - lg / 2:.3f},0.6) {{la voiture\\\\s’arrête}};\n"
    yb = -0.8
    s += f"\\fill[otInk!40] (0,{yb - 0.12:.3f}) rectangle ({xr:.3f},{yb + 0.12:.3f});\n\\fill[red!60] ({xr:.3f},{yb - 0.12:.3f}) rectangle ({xf:.3f},{yb + 0.12:.3f});\n"
    for x in (0.0, xr, xf):
        s += f"\\draw[otInk!60,line width=0.5pt] ({x:.3f},0.0) -- ({x:.3f},{yb - 0.2:.3f});\n"
    if symboles:
        s += f"\\node[leg,anchor=north] at ({xr / 2:.3f},{yb - 0.22:.3f}) {{$d_R$}};\n\\node[legR,anchor=north] at ({(xr + xf) / 2:.3f},{yb - 0.22:.3f}) {{$d_F$}};\n"
        yc = yb - 0.85
        s += f"\\draw[cote] (0,{yc:.3f}) -- ({xf:.3f},{yc:.3f});\n\\node[legN,anchor=north] at ({xf / 2:.3f},{yc - 0.05:.3f}) {{$d_A$}};\n"
    else:
        s += f"\\node[leg,anchor=north] at ({xr / 2:.3f},{yb - 0.22:.3f}) {{distance\\\\de réaction}};\n"
        s += f"\\node[legR,anchor=north] at ({(xr + xf) / 2:.3f},{yb - 0.22:.3f}) {{distance\\\\de freinage}};\n"
        yc = yb - 1.3
        s += f"\\draw[cote] (0,{yc:.3f}) -- ({xf:.3f},{yc:.3f});\n\\node[legN,anchor=north] at ({xf / 2:.3f},{yc - 0.05:.3f}) {{distance d’arrêt}};\n"
    return s


FIGURES["c_arret"] = tikz(arret(90))


# ====================================================================== cours 4 : distances d'arrêt à 50, 90 et 130 km/h (route sèche)
VITESSES_C = (50, 90, 130)


def barres_arret(vitesses, a=A_SEC, k=0.045, titre="route sèche", detail=False):
    s = ""
    for i, vk in enumerate(vitesses):
        v = kmh(vk)
        dr, dfr = v * T_R, d_freinage(v, a)
        y = -0.75 * i
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{${vk}$ km/h}};\n"
        s += f"\\fill[otInk!40] (0,{y - 0.2:.2f}) rectangle ({dr * k:.3f},{y + 0.2:.2f});\n\\fill[red!60] ({dr * k:.3f},{y - 0.2:.2f}) rectangle ({(dr + dfr) * k:.3f},{y + 0.2:.2f});\n"
        txt = f"${fr(dr, 0)} + {fr(dfr, 0)} = {fr(dr + dfr, 0)}$ m" if detail else f"${fr(dr + dfr, 0)}$ m"
        s += f"\\node[{'legV' if detail else 'leg'},anchor=west] at ({(dr + dfr) * k + 0.1:.3f},{y:.2f}) {{{txt}}};\n"
    yl = -0.75 * len(vitesses) + 0.15
    s += f"\\fill[otInk!40] (0,{yl - 0.08:.2f}) rectangle (0.3,{yl + 0.12:.2f});\n\\node[leg,anchor=west] at (0.35,{yl + 0.02:.2f}) {{réaction ($1$ s)}};\n"
    s += f"\\fill[red!60] (3.0,{yl - 0.08:.2f}) rectangle (3.3,{yl + 0.12:.2f});\n\\node[leg,anchor=west] at (3.35,{yl + 0.02:.2f}) {{freinage ({titre})}};\n"
    return s


FIGURES["c_vitesses"] = tikz(barres_arret(VITESSES_C))


# ====================================================================== cours 5 : route sèche ou mouillée, à 90 km/h
def pluie_barres():
    v = kmh(90)
    dr = v * T_R
    s = "\\node[legG,anchor=south] at (2.3,0.35) {à $90$ km/h, temps de réaction $1$ s};\n"
    for i, (nom, a) in enumerate((("route sèche", A_SEC), ("route mouillée", A_MOUILLE))):
        y = -0.75 * i
        da = dr + d_freinage(v, a)
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n"
        s += f"\\fill[otInk!40] (0,{y - 0.2:.2f}) rectangle ({dr * 0.05:.3f},{y + 0.2:.2f});\n\\fill[red!60] ({dr * 0.05:.3f},{y - 0.2:.2f}) rectangle ({da * 0.05:.3f},{y + 0.2:.2f});\n"
        s += f"\\node[leg,anchor=west] at ({da * 0.05 + 0.1:.3f},{y:.2f}) {{${fr(da, 0)}$ m}};\n"
    s += "\\fill[otInk!40] (0,-1.43) rectangle (0.3,-1.23);\n\\node[leg,anchor=west] at (0.35,-1.33) {réaction};\n"
    s += "\\fill[red!60] (2.4,-1.43) rectangle (2.7,-1.23);\n\\node[leg,anchor=west] at (2.75,-1.33) {freinage};\n"
    return s


FIGURES["c_pluie"] = tikz(pluie_barres())


# ====================================================================== exercice 1 : le cycliste (choisir la formule)
M1, V1 = 80, 10.0


def cycliste1(cor=False):
    s = "\\fill[otInk!20] (-0.8,-0.1) rectangle (3.4,0);\n" + velo(0.2, 0.0, 1.0)
    s += "\\draw[flN] (2.4,1.4) -- (3.3,1.4);\n\\node[legN,anchor=south] at (2.85,1.45) {$v = 10$ m/s};\n"
    s += "\\node[leg,anchor=west] at (3.5,0.6) {cycliste et vélo :\\\\$m = 80$ kg};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.8,-0.25) {$E_c = \\dfrac{1}{2} \\times 80 \\times 10^2 = 4\\,000$ J};\n"
    return tikz(s)


FIGURES["en1_cycliste"] = cycliste1()
FIGURES["ex1_cor"] = cycliste1(cor=True)


# ====================================================================== exercice 2 : le ballon de football
M2, V2 = 0.43, 25.0


def ballon(x, y, r=0.35):
    """Ballon de football : pentagone central, coutures et pentagones du bord (coupés par le contour)."""
    a = 0.32 * r
    pent = lambda cx, cy, rot: " -- ".join(f"({cx + a * math.cos(math.radians(rot + 72 * j)):.3f},{cy + a * math.sin(math.radians(rot + 72 * j)):.3f})" for j in range(5)) + " -- cycle"
    s = f"\\fill[white] ({x:.3f},{y:.3f}) circle ({r:.3f});\n\\begin{{scope}}\n\\clip ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    s += f"\\fill[otInk!85] {pent(x, y, 90)};\n"
    for kk in range(5):
        t = math.radians(90 + 72 * kk)
        cx, cy = x + 0.98 * r * math.cos(t), y + 0.98 * r * math.sin(t)
        s += f"\\fill[otInk!85] {pent(cx, cy, 90 + 72 * kk + 180)};\n"
        s += f"\\draw[otInk!70,line width=0.5pt] ({x + a * math.cos(t):.3f},{y + a * math.sin(t):.3f}) -- ({x + 0.66 * r * math.cos(t):.3f},{y + 0.66 * r * math.sin(t):.3f});\n"
    s += f"\\end{{scope}}\n\\draw[otInk!85,line width=0.8pt] ({x:.3f},{y:.3f}) circle ({r:.3f});\n"
    return s


def ballon2(cor=False):
    s = "\\fill[green!45!black!30] (-1.6,-0.62) rectangle (4.6,-0.45);\n" + ballon(0, 0)
    for kk in range(3):
        s += f"\\draw[otInk!40,line width=0.8pt,line cap=round] ({-0.5 - 0.25 * kk:.2f},{0.15 - 0.15 * kk:.2f}) -- ({-1.1 - 0.25 * kk:.2f},{0.15 - 0.15 * kk:.2f});\n"
    s += "\\draw[flN] (0.55,0) -- (2.25,0);\n\\node[legN,anchor=south] at (1.4,0.08) {$v = 25$ m/s};\n"
    s += "\\node[leg,anchor=west] at (2.5,0) {masse : $430$ g};\n"
    if cor:
        s += "\\node[legV,anchor=north west] at (-1.6,-0.75) {$E_c = 0{,}5 \\times 0{,}43 \\times 25^2 \\approx 134$ J};\n"
    return tikz(s)


FIGURES["en2_ballon"] = ballon2()
FIGURES["ex2_cor"] = ballon2(cor=True)


# ====================================================================== exercice 3 : panneaux de limitation
V3 = (50, 90, 130)
M3 = 1200


def panneaux3(cor=False):
    s = "\\fill[otInk!30] (-0.7,0.08) rectangle (4.7,0.12);\n"
    for i, n in enumerate(V3):
        x = 2.0 * i
        s += panneau(x, 1.2, n, sol=0.12)
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},0.0) {{${fr(kmh(n), 1)}$ m/s}};\n"
    return tikz(s)


FIGURES["en3_panneaux"] = panneaux3()
FIGURES["ex3_cor"] = panneaux3(cor=True)


# ====================================================================== exercice 4 : le scooter, de 30 à 50 km/h
M4 = 150
courbe4 = "\\draw[courbe] " + " -- ".join(f"({v / 4 * 0.4:.3f},{ec(M4, v / 4) / 1000 * 0.15:.3f})" for v in range(0, 65)) + ";\n"
FIGURES["en4_scooter"] = tikz(graphe(16, 20, 0.4, 0.15, 2, 5, "$v$ (m/s)", "$E_c$ (kJ)") + courbe4 +
                              "\\node[legG,anchor=north west] at (0.3,2.9) {scooter et conducteur : $150$ kg};\n")
FIGURES["ex4_cor"] = tikz(ec_v(points=((30, "30 km/h"), (50, "50 km/h")), m=M4, vmax=16, ymax=20, kx=0.4, ky=0.15, ypas=5, xpas=2))


# ====================================================================== exercice 5 : graphique Ec(t) d'un freinage
M5, EC5, T5 = 1000, 300.0, 4.0        # kg, kJ, s


def freinage5(cor=False):
    kx, ky = 1.4, 0.009
    s = graphe(5, 300, kx, ky, 1, 50, "$t$ (s)", "$E_c$ (kJ)")
    pts = [(t / 20, EC5 * (1 - t / 20 / T5) ** 2) for t in range(0, int(T5 * 20) + 1)]
    s += "\\draw[courbe] " + " -- ".join(f"({t * kx:.3f},{e * ky:.3f})" for t, e in pts) + f" -- ({5 * kx:.3f},0);\n"
    if cor:
        s += f"\\node[legV,anchor=south west,align=left] at ({1.8 * kx:.3f},{150 * ky:.3f}) {{l’énergie cinétique diminue :\\\\elle devient thermique (freins)}};\n"
        s += f"\\fill[red!70!black] ({T5 * kx:.3f},0) circle (0.06);\n\\node[legR,anchor=south] at ({T5 * kx:.3f},0.12) {{arrêt}};\n"
        e2 = EC5 * (1 - 2 / T5) ** 2
        s += f"\\draw[rappel,dashed] ({2 * kx:.3f},0) -- ({2 * kx:.3f},{e2 * ky:.3f}) -- (0,{e2 * ky:.3f});\n\\fill[red!70!black] ({2 * kx:.3f},{e2 * ky:.3f}) circle (0.06);\n"
        s += f"\\node[legR,anchor=south west] at ({2 * kx + 0.06:.3f},{e2 * ky + 0.04:.3f}) {{${fr(e2, 0)}$ kJ}};\n"
    return tikz(s)


FIGURES["en5_graphe"] = freinage5()
FIGURES["ex5_cor"] = freinage5(cor=True)


# ====================================================================== exercice 6 : le temps de réaction (téléphone)
V6 = 25.0


def reaction6(cor=False):
    k = 0.1
    lg = 4.25 * 0.3
    s = route(-1.5, 5.8)
    s += voiture(-lg / 2, 0.02, 0.3, "blue!45")
    s += "\\node[legG,anchor=south west] at (-1.5,0.62) {voiture à $90$ km/h, soit $25$ m/s};\n"
    for i, (t, lab, col) in enumerate(((1.0, "attentif ($1$ s)", "otInk!45"), (2.0, "au téléphone ($2$ s)", "red!55"))):
        y = -0.85 - 0.6 * i
        d = V6 * t
        s += f"\\fill[{col}] (0,{y - 0.12:.2f}) rectangle ({d * k:.3f},{y + 0.12:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{lab}}};\n"
        if cor:
            s += f"\\node[legV,anchor=west] at ({d * k + 0.1:.3f},{y:.2f}) {{${fr(d, 0)}$ m}};\n"
    s += "\\draw[otInk!60,line width=0.5pt] (0,0) -- (0,-1.65);\n"
    return tikz(s)


FIGURES["en6_reaction"] = reaction6()
FIGURES["ex6_cor"] = reaction6(cor=True)


# ====================================================================== exercice 7 : distances d'arrêt
FIGURES["en7_arret"] = tikz(arret(90, symboles=True))
FIGURES["ex7_cor"] = tikz(barres_arret(VITESSES_C, k=0.035, detail=True))


# ====================================================================== exercice 8 : le vélo à assistance électrique
M8 = 85


def velo8(cor=False):
    s = "\\fill[otInk!20] (-0.8,-0.1) rectangle (4.6,0);\n" + velo(0.2, 0.0, 1.0, col_cadre="teal!70!black", col_haut="otOrange!80", electrique=True)
    s += panneau(3.8, 1.6, 25, r=0.38, sol=0.0)
    s += "\\node[leg,anchor=north] at (1.9,-0.15) {vélo électrique et cycliste : $85$ kg};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.8,-0.7) {$25$ km/h : $E_c \\approx 2\\,050$ J ; "
              "$45$ km/h : $E_c \\approx 6\\,640$ J\\\\soit plus de $3$ fois plus d’énergie cinétique};\n")
    return tikz(s)


FIGURES["en8_velo"] = velo8()
FIGURES["ex8_cor"] = velo8(cor=True)


# ====================================================================== exercice 9 : la météorite (étoile filante)
M9, V9 = 10.0, 15000.0
ETOILES = ((0.3, 2.3), (0.8, 1.6), (1.4, 2.45), (2.6, 2.2), (3.1, 2.5), (4.2, 2.3), (4.8, 1.9), (0.5, 0.95),
           (2.2, 1.05), (4.6, 1.2), (1.8, 1.75), (3.9, 1.65), (2.9, 0.85), (1.1, 0.7))


def meteorite9(cor=False):
    s = "\\fill[blue!30!black] (0,0) rectangle (5.2,2.7);\n"
    for ex, ey in ETOILES:
        s += f"\\fill[white] ({ex:.2f},{ey:.2f}) circle (0.022);\n"
    s += "\\fill[cyan!40!blue!70!black] (0,0) -- (0,0.42) .. controls (1.7,0.62) and (3.5,0.62) .. (5.2,0.42) -- (5.2,0) -- cycle;\n"
    s += "\\fill[green!30!black] (0,0) -- (0,0.32) .. controls (1.7,0.52) and (3.5,0.52) .. (5.2,0.32) -- (5.2,0) -- cycle;\n"
    hx, hy = 3.7, 1.15
    tx, ty = 1.0, 2.45
    nx, ny = -(ty - hy), tx - hx
    n = math.hypot(nx, ny)
    for larg, coul, op in ((0.3, "otOrange", 0.35), (0.18, "yellow!80!orange", 0.6), (0.07, "white", 0.9)):
        s += (f"\\fill[{coul},opacity={op}] ({hx + larg * nx / n:.3f},{hy + larg * ny / n:.3f}) -- ({tx:.3f},{ty:.3f}) -- "
              f"({hx - larg * nx / n:.3f},{hy - larg * ny / n:.3f}) -- cycle;\n")
    s += f"\\fill[otOrange,opacity=0.4] ({hx},{hy}) circle (0.34);\n\\fill[yellow!70,opacity=0.8] ({hx},{hy}) circle (0.2);\n\\fill[white] ({hx},{hy}) circle (0.1);\n"
    s += f"\\draw[otMuted,line width=0.5pt] ({hx + 0.36:.2f},{hy + 0.05:.2f}) -- (5.35,1.5);\n"
    s += "\\node[leg,anchor=west,align=left] at (5.35,1.5) {météorite\\\\$m = 10$ kg\\\\$v = 15$ km/s};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (0,-0.12) {freinée par l’air, elle chauffe et brille :\\\\"
              "énergie cinétique $\\to$ thermique et lumineuse};\n")
    return tikz(s)


FIGURES["en9_meteorite"] = meteorite9()
FIGURES["ex9_cor"] = meteorite9(cor=True)


# ====================================================================== exercice 10 : le car scolaire sous la pluie
M10, V10, OBST10 = 12000, 20.0, 55.0


def car10(cor=False):
    k = 0.085
    dr = V10 * T_R
    xo = OBST10 * k
    s = route(-2.0, xo + 0.9)
    s += bus(-0.9, 0.02, 0.3)
    for i in range(14):
        px, py = -1.85 + 0.5 * i, 0.95 + 0.16 * ((i * 5) % 3)
        s += f"\\draw[cyan!60!blue,line width=0.6pt,line cap=round] ({px:.2f},{py:.2f}) -- ({px - 0.06:.2f},{py - 0.2:.2f});\n"
    s += "\\node[legG,anchor=south west] at (-2.0,1.45) {car à $72$ km/h, soit $20$ m/s, sous la pluie};\n"
    s += cone(xo + 0.22, 0.02)
    s += f"\\draw[otInk!60,line width=0.5pt] (0,0) -- (0,-0.95);\n\\draw[otInk!60,line width=0.5pt] ({xo:.3f},0) -- ({xo:.3f},-0.95);\n"
    s += f"\\draw[cote] (0,-0.8) -- ({xo:.3f},-0.8);\n\\node[leg,anchor=north] at ({xo / 2:.3f},-0.85) {{obstacle à ${fr(OBST10, 0)}$ m}};\n"
    if cor:
        for i, (a, lab) in enumerate(((A_SEC, "sèche"), (A_MOUILLE, "mouillée"))):
            y = -1.65 - 0.55 * i
            da = dr + d_freinage(V10, a)
            s += f"\\fill[otInk!40] (0,{y - 0.12:.2f}) rectangle ({dr * k:.3f},{y + 0.12:.2f});\n\\fill[red!60] ({dr * k:.3f},{y - 0.12:.2f}) rectangle ({da * k:.3f},{y + 0.12:.2f});\n"
            s += f"\\node[legV,anchor=east] at (-0.1,{y:.2f}) {{{lab} : ${fr(da, 0)}$ m}};\n"
        s += f"\\draw[red!70!black,line width=0.8pt,dashed] ({xo:.3f},-0.95) -- ({xo:.3f},-2.45);\n"
    return tikz(s)


FIGURES["en10_car"] = car10()
FIGURES["ex10_cor"] = car10(cor=True)


# ====================================================================== exercice 11 : le crash-test
M11, V11_KMH = 1200, 64


def crash11(cor=False):
    s = "\\fill[otInk!20] (-2.6,-0.1) rectangle (2.6,0);\n"
    s += "\\fill[otInk!55] (1.6,0) rectangle (2.3,1.9);\n\\fill[yellow!70] (1.6,0.2) rectangle (1.66,1.7);\n"
    s += voiture(0.3, 0.0, 0.55, "otNavy!45")
    s += "\\draw[flN] (-2.3,1.3) -- (-1.3,1.3);\n\\node[legN,anchor=south] at (-1.8,1.35) {$64$ km/h};\n"
    s += "\\node[leg,anchor=south] at (1.95,1.95) {mur};\n\\node[leg,anchor=north] at (0.3,-0.15) {voiture de $1\\,200$ kg};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-2.6,-0.65) {$E_c \\approx 1{,}9 \\times 10^{5}$ J absorbés par la déformation de l’avant :\\\\comme une chute d’environ $16$ m de haut};\n"
    return tikz(s)


FIGURES["en11_crash"] = crash11()
FIGURES["ex11_cor"] = crash11(cor=True)


# ====================================================================== exercice 12 : la moto
M12 = 250


def moto12(cor=False):
    s = "\\fill[otInk!20] (-0.8,-0.1) rectangle (4.8,0);\n" + moto(0.3, 0.0, 1.0)
    s += panneau(4.0, 1.6, 80, r=0.38, sol=0.0)
    s += "\\node[leg,anchor=north] at (1.2,-0.15) {moto et pilote : $250$ kg};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.8,-0.65) {$90$ km/h : $78\\,125$ J ; $80$ km/h : environ $61\\,700$ J ;\\\\$21\\ \\%$ d’énergie cinétique en moins};\n"
    return tikz(s)


FIGURES["en12_moto"] = moto12()
FIGURES["ex12_cor"] = moto12(cor=True)
