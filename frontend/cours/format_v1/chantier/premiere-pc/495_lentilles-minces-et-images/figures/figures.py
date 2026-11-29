# -*- coding: utf-8 -*-
"""Figures de la notion « Lentilles minces et images » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Constructions exactes : l'image est calculée par la relation de conjugaison, puis les rayons particuliers sont tracés
jusqu'à elle (ils s'y coupent par construction). Échelles indiquées quand des mesures sont demandées.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  ray/.style={line width=0.8pt,postaction={decorate},decoration={markings,mark=at position 0.5 with {\arrow{Stealth[length=1.8mm]}}}},
  virt/.style={line width=0.6pt,dash pattern=on 2.5pt off 2pt},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  pointille/.style={otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
\usetikzlibrary{decorations.markings}
"""

FIGURES = {}
C1, C2, C3 = "otOrange!85!black", "otGreenDark", "red!70!black"


def fl(x, d=1):
    t = f"{abs(x):,.{d}f}".replace(",", "\\,").replace(".", "{,}")
    return ("-" if x < 0 and round(abs(x), d) != 0 else "") + t


def conj(OA, f):
    """Position de l'image (même unité que OA et f)."""
    return 1 / (1 / f + 1 / OA)


def lentille(h, x=0.0, conv=True):
    s = f"\\draw[otNavy,line width=1.3pt] ({x},{-h}) -- ({x},{h});\n"
    if conv:
        s += f"\\draw[otNavy,line width=1.3pt] ({x - 0.12},{h - 0.15}) -- ({x},{h}) -- ({x + 0.12},{h - 0.15});\n"
        s += f"\\draw[otNavy,line width=1.3pt] ({x - 0.12},{-h + 0.15}) -- ({x},{-h}) -- ({x + 0.12},{-h + 0.15});\n"
    return s


