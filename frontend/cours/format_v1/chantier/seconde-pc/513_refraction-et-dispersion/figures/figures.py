# -*- coding: utf-8 -*-
"""Figures de la notion « Réfraction et dispersion » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur :
- angles mesurés à partir de la normale ; chaque rayon réfracté est tracé avec l’angle donné par n1 sin i1 = n2 sin i2,
  chaque rayon réfléchi avec r = i1 ;
- prisme et goutte : réfraction vectorielle exacte à chaque face, indice du verre (ou de l’eau) fonction de λ (loi de Cauchy),
  couleurs calculées à partir de λ ;
- le poisson : point de la surface calculé pour que le rayon fasse respecter la loi de la réfraction ;
- les schémas d’énoncé ne portent jamais la réponse. verif_513.py relit ces données.
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legR/.style={leg,text=red!70!black},
  legB/.style={leg,text=blue!65!black},
  legP/.style={leg,text=violet!75!black},
  legO/.style={leg,text=otOrange!80!black},
  ray/.style={red!75!black,line width=1.1pt},
  rayF/.style={red!75!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  rayR/.style={red!75!black!60,line width=0.9pt,dash pattern=on 3pt off 1.5pt,-{Stealth[length=2.2mm]}},
  normale/.style={otInk!60,line width=0.6pt,dash pattern=on 3pt off 2pt},
  arc/.style={otInk!70,line width=0.6pt},
  cote/.style={otInk!75,line width=0.6pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}},
  rappel/.style={otMuted,line width=0.45pt,dash pattern=on 1.5pt off 1.5pt},
  fleche/.style={otInk!75,line width=1.0pt,-{Stealth[length=2.4mm]}},
}
"""

FIGURES = {}
C_LUM = 3.00e8
N_AIR, N_EAU, N_VERRE, N_PLEXI, N_DIAMANT = 1.00, 1.33, 1.50, 1.50, 2.42


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def lab(x, y, texte, st="leg", ancre="west"):
    return f"\\node[{st},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{texte}}};\n"


def pt(x, y, col="otInk", r=0.05):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({r});\n"


def refr(n1, n2, i1):
    """Angle de réfraction (degrés) ou None s’il n’existe pas."""
    s = n1 * sin(radians(i1)) / n2
    return None if s > 1 else degrees(asin(s))


# ====================================================================== couleurs (λ en nm)
def rgb(l):
    if l < 380 or l > 800:
        return (0, 0, 0)
    if l < 440:
        r, g, b = -(l - 440) / 60, 0.0, 1.0
    elif l < 490:
        r, g, b = 0.0, (l - 440) / 50, 1.0
    elif l < 510:
        r, g, b = 0.0, 1.0, -(l - 510) / 20
    elif l < 580:
        r, g, b = (l - 510) / 70, 1.0, 0.0
    elif l < 645:
        r, g, b = 1.0, -(l - 645) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 0.35 + 0.65 * (l - 380) / 40 if l < 420 else (1.0 if l <= 700 else 0.35 + 0.65 * (800 - l) / 100)
    return tuple(int(round(255 * (c * f) ** 0.8)) for c in (r, g, b))


def col(l):
    r, g, b = rgb(l)
    return f"{{rgb,255:red,{r};green,{g};blue,{b}}}"


A_FLINT, B_FLINT = 1.70, 1.3e4                 # loi de Cauchy n = A + B / λ² (λ en nm), verre flint très dispersif


def n_flint(l):
    return A_FLINT + B_FLINT / l ** 2


A_EAU_C, B_EAU_C = 1.3239, 3.3e3                # eau : n ≈ 1,331 (rouge, 700 nm) ; 1,343 (violet, 400 nm)


def n_eau(l):
    return A_EAU_C + B_EAU_C / l ** 2


# ====================================================================== dioptre plan (interface horizontale y = 0)
def milieu(x1, x2, y1, y2, fond):
    return f"\\fill[{fond}] ({x1:.2f},{y1:.2f}) rectangle ({x2:.2f},{y2:.2f});\n"


def rayon_vers(x0, y0, x1, y1, style="ray", fleche_milieu=True):
    """Rayon de (x0, y0) à (x1, y1), flèche au milieu."""
    if not fleche_milieu:
        return f"\\draw[{style}] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});\n"
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    return (f"\\draw[{style}F] ({x0:.3f},{y0:.3f}) -- ({xm:.3f},{ym:.3f});\n" if style == "ray" else f"\\draw[{style},-{{Stealth[length=2.4mm]}}] ({x0:.3f},{y0:.3f}) -- ({xm:.3f},{ym:.3f});\n") + \
        f"\\draw[{style}] ({xm:.3f},{ym:.3f}) -- ({x1:.3f},{y1:.3f});\n"


def angle_arc(a_deb, a_fin, r, texte, rl=None, st="leg"):
    """Arc de cercle centré sur O entre deux directions (degrés, sens trigonométrique), étiquette à mi-angle."""
    rl = rl or r + 0.32
    am = radians((a_deb + a_fin) / 2)
    return (f"\\draw[arc] ({r * cos(radians(a_deb)):.3f},{r * sin(radians(a_deb)):.3f}) arc[start angle={a_deb:.2f},end angle={a_fin:.2f},radius={r:.2f}];\n"
            + lab(rl * cos(am), rl * sin(am), texte, st, "center"))


