# -*- coding: utf-8 -*-
"""Figures de la notion « Modéliser une action par une force » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Rigueur : chaque force part de son point d’application (poids en G ; action d’un support au centre de la surface
de contact, sur la verticale de G quand l’objet est à l’équilibre ; tension au point d’attache du fil), sa
longueur vaut norme / échelle (ECH_*, en N par cm), une couleur par type de force ; les schémas d’énoncé ne
portent aucune force. verif_509.py relit les longueurs des flèches dans le code TikZ.
"""
from math import cos, radians, sin, sqrt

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
  fP/.style={red!75!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fR/.style={blue!65!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fT/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fG/.style={violet!75!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  fA/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  rappel/.style={otMuted,line width=0.45pt},
  interC/.style={otInk!75,line width=1.0pt},
  interD/.style={otInk!75,line width=1.0pt,dash pattern=on 4pt off 2.5pt},
  objet/.style={draw=otNavy!70,line width=0.7pt,fill=otNavy!5,rounded corners=8pt,minimum width=1.9cm,minimum height=0.75cm,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
  systeme/.style={objet,draw=otOrange!85!black,line width=1.2pt,fill=otOrange!10},
}
"""

FIGURES = {}
G_T = 9.8                    # N/kg, intensité de la pesanteur terrestre utilisée dans le chapitre


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pt(x, y, col="otInk"):
    return f"\\fill[{col}] ({x:.3f},{y:.3f}) circle (0.05);\n"


def force(x, y, dx, dy, style):
    """Flèche de force depuis le point d’application (x, y)."""
    return pt(x, y) + f"\\draw[{style}] ({x:.3f},{y:.3f}) -- ({x + dx:.3f},{y + dy:.3f});\n"


def echelle(x, y, texte):
    return f"\\node[legG,anchor=west] at ({x:.2f},{y:.2f}) {{échelle : {texte}}};\n"


def sol(x1, x2, y, hachures=True):
    s = f"\\draw[otInk!75,line width=0.8pt] ({x1:.2f},{y:.2f}) -- ({x2:.2f},{y:.2f});\n"
    if hachures:
        x = x1 + 0.1
        while x < x2:
            s += f"\\draw[otInk!40,line width=0.4pt] ({x:.2f},{y:.2f}) -- ({x - 0.15:.2f},{y - 0.15:.2f});\n"
            x += 0.25
    return s


def bonhomme(x, y, col="otNavy", h=1.0):
    """Personnage de hauteur h, pieds en (x, y) ; renvoie (code, centre de gravité)."""
    k = h
    s = (f"\\fill[{col}] ({x:.2f},{y + 0.9 * k:.2f}) circle ({0.1 * k:.2f});\n"
         f"\\draw[{col},line width=1.0pt] ({x:.2f},{y + 0.8 * k:.2f}) -- ({x:.2f},{y + 0.38 * k:.2f}) "
         f"({x - 0.14 * k:.2f},{y:.2f}) -- ({x:.2f},{y + 0.38 * k:.2f}) -- ({x + 0.14 * k:.2f},{y:.2f}) "
         f"({x - 0.2 * k:.2f},{y + 0.62 * k:.2f}) -- ({x + 0.2 * k:.2f},{y + 0.62 * k:.2f});\n")
    return s, (x, y + 0.5 * k)


# ====================================================================== cours : caractéristiques d’une force
F_CAISSE, ECH_CAISSE = 150, 50


def caract():
    s = "\\begin{tikzpicture}\n" + sol(-0.3, 6.6, 0)
    s += "\\filldraw[fill=otOrange!20,draw=otOrange!70!black,line width=0.7pt] (0,0) rectangle (2.0,1.4);\n"
    s += "\\draw[otInk!60,line width=0.9pt] (2.0,0.7) -- (6.4,0.7);\n"
    L = F_CAISSE / ECH_CAISSE
    s += force(2.0, 0.7, L, 0, "fA")
    s += "\\node[leg,anchor=north east] at (1.95,0.65) {A};\n"
    s += f"\\node[legO,anchor=south] at ({2.0 + L / 2:.2f},0.78) {{$\\vec{{F}}$}};\n"
    s += "\\node[leg,anchor=north west,align=left] at (0,-0.25) {point d’application : A ; direction : horizontale ;\\\\sens : vers la droite ; norme : $150$ N, soit $3{,}0$ cm};\n"
    s += echelle(0, -1.25, "$1$ cm pour $50$ N")
    return s + "\\end{tikzpicture}"


FIGURES["c_caract"] = caract()


# ====================================================================== diagrammes objet-interactions
def doi(objets, liens, legende=True):
    """objets : (nom, x, y, systeme) ; liens : (a, b, contact)."""
    s = "\\begin{tikzpicture}\n"
    for nom, x, y, sy in objets:
        s += f"\\node[{'systeme' if sy else 'objet'}] ({nom.replace(' ', '')}) at ({x},{y}) {{{nom}}};\n"
    for a, b, contact in liens:
        s += f"\\draw[{'interC' if contact else 'interD'}] ({a.replace(' ', '')}) -- ({b.replace(' ', '')});\n"
    if legende:
        s += "\\draw[interC] (-0.2,-1.6) -- (0.6,-1.6);\n\\node[leg,anchor=west] at (0.7,-1.6) {action de contact};\n"
        s += "\\draw[interD] (-0.2,-2.05) -- (0.6,-2.05);\n\\node[leg,anchor=west] at (0.7,-2.05) {action à distance};\n"
        s += "\\node[leg,anchor=west] at (4.4,-1.6) {encadré orange : système};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_doi"] = doi([("Terre", 0.6, 0.0, False), ("livre", 3.5, 0.0, True), ("table", 6.4, 0.0, False)],
                       [("Terre", "livre", False), ("livre", "table", True)])


# ====================================================================== cours : livre posé et lampe suspendue
M_LIVRE, M_LAMPE, ECH_C = 1.2, 0.80, 8.0
# centre de gravité de l’abat-jour (trapèze plein : petite base 0,4 en haut, grande base 1,4 en bas, hauteur 0,7) :
# distance à la grande base = h (2a + b) / (3 (a + b))
Y_G_LAMPE = 0.9 + 0.7 * (2 * 0.4 + 1.4) / (3 * (0.4 + 1.4))


def forces_cours():
    s = "\\begin{tikzpicture}\n"
    # (a) livre posé sur une table
    s += sol(-0.6, 2.6, 0)
    s += "\\filldraw[fill=otNavy!15,draw=otInk!75,line width=0.7pt] (0.2,0) rectangle (1.8,0.5);\n"
    L = M_LIVRE * G_T / ECH_C
    s += force(1.0, 0.25, 0, -L, "fP") + "\\node[leg,anchor=west] at (1.16,0.25) {G};\n"
    s += force(1.0, 0.0, 0, L, "fR")
    s += f"\\node[legR,anchor=west] at (1.08,{0.25 - L + 0.25:.2f}) {{$\\vec{{P}}$}};\n\\node[legB,anchor=west] at (1.08,{L - 0.2:.2f}) {{$\\vec{{R}}$}};\n"
    s += "\\node[legN,anchor=north] at (1.0,-1.6) {livre posé :\\\\$\\vec{R}$ part du centre\\\\de la surface de contact};\n"
    # (b) lampe suspendue à un fil
    x0 = 5.2
    s += f"\\fill[otInk!20] ({x0 - 1.1:.2f},3.0) rectangle ({x0 + 1.1:.2f},3.2);\n\\draw[otInk!75,line width=0.8pt] ({x0 - 1.1:.2f},3.0) -- ({x0 + 1.1:.2f},3.0);\n"
    s += f"\\draw[otInk!60,line width=0.9pt] ({x0:.2f},3.0) -- ({x0:.2f},1.6);\n"
    s += f"\\filldraw[fill=otOrange!35,draw=otOrange!70!black,line width=0.7pt] ({x0 - 0.2:.2f},1.6) -- ({x0 + 0.2:.2f},1.6) -- ({x0 + 0.7:.2f},0.9) -- ({x0 - 0.7:.2f},0.9) -- cycle;\n"
    L = M_LAMPE * G_T / ECH_C
    yG = Y_G_LAMPE
    s += force(x0, 1.6, 0, L, "fT") + force(x0, yG, 0, -L, "fP")
    s += f"\\node[leg,anchor=west] at ({x0 + 0.1:.2f},{yG:.3f}) {{G}};\n"
    s += f"\\node[legV,anchor=west] at ({x0 + 0.1:.2f},{1.6 + L - 0.1:.2f}) {{$\\vec{{T}}$}};\n\\node[legR,anchor=west] at ({x0 + 0.1:.2f},{yG - L + 0.1:.2f}) {{$\\vec{{P}}$}};\n"
    s += f"\\node[legN,anchor=north] at ({x0:.2f},-1.6) {{lampe suspendue :\\\\$\\vec{{T}}$ part du point\\\\d’attache du fil}};\n"
    s += echelle(-0.6, -3.1, "$1$ cm pour $8$ N")
    return s + "\\end{tikzpicture}"


FIGURES["c_forces"] = forces_cours()


# ====================================================================== interactions gravitationnelles (actions réciproques)
G_U = 6.67e-11


def f_grav(m1, m2, d):
    return G_U * m1 * m2 / d ** 2


M_SOLEIL, M_TERRE, D_TS = 1.99e30, 5.97e24, 1.50e11
M_LUNE, D_TL = 7.35e22, 3.84e8
F_TS = f_grav(M_SOLEIL, M_TERRE, D_TS)
F_TL = f_grav(M_TERRE, M_LUNE, D_TL)
ECH_TS, ECH_TL = 1.0e22, 1.0e20


def deux_astres(xa, ra, ca, na, xb, rb, cb, nb, F, ech, lab_ab, lab_ba, cor=True, note="tailles et distances non respectées"):
    s = "\\begin{tikzpicture}\n"
    s += f"\\shade[ball color={ca}] ({xa},0) circle ({ra});\n\\shade[ball color={cb}] ({xb},0) circle ({rb});\n"
    s += f"\\node[leg,anchor=north] at ({xa},{-ra - 0.1:.2f}) {{{na}}};\n\\node[leg,anchor=north] at ({xb},{-max(rb, 0.3) - 0.1:.2f}) {{{nb}}};\n"
    if cor:
        L = F / ech
        s += force(xa, 0, L, 0, "fG") + force(xb, 0, -L, 0, "fG")
        s += f"\\node[legP,anchor=south] at ({xa + L / 2 + 0.2:.2f},0.12) {{{lab_ba}}};\n"
        s += f"\\node[legP,anchor=south] at ({xb - L / 2 - 0.2:.2f},0.12) {{{lab_ab}}};\n"
    s += f"\\node[legG,anchor=north west] at ({xa - ra:.2f},{-ra - 0.65:.2f}) {{{note}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_reciproques"] = deux_astres(0, 0.9, "yellow!85!orange", "Soleil", 8.0, 0.25, "otSky!50!otNavy", "Terre", F_TS, ECH_TS,
                                       "$\\vec{F}_{\\mathrm{S/T}}$", "$\\vec{F}_{\\mathrm{T/S}}$",
                                       note="tailles et distances non respectées ;\\\\échelle des forces : $1$ cm pour $10^{22}$ N")
FIGURES["en5_terrelune"] = deux_astres(0, 0.6, "otSky!50!otNavy", "Terre", 7.0, 0.17, "otInk!25", "Lune", F_TL, ECH_TL, "", "", cor=False)
FIGURES["ex5_cor"] = deux_astres(0, 0.6, "otSky!50!otNavy", "Terre", 7.0, 0.17, "otInk!25", "Lune", F_TL, ECH_TL,
                                 "$\\vec{F}_{\\mathrm{T/L}}$", "$\\vec{F}_{\\mathrm{L/T}}$",
                                 note="tailles et distances non respectées ;\\\\échelle des forces : $1$ cm pour $10^{20}$ N")


# ====================================================================== exercice 1 : contact ou à distance
def situations(cor=False):
    """Quatre vignettes séparées (origines : (0,0), (4.4,0), (0,-3.7), (4.4,-3.7)), chacune dans x ∈ [0 ; 3,8]."""
    s = "\\begin{tikzpicture}\n"
    vign = []
    # (a) pied qui frappe un ballon
    a = ("\\filldraw[fill=otInk!70,draw=otInk,rounded corners=4pt] (0.5,1.0) -- (1.3,1.0) -- (1.7,0.75) -- (1.3,0.55) -- (0.5,0.55) -- cycle;\n"
         "\\filldraw[fill=white,draw=otInk!75,line width=0.7pt] (2.15,0.78) circle (0.36);\n\\draw[otInk!60] (2.15,0.78) circle (0.13);\n")
    vign.append((0.0, 0.0, a, "(a) le pied frappe le ballon", "contact"))
    # (b) pomme qui tombe d’un arbre
    b = ("\\fill[otInk!50] (0.85,0.3) rectangle (1.0,1.5);\n\\fill[otGreen!65] (0.92,1.6) circle (0.42);\n"
         "\\fill[red!65] (2.1,1.05) circle (0.2);\n\\draw[otGreenDark,line width=0.8pt] (2.1,1.25) -- (2.15,1.4);\n"
         "\\draw[otInk!40,line width=0.5pt,dash pattern=on 2pt off 2pt] (2.1,0.8) -- (2.1,0.4);\n" + sol(0.3, 3.0, 0.3, False))
    vign.append((4.4, 0.0, b, "(b) une pomme tombe", "à distance (Terre)"))
    # (c) aimant en U et trombone
    c = ("\\filldraw[fill=otInk!25,draw=otInk!70] (0.7,0.2) rectangle (0.95,1.4);\n"
         "\\filldraw[fill=red!60,draw=otInk!70] (0.95,1.1) rectangle (1.55,1.4);\n\\filldraw[fill=blue!50,draw=otInk!70] (0.95,0.2) rectangle (1.55,0.5);\n"
         "\\draw[otInk!75,line width=0.9pt,rounded corners=2pt] (2.25,0.65) -- (2.9,0.65) -- (2.9,0.95) -- (2.35,0.95) -- (2.35,0.75) -- (2.8,0.75);\n")
    vign.append((0.0, -3.7, c, "(c) l’aimant attire\\\\le trombone", "à distance"))
    # (d) skieur tiré par la perche d’un téléski (câble parallèle à la pente)
    pente_ = lambda x: 0.2 + 0.25 * x
    d = f"\\draw[otInk!70,line width=0.8pt] (0.2,{pente_(0.2):.3f}) -- (3.6,{pente_(3.6):.3f});\n"
    d += f"\\draw[otInk!75,line width=0.8pt] (0.2,{pente_(0.2) + 1.55:.3f}) -- (3.6,{pente_(3.6) + 1.55:.3f});\n"
    sk, _ = bonhomme(1.5, pente_(1.5), "otNavy", 0.9)
    d += sk + f"\\draw[otInk!60,line width=0.9pt] (1.5,{pente_(1.5) + 0.45:.3f}) -- (2.3,{pente_(2.3) + 1.55:.3f});\n"
    d += f"\\fill[otInk!75] (2.3,{pente_(2.3) + 1.55:.3f}) circle (0.06);\n"
    vign.append((4.4, -3.7, d, "(d) la perche\\\\tire le skieur", "contact"))
    for ox, oy, code, titre, rep in vign:
        s += f"\\begin{{scope}}[shift={{({ox},{oy})}}]\n" + code
        s += f"\\node[legN,anchor=north] at (1.9,-0.1) {{{titre}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at (1.9,{-0.55 if oy == 0 else -0.95}) {{{rep}}};\n"
        s += "\\end{scope}\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_actions"] = situations()
FIGURES["ex1_cor"] = situations(cor=True)


# ====================================================================== exercice 2 : la lampe suspendue (DOI)
M_LAMPE2, ECH2 = 1.5, 15.0
Y_G_LAMPE2 = 1.0 + 0.7 / 3          # abat-jour triangulaire plein : G au tiers de la hauteur, depuis la base


def lampe2(x0=0.0, forces=False):
    s = f"\\fill[otInk!20] ({x0 - 1.0:.2f},3.0) rectangle ({x0 + 1.0:.2f},3.2);\n\\draw[otInk!75,line width=0.8pt] ({x0 - 1.0:.2f},3.0) -- ({x0 + 1.0:.2f},3.0);\n"
    s += f"\\draw[otInk!60,line width=0.9pt] ({x0:.2f},3.0) -- ({x0:.2f},1.7);\n"
    s += f"\\filldraw[fill=otOrange!35,draw=otOrange!70!black,line width=0.7pt] ({x0:.2f},1.7) -- ({x0 + 0.55:.2f},1.0) -- ({x0 - 0.55:.2f},1.0) -- cycle;\n"
    s += f"\\fill[yellow!70] ({x0:.2f},0.92) circle (0.14);\n"
    if forces:
        L = M_LAMPE2 * G_T / ECH2
        s += force(x0, 1.7, 0, L, "fT") + force(x0, Y_G_LAMPE2, 0, -L, "fP")
        s += f"\\node[legV,anchor=west] at ({x0 + 0.1:.2f},{1.7 + L - 0.15:.2f}) {{$\\vec{{T}}$}};\n\\node[legR,anchor=west] at ({x0 + 0.1:.2f},{Y_G_LAMPE2 - L + 0.15:.2f}) {{$\\vec{{P}}$}};\n"
        s += f"\\node[leg,anchor=west] at ({x0 + 0.07:.2f},{Y_G_LAMPE2:.3f}) {{G}};\n"
    return s


def ex2(cor=False):
    if not cor:
        return "\\begin{tikzpicture}\n" + lampe2() + "\\node[leg,anchor=west] at (0.15,2.4) {fil};\n\\node[leg,anchor=west] at (0.6,1.35) {lampe};\n\\node[leg,anchor=south] at (0,3.2) {plafond};\n\\end{tikzpicture}"
    s = "\\begin{tikzpicture}\n"
    s += "\\node[objet] (fil) at (0,2.6) {fil};\n\\node[systeme] (lampe) at (0,1.2) {lampe};\n\\node[objet] (Terre) at (0,-0.2) {Terre};\n"
    s += "\\draw[interC] (fil) -- (lampe);\n\\draw[interD] (lampe) -- (Terre);\n"
    s += "\\node[legG,anchor=north] at (0,-0.75) {trait plein : contact\\\\tirets : à distance};\n"
    s += lampe2(4.2, forces=True) + echelle(2.6, -1.0, "$1$ cm pour $15$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en2_lampe"] = ex2()
FIGURES["ex2_cor"] = ex2(cor=True)


# ====================================================================== exercice 3 : petite voiture tirée par une ficelle
F3, ECH3 = 6.0, 2.0


def voiture(cor=False):
    s = "\\begin{tikzpicture}\n" + sol(-0.3, 6.8, 0)
    s += "\\filldraw[fill=otNavy!35,draw=otInk!75,line width=0.7pt,rounded corners=3pt] (0,0.2) rectangle (1.8,0.65);\n"
    s += "\\filldraw[fill=otNavy!20,draw=otInk!75,line width=0.6pt,rounded corners=3pt] (0.35,0.65) rectangle (1.3,0.95);\n"
    for x in (0.4, 1.4):
        s += f"\\filldraw[fill=otInk!75] ({x},0.18) circle (0.17);\n"
    s += "\\draw[otInk!60,line width=0.8pt] (1.8,0.45) -- (6.2,0.45);\n"
    s += "\\fill[otOrange!50!brown] (6.2,0.45) circle (0.14);\n\\node[leg,anchor=south] at (6.2,0.62) {main};\n"
    s += "\\node[leg,anchor=south] at (4.75,0.52) {ficelle};\n\\node[leg,anchor=north west] at (1.84,0.4) {A};\n"
    if cor:
        L = F3 / ECH3
        s += force(1.8, 0.45, L, 0, "fA")
        s += f"\\node[legO,anchor=south] at ({1.8 + L / 2:.2f},0.52) {{$\\vec{{F}}$ ($6{{,}}0$ N)}};\n" + echelle(0, -0.75, "$1$ cm pour $2$ N")
    else:
        s += pt(1.8, 0.45)
    return s + "\\end{tikzpicture}"


FIGURES["en3_voiture"] = voiture()
FIGURES["ex3_cor"] = voiture(cor=True)


# ====================================================================== exercice 4 : l’astronaute sur la Terre et sur la Lune
M_ASTRO, G_LUNE, ECH4 = 120, 1.6, 600


def astronaute(cor=False):
    """Astronaute (avec sa combinaison) : G au milieu du corps ; le poids part de G, vers le bas (il peut dépasser le sol)."""
    s = "\\begin{tikzpicture}\n"
    for x0, g, nom, couleur_sol in ((0.0, G_T, "sur la Terre", "otGreen!35"), (4.2, G_LUNE, "sur la Lune", "otInk!20")):
        s += f"\\fill[{couleur_sol}] ({x0 - 1.4:.2f},-0.2) rectangle ({x0 + 1.4:.2f},0);\n\\draw[otInk!70,line width=0.7pt] ({x0 - 1.4:.2f},0) -- ({x0 + 1.4:.2f},0);\n"
        b, Gp = bonhomme(x0, 0, "otNavy", 2.0)
        s += b + f"\\filldraw[fill=white,draw=otNavy,line width=0.6pt] ({x0 - 0.55:.2f},0.95) rectangle ({x0 - 0.22:.2f},1.6);\n"
        s += f"\\node[legN,anchor=south] at ({x0:.2f},2.15) {{{nom}}};\n"
        if cor:
            L = M_ASTRO * g / ECH4
            s += force(Gp[0], Gp[1], 0, -L, "fP")
            s += f"\\node[leg,anchor=north west] at ({Gp[0] + 0.08:.2f},{Gp[1] - 0.03:.2f}) {{G}};\n"
            s += f"\\node[legR,anchor=west] at ({Gp[0] + 0.35:.2f},{(Gp[1] - L + 0.15) if L > 1 else (Gp[1] - 0.6):.2f}) {{$P = {M_ASTRO * g:.0f}$ N}};\n"
    if cor:
        s += echelle(-1.4, -1.35, "$1$ cm pour $600$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en4_astronaute"] = astronaute()
FIGURES["ex4_cor"] = astronaute(cor=True)


# ====================================================================== exercice 6 : le poids, une force gravitationnelle
M_PERS, R_TERRE, ECH6 = 70, 6.38e6, 400
F6 = f_grav(M_TERRE, M_PERS, R_TERRE)


def terre_personne(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=otSky,outer color=otNavy!22] (0,0) circle (1.6);\n\\fill[otInk] (0,0) circle (0.04);\n\\node[leg,anchor=north] at (0,-0.08) {O};\n"
    b, Gp = bonhomme(0, 1.6, "otOrange!85!black", 1.3)
    s += b
    s += "\\draw[otInk!60,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) -- (-1.13,1.13);\n\\node[leg,anchor=south west] at (-0.5,0.62) {$R_T$};\n"
    s += "\\node[legG,anchor=north west] at (-1.9,-1.75) {personne agrandie, échelles non respectées};\n"
    if cor:
        L = F6 / ECH6
        s += force(Gp[0], Gp[1], 0, -L, "fP")
        s += f"\\node[leg,anchor=north west] at ({Gp[0] + 0.1:.2f},{Gp[1] - 0.03:.2f}) {{G}};\n"
        s += f"\\node[legR,anchor=west] at (0.15,1.0) {{$\\vec{{P}} = \\vec{{F}}_{{\\mathrm{{T/p}}}}$ : ${F6:.0f}$ N}};\n"
        s += echelle(-1.9, -2.4, "$1$ cm pour $400$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en6_terre"] = terre_personne()
FIGURES["ex6_cor"] = terre_personne(cor=True)


# ====================================================================== exercice 7 : deux patineurs
F7, ECH7 = 60, 80
C7 = (1.6, 1.15)          # point de contact des mains


def patineurs(cor=False):
    s = "\\begin{tikzpicture}\n\\fill[otSky] (-0.6,-0.25) rectangle (3.8,0);\n\\draw[otInk!60,line width=0.6pt] (-0.6,0) -- (3.8,0);\n"
    a, _ = bonhomme(0.5, 0, "otNavy", 1.75)
    b, _ = bonhomme(2.7, 0, "otOrange!85!black", 1.55)
    s += a + b
    s += f"\\draw[otNavy,line width=1.0pt] (0.5,1.09) -- {C7};\n\\draw[otOrange!85!black,line width=1.0pt] (2.7,0.96) -- {C7};\n"
    s += "\\node[legN,anchor=north] at (0.5,-0.3) {A ($80$ kg)};\n\\node[legO,anchor=north] at (2.7,-0.3) {B ($50$ kg)};\n"
    if cor:
        L = F7 / ECH7
        s += force(C7[0], C7[1], L, 0, "fA") + force(C7[0], C7[1], -L, 0, "fT")
        s += f"\\node[legO,anchor=north] at ({C7[0] + L / 2:.2f},{C7[1] - 0.12:.2f}) {{$\\vec{{F}}_{{\\mathrm{{A/B}}}}$}};\n"
        s += f"\\node[legV,anchor=north] at ({C7[0] - L / 2:.2f},{C7[1] - 0.12:.2f}) {{$\\vec{{F}}_{{\\mathrm{{B/A}}}}$}};\n"
        s += echelle(-0.6, -0.95, "$1$ cm pour $80$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en7_patineurs"] = patineurs()
FIGURES["ex7_cor"] = patineurs(cor=True)


# ====================================================================== exercice 8 : caisse immobile sur une pente
ALPHA8, M8, ECH8 = 25, 5.0, 40.0
COTE8 = (1.4, 0.9)         # longueur et hauteur de la caisse (cm de dessin)
S8 = 2.6                   # abscisse, le long de la pente, du coin bas de la caisse


def pente(cor=False):
    a = radians(ALPHA8)
    u, n = (cos(a), sin(a)), (-sin(a), cos(a))          # le long de la pente (montée) et normale
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otInk!12,draw=otInk!75,line width=0.7pt] (0,0) -- (6.2,0) -- (6.2,{6.2 * sin(a) / cos(a):.3f}) -- cycle;\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0.9,0) arc[start angle=0,end angle={ALPHA8},radius=0.9];\n\\node[leg,anchor=west] at (0.95,0.2) {{$25°$}};\n"
    p0 = (S8 * u[0], S8 * u[1])
    L_, H_ = COTE8
    coins = [p0, (p0[0] + L_ * u[0], p0[1] + L_ * u[1]), (p0[0] + L_ * u[0] + H_ * n[0], p0[1] + L_ * u[1] + H_ * n[1]), (p0[0] + H_ * n[0], p0[1] + H_ * n[1])]
    s += "\\filldraw[fill=otOrange!25,draw=otOrange!70!black,line width=0.7pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in coins) + " -- cycle;\n"
    G = (p0[0] + L_ / 2 * u[0] + H_ / 2 * n[0], p0[1] + L_ / 2 * u[1] + H_ / 2 * n[1])
    if cor:
        # point H de la face d’appui situé à la verticale de G (intersection de x = G_x avec la droite p0 + s u)
        s_h = (G[0] - p0[0]) / u[0]
        H = (p0[0] + s_h * u[0], p0[1] + s_h * u[1])
        L = M8 * G_T / ECH8
        s += force(G[0], G[1], 0, -L, "fP") + force(H[0], H[1], 0, L, "fR")
        s += f"\\node[leg,anchor=west] at ({G[0] + 0.07:.3f},{G[1] + 0.05:.3f}) {{G}};\n"
        s += f"\\node[legR,anchor=east] at ({G[0] - 0.08:.3f},{G[1] - L + 0.2:.3f}) {{$\\vec{{P}}$}};\n"
        s += f"\\node[legB,anchor=east] at ({H[0] - 0.08:.3f},{H[1] + L - 0.15:.3f}) {{$\\vec{{R}}$}};\n"
        s += echelle(0, -0.5, "$1$ cm pour $40$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en8_pente"] = pente()
FIGURES["ex8_cor"] = pente(cor=True)


def point_appui8():
    a = radians(ALPHA8)
    u, n = (cos(a), sin(a)), (-sin(a), cos(a))
    p0 = (S8 * u[0], S8 * u[1])
    G = (p0[0] + COTE8[0] / 2 * u[0] + COTE8[1] / 2 * n[0], p0[1] + COTE8[0] / 2 * u[1] + COTE8[1] / 2 * n[1])
    s_h = (G[0] - p0[0]) / u[0]
    return G, (p0[0] + s_h * u[0], p0[1] + s_h * u[1]), s_h


# ====================================================================== exercice 9 : force de gravitation selon l’altitude (Python)
M_SAT = 1000
H9 = [0, 400e3, 36000e3]
F9 = [f_grav(M_TERRE, M_SAT, R_TERRE + h) for h in H9]
KB9 = 1 / 5000          # cm par newton pour les barres


def altitude(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=otSky,outer color=otNavy!22] (0,0) circle (1.3);\n"
    for (x, nom, h) in ((1.3, "au sol", "$0$ km"), (3.3, "station", "$400$ km"), (5.8, "satellite\\\\géostationnaire", "$36\\,000$ km")):
        a_ = "south west" if x < 2 else "south"
        b_ = "north west" if x < 2 else "north"
        s += f"\\fill[otOrange!85!black] ({x},0) circle (0.07);\n\\node[leg,anchor={a_}] at ({x + (0.05 if x < 2 else 0)},0.12) {{{nom}}};\n\\node[legG,anchor={b_}] at ({x + (0.05 if x < 2 else 0)},-0.12) {{{h}}};\n"
    s += "\\draw[otInk!50,line width=0.5pt,dash pattern=on 2pt off 2pt] (1.37,0) -- (3.23,0) (3.37,0) -- (5.73,0);\n"
    s += "\\node[legG,anchor=north west] at (-1.3,-1.45) {altitudes non respectées ; satellite de $1\\,000$ kg};\n"
    if cor:
        base = -4.4
        for i, (F, nom) in enumerate(zip(F9, ("au sol", "$400$ km", "$36\\,000$ km"))):
            x = 1.0 + 2.1 * i
            s += f"\\fill[violet!55] ({x - 0.3:.2f},{base:.2f}) rectangle ({x + 0.3:.2f},{base + max(F * KB9, 0.03):.3f});\n"
            s += f"\\node[legP,anchor=south] at ({x:.2f},{base + F * KB9 + 0.03:.3f}) {{${F:.0f}$ N}};\n\\node[leg,anchor=north] at ({x:.2f},{base - 0.05:.2f}) {{{nom}}};\n"
        s += f"\\draw[otInk!70,line width=0.6pt] (0.4,{base}) -- (5.9,{base});\n"
        s += f"\\node[legP,anchor=north west] at (-1.3,{base - 0.55:.2f}) {{force exercée par la Terre sur le satellite}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_altitude"] = altitude()
FIGURES["ex9_cor"] = altitude(cor=True)


# ====================================================================== exercice 10 : le livre et la table
M10, ECH10 = 0.60, 6.0


def table(x0, s=""):
    s += f"\\filldraw[fill=otOrange!30!brown!40,draw=otInk!75,line width=0.7pt] ({x0 - 1.3:.2f},1.2) rectangle ({x0 + 1.3:.2f},1.4);\n"
    s += f"\\draw[otInk!75,line width=1.2pt] ({x0 - 1.1:.2f},1.2) -- ({x0 - 1.1:.2f},0) ({x0 + 1.1:.2f},1.2) -- ({x0 + 1.1:.2f},0);\n"
    return s + sol(x0 - 1.6, x0 + 1.6, 0, False)


def livre(x0):
    return f"\\filldraw[fill=otNavy!20,draw=otInk!75,line width=0.7pt] ({x0 - 0.6:.2f},1.4) rectangle ({x0 + 0.6:.2f},1.8);\n"


def ex10(cor=False):
    s = "\\begin{tikzpicture}\n" + table(0) + livre(0)
    if not cor:
        s += "\\node[leg,anchor=south] at (0,1.85) {livre};\n\\node[leg,anchor=north] at (0,1.15) {table};\n"
        return s + "\\end{tikzpicture}"
    L = M10 * G_T / ECH10
    s += force(0, 1.6, 0, -L, "fP") + force(0, 1.4, 0, L, "fR")
    s += "\\node[leg,anchor=east] at (-0.06,1.68) {G};\n"
    s += f"\\node[legR,anchor=west] at (0.08,{1.6 - L + 0.15:.2f}) {{$\\vec{{P}}$}};\n\\node[legB,anchor=west] at (0.08,{1.4 + L - 0.05:.2f}) {{$\\vec{{R}}_{{\\mathrm{{T/L}}}}$}};\n"
    s += "\\node[legN,anchor=north] at (0,-0.15) {forces sur le livre};\n"
    s += table(4.6) + livre(4.6)
    s += force(4.6, 1.4, 0, -L, "fA")
    s += f"\\node[legO,anchor=east] at (4.52,{1.4 - L + 0.05:.2f}) {{$\\vec{{F}}_{{\\mathrm{{L/T}}}}$}};\n"
    s += "\\node[legN,anchor=north] at (4.6,-0.15) {force sur la table};\n" + echelle(-1.6, -0.75, "$1$ cm pour $6$ N")
    s += "\\node[legG,anchor=north west] at (-1.6,-1.15) {L : livre ; T : table ; $\\vec{F}_{\\mathrm{L/T}}$ : force exercée par le livre sur la table};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_livre"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : la Station spatiale internationale
M_ISS, H_ISS, ECH11 = 4.2e5, 400e3, 4.0e6
F_ISS = f_grav(M_TERRE, M_ISS, R_TERRE + H_ISS)


def iss(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=otSky,outer color=otNavy!22] (0,0) circle (1.6);\n\\fill[otInk] (0,0) circle (0.04);\n"
    s += "\\draw[otInk!40,line width=0.5pt,dash pattern=on 2pt off 2pt] (0,0) circle (2.6);\n"
    s += "\\fill[otInk!70] (-0.25,2.55) rectangle (0.25,2.65);\n\\fill[otNavy!50] (-0.45,2.5) rectangle (-0.27,2.7);\n\\fill[otNavy!50] (0.27,2.5) rectangle (0.45,2.7);\n"
    s += "\\node[leg,anchor=south] at (0,2.75) {station (ISS)};\n\\node[leg,anchor=north] at (0.0,-0.08) {centre de la Terre};\n"
    s += "\\node[legG,anchor=north west] at (-2.0,-2.75) {altitude et tailles non respectées};\n"
    if cor:
        L = F_ISS / ECH11
        s += force(0, 2.6, 0, -L, "fG") + force(0, 0, 0, L, "fG")
        s += f"\\node[legP,anchor=west] at (0.1,{2.6 - L / 2:.2f}) {{$\\vec{{F}}_{{\\mathrm{{T/S}}}}$}};\n\\node[legP,anchor=west] at (0.1,{L / 2 + 0.1:.2f}) {{$\\vec{{F}}_{{\\mathrm{{S/T}}}}$}};\n"
        s += echelle(-2.0, -3.4, "$1$ cm pour $4 \\times 10^{6}$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en11_iss"] = iss()
FIGURES["ex11_cor"] = iss(cor=True)


# ====================================================================== exercice 12 : un robot sur Mars
M_MARS, R_MARS, M_ROBOT, ECH12 = 6.42e23, 3.39e6, 1025, 5.0e3
G_MARS = G_U * M_MARS / R_MARS ** 2
P_MARS = M_ROBOT * G_MARS


def mars(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\shade[inner color=otOrange!15,outer color=otOrange!45] (0,0) circle (2.2);\n\\fill[otInk] (0,0) circle (0.04);\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!75,line width=0.6pt] (-0.35,2.3) rectangle (0.35,2.6);\n"
    for x in (-0.25, 0.25):
        s += f"\\filldraw[fill=otInk!75] ({x},2.27) circle (0.07);\n"
    s += "\\node[leg,anchor=south] at (-0.9,2.65) {robot};\n\\node[leg,anchor=north] at (0,-0.08) {centre de Mars};\n"
    s += "\\node[legG,anchor=north west] at (-2.4,-2.3) {robot agrandi, échelles non respectées};\n"
    if cor:
        L = P_MARS / ECH12
        s += force(0, 2.45, 0, -L, "fP") + force(0, 2.2, 0.0, L, "fR") + force(0, 0, 0, L, "fG")
        s += f"\\node[legR,anchor=east] at (-0.1,{2.45 - L + 0.1:.2f}) {{$\\vec{{P}}$}};\n"
        s += f"\\node[legB,anchor=west] at (0.1,{2.2 + L - 0.1:.2f}) {{$\\vec{{R}}$}};\n"
        s += f"\\node[legP,anchor=west] at (0.1,{L / 2:.2f}) {{$\\vec{{F}}_{{\\mathrm{{robot/Mars}}}}$}};\n"
        s += echelle(-2.4, -2.95, "$1$ cm pour $5 \\times 10^{3}$ N")
    return s + "\\end{tikzpicture}"


FIGURES["en12_mars"] = mars()
FIGURES["ex12_cor"] = mars(cor=True)


# ====================================================================== diagrammes objet-interactions des corrigés (consigne du 23/11 : un schéma par question qui en a besoin)
FIGURES["ex8_cor2"] = doi([("Terre", 0.6, 0.0, False), ("caisse", 3.5, 0.0, True), ("pente", 6.4, 0.0, False)],
                          [("Terre", "caisse", False), ("caisse", "pente", True)])


def doi_mars():
    """Le robot subit deux actions de Mars : une à distance (attraction) et une de contact (le sol)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\node[systeme] (robot) at (0,0) {robot};\n" + "\\node[objet] (Mars) at (5.0,0) {Mars};\n"
    s += "\\draw[interC] (robot.15) -- (Mars.165);\n" + "\\draw[interD] (robot.-15) -- (Mars.-165);\n"
    s += "\\node[leg,anchor=south] at (2.5,0.42) {contact : le sol};\n" + "\\node[leg,anchor=north] at (2.5,-0.42) {à distance : l’attraction};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_cor2"] = doi_mars()
FIGURES["ex10_cor2"] = doi([("Terre", 0.6, 0.0, False), ("livre", 3.5, 0.0, True), ("table", 6.4, 0.0, False)],
                           [("Terre", "livre", False), ("livre", "table", True)], legende=True).replace("livre", "livre", 1)


# ====================================================================== reprise du 27/11 (audit) : actions réciproques, poids, schémas de corrigé
F_NAGEUR, ECH_NAGEUR = 400, 200          # N, N par cm


def nageur():
    """Cours III : le nageur pousse le mur, le mur pousse le nageur : même direction, même norme, sens opposés."""
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otInk!15] (-0.6,-1.2) rectangle (0,1.2);\n\\draw[otInk!75,line width=0.9pt] (0,-1.2) -- (0,1.2);\n"
    s += "\\node[leg,anchor=south] at (-0.3,1.25) {mur};\n"
    # nageur allongé, pieds contre le mur
    s += "\\draw[otNavy,line width=1.1pt] (0.05,0.0) -- (0.5,0.45) -- (1.0,0.55) -- (2.2,0.65);\n"
    s += "\\fill[otNavy] (2.4,0.68) circle (0.14);\n\\draw[otNavy,line width=1.0pt] (1.9,0.62) -- (2.6,0.95);\n"
    s += "\\node[legN,anchor=south] at (1.4,0.75) {nageur};\n"
    L = F_NAGEUR / ECH_NAGEUR
    s += f"\\draw[fA] (0,0) -- ({-L:.2f},0);\n"
    s += f"\\draw[fR] (0,0) -- ({L:.2f},0);\n"
    s += pt(0, 0)
    s += f"\\node[legO,anchor=north] at ({-L * 0.78:.2f},-0.12) {{$\\vec{{F}}_{{\\mathrm{{nageur/mur}}}}$}};\n"
    s += f"\\node[legB,anchor=north] at ({L / 2:.2f},-0.12) {{$\\vec{{F}}_{{\\mathrm{{mur/nageur}}}}$}};\n"
    s += f"\\node[legG,anchor=north west,align=left] at (-2.2,-1.35) {{même direction, même norme ($400$ N), sens opposés ;\\\\chacune s’exerce sur un objet différent ;\\\\échelle : $1$ cm pour $200$ N}};\n"
    return s + "\\end{tikzpicture}"


M_CARTABLE, ECH_CARTABLE = 8.0, 20.0


def cartable():
    """Cours V : poids d'un cartable de 8,0 kg, depuis G, vertical vers le bas, 1 cm pour 20 N."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!25,draw=otOrange!70!black,line width=0.8pt,rounded corners=4pt] (-0.9,-0.65) rectangle (0.9,0.65);\n"
    s += "\\draw[otOrange!70!black,line width=0.9pt] (-0.35,0.65) .. controls (-0.35,1.05) and (0.35,1.05) .. (0.35,0.65);\n"
    L = M_CARTABLE * G_T / ECH_CARTABLE
    s += force(0, 0, 0, -L, "fP")
    s += "\\node[leg,anchor=west] at (0.08,0.12) {G};\n"
    s += f"\\node[legR,anchor=west] at (0.12,{-L + 0.3:.2f}) {{$\\vec{{P}}$ : $78$ N}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (-1.2,0) -- (-1.2,{-L:.2f});\n"
    s += f"\\node[leg,anchor=east] at (-1.25,{-L / 2:.2f}) {{$3{{,}}9$ cm}};\n"
    s += f"\\node[legG,anchor=north] at (0,{-L - 0.15:.2f}) {{échelle : $1$ cm pour $20$ N}};\n"
    return s + "\\end{tikzpicture}"


def lampe_forces():
    """Ex. 2 Q5 : P et T, de même norme 14,7 N, longueur 0,98 cm avec 1 cm pour 15 N."""
    s = "\\begin{tikzpicture}\n" + lampe2(0, forces=True)
    s += "\\node[legG,anchor=north west,align=left] at (0.8,1.9) {$P = T = 14{,}7$ N ;\\\\flèches de $0{,}98$ cm ;\\\\échelle : $1$ cm pour $15$ N};\n"
    return s + "\\end{tikzpicture}"


def distance_iss():
    """Ex. 11 Q1 : distance du centre de la Terre à la station = rayon de la Terre + altitude (échelles non respectées)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otSky!50!otNavy!30,draw=otNavy!60,line width=0.7pt] (0,0) circle (1.3);\n"
    s += pt(0, 0) + "\\node[leg,anchor=north] at (0,-0.08) {centre O};\n"
    s += "\\fill[otInk!70] (2.4,0) rectangle (2.62,0.12);\n\\draw[otInk!70,line width=0.8pt] (2.3,0.06) -- (2.72,0.06);\n"
    s += "\\node[leg,anchor=south] at (2.5,0.18) {station};\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-1.55) -- (1.3,-1.55);\n\\node[leg,anchor=north] at (0.65,-1.6) {$R_T$};\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (1.3,-1.55) -- (2.5,-1.55);\n\\node[leg,anchor=north] at (1.9,-1.6) {$h$};\n"
    s += "\\draw[otOrange!85!black,line width=0.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-2.25) -- (2.5,-2.25);\n"
    s += "\\node[legO,anchor=north] at (1.25,-2.3) {$d = R_T + h = 6{,}78 \\times 10^{6}$ m};\n"
    s += "\\draw[otInk!30,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (2.5,0) -- (2.5,-2.25) (1.3,0) -- (1.3,-1.55);\n"
    s += "\\node[legG,anchor=north west] at (-1.3,-2.9) {tailles et distances non respectées};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_nageur"] = nageur()
FIGURES["c_cartable"] = cartable()
FIGURES["ex2_cor5"] = lampe_forces()
FIGURES["ex11_cor0"] = distance_iss()