def montage(f, OA, AB, xmin, xmax, h, rayons=(1, 2, 3), image=True, noms=True, echelle=None, foyers=True,
            ext=0.35, cotes=False, unite="cm", k=1.0, lab_img=True):
    """Lentille convergente en O ; f, OA, AB en unités de dessin (cm) ; rayons : 1 = par O, 2 = parallèle puis F', 3 = par F."""
    OAp = conj(OA, f)
    g = OAp / OA
    ApBp = g * AB
    xa, xb = OA, OAp
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=2mm]}}] ({xmin},0) -- ({xmax},0);\n"
    s += lentille(h)
    s += "\\fill[otInk] (0,0) circle (0.04);\n\\node[leg,anchor=north east] at (-0.03,-0.03) {$O$};\n"
    reel = OAp > 0
    if foyers:
        # F en bas à gauche de sa marque, F' en haut à droite : zones que les rayons ne traversent pas
        s += f"\\draw[otInk!80,line width=0.8pt] ({-f},-0.08) -- ({-f},0.08) ({f},-0.08) -- ({f},0.08);\n"
        s += f"\\node[leg,anchor=north east] at ({-f - 0.04},-0.06) {{$F$}};\n\\node[leg,anchor=south west] at ({f + 0.04},0.06) {{$F'$}};\n"
    # objet
    s += f"\\draw[vec,otInk!85] ({xa},0) -- ({xa},{AB});\n"
    if noms:
        s += f"\\node[leg,anchor=north] at ({xa},-0.08) {{$A$}};\n"
        if reel:      # pour une image virtuelle, les prolongements passent près de B : on ne l'étiquette pas
            s += f"\\node[leg,anchor={'south' if AB > 0 else 'north'}] at ({xa},{AB}) {{$B$}};\n"
    yB = AB
    # rayon 1 : par O
    if 1 in rayons:
        if reel:
            s += f"\\draw[ray,{C1}] ({xa},{yB}) -- (0,0) -- ({xb + ext:.3f},{ApBp * (xb + ext) / xb:.3f});\n"
        else:
            xe = xmax - 0.1
            s += f"\\draw[ray,{C1}] ({xa},{yB}) -- (0,0) -- ({xe:.3f},{yB / xa * xe:.3f});\n"
            s += f"\\draw[virt,{C1}] (0,0) -- ({xb:.3f},{ApBp:.3f});\n"
    # rayon 2 : parallèle à l'axe, puis par F'
    if 2 in rayons:
        if reel:
            xe = xb + ext
            s += f"\\draw[ray,{C2}] ({xa},{yB}) -- (0,{yB}) -- ({xe:.3f},{yB + (xe) * (-yB / f):.3f});\n"
        else:
            xe = xmax - 0.1
            s += f"\\draw[ray,{C2}] ({xa},{yB}) -- (0,{yB}) -- ({xe:.3f},{yB - yB / f * xe:.3f});\n"
            s += f"\\draw[virt,{C2}] (0,{yB}) -- ({xb:.3f},{ApBp:.3f});\n"
    # rayon 3 : passe par F (ou semble en venir), ressort parallèle
    if 3 in rayons:
        yL = yB * f / (f + xa) if abs(f + xa) > 1e-9 else None   # ordonnée sur la lentille de la droite (B, F)
        if yL is not None:
            if reel:
                s += f"\\draw[ray,{C3}] ({xa},{yB}) -- (0,{yL:.3f}) -- ({xb + ext:.3f},{yL:.3f});\n"
            else:
                s += f"\\draw[virt,{C3}] ({-f},0) -- ({xa},{yB});\n"
                s += f"\\draw[ray,{C3}] ({xa},{yB}) -- (0,{yL:.3f}) -- ({xmax - 0.1:.3f},{yL:.3f});\n"
                s += f"\\draw[virt,{C3}] (0,{yL:.3f}) -- ({xb:.3f},{yL:.3f});\n"
    if image:
        st = "vec,otNavy" if reel else "vec,otNavy,dash pattern=on 3pt off 2pt"
        s += f"\\draw[{st}] ({xb:.3f},0) -- ({xb:.3f},{ApBp:.3f});\n"
        if noms and lab_img:
            if ApBp < 0:    # image renversée : A' au-dessus de l'axe, B' en bas à gauche (les rayons arrivent par le haut)
                s += f"\\node[legN,anchor=south] at ({xb:.3f},0.08) {{$A'$}};\n"
                s += f"\\node[legN,anchor=north east] at ({xb - 0.05:.3f},{ApBp - 0.03:.3f}) {{$B'$}};\n"
            else:
                s += f"\\node[legN,anchor=north] at ({xb:.3f},-0.08) {{$A'$}};\n"
                s += f"\\node[legN,anchor=south] at ({xb:.3f},{ApBp:.3f}) {{$B'$}};\n"
    if echelle:
        s += f"\\node[legG,anchor=north west] at ({xmin},{-h - 0.25}) {{{echelle}}};\n"
    return s, OAp, g


def fin(s):
    return s + "\\end{tikzpicture}"


# ====================================================================== cours
s, _, _ = montage(1.6, -2.4, 0.8, -3.2, 6.0, 1.3, rayons=(1, 2, 3), image=False, noms=True)
s += "\\node[legV,anchor=south west,align=left] at (0.15,0.85) {parallèle à l’axe :\\\\ressort par $F'$};\n"
s += "\\node[legR,anchor=north west,align=left] at (1.0,-1.72) {passe par $F$ : ressort parallèle à l’axe};\n"
s += "\\node[legO,anchor=south east,align=right] at (-0.35,1.0) {par $O$ :\\\\pas dévié};\n"
FIGURES["c_rayons"] = fin(s)

s, _, _ = montage(1.6, -2.4, 0.8, -3.2, 6.0, 1.3, rayons=(1, 2, 3))
s += "\\node[legN,anchor=west,align=left] at (5.4,-0.75) {image réelle,\\\\renversée,\\\\agrandie};\n"
FIGURES["c_reelle"] = fin(s)