def dioptre(n1, n2, i1, nom1, nom2, fond2="otSky!25", fond1="white", L=2.6, reflechi=True, refracte=True, angles=True,
            incident=True, noms_angles=("$i_1$", "$r$", "$i_2$"), valeurs=False, haut_gauche=True, normale=True):
    s = milieu(-3.2, 3.2, -2.4, 0, fond2) + (milieu(-3.2, 3.2, 0, 2.4, fond1) if fond1 != "white" else "")
    s += "\\draw[otInk!70,line width=0.8pt] (-3.2,0) -- (3.2,0);\n"
    if normale:
        s += "\\draw[normale] (0,-2.3) -- (0,2.3);\n"
    a = radians(i1)
    if incident:
        s += rayon_vers(-L * sin(a), L * cos(a), 0, 0)
    if reflechi:
        s += f"\\draw[rayR] (0,0) -- ({0.8 * L * sin(a):.3f},{0.8 * L * cos(a):.3f});\n"
    i2 = refr(n1, n2, i1)
    if refracte and i2 is not None:
        b = radians(i2)
        s += f"\\draw[rayF] (0,0) -- ({L * sin(b):.3f},{-L * cos(b):.3f});\n"
    if angles and incident:
        s += angle_arc(90, 90 + i1, 0.8, noms_angles[0], rl=1.15)
        lignes = [f"{noms_angles[0]} $= {fr(i1, 0)}°$"]
        if reflechi:
            s += angle_arc(90 - i1, 90, 0.65, noms_angles[1], rl=1.0)
            lignes.append(f"{noms_angles[1]} $= {fr(i1, 0)}°$")
        if refracte and i2 is not None:
            s += angle_arc(270, 270 + i2, 0.8, noms_angles[2], rl=1.15)
            lignes.append(f"{noms_angles[2]} $= {fr(i2, 1)}°$")
        if valeurs:
            s += lab(-3.1, -0.2, "\\\\".join(lignes), "legR", "north west")
    s += lab(3.1, 2.25, nom1, "legN", "north east") + lab(-3.1, -2.25, nom2, "legN", "south west")
    return s


# ====================================================================== cours : lois de Snell-Descartes
I1_C = 50
I2_C = refr(N_AIR, N_EAU, I1_C)


def lois_cours():
    s = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N_EAU, I1_C, "air ($n_1 = 1{,}00$)", "eau ($n_2 = 1{,}33$)", valeurs=True)
    a, b = radians(I1_C), radians(I2_C)
    s += lab(-2.6 * sin(a) - 0.08, 2.6 * cos(a), "incident", "legR", "east") + lab(2.08 * sin(a) + 0.1, 2.08 * cos(a), "réfléchi", "legR", "west")
    s += lab(2.6 * sin(b) + 0.1, -2.6 * cos(b), "réfracté", "legR", "west")
    s += lab(-0.08, 2.3, "normale", "legG", "north east") + lab(-0.1, -0.08, "I", "leg", "north east")
    return s + "\\end{tikzpicture}"


FIGURES["c_lois"] = lois_cours()


# ====================================================================== cours : droite sin i2 = f(sin i1)
I1_MES_C = [10, 20, 30, 40, 50, 60, 70, 80]


def droite(points, n2, k=5.0, titre_droite=None, avec_droite=True):
    s = ""
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        s += f"\\draw[otInk!13,line width=0.35pt] ({v * k:.2f},0) -- ({v * k:.2f},{k:.2f});\n\\draw[otInk!13,line width=0.35pt] (0,{v * k:.2f}) -- ({k:.2f},{v * k:.2f});\n"
        s += lab(v * k, -0.08, f"${fr(v)}$", "legG", "north") + lab(-0.08, v * k, f"${fr(v)}$", "legG", "east")
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({k + 0.35:.2f},0);\n\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{k + 0.35:.2f});\n"
    s += lab(k + 0.35, -0.5, "$\\sin i_1$", "leg", "north east") + lab(0, k + 0.42, "$\\sin i_2$", "leg", "south")
    if avec_droite:
        s += f"\\draw[otOrange!85!black,line width=1.0pt] (0,0) -- ({k:.2f},{k / n2:.3f});\n"
    for x, y in points:
        s += f"\\draw[otNavy,line width=1.0pt] ({x * k - 0.08:.3f},{y * k - 0.08:.3f}) -- ({x * k + 0.08:.3f},{y * k + 0.08:.3f}) ({x * k - 0.08:.3f},{y * k + 0.08:.3f}) -- ({x * k + 0.08:.3f},{y * k - 0.08:.3f});\n"
    if titre_droite:
        s += lab(k + 0.1, k / n2, titre_droite, "legO", "west")
    return s