s, _, _ = montage(2.0, -1.2, 0.6, -3.8, 3.6, 1.9, rayons=(1, 2, 3))
s += "\\node[legN,anchor=north west,align=left] at (-3.8,-0.45) {image virtuelle,\\\\droite, agrandie};\n"
s += "\\node[legG,anchor=north west,align=left] at (0.25,-1.95) {l’œil, placé après la lentille,\\\\voit l’image à travers elle};\n"
FIGURES["c_virtuelle"] = fin(s)


def oeil(proche=False, cor=False):
    """Œil réduit : cristallin en O, rétine à 1,7 cm (échelle 1 : 1 cm pour 1 cm)."""
    d = 1.7
    s = "\\begin{tikzpicture}\n"
    # globe oculaire : la rétine (au fond) est sur le cercle, le cristallin à l’avant
    s += "\\draw[otInk!50,line width=0.8pt] (0.55,0) circle (1.15);\n"
    s += f"\\draw[otOrange!85!black,line width=2.2pt] ({d},-0.6) -- ({d},0.6);\n\\node[legO,anchor=west] at ({d + 0.12},0.45) {{rétine}};\n"
    s += "\\draw[otInk!80,line width=1.6pt] (0,0.32) -- (0,0.55) (0,-0.32) -- (0,-0.55);\n"
    s += "\\draw[otInk!50,line width=0.4pt] (0,0.55) -- (-0.55,1.45);\n\\node[leg,anchor=south] at (-0.55,1.45) {iris};\n"
    s += lentille(0.32)
    s += "\\draw[otInk!50,line width=0.4pt] (-0.02,-0.25) -- (-0.9,-1.15);\n\\node[legN,anchor=north east] at (-0.9,-1.1) {cristallin};\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (-3.4,0) -- ({d + 0.3},0);\n"
    s += f"\\draw[cote] (0,-1.45) -- ({d},-1.45);\n\\node[leg,anchor=north] at ({d / 2},-1.5) {{$17$ mm}};\n"
    if not proche:
        for y in (0.25, 0.0, -0.25):
            s += f"\\draw[ray,{C2}] (-3.3,{y}) -- (0,{y}) -- ({d},0);\n"
        s += "\\node[legG,anchor=south west,align=left] at (-3.4,0.35) {rayons venant\\\\d’un point\\\\éloigné};\n"
    else:
        xa = -3.0
        for y in (0.25, -0.25):
            s += f"\\draw[ray,{C3}] ({xa},0) -- (0,{y}) -- ({d},0);\n"
        s += f"\\fill[otInk] ({xa},0) circle (0.05);\n\\node[leg,anchor=north] at ({xa},-0.08) {{objet proche}};\n"
        s += "\\node[legR,anchor=south west,align=left] at (-3.4,0.35) {le cristallin\\\\se bombe :\\\\$f'$ diminue};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_oeil"] = oeil()