def droite_cours():
    pts = [(sin(radians(i)), sin(radians(refr(N_AIR, N_EAU, i)))) for i in I1_MES_C]
    s = "\\begin{tikzpicture}\n" + droite(pts, N_EAU)
    s += lab(-0.6, -1.0, "air vers eau : points alignés sur une droite\\\\passant par l’origine, de pente $\\approx 0{,}75$", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_droite"] = droite_cours()


# ====================================================================== prisme (réfraction vectorielle exacte)
def unit(x, y):
    L = sqrt(x * x + y * y)
    return x / L, y / L


def refr_vec(d, nrm, n1, n2):
    """d : direction incidente ; nrm : normale unitaire tournée vers le milieu d’incidence."""
    eta = n1 / n2
    ci = -(d[0] * nrm[0] + d[1] * nrm[1])
    k = 1 - eta ** 2 * (1 - ci ** 2)
    if k < 0:
        return None
    a = eta * ci - sqrt(k)
    return unit(eta * d[0] + a * nrm[0], eta * d[1] + a * nrm[1])


def inter(p, d, a, b):
    """Intersection de la demi-droite p + t d avec la droite (a, b)."""
    ex, ey = b[0] - a[0], b[1] - a[1]
    den = d[0] * (-ey) - d[1] * (-ex)
    t = ((a[0] - p[0]) * (-ey) - (a[1] - p[1]) * (-ex)) / den
    return p[0] + t * d[0], p[1] + t * d[1]


PB, PC, PD = (0.0, 0.0), (3.0, 0.0), (1.5, 1.5 * sqrt(3))
N_GAUCHE = (-sqrt(3) / 2, 0.5)                  # normale sortante de la face gauche
N_DROITE = (sqrt(3) / 2, 0.5)
I_PRISME = 61.0                                  # angle d’incidence sur la face gauche (degrés)
LAMBDAS = [700, 650, 590, 530, 470, 410]


def trajet_prisme(l, entree=(0.75, 0.75 * sqrt(3)), longueur_sortie=3.2):
    n = n_flint(l)
    ang = -30 + I_PRISME                         # la normale rentrante est à −30°
    d = (cos(radians(ang)), sin(radians(ang)))
    t1 = refr_vec(d, N_GAUCHE, 1.0, n)
    p2 = inter(entree, t1, PD, PC)
    t2 = refr_vec(t1, (-N_DROITE[0], -N_DROITE[1]), n, 1.0)
    p3 = (p2[0] + longueur_sortie * t2[0], p2[1] + longueur_sortie * t2[1])
    return d, t1, p2, t2, p3


def prisme(couleurs=True, incident_seul=False, normale_entree=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otSky!15,draw=otInk!70,line width=0.7pt] {PB} -- {PD} -- {PC} -- cycle;\n".replace("(", "(").replace(")", ")")
    e = (0.75, 0.75 * sqrt(3))
    d, *_ = trajet_prisme(600)
    a0 = (e[0] - 2.4 * d[0], e[1] - 2.4 * d[1])
    s += f"\\draw[otInk!80,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({a0[0]:.3f},{a0[1]:.3f}) -- ({(a0[0] + e[0]) / 2:.3f},{(a0[1] + e[1]) / 2:.3f});\n"
    s += f"\\draw[otInk!80,line width=1.6pt] ({(a0[0] + e[0]) / 2:.3f},{(a0[1] + e[1]) / 2:.3f}) -- ({e[0]:.3f},{e[1]:.3f});\n"
    s += lab(a0[0] - 0.05, a0[1], "lumière\\\\blanche", "leg", "east")
    if normale_entree:
        s += f"\\draw[normale] ({e[0] - 1.0 * N_GAUCHE[0]:.3f},{e[1] - 1.0 * N_GAUCHE[1]:.3f}) -- ({e[0] + 1.2 * N_GAUCHE[0]:.3f},{e[1] + 1.2 * N_GAUCHE[1]:.3f});\n"
    if not incident_seul:
        for l in LAMBDAS:
            d, t1, p2, t2, p3 = trajet_prisme(l)
            c = col(l) if couleurs else "otInk!70"
            s += f"\\draw[draw={c},line width=0.9pt] ({e[0]:.3f},{e[1]:.3f}) -- ({p2[0]:.3f},{p2[1]:.3f}) -- ({p3[0]:.3f},{p3[1]:.3f});\n"
        _, _, _, _, ph = trajet_prisme(700)
        _, _, _, _, pb = trajet_prisme(410)
        s += lab(ph[0] + 0.1, ph[1] + 0.05, "rouge", "legR", "west") + lab(pb[0] + 0.1, pb[1] - 0.05, "violet", "legP", "west")
    s += lab(1.5, -0.12, "prisme de verre", "legG", "north")
    return s + "\\end{tikzpicture}"


FIGURES["c_prisme"] = prisme()


def indice_cours():
    s = "\\begin{tikzpicture}\n"
    kx, ky, n0 = 0.016, 40.0, 1.72                # cm par nm ; cm par unité d’indice ; indice au bas de l’axe
    for l in range(400, 801, 100):
        s += f"\\draw[otInk!13,line width=0.35pt] ({(l - 400) * kx:.3f},0) -- ({(l - 400) * kx:.3f},{0.07 * ky:.3f});\n" + lab((l - 400) * kx, -0.08, f"${l}$", "legG", "north")
    for v in (1.73, 1.75, 1.77, 1.79):
        y = (v - n0) * ky
        s += f"\\draw[otInk!13,line width=0.35pt] (0,{y:.3f}) -- ({400 * kx:.3f},{y:.3f});\n" + lab(-0.08, y, f"${fr(v, 2)}$", "legG", "east")
    s += f"\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- ({400 * kx + 0.35:.3f},0);\n\\draw[otInk!70,line width=0.7pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{0.07 * ky + 0.35:.3f});\n"
    pts = " ".join(f"({(l - 400) * kx:.3f},{(n_flint(l) - n0) * ky:.3f})" for l in range(400, 801, 10))
    s += f"\\draw[otNavy,line width=1.3pt] plot coordinates {{{pts}}};\n"
    s += lab(400 * kx + 0.35, -0.5, "$\\lambda$ (nm)", "leg", "north east") + lab(0, 0.07 * ky + 0.42, "indice $n$ du verre", "leg", "south west")
    s += lab(-0.6, -1.0, "l’indice diminue quand la longueur d’onde augmente :\\\\le violet est plus dévié que le rouge", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["c_indice"] = indice_cours()


# ====================================================================== exercice 1 : miroir
I_MIROIR = 35


def miroir(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!80,line width=1.6pt] (-3.0,0) -- (3.0,0);\n"
    x = -2.9
    while x < 3.0:
        s += f"\\draw[otInk!45,line width=0.4pt] ({x:.2f},0) -- ({x - 0.15:.2f},-0.15);\n"
        x += 0.25
    s += "\\draw[normale] (0,0) -- (0,2.4);\n"
    a = radians(I_MIROIR)
    s += rayon_vers(-2.6 * sin(a), 2.6 * cos(a), 0, 0)
    s += angle_arc(90, 90 + I_MIROIR, 0.8, "$i$", rl=1.15)
    if cor:
        s += rayon_vers(0, 0, 2.6 * sin(a), 2.6 * cos(a))
        s += angle_arc(90 - I_MIROIR, 90, 0.8, "$r$", rl=1.15)
        s += lab(2.6 * sin(a) + 0.1, 2.6 * cos(a), f"$r = i = {I_MIROIR}°$", "legR", "west")
    s += lab(-0.08, -0.2, "I", "leg", "north east") + lab(3.0, -0.25, "miroir plan", "legG", "north east")
    return s + "\\end{tikzpicture}"


MIROIRS_PERISCOPE = ((-0.5, 4.1, 0.5, 3.1), (-0.5, 0.9, 0.5, -0.1))


def periscope():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.8pt] (-0.5,0.9) -- (-0.5,3.3) (0.5,0.7) -- (0.5,3.1);\n"
    for (x1, y1, x2, y2) in MIROIRS_PERISCOPE:
        s += f"\\draw[otInk!85,line width=1.8pt] ({x1:.2f},{y1:.2f}) -- ({x2:.2f},{y2:.2f});\n"
    s += "\\draw[rayF] (-2.2,3.6) -- (-1.0,3.6);\n\\draw[ray] (-1.0,3.6) -- (0,3.6);\n"
    s += "\\draw[rayF] (0,3.6) -- (0,1.8);\n\\draw[ray] (0,1.8) -- (0,0.4);\n"
    s += "\\draw[rayF] (0,0.4) -- (1.4,0.4);\n\\draw[ray] (1.4,0.4) -- (2.2,0.4);\n"
    s += lab(-0.9, 3.75, "lumière venant\\\\de l’objet", "legR", "south east") + lab(2.25, 0.4, "œil", "leg", "west")
    s += lab(0.65, 3.6, "miroir à $45°$", "legG", "west") + lab(-0.65, 0.4, "miroir à $45°$", "legG", "east")
    s += lab(0.65, 2.0, "chaque miroir\\\\dévie la lumière\\\\de $90°$", "legP", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en1_miroir"] = miroir()
FIGURES["ex1_cor"] = miroir(cor=True)
FIGURES["ex1_cor2"] = periscope()


# ====================================================================== exercice 2 : vocabulaire (air → verre)
I1_2 = 45
I2_2 = refr(N_AIR, N_VERRE, I1_2)


def ex2(cor=False):
    s = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N_VERRE, I1_2, "air", "verre", fond2="otInk!10", angles=cor,
                                           noms_angles=("$i_1$", "$r$", "$i_2$"), valeurs=False)
    a, b = radians(I1_2), radians(I2_2)
    s += lab(-2.6 * sin(a) - 0.08, 2.6 * cos(a), "1", "legN", "east") + lab(0.8 * 2.6 * sin(a) + 0.1, 0.8 * 2.6 * cos(a), "2", "legN", "west")
    s += lab(2.6 * sin(b) + 0.1, -2.6 * cos(b), "3", "legN", "west") + lab(0.1, 2.3, "4", "legN", "north west") + lab(-0.1, -0.08, "I", "leg", "north east")
    if cor:
        s += lab(1.65, -0.25, "1 : incident\\\\2 : réfléchi\\\\3 : réfracté\\\\4 : normale", "legP", "north west")
        s += lab(-3.1, -0.2, f"$i_1 = r = {I1_2}°$\\\\$i_2 = {fr(I2_2)}°$", "legR", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en2_vocabulaire"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : indice et vitesse
MILIEUX3 = [("eau", N_EAU), ("verre", N_VERRE), ("diamant", N_DIAMANT)]


def ex3(cor=False):
    s = "\\begin{tikzpicture}\n"
    if not cor:
        for k, (nom, n) in enumerate(MILIEUX3):
            x = 2.6 * k
            s += f"\\filldraw[fill=otSky!{15 + 15 * k},draw=otInk!60,line width=0.6pt,rounded corners=3pt] ({x:.2f},0) rectangle ({x + 2.0:.2f},1.0);\n"
            s += lab(x + 1.0, 0.5, f"{nom}\\\\$n = {fr(n, 2)}$", "leg", "center")
        s += lab(0, -0.15, "dans le vide : $c = 3{,}00 \\times 10^{8}$ m/s", "legG", "north west")
    else:
        k = 2.2                                  # cm pour 10^8 m/s
        rangs = [("vide", 1.0)] + MILIEUX3
        for j, (nom, n) in enumerate(rangs):
            y = -0.55 * j
            v = C_LUM / n / 1e8
            s += f"\\fill[otOrange!35] (0,{y:.2f}) rectangle ({v * k:.3f},{y + 0.38:.2f});\n\\draw[otOrange!80!black,line width=0.5pt] (0,{y:.2f}) rectangle ({v * k:.3f},{y + 0.38:.2f});\n"
            s += lab(-0.1, y + 0.19, nom, "leg", "east") + lab(v * k + 0.1, y + 0.19, f"${fr(v, 2)} \\times 10^{{8}}$ m/s", "leg", "west")
        s += lab(-1.4, -2.35, "plus l’indice est grand, plus la lumière est lente", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en3_indices"] = ex3()
FIGURES["ex3_cor"] = ex3(cor=True)


# ====================================================================== exercice 4 : air → eau
I1_4 = 40
I2_4 = refr(N_AIR, N_EAU, I1_4)
FIGURES["en4_eau"] = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N_EAU, I1_4, "air ($n_1 = 1{,}00$)", "eau ($n_2 = 1{,}33$)", reflechi=False, refracte=False, valeurs=True) + "\\end{tikzpicture}"
FIGURES["ex4_cor"] = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N_EAU, I1_4, "air ($n_1 = 1{,}00$)", "eau ($n_2 = 1{,}33$)", reflechi=True, refracte=True, valeurs=True) + "\\end{tikzpicture}"


# ====================================================================== exercice 5 : plexiglas
I1_5, I2_5 = 60, 35.3


def ex5(cor=False):
    s = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N_PLEXI, I1_5, "air", "plexiglas", fond2="otInk!10", reflechi=False, refracte=True, valeurs=True)
    if cor:
        s += lab(-3.1, -1.45, f"$n_2 = \\dfrac{{\\sin {I1_5}°}}{{\\sin {fr(I2_5)}°}} \\approx {fr(N_PLEXI, 2)}$", "legP", "west")
    return s + "\\end{tikzpicture}"