# ====================================================================== exercice 1 : rayons à compléter
def rayons1(cor=False):
    f = 1.8
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-4.0,0) -- (4.6,0);\n" + lentille(1.4)
    s += "\\fill[otInk] (0,0) circle (0.04);\n\\node[leg,anchor=north east] at (-0.03,-0.03) {$O$};\n"
    for xf, n in ((-f, "F"), (f, "F'")):
        s += f"\\draw[otInk!80,line width=0.8pt] ({xf},-0.08) -- ({xf},0.08);\n\\node[leg,anchor=north] at ({xf},-0.1) {{${n}$}};\n"
    # rayon a : parallèle à l'axe (y = 0.9) ; rayon b : passe par O (depuis (-3.6, 1.2)) ; rayon c : passe par F (depuis (-3.6, 1.0))
    s += f"\\draw[ray,{C2}] (-3.8,0.9) -- (0,0.9);\n\\node[legV,anchor=north west] at (-3.95,0.84) {{rayon 1}};\n"
    s += f"\\draw[ray,{C1}] (-3.6,1.25) -- (0,0);\n\\node[legO,anchor=south] at (-3.4,1.27) {{rayon 2}};\n"
    yl = 1.0 * f / (f - 3.6)    # droite passant par (-3.6, 1.0) et F(-1.8, 0), à x = 0
    s += f"\\draw[ray,{C3}] (-3.6,{-1.0}) -- (0,{-yl:.3f});\n\\node[legR,anchor=north] at (-3.4,-1.02) {{rayon 3}};\n"
    s += "\\node[legG,anchor=north west] at (-4.0,-1.55) {échelle : $1$ cm pour $5$ cm};\n"
    if cor:
        s += f"\\draw[ray,{C2}] (0,0.9) -- (4.4,{0.9 - 0.9 / f * 4.4:.3f});\n"
        s += f"\\draw[ray,{C1}] (0,0) -- (4.4,{-1.25 / 3.6 * 4.4:.3f});\n"
        s += f"\\draw[ray,{C3}] (0,{-yl:.3f}) -- (4.4,{-yl:.3f});\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_rayons"] = rayons1()
FIGURES["ex1_cor"] = rayons1(cor=True)


# ====================================================================== exercice 2 : construction à l'échelle 1
def grille_fond(xmin, xmax, ymin, ymax):
    return f"\\draw[otRule!70,line width=0.25pt,step=0.5] ({xmin},{ymin}) grid ({xmax},{ymax});\n"


def construction2(cor=False):
    s, OAp, g = montage(2.0, -6.0, 2.0, -6.6, 4.0, 2.3, rayons=(1, 2, 3) if cor else (), image=cor, noms=True, foyers=cor)
    s = s.replace("\\begin{tikzpicture}\n", "\\begin{tikzpicture}\n" + grille_fond(-6.5, 3.5, -2.0, 2.5), 1)
    s += "\\node[legG,anchor=north west] at (-6.6,-2.6) {échelle $1$ : un carreau pour $5$ mm ; $f' = 2{,}0$ cm};\n"
    return fin(s)


FIGURES["en2_construction"] = construction2()
FIGURES["ex2_cor"] = construction2(cor=True)


# ====================================================================== exercice 3 : faisceau parallèle et foyer
def faisceau3(cor=False):
    f = 4.0
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-2.4,0) -- (6.0,0);\n" + lentille(1.3)
    for y in (0.9, 0.45, -0.45, -0.9):
        s += f"\\draw[ray,{C2}] (-2.2,{y}) -- (0,{y}) -- (5.6,{y - y / f * 5.6:.3f});\n"
    s += f"\\fill[otOrange] ({f},0) circle (0.07);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,-1.7) -- (6.0,-1.7);\n"
    for i in range(7):
        s += f"\\draw[otInk!70] ({i},-1.7) -- ({i},-1.58);\n\\node[leg,anchor=north,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont] at ({i},-1.72) {{${i}$}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-2.4,-2.1) {rayons venant du Soleil ;\\\\règle graduée en centimètres, zéro sur la lentille};\n"
    if cor:
        s += f"\\draw[pointille] ({f},0) -- ({f},-1.6);\n\\node[legO,anchor=south] at ({f},0.15) {{$F'$}};\n"
        s += f"\\draw[cote,otOrange!85!black] (0,1.05) -- ({f},1.05);\n\\node[legO,anchor=south] at ({f / 2},1.08) {{$f' = 4{{,}}0$ cm}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_faisceau"] = faisceau3()
FIGURES["ex3_cor"] = faisceau3(cor=True)