FIGURES["en5_plexi"] = ex5()
FIGURES["ex5_cor"] = ex5(cor=True)


# ====================================================================== exercice 6 : eau → air
I1_6 = 30
I2_6 = refr(N_EAU, N_AIR, I1_6)


def ex6(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += milieu(-3.2, 3.2, 0, 2.4, "otSky!25") + "\\draw[otInk!70,line width=0.8pt] (-3.2,0) -- (3.2,0);\n\\draw[normale] (0,-2.3) -- (0,2.3);\n"
    a = radians(I1_6)
    s += rayon_vers(-2.6 * sin(a), 2.6 * cos(a), 0, 0)
    s += angle_arc(90, 90 + I1_6, 0.8, "$i_1$", rl=1.15)
    if cor:
        b = radians(I2_6)
        s += f"\\draw[rayF] (0,0) -- ({2.6 * sin(b):.3f},{-2.6 * cos(b):.3f});\n"
        s += angle_arc(270, 270 + I2_6, 0.8, "$i_2$", rl=1.15)
        s += lab(-3.1, -0.2, f"$i_1 = {I1_6}°$\\\\$i_2 = {fr(I2_6)}°$", "legR", "north west")
        s += lab(-3.1, -0.95, "le rayon s’écarte\\\\de la normale", "legP", "north west")
    s += lab(3.1, 2.25, "eau ($n_1 = 1{,}33$)", "legN", "north east") + lab(-3.1, -2.25, "air ($n_2 = 1{,}00$)", "legN", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["en6_eau_air"] = ex6()
FIGURES["ex6_cor"] = ex6(cor=True)


# ====================================================================== exercice 7 : tester la loi (plexiglas)
MESURES7 = [(10, 6.5), (20, 13.0), (30, 19.5), (40, 25.5), (50, 30.5), (60, 35.5), (70, 39.0)]


def demi_cylindre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!40,line width=0.5pt] (0,0) circle (2.0);\n"
    for a in range(0, 360, 10):
        r1 = 1.85 if a % 30 else 1.75
        s += f"\\draw[otInk!50,line width=0.4pt] ({r1 * cos(radians(a)):.3f},{r1 * sin(radians(a)):.3f}) -- ({2.0 * cos(radians(a)):.3f},{2.0 * sin(radians(a)):.3f});\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt] (-1.5,0) arc[start angle=180,end angle=360,radius=1.5] -- cycle;\n"
    s += "\\draw[normale] (0,-2.2) -- (0,2.2);\n"
    a = radians(40)
    s += rayon_vers(-2.0 * sin(a), 2.0 * cos(a), 0, 0)
    b = radians(25.5)
    s += f"\\draw[rayF] (0,0) -- ({2.0 * sin(b):.3f},{-2.0 * cos(b):.3f});\n"
    s += lab(2.15, 1.3, "disque gradué\\\\en degrés", "legG", "west") + lab(2.15, -0.9, "demi-cylindre\\\\de plexiglas", "legG", "west")
    s += lab(-2.0 * sin(a) - 0.1, 2.0 * cos(a), "laser", "legR", "east")
    if cor:
        xs, ys = 1.5 * sin(b), -1.5 * cos(b)
        ux, uy = sin(b), -cos(b)
        vx, vy = -uy, ux
        q = 0.18
        s += f"\\draw[otInk!80,line width=0.6pt] ({xs - q * ux:.3f},{ys - q * uy:.3f}) -- ({xs - q * ux + q * vx:.3f},{ys - q * uy + q * vy:.3f}) -- ({xs + q * vx:.3f},{ys + q * vy:.3f});\n"
        s += lab(-2.1, -2.35, "le faisceau suit un rayon du demi-cercle :\\\\il arrive perpendiculairement à la face courbe", "legP", "north west")
    return s + "\\end{tikzpicture}"


def ex7_graphe():
    pts = [(sin(radians(i1)), sin(radians(i2))) for i1, i2 in MESURES7]
    s = "\\begin{tikzpicture}\n" + droite(pts, N_PLEXI)
    s += lab(-0.6, -1.0, "droite passant par l’origine :\\\\$\\sin i_2 = 0{,}67 \\sin i_1$", "legG", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en7_mesures"] = demi_cylindre()
FIGURES["ex7_cor"] = ex7_graphe()
FIGURES["ex7_cor2"] = demi_cylindre(cor=True)


# ====================================================================== exercice 8 : prisme
I1_8 = 50
N8 = {"rouge": round(n_flint(700), 3), "violet": round(n_flint(410), 3)}


def ex8_entree():
    s = "\\begin{tikzpicture}\n" + dioptre(N_AIR, N8["violet"], I1_8, "air", "verre", fond2="otSky!15", reflechi=False, refracte=False, valeurs=True)
    a = radians(I1_8)
    for nom, c in (("rouge", "red!75!black"), ("violet", "violet!80!black")):
        i2 = refr(N_AIR, N8[nom], I1_8)
        b = radians(i2)
        s += f"\\draw[{c},line width=0.9pt,-{{Stealth[length=2.2mm]}}] (0,0) -- ({2.6 * sin(b):.3f},{-2.6 * cos(b):.3f});\n"
    s += lab(2.6 * sin(radians(refr(N_AIR, N8["rouge"], I1_8))) + 0.1, -2.6 * cos(radians(refr(N_AIR, N8["rouge"], I1_8))) + 0.15, f"rouge : ${fr(refr(N_AIR, N8['rouge'], I1_8))}°$", "legR", "west")
    s += lab(2.6 * sin(radians(refr(N_AIR, N8["violet"], I1_8))) - 0.1, -2.6 * cos(radians(refr(N_AIR, N8["violet"], I1_8))) - 0.1, f"violet : ${fr(refr(N_AIR, N8['violet'], I1_8))}°$", "legP", "north east")
    s += lab(-3.1, -0.75, "rayons presque\\\\confondus :\\\\écart de $0{,}8°$", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en8_prisme"] = prisme(couleurs=False, incident_seul=True, normale_entree=True)
FIGURES["ex8_cor"] = ex8_entree()
FIGURES["ex8_cor2"] = prisme()


# ====================================================================== exercice 9 : Python
I1_9 = [20, 40, 60, 80]


def ex9(cor=False):
    s = "\\begin{tikzpicture}\n" + milieu(-3.2, 3.2, -2.4, 0, "otSky!25") + "\\draw[otInk!70,line width=0.8pt] (-3.2,0) -- (3.2,0);\n\\draw[normale] (0,-2.3) -- (0,2.3);\n"
    for i1 in I1_9:
        a = radians(i1)
        s += f"\\draw[ray] ({-2.5 * sin(a):.3f},{2.5 * cos(a):.3f}) -- (0,0);\n"
        s += lab(-2.6 * sin(a), 2.6 * cos(a), f"${i1}°$", "legR", "south east" if i1 < 70 else "east")
        if cor:
            b = radians(refr(N_AIR, N_EAU, i1))
            s += f"\\draw[red!75!black,line width=0.9pt] (0,0) -- ({2.3 * sin(b):.3f},{-2.3 * cos(b):.3f});\n"
    if cor:
        s += lab(-3.1, -0.2, "\\\\".join(f"${i1}° \\rightarrow {fr(refr(N_AIR, N_EAU, i1))}°$" for i1 in I1_9), "legR", "north west")
    s += lab(3.1, 2.25, "air", "legN", "north east") + lab(-3.1, -2.25, "eau", "legN", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["en9_python"] = ex9()
FIGURES["ex9_cor"] = ex9(cor=True)


# ====================================================================== exercice 10 : le poisson
POISSON10, OEIL10 = (-0.4, -1.6), (3.0, 1.4)


def point_surface10():
    """Point P de la surface (y = 0) tel que n_eau sin i_eau = n_air sin i_air, trouvé par dichotomie."""
    a, b = POISSON10[0], OEIL10[0]
    for _ in range(80):
        x = (a + b) / 2
        si = (x - POISSON10[0]) / sqrt((x - POISSON10[0]) ** 2 + POISSON10[1] ** 2)
        sr = (OEIL10[0] - x) / sqrt((OEIL10[0] - x) ** 2 + OEIL10[1] ** 2)
        if N_EAU * si > N_AIR * sr:
            b = x
        else:
            a = x
    return x


XP10 = point_surface10()


def poisson(x, y, couleur="otOrange!70", trait="otInk!70"):
    return (f"\\filldraw[fill={couleur},draw={trait},line width=0.5pt] ({x:.2f},{y:.2f}) ellipse (0.35 and 0.15);\n"
            f"\\filldraw[fill={couleur},draw={trait},line width=0.5pt] ({x - 0.32:.2f},{y:.2f}) -- ({x - 0.55:.2f},{y + 0.15:.2f}) -- ({x - 0.55:.2f},{y - 0.15:.2f}) -- cycle;\n")


def ex10(cor=False):
    s = "\\begin{tikzpicture}\n" + milieu(-2.0, 4.2, -2.4, 0, "otSky!25") + "\\draw[otInk!70,line width=0.8pt] (-2.0,0) -- (4.2,0);\n"
    s += poisson(*POISSON10) + lab(POISSON10[0], POISSON10[1] - 0.25, "poisson", "leg", "north")
    s += pt(*OEIL10, col="otInk", r=0.07) + lab(OEIL10[0] + 0.1, OEIL10[1], "œil du\\\\pêcheur", "leg", "west")
    s += lab(4.1, 0.1, "air", "legN", "south east") + lab(4.1, -0.1, "eau", "legN", "north east")
    if cor:
        s += f"\\draw[rayF] {POISSON10} -- ({XP10:.3f},0);\n\\draw[rayF] ({XP10:.3f},0) -- {OEIL10};\n"
        s += f"\\draw[normale] ({XP10:.3f},-1.3) -- ({XP10:.3f},1.3);\n"
        dx, dy = OEIL10[0] - XP10, OEIL10[1]
        t = (POISSON10[0] - XP10) / dx
        yi = t * dy
        s += f"\\draw[rappel] ({XP10:.3f},0) -- ({POISSON10[0]:.3f},{yi:.3f});\n"
        s += poisson(POISSON10[0], yi, couleur="otOrange!25", trait="otInk!35") + lab(POISSON10[0] - 0.6, yi, "image vue\\\\par le pêcheur", "legG", "east")
    return s + "\\end{tikzpicture}"


FIGURES["en10_poisson"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : goutte de pluie
I1_11 = 60
N11 = {"rouge": round(n_eau(700), 3), "violet": round(n_eau(400), 3)}


def goutte(cor=False):
    s = "\\begin{tikzpicture}\n"
    R = 2.0
    s += f"\\filldraw[fill=otSky!20,draw=otNavy!60,line width=0.7pt] (0,0) circle ({R});\n"
    # point d’entrée : normale à 180° + 60° → le rayon horizontal arrive avec i = 60°
    th = radians(180 - I1_11)
    e = (R * cos(th), R * sin(th))
    s += f"\\draw[otInk!80,line width=1.6pt,-{{Stealth[length=2.6mm]}}] ({e[0] - 2.6:.3f},{e[1]:.3f}) -- ({e[0] - 1.2:.3f},{e[1]:.3f});\n\\draw[otInk!80,line width=1.6pt] ({e[0] - 1.2:.3f},{e[1]:.3f}) -- ({e[0]:.3f},{e[1]:.3f});\n"
    s += lab(e[0] - 0.9, e[1] - 0.1, "lumière du Soleil", "leg", "north east")
    s += f"\\draw[normale] ({e[0] + 1.0 * cos(th) * -1:.3f},{e[1] - 1.0 * sin(th):.3f}) -- ({e[0] + 0.9 * cos(th):.3f},{e[1] + 0.9 * sin(th):.3f});\n"
    if cor:
        for nom, c in (("rouge", "red!75!black"), ("violet", "violet!80!black")):
            i2 = refr(N_AIR, N11[nom], I1_11)
            # direction réfractée : on tourne la normale rentrante (vers le centre) de i2 dans le sens de la lumière
            nin = (-cos(th), -sin(th))
            ang = atan2(nin[1], nin[0]) + radians(i2)
            d = (cos(ang), sin(ang))
            # second point d’intersection avec le cercle
            t = -2 * (e[0] * d[0] + e[1] * d[1])
            q = (e[0] + t * d[0], e[1] + t * d[1])
            s += f"\\draw[{c},line width=1.0pt] ({e[0]:.3f},{e[1]:.3f}) -- ({q[0]:.3f},{q[1]:.3f});\n"
        s += lab(0.2, -0.4, f"rouge : $i_2 = {fr(refr(N_AIR, N11['rouge'], I1_11))}°$\\\\violet : $i_2 = {fr(refr(N_AIR, N11['violet'], I1_11))}°$", "leg", "north")
    s += lab(e[0] + 0.3, e[1] + 0.35, f"$i_1 = {I1_11}°$", "leg", "south west")
    s += lab(R * 0.75, R * 0.85, "goutte d’eau", "legN", "south west")
    return s + "\\end{tikzpicture}"


def arc_en_ciel():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (-0.5,0) -- (7.5,0);\n"
    oeil = (1.0, 0.6)
    s += f"\\fill[otNavy] ({oeil[0]:.2f},{oeil[1]:.2f}) circle (0.08);\n" + lab(oeil[0], oeil[1] - 0.12, "observateur", "legN", "north")
    s += "\\filldraw[fill=yellow!60!orange,draw=otOrange!80!black] (-0.2,2.6) circle (0.25);\n" + lab(-0.2, 2.9, "Soleil\\\\(dans le dos)", "legO", "south")
    for ang, c, nom in ((42, "red!75!black", "rouge : $42°$"), (40, "violet!80!black", "violet : $40°$")):
        L = 5.6
        x, y = oeil[0] + L * cos(radians(ang)), oeil[1] + L * sin(radians(ang))
        s += f"\\draw[{c},line width=0.9pt] ({oeil[0]:.2f},{oeil[1]:.2f}) -- ({x:.3f},{y:.3f});\n"
        s += lab(x - 0.1, y + 0.05, nom, "legR", "south east") if ang == 42 else lab(x + 0.12, y - 0.05, nom, "legP", "north west")
    s += f"\\draw[rappel] ({oeil[0]:.2f},{oeil[1]:.2f}) -- (6.6,{oeil[1]:.2f});\n" + lab(6.6, oeil[1] + 0.05, "direction opposée\\\\au Soleil", "legG", "south west")
    s += lab(-0.5, -0.15, "le rouge est vu plus haut dans le ciel que le violet", "legP", "north west")
    return s + "\\end{tikzpicture}"


FIGURES["en11_goutte"] = goutte()
FIGURES["ex11_cor"] = goutte(cor=True)
FIGURES["ex11_cor2"] = arc_en_ciel()


# ====================================================================== exercice 12 : aquarium (air / verre / eau)
I1_12 = 45
E12 = 0.9                                      # épaisseur de la vitre sur le schéma (cm)


def aquarium(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += milieu(-3.2, 3.2, -E12, 0, "otInk!12") + milieu(-3.2, 3.2, -2.9, -E12, "otSky!25")
    s += f"\\draw[otInk!70,line width=0.8pt] (-3.2,0) -- (3.2,0) (-3.2,{-E12:.2f}) -- (3.2,{-E12:.2f});\n"
    a = radians(I1_12)
    s += "\\draw[normale] (0,-1.5) -- (0,2.0);\n" + rayon_vers(-2.2 * sin(a), 2.2 * cos(a), 0, 0)
    s += angle_arc(90, 90 + I1_12, 0.7, f"${I1_12}°$", rl=1.1)
    if cor:
        iv = refr(N_AIR, N_VERRE, I1_12)
        ie = refr(N_VERRE, N_EAU, iv)
        x1 = E12 * sin(radians(iv)) / cos(radians(iv))
        s += f"\\draw[rayF] (0,0) -- ({x1:.3f},{-E12:.3f});\n"
        s += f"\\draw[normale] ({x1:.3f},{-E12 + 0.6:.3f}) -- ({x1:.3f},-2.8);\n"
        L = 1.9
        s += f"\\draw[rayF] ({x1:.3f},{-E12:.3f}) -- ({x1 + L * sin(radians(ie)):.3f},{-E12 - L * cos(radians(ie)):.3f});\n"
        s += lab(x1 + L * sin(radians(ie)) + 0.1, -E12 - L * cos(radians(ie)), f"${fr(ie)}°$ dans l’eau", "legR", "west")
        s += lab(x1 + 0.25, -E12 / 2, f"${fr(iv)}°$ dans le verre", "legR", "west")
    s += lab(3.1, 1.9, "air ($n = 1{,}00$)", "legN", "north east") + lab(-3.1, -E12 / 2, "verre ($1{,}50$)", "legN", "west")
    s += lab(-3.1, -2.75, "eau ($n = 1{,}33$)", "legN", "south west")
    return s + "\\end{tikzpicture}"


FIGURES["en12_aquarium"] = aquarium()
FIGURES["ex12_cor"] = aquarium(cor=True)


# ====================================================================== reprise du 27/11 (audit) : le réseau (CD) disperse aussi la lumière blanche
COULEURS_RESEAU = ["violet!80!black", "blue!75", "green!65!black", "yellow!85!black", "orange", "red!80!black"]   # du moins au plus dévié


def reseau_cd():
    """Ex. 8 Q6 : un CD (réseau de traits fins et serrés) éclairé en lumière blanche renvoie des couleurs séparées."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!6,draw=otInk!70,line width=0.7pt] (0,0) ellipse (1.6 and 0.45);\n"
    for k in (1.35, 1.1, 0.85):
        s += f"\\draw[otInk!35,line width=0.3pt] (0,0) ellipse ({k:.2f} and {k * 0.28:.3f});\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (0,0) ellipse (0.25 and 0.07);\n"
    s += "\\draw[otInk!80,line width=1.4pt,-{Stealth[length=2.6mm]}] (-2.6,2.0) -- (0.27,0.12);\n"
    s += "\\node[leg,anchor=south] at (-2.6,2.05) {lumière blanche};\n"
    for i, c in enumerate(COULEURS_RESEAU):
        a = 52 + 7 * i
        s += f"\\draw[{c},line width=1.1pt,-{{Stealth[length=2mm]}}] (0.35,0.1) -- ++({a}:2.3);\n"
    s += "\\node[leg,anchor=west,align=left] at (1.9,2.1) {couleurs séparées :\\\\le rouge est le plus dévié};\n"
    s += "\\node[leg,anchor=north] at (0,-0.55) {CD : surface couverte de traits\\\\très fins et serrés, un réseau};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor6"] = reseau_cd()