# ====================================================================== exercice 4 : banc d'optique (f' = 10 cm, OA = -15 cm, AB = 1,0 cm)
def banc4():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!15,draw=otInk!60] (-1.0,-0.25) rectangle (7.4,-0.05);\n"
    for x, nom, c in ((0.0, "objet\\\\lumineux", "otOrange!60"), (1.5, "lentille", "otNavy!40"), (4.5, "écran", "otInk!40")):
        s += f"\\filldraw[fill={c},draw=otInk!70] ({x - 0.08},-0.05) rectangle ({x + 0.08},1.1);\n\\node[leg,anchor=south] at ({x},1.15) {{{nom}}};\n"
    s += "\\draw[cote] (0,-0.5) -- (1.5,-0.5);\n\\node[leg,anchor=north] at (0.75,-0.55) {$15$ cm};\n"
    s += "\\draw[cote] (1.5,-0.5) -- (4.5,-0.5);\n\\node[leg,anchor=north] at (3.0,-0.55) {?};\n"
    s += "\\node[legG,anchor=north west] at (-1.0,-1.0) {lentille de distance focale $f' = 10$ cm ; objet de $1{,}0$ cm de haut};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_banc"] = banc4()
s, _, _ = montage(1.0, -1.5, 0.4, -2.0, 3.6, 1.0, rayons=(1, 2, 3))
s += "\\node[legG,anchor=north west] at (-2.0,-1.3) {échelle horizontale : $1$ cm pour $10$ cm ; verticale exagérée};\n"
FIGURES["ex4_cor"] = fin(s)


# ====================================================================== exercice 5 : la loupe (f' = 5,0 cm, OA = -3,0 cm)
def loupe5():
    """Vue de côté, le long de l’axe : timbre, loupe, œil alignés (échelle : 1 cm pour 3,3 cm)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!50,line width=0.5pt,dash pattern=on 3pt off 2pt] (-1.4,0) -- (2.6,0);\n"
    s += "\\filldraw[fill=otOrange!40,draw=otInk!60] (-0.95,-0.3) rectangle (-0.87,0.3);\n\\node[leg,anchor=south] at (-0.91,0.32) {timbre};\n"
    s += "\\fill[otSky!30] (0,0) ellipse (0.12 and 0.75);\n\\draw[otInk!70,line width=1.0pt] (0,0) ellipse (0.12 and 0.75);\n"
    s += "\\draw[otInk!70,line width=2.4pt] (0.04,-0.74) -- (0.6,-1.4);\n\\node[leg,anchor=south] at (0,0.8) {loupe};\n"
    s += "\\fill[otInk!70] (2.0,0) ellipse (0.11 and 0.18);\n\\node[leg,anchor=south] at (2.0,0.22) {œil};\n"
    s += "\\draw[pointille] (-0.91,-0.32) -- (-0.91,-1.0) (0,-0.77) -- (0,-1.0);\n"
    s += "\\draw[cote] (-0.91,-0.95) -- (0,-0.95);\n\\node[leg,anchor=north] at (-0.45,-1.0) {$3{,}0$ cm};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-1.4,-1.55) {loupe : $f' = 5{,}0$ cm ;\\\\vue de côté, le long de l’axe};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_loupe"] = loupe5()
s, _, _ = montage(1.5, -0.9, 0.5, -2.8, 2.4, 1.6, rayons=(1, 2))
s += "\\node[legG,anchor=north west] at (-2.8,-1.85) {échelle : $1$ cm pour $3{,}3$ cm ; prolongements en pointillés};\n"
FIGURES["ex5_cor"] = fin(s)


# ====================================================================== exercice 6 : le projecteur
def projecteur(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70] (-1.2,-0.5) rectangle (0.2,0.5);\n\\node[leg] at (-0.5,0) {lampe};\n"
    s += "\\filldraw[fill=otOrange!40,draw=otInk!70] (0.35,-0.25) rectangle (0.45,0.25);\n\\node[legO,anchor=south] at (0.4,0.55) {diapositive};\n"
    s += lentille(0.45, 0.9)
    s += "\\node[legN,anchor=north] at (0.9,-0.55) {objectif};\n"
    s += "\\draw[otInk!70,line width=2pt] (6.8,-1.4) -- (6.8,1.4);\n\\node[leg,anchor=west] at (6.9,1.2) {écran};\n"
    s += f"\\draw[otOrange!50,line width=0.5pt] (0.9,0.2) -- (6.8,-1.3) (0.9,-0.2) -- (6.8,1.3);\n"
    s += "\\draw[cote] (0.9,-1.7) -- (6.8,-1.7);\n\\node[leg,anchor=north] at (3.85,-1.75) {$3{,}0$ m};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-1.2,-2.2) {diapositive : $24$ mm de haut ; objectif : $f' = 10$ cm ;\\\\schéma sans échelle};\n"
    if cor:
        s += "\\draw[vec,otNavy] (6.6,1.3) -- (6.6,-1.3);\n\\node[legN,anchor=east,align=right] at (6.5,0) {image renversée :\\\\$0{,}70$ m};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_projecteur"] = projecteur()
FIGURES["ex6_cor"] = projecteur(cor=True)


# ====================================================================== exercice 7 : l'œil qui accommode
FIGURES["en7_oeil"] = oeil()
FIGURES["ex7_cor"] = oeil(proche=True)


# ====================================================================== exercice 8 : mesure de f' (graphique)
OA8 = [-0.200, -0.250, -0.300, -0.400, -0.500, -0.800]       # m
F8 = 0.125


def ap8(oa):
    return round(conj(oa, F8), 3)


def graphe8(cor=False):
    pts = [(1 / oa, 1 / ap8(oa)) for oa in OA8]
    corps = "\\addplot[only marks,mark=*,mark size=2pt,otOrange] coordinates {" + " ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + "};\n"
    if cor:
        corps += "\\addplot[otNavy,line width=1.0pt,domain=-5.5:0] {x+8};\n"
        corps += "\\draw[otInk!70,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:0,8) -- (axis cs:-1.2,8);\n"
        corps += "\\node[legN,anchor=east,fill=white,inner sep=1pt] at (axis cs:-1.3,8) {ordonnée à l’origine : $8{,}0\\ \\mathrm{m^{-1}}$};\n"
    return (
        "\\begin{tikzpicture}\n\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7.2cm, height=4.8cm, xmin=-5.5, xmax=0, ymin=0, ymax=9, xtick={-5,-4,...,0}, ytick={0,2,...,8}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, axis y line=right, axis x line=bottom, "
        "every axis y label/.style={at={(axis description cs:1,1)},anchor=south east,rotate=0}, "
        "xlabel={$1/\\overline{OA}$ ($\\mathrm{m^{-1}}$)}, ylabel={$1/\\overline{OA'}$ ($\\mathrm{m^{-1}}$)}]\n" + corps + "\\end{axis}\n\\end{tikzpicture}")


FIGURES["en8_mesures"] = graphe8()
FIGURES["ex8_cor"] = graphe8(cor=True)


# ====================================================================== exercice 9 : appareil photographique
def appareil(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,rounded corners=2pt] (0.0,-0.8) rectangle (1.4,0.8);\n"
    s += lentille(0.55, 0.0)
    s += "\\draw[otOrange!85!black,line width=2.2pt] (1.25,-0.6) -- (1.25,0.6);\n\\node[legO,anchor=west] at (1.5,0.5) {capteur};\n"
    s += "\\node[legN,anchor=south] at (0.0,0.85) {objectif};\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-5.0,0) -- (1.4,0);\n"
    s += "\\fill[otInk!60] (-4.6,1.3) circle (0.12);\n\\draw[otInk!60,line width=2pt,line cap=round] (-4.6,1.15) -- (-4.6,0.5) -- (-4.8,0.0) (-4.6,0.5) -- (-4.4,0.0) (-4.6,1.0) -- (-4.85,0.65) (-4.6,1.0) -- (-4.35,0.65);\n"
    s += "\\draw[cote] (-4.6,-1.05) -- (0,-1.05);\n\\node[leg,anchor=north] at (-2.3,-1.1) {$2{,}0$ m (schéma sans échelle)};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-5.0,-1.5) {objectif : $f' = 50$ mm ; capteur de $24$ mm de haut ;\\\\personne de $1{,}80$ m};\n"
    if cor:
        s += "\\draw[cote,otNavy] (1.85,-0.05) -- (1.85,-0.55);\n\\node[legN,anchor=west,align=left] at (1.9,-0.3) {image : $46$ mm,\\\\trop grande};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_appareil"] = appareil()
FIGURES["ex9_cor"] = appareil(cor=True)


# ====================================================================== exercice 10 : programme
def corde10():
    return montage(1.0, -3.0, 0.6, -3.6, 3.6, 1.0, rayons=(), image=False, noms=False)[0] + \
        "\\node[legG,anchor=north west] at (-3.6,-1.3) {lentille de distance focale $f' = 10$ cm ; objet à placer sur l’axe};\n\\end{tikzpicture}"


FIGURES["en10_lentille"] = corde10()


def courbe10():
    f = 0.10
    xs = [-0.30, -0.15, -0.05]
    corps = "\\draw[otInk!55,line width=0.6pt] (axis cs:-0.32,0) -- (axis cs:0,0);\n"
    corps += "\\addplot[otNavy,line width=1.0pt,domain=-0.32:-0.1201,samples=120] {1/(1/0.10 + 1/x)};\n"
    corps += "\\addplot[otNavy,line width=1.0pt,domain=-0.0851:-0.02,samples=120] {1/(1/0.10 + 1/x)};\n"
    corps += "\\addplot[only marks,mark=*,mark size=2.2pt,otOrange] coordinates {" + " ".join(f"({x},{conj(x, f):.4f})" for x in xs) + "};\n"
    corps += "\\draw[otMuted,line width=0.5pt,dash pattern=on 3pt off 2pt] (axis cs:-0.10,-0.6) -- (axis cs:-0.10,0.6);\n"
    corps += "\\node[legG,anchor=south west] at (axis cs:-0.097,0.42) {$\\overline{OA} = -f'$};\n"
    corps += "\\node[legN,anchor=north west,align=left] at (axis cs:-0.315,0.58) {image réelle\\\\($\\overline{OA'} > 0$)};\n"
    corps += "\\node[legN,anchor=south west,align=left] at (axis cs:-0.315,-0.58) {image virtuelle\\\\($\\overline{OA'} < 0$)};\n"
    return (
        "\\begin{tikzpicture}\n\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7.2cm, height=5cm, xmin=-0.32, xmax=0, ymin=-0.6, ymax=0.6, xtick={-0.3,-0.2,-0.1,0}, ytick={-0.4,-0.2,0,0.2,0.4}, "
        "xticklabels={$-0{,}3$,$-0{,}2$,$-0{,}1$,$0$}, yticklabels={$-0{,}4$,$-0{,}2$,$0$,$0{,}2$,$0{,}4$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\overline{OA}$ (m)}, ylabel={$\\overline{OA'}$ (m)}]\n" + corps + "\\end{axis}\n\\end{tikzpicture}")


FIGURES["ex10_cor"] = courbe10()


# ====================================================================== exercice 11 : presbytie (verre convergent)
def presbyte(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!60,line width=0.6pt,-{Stealth[length=2mm]}] (-6.4,0) -- (1.8,0);\n"
    s += lentille(0.9)
    s += "\\node[legN,anchor=south] at (0,0.95) {verre};\n"
    s += "\\draw[otInk!50,line width=0.8pt] (0.45,0) circle (0.32);\n\\node[leg,anchor=north] at (0.5,-0.36) {œil};\n"
    s += "\\draw[vec,otInk!85] (-1.5,0) -- (-1.5,0.5);\n\\node[leg,anchor=north] at (-1.5,-0.08) {livre};\n"
    s += "\\draw[cote] (-1.5,-0.6) -- (0,-0.6);\n\\node[leg,anchor=north] at (-0.75,-0.65) {$25$ cm};\n"
    if cor:
        s += "\\draw[vec,otNavy,dash pattern=on 3pt off 2pt] (-6.0,0) -- (-6.0,2.0);\n\\node[legN,anchor=north] at (-6.0,-0.08) {image virtuelle};\n"
        s += "\\draw[cote,otNavy] (-6.0,-1.2) -- (0,-1.2);\n\\node[legN,anchor=north] at (-3.0,-1.25) {$1{,}0$ m (punctum proximum)};\n"
        s += f"\\draw[virt,{C1}] (-6.0,2.0) -- (0,0);\n\\draw[ray,{C1}] (-1.5,0.5) -- (0,0) -- (1.0,{-0.5 / 1.5:.3f});\n"
    s += "\\node[legG,anchor=north west,align=left] at (-6.4,-1.75) {échelle horizontale : $6$ cm pour $1$ m ;\\\\modèle : verre placé contre l’œil};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_presbyte"] = presbyte()
FIGURES["ex11_cor"] = presbyte(cor=True)


# ====================================================================== exercice 12 : smartphone
def smartphone(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otGreenDark!35,draw=otGreenDark!70] (-5.6,0.7) ellipse (0.55 and 0.75);\n\\fill[brown!50] (-5.68,-0.6) rectangle (-5.52,0.05);\n"
    s += "\\draw[cote] (-6.35,-0.6) -- (-6.35,1.45);\n\\node[leg,anchor=east] at (-6.4,0.4) {$10$ m};\n"
    s += "\\draw[otInk!50,line width=0.5pt] (-6.6,-0.6) -- (1.4,-0.6);\n"
    s += "\\filldraw[fill=otInk!80,draw=otInk,rounded corners=2pt] (0.2,-0.3) rectangle (0.5,0.9);\n"
    s += "\\draw[cote] (-5.6,-0.95) -- (0.2,-0.95);\n\\node[leg,anchor=north] at (-2.7,-1.0) {$25$ m (schéma sans échelle)};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-6.6,-1.45) {objectif : $f' = 4{,}0$ mm ; capteur de $4{,}8$ mm de haut};\n"
    if cor:
        s += "\\node[legN,anchor=west,align=left] at (0.6,0.3) {image : $1{,}6$ mm,\\\\renversée,\\\\tient sur\\\\le capteur};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_photo"] = smartphone()
FIGURES["ex12_cor"] = smartphone(cor=True)


# ====================================================================== reprise du 27/11 (audit)
# Corrigé ex. 2, question 1 : les deux foyers placés à 2,0 cm de O, de part et d'autre de la lentille
def foyers2():
    s, OAp, g = montage(2.0, -6.0, 2.0, -6.6, 4.0, 2.3, rayons=(), image=False, noms=True, foyers=True)
    s = s.replace("\\begin{tikzpicture}\n", "\\begin{tikzpicture}\n" + grille_fond(-6.5, 3.5, -2.0, 2.5), 1)
    s += "\\draw[otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-2.0,-0.75) -- (0,-0.75);\n"
    s += "\\draw[otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.75) -- (2.0,-0.75);\n"
    s += "\\node[legO,anchor=north] at (-1.0,-0.8) {$2{,}0$ cm};\n\\node[legO,anchor=north] at (1.0,-0.8) {$2{,}0$ cm};\n"
    s += "\\node[legG,anchor=north west] at (-6.6,-2.6) {$OF = OF' = f' = 2{,}0$ cm, soit $4$ carreaux de part et d’autre de $O$};\n"
    return fin(s)


FIGURES["ex2_foyers_cor"] = foyers2()
