# -*- coding: utf-8 -*-
"""Figures de la notion « Couleurs et vision » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Synthèses additive et soustractive coloriées zone par zone (intersections calculées par découpage), lumières décomposées
en composantes R, V, B (une flèche par composante), courbes de sensibilité et spectres tracés à partir de fonctions.
"""

PREAMBULE_EXTRA = r"""
\definecolor{cR}{RGB}{230,30,30}
\definecolor{cV}{RGB}{40,170,60}
\definecolor{cB}{RGB}{40,80,230}
\definecolor{cJ}{RGB}{245,215,30}
\definecolor{cC}{RGB}{40,200,215}
\definecolor{cM}{RGB}{215,50,190}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  pointille/.style={otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}
COUL = {"R": "cR", "V": "cV", "B": "cB", "J": "cJ", "C": "cC", "M": "cM", "W": "white", "N": "black"}
NOM = {"R": "rouge", "V": "vert", "B": "bleu", "J": "jaune", "C": "cyan", "M": "magenta", "W": "blanc", "N": "noir"}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def compo_vers_nom(s_):
    s_ = frozenset(s_)
    table = {frozenset(): "N", frozenset("R"): "R", frozenset("V"): "V", frozenset("B"): "B", frozenset("RV"): "J",
             frozenset("RB"): "M", frozenset("VB"): "C", frozenset("RVB"): "W"}
    return table[s_]


# ====================================================================== trois disques (additif / soustractif)
CENTRES = [(0.0, 0.72), (-0.66, -0.42), (0.66, -0.42)]
RAY = 1.12


def _pos_zone(combo):
    """Point bien à l'intérieur de la zone : centre (une seule couleur) ou milieu (deux couleurs) écarté du centre commun."""
    from math import hypot
    gx = sum(c[0] for c in CENTRES) / 3
    gy = sum(c[1] for c in CENTRES) / 3
    if len(combo) == 3:
        return gx, gy
    mx = sum(CENTRES[i][0] for i in combo) / len(combo)
    my = sum(CENTRES[i][1] for i in combo) / len(combo)
    dx, dy = mx - gx, my - gy
    n = hypot(dx, dy)
    k = 0.6 if len(combo) == 1 else 0.36
    return mx + k * dx / n, my + k * dy / n


CADRE = (-2.0, -1.75, 2.0, 2.05)   # fond (noir en additif, blanc en soustractif)
ANCRE = {90: "south", 30: "south west", 330: "north west", 270: "north", 210: "north east", 150: "south east", 0: "west"}


def _etiquette_zone(combo):
    """Point d'étiquette hors du cadre, dans la direction de la zone vue depuis le centre commun (centre : à droite)."""
    from math import atan2, degrees, cos, sin, radians
    gx = sum(c[0] for c in CENTRES) / 3
    gy = sum(c[1] for c in CENTRES) / 3
    if len(combo) == 3:
        ang = 0
    else:
        x, y = _pos_zone(combo)
        ang = round(degrees(atan2(y - gy, x - gx)) / 30) * 30 % 360
    t = 0.0
    while True:
        t += 0.01
        x, y = gx + t * cos(radians(ang)), gy + t * sin(radians(ang))
        if not (CADRE[0] - 0.1 < x < CADRE[2] + 0.1 and CADRE[1] - 0.1 < y < CADRE[3] + 0.1):
            return x, y, ang


def disques(additif=True, noms_zones=True, inconnu=False, lettres=None):
    """Additif : disques R (haut), V (bas gauche), B (bas droite) sur fond noir.
    Soustractif : disques J, C, M sur fond blanc (filtres superposés éclairés en lumière blanche).
    Étiquettes hors du fond, reliées à leur zone par un trait de rappel (jamais de texte sur une couleur)."""
    prim = ["R", "V", "B"] if additif else ["J", "C", "M"]
    comp = [set("R"), set("V"), set("B")] if additif else [set("RV"), set("VB"), set("RB")]
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[{'black' if additif else 'white'}] ({CADRE[0]},{CADRE[1]}) rectangle ({CADRE[2]},{CADRE[3]});\n"
    s += f"\\draw[otInk!40,line width=0.5pt] ({CADRE[0]},{CADRE[1]}) rectangle ({CADRE[2]},{CADRE[3]});\n"
    # chaque zone = intersection des disques présents, privée des autres
    import itertools
    for n in (1, 2, 3):
        for combo in itertools.combinations(range(3), n):
            if additif:
                c = set().union(*(comp[i] for i in combo))
            else:
                c = set("RVB")
                for i in combo:
                    c &= comp[i]
            nom = compo_vers_nom(c)
            clips = "".join(f"\\clip ({CENTRES[i][0]},{CENTRES[i][1]}) circle ({RAY});\n" for i in combo)
            s += "\\begin{scope}\n" + clips + f"\\fill[{COUL[nom]}] (-2.5,-2.5) rectangle (2.5,2.5);\n\\end{{scope}}\n"
    for i in range(3):
        s += f"\\draw[otInk!50,line width=0.4pt] ({CENTRES[i][0]},{CENTRES[i][1]}) circle ({RAY});\n"
    # étiquettes des zones
    if noms_zones:
        for combo in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
            x, y = _pos_zone(combo)
            if additif:
                c = set().union(*(comp[i] for i in combo))
            else:
                c = set("RVB")
                for i in combo:
                    c &= comp[i]
            nom = compo_vers_nom(c)
            txt = "?" if (inconnu and len(combo) > 1) else (lettres or NOM)[nom]
            ex, ey, ang = _etiquette_zone(combo)
            s += f"\\draw[gray!70,line width=0.5pt] ({ex:.3f},{ey:.3f}) -- ({x:.3f},{y:.3f});\n"
            s += f"\\filldraw[fill=white,draw=otInk,line width=0.4pt] ({x:.3f},{y:.3f}) circle (0.045);\n"
            s += f"\\node[leg,anchor={ANCRE[ang]}] at ({ex:.3f},{ey:.3f}) {{{txt}}};\n"
    titre = "lumières superposées (fond noir)" if additif else "filtres superposés (lumière blanche)"
    s += f"\\node[legG,anchor=north] at (0,{CADRE[1] - 0.62}) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_additive"] = disques(True)
FIGURES["c_soustractive"] = disques(False)
FIGURES["en2_projecteurs"] = disques(True, inconnu=True)
FIGURES["ex2_cor"] = disques(True)


# ====================================================================== courbes de sensibilité des cônes
def cones(manque=None, notes=False):
    corps = ""
    for nom, mu, sig, c in (("S", 440, 28, "cB"), ("M", 535, 42, "cV"), ("L", 565, 48, "cR")):
        st = "dash pattern=on 3pt off 2pt" if nom == manque else ""
        corps += f"\\addplot[{c},line width=1.2pt,{st},domain=380:720,samples=150] {{exp(-((x-{mu})/{sig})^2)}};\n"
    corps += "\\node[leg,text=cB,anchor=south] at (axis cs:440,1.03) {bleu (S)};\n"
    corps += "\\node[leg,text=cV,anchor=south] at (axis cs:528,1.03) {vert (M)};\n"
    corps += "\\node[leg,text=cR,anchor=south west] at (axis cs:578,1.03) {rouge (L)};\n"
    # bande du spectre visible sous l'axe
    bandes = [(380, 440, "violet!70!blue"), (440, 490, "cB"), (490, 510, "cC"), (510, 570, "cV"), (570, 590, "cJ"),
              (590, 620, "orange"), (620, 720, "cR")]
    for a, b, c in bandes:
        corps += f"\\fill[{c}] (axis cs:{a},-0.16) rectangle (axis cs:{b},-0.08);\n"
    if manque:
        corps += "\\node[legG,anchor=north] at (axis description cs:0.5,-0.19) {en pointillés : cônes L absents};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, clip=false, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=6.6cm, height=4.8cm, xmin=380, xmax=720, ymin=-0.18, ymax=1.3, xtick={400,450,...,700}, ytick={0,0.5,1}, "
        "yticklabels={$0$,$0{,}5$,$1$}, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}, "
        "xlabel={$\\lambda$ (nm)}, ylabel={sensibilité relative}]\n" + corps + "\\end{axis}\n")


FIGURES["c_cones"] = cones()
FIGURES["en9_cones"] = cones()
FIGURES["ex9_cor"] = cones(manque="L")


# ====================================================================== flèches de composantes (lumière)
def faisceau(x0, x1, y, compo, ecart=0.18, fleche=True):
    s = ""
    ordre = [c for c in "RVB" if c in compo]
    n = len(ordre)
    for k, c in enumerate(ordre):
        yy = y + (k - (n - 1) / 2) * ecart
        st = "vec," if fleche else "line width=1.2pt,"
        s += f"\\draw[{st}{COUL[c]}] ({x0},{yy:.3f}) -- ({x1},{yy:.3f});\n"
    return s


def filtre(x, nom, y=0.0, h=0.55):
    return (f"\\fill[{COUL[nom]},opacity=0.85] ({x - 0.09},{y - h}) rectangle ({x + 0.09},{y + h});\n"
            f"\\draw[otInk!60,line width=0.5pt] ({x - 0.09},{y - h}) rectangle ({x + 0.09},{y + h});\n"
            f"\\node[leg,anchor=south] at ({x},{y + h + 0.03}) {{filtre\\\\{NOM[nom]}}};\n")


TRANSMET = {"R": set("R"), "V": set("V"), "B": set("B"), "J": set("RV"), "C": set("VB"), "M": set("RB")}


def chaine_filtres(filtres, lumiere="RVB", cor=True, y=0.0, x0=0.0, titre=True, nom_lumiere="lumière blanche"):
    s = ""
    compo = set(lumiere)
    x = x0
    if titre:
        s += f"\\node[legG,anchor=east] at ({x - 0.08},{y}) {{{nom_lumiere.replace(' ', chr(92) * 2, 1)}}};\n"
    for f in filtres:
        xf = x + 1.7
        s += faisceau(x, xf - 0.1, y, compo)
        s += filtre(xf, f, y)
        compo = compo & TRANSMET[f]
        x = xf + 0.1
    if cor:
        if compo:
            s += faisceau(x, x + 1.3, y, compo)
        nom = compo_vers_nom(compo)
        s += f"\\node[leg,anchor=west] at ({x + (1.4 if compo else 0.15)},{y}) {{{NOM[nom]}}};\n"
    else:
        s += f"\\node[leg,anchor=west] at ({x + 0.15},{y}) {{?}};\n"
    return s


# ====================================================================== couleur d'un objet
def objet(nom_obj, couleur_obj, diffuse, eclairage="RVB", x=0.0, titre=None):
    """Objet éclairé : flèches incidentes (composantes de l'éclairage), flèches diffusées (composantes présentes ET diffusées)."""
    s = f"\\shade[ball color={couleur_obj}] ({x},0) circle (0.42);\n"
    s += f"\\node[leg,anchor=north] at ({x},-0.48) {{{nom_obj}}};\n"
    ordre = [c for c in "RVB" if c in eclairage]
    for k, c in enumerate(ordre):
        dx = (k - (len(ordre) - 1) / 2) * 0.16
        s += f"\\draw[vec,{COUL[c]}] ({x - 1.3 + dx},{1.25}) -- ({x - 0.32 + dx},{0.32});\n"
    rendu = [c for c in ordre if c in diffuse]
    for k, c in enumerate(rendu):
        dx = (k - (len(rendu) - 1) / 2) * 0.16
        s += f"\\draw[vec,{COUL[c]}] ({x + 0.32 + dx},{0.32}) -- ({x + 1.3 + dx},{1.25});\n"
    nom = compo_vers_nom(set(rendu))
    if titre:
        s += f"\\node[legG,anchor=south] at ({x - 1.3},{1.3}) {{{titre.replace(' ', chr(92) * 2, 1)}}};\n"
    s += f"\\node[leg,anchor=south] at ({x + 1.3},{1.3}) {{paraît\\\\{NOM[nom]}}};\n"
    absorbe = [NOM[c] for c in ordre if c not in diffuse]
    if absorbe:
        s += f"\\node[legG,anchor=north] at ({x},-0.95) {{{' et '.join(absorbe)} absorbé{'s' if len(absorbe) > 1 else ''}}};\n"
    return s


FIGURES["c_objet"] = tikz(objet("tomate", "cR", "R", "RVB", 0.0, "lumière blanche"), objet("tomate", "cR", "R", "V", 4.6, "lumière verte"))


# ====================================================================== exercice 1 : pixels d'un écran
def pixels(cor=False):
    s = "\\begin{tikzpicture}\n"
    etats = [("RV", "pixel 1"), ("RB", "pixel 2"), ("RVB", "pixel 3"), ("", "pixel 4")]
    for i, (on, nom) in enumerate(etats):
        x0 = 2.0 * i
        s += f"\\fill[black] ({x0 - 0.1},-0.1) rectangle ({x0 + 1.3},1.6);\n"
        for j, c in enumerate("RVB"):
            col = COUL[c] if c in on else f"{COUL[c]}!18!black"
            s += f"\\fill[{col}] ({x0 + 0.05 + 0.4 * j},0.05) rectangle ({x0 + 0.35 + 0.4 * j},1.45);\n"
        s += f"\\node[leg,anchor=north] at ({x0 + 0.6},-0.15) {{{nom}}};\n"
        if cor:
            s += f"\\node[leg,anchor=north] at ({x0 + 0.6},-0.55) {{{NOM[compo_vers_nom(set(on))]}}};\n"
    s += (f"\\node[legG,anchor=north west,align=left] at (-0.1,{-0.95 if cor else -0.6}) "
          "{sous-pixels rouge, vert et bleu (très agrandis)\\\\allumé : couleur vive ; éteint : sombre};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en1_pixels"] = pixels()
FIGURES["ex1_cor"] = pixels(cor=True)


# ====================================================================== exercice 3 : cercle chromatique
def cercle(cor=False):
    from math import cos, sin, radians
    s = "\\begin{tikzpicture}\n"
    ordre = ["R", "J", "V", "C", "B", "M"]
    for i, c in enumerate(ordre):
        a0 = 90 - 60 * i - 30
        s += f"\\fill[{COUL[c]}] (0,0) -- ({a0}:1.4) arc[start angle={a0},end angle={a0 + 60},radius=1.4] -- cycle;\n"
        am = radians(a0 + 30)
        connu = cor or c in ("R", "V", "B")
        txt = NOM[c] if connu else "?"
        anc = {90: "south", 30: "south west", 330: "north west", 270: "north", 210: "north east", 150: "south east"}[(a0 + 30) % 360]
        s += f"\\node[leg,anchor={anc}] at ({1.6 * cos(am):.3f},{1.6 * sin(am):.3f}) {{{txt}}};\n"
    s += "\\fill[white] (0,0) circle (0.55);\n"
    if cor:
        for a in (90, 30, 150):
            s += f"\\draw[otInk!80,line width=0.9pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({a}:0.5) -- ({a + 180}:0.5);\n"
        s += "\\node[legG,anchor=west,align=left] at (2.4,0) {couleurs opposées :\\\\complémentaires};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_cercle"] = cercle()
FIGURES["ex3_cor"] = cercle(cor=True)


# ====================================================================== exercice 4 : filtres
def ex4(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += chaine_filtres(["C", "J"], cor=cor, y=0.0)
    s += chaine_filtres(["C", "R"], cor=cor, y=-2.3)
    s += chaine_filtres(["M"], lumiere="RV", cor=cor, y=-4.6, nom_lumiere="lumière jaune")
    return s + "\\end{tikzpicture}"


FIGURES["en4_filtres"] = ex4()
FIGURES["ex4_cor"] = ex4(cor=True)


# ====================================================================== exercice 5 : objets sous différents éclairages
OBJ5 = [("tomate", "cR", "R"), ("citron", "cJ", "RV"), ("feuille", "cV", "V")]
ECL5 = [("blanche", "RVB"), ("rouge", "R"), ("verte", "V"), ("bleue", "B")]


def tableau5(cor=False):
    s = "\\begin{tikzpicture}\n"
    X0, DX = 2.85, 1.7
    for j, (ne, compo) in enumerate(ECL5):
        s += f"\\node[leg,anchor=south] at ({X0 + DX * j},0.3) {{\\strut lumière\\\\\\strut {ne}}};\n"
    for i, (no, col, dif) in enumerate(OBJ5):
        y = -0.62 * i
        s += f"\\shade[ball color={col}] (0.2,{y:.2f}) circle (0.2);\n\\node[leg,anchor=west] at (0.45,{y:.2f}) {{{no}}};\n"
        for j, (ne, compo) in enumerate(ECL5):
            x = X0 + DX * j
            nom = compo_vers_nom(set(compo) & set(dif))
            s += f"\\draw[otInk!40] ({x - 0.76:.2f},{y - 0.24:.2f}) rectangle ({x + 0.76:.2f},{y + 0.24:.2f});\n"
            if cor:
                # pastille de la couleur perçue + son nom écrit à côté (jamais de texte sur la couleur)
                s += f"\\filldraw[fill={COUL[nom]},draw=otInk!60,line width=0.4pt] ({x - 0.68:.2f},{y - 0.13:.2f}) rectangle ({x - 0.42:.2f},{y + 0.13:.2f});\n"
                s += f"\\node[leg,anchor=west] at ({x - 0.37:.2f},{y:.2f}) {{{NOM[nom]}}};\n"
            else:
                s += f"\\node[leg] at ({x},{y:.2f}) {{?}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_objets"] = tableau5()
FIGURES["ex5_cor"] = tableau5(cor=True)


# ====================================================================== exercice 6 : spectre d'absorption
def absorbance(cor=False):
    corps = "\\addplot[otNavy,line width=1.2pt,domain=400:750,samples=150] {0.08+0.92*exp(-((x-620)/45)^2)};\n"
    if cor:
        corps += "\\fill[orange,opacity=0.25] (axis cs:580,0) rectangle (axis cs:665,1.05);\n"
        corps += "\\node[legO,anchor=south,align=center,fill=white,inner sep=1pt] at (axis cs:622,1.06) {absorbé :\\\\orangé-rouge};\n"
        corps += "\\node[leg,anchor=north west,align=left,fill=white,inner sep=1pt] at (axis cs:406,1.0) {transmis :\\\\bleu et vert\\\\$\\to$ solution\\\\bleu-vert};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=6.6cm, height=4.8cm, xmin=400, xmax=750, ymin=0, ymax=1.35, xtick={400,450,...,750}, ytick={0,0.5,1}, "
        "yticklabels={$0$,$0{,}5$,$1$}, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\lambda$ (nm)}, ylabel={absorbance}]\n" + corps + "\\end{axis}\n")


FIGURES["en6_spectre"] = absorbance()
FIGURES["ex6_cor"] = absorbance(cor=True)


# ====================================================================== exercice 7 : codes RVB
CODES7 = [(255, 0, 0), (255, 255, 0), (0, 255, 255), (255, 128, 0), (128, 128, 128), (0, 0, 0)]
NOMS7 = ["rouge", "jaune", "cyan", "orange", "gris", "noir"]


def codes(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (c, n) in enumerate(zip(CODES7, NOMS7)):
        x, y = 2.4 * (i % 3), -(1.75 if cor else 1.3) * (i // 3)
        if cor:
            s += f"\\definecolor{{k{i}}}{{RGB}}{{{c[0]},{c[1]},{c[2]}}}\n"
            s += f"\\fill[k{i}] ({x},{y}) rectangle ({x + 1.9},{y + 0.65});\n"
        s += f"\\draw[otInk!50] ({x},{y}) rectangle ({x + 1.9},{y + 0.65});\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.95},{y - 0.03}) {{$({c[0]},\\ {c[1]},\\ {c[2]})$}};\n"
        if cor:
            # nom écrit sous le code, jamais sur la couleur
            s += f"\\node[legN,anchor=north] at ({x + 0.95},{y - 0.45}) {{\\strut {n}}};\n"
        else:
            s += f"\\node[leg] at ({x + 0.95},{y + 0.33}) {{?}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_codes"] = codes()
FIGURES["ex7_cor"] = codes(cor=True)


# ====================================================================== exercice 8 : scène éclairée par deux projecteurs
SC_XP, SC_YP, SC_XC, SC_R, SC_H = 4.6, 1.25, 1.9, 0.26, 1.7   # projecteurs (x, ±y), comédien (x, rayon), demi-hauteur du fond


def _bords_ombre(yp):
    """Ordonnées, sur le fond (x = 0), des deux rayons issus du projecteur (SC_XP, yp) tangents au comédien
    (disque de centre (SC_XC, 0) et de rayon SC_R, vu de dessus) : bornes exactes de l'ombre portée."""
    from math import atan2, asin, hypot, tan
    dx, dy = SC_XC - SC_XP, 0 - yp
    d = hypot(dx, dy)
    a0, da = atan2(dy, dx), asin(SC_R / d)
    return sorted(yp + tan(a) * (0 - SC_XP) for a in (a0 - da, a0 + da))


def scene(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otInk!8] (-0.22,{-SC_H}) rectangle (0,{SC_H});\n\\draw[otInk!50,line width=0.4pt] (-0.22,{-SC_H}) rectangle (0,{SC_H});\n"
    s += f"\\node[legG,anchor=south west] at (0.0,{SC_H + 0.03}) {{fond blanc}};\n"
    for y, c, nom in ((SC_YP, "R", "rouge"), (-SC_YP, "V", "vert")):
        s += (f"\\filldraw[fill={COUL[c]},draw=otInk!70] ({SC_XP},{y - 0.18}) rectangle ({SC_XP + 0.45},{y + 0.18});\n"
              f"\\node[leg,anchor=west,align=left] at ({SC_XP + 0.5},{y}) {{projecteur\\\\{nom}}};\n")
    s += f"\\fill[otInk!75] ({SC_XC},0) circle ({SC_R});\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({SC_XC + SC_R:.3f},0) -- (3.25,0);\n\\node[leg,anchor=west] at (3.25,0) {{comédien}};\n"
    bR, bV = _bords_ombre(SC_YP), _bords_ombre(-SC_YP)
    for yp, c, bords in ((SC_YP, "R", bR), (-SC_YP, "V", bV)):
        for yb in bords:
            s += f"\\draw[{COUL[c]},line width=0.5pt,dash pattern=on 2.5pt off 1.5pt] ({SC_XP},{yp}) -- (0,{yb:.3f});\n"
    if cor:
        # fond : jaune (rouge + vert) partout, sauf dans l'ombre du rouge (seul le vert y arrive) et dans celle du vert
        s += f"\\fill[cJ] (-0.22,{-SC_H}) rectangle (0,{SC_H});\n"
        s += f"\\fill[cV] (-0.22,{bR[0]:.3f}) rectangle (0,{bR[1]:.3f});\n"
        s += f"\\fill[cR] (-0.22,{bV[0]:.3f}) rectangle (0,{bV[1]:.3f});\n"
        s += f"\\draw[otInk!50,line width=0.4pt] (-0.22,{-SC_H}) rectangle (0,{SC_H});\n"
        etiq = [((bR[0] + bR[1]) / 2, "vert"), ((bV[0] + bV[1]) / 2, "rouge"), (0.0, "jaune"),
                ((bV[1] + SC_H) / 2, "jaune"), ((bR[0] - SC_H) / 2, "jaune")]
        for y, t in etiq:
            s += f"\\node[leg,anchor=east] at (-0.3,{y:.3f}) {{{t}}};\n"
        s += (f"\\node[legG,anchor=north west,align=left] at (-1.3,{-SC_H - 0.15}) "
              "{ombre du projecteur rouge : seul le vert l'éclaire ;\\\\ombre du projecteur vert : seul le rouge l'éclaire};\n")
    else:
        s += f"\\node[legG,anchor=north west] at (-0.22,{-SC_H - 0.15}) {{vue de dessus, sans échelle}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_scene"] = scene()
FIGURES["ex8_cor"] = scene(cor=True)


# ====================================================================== exercice 10 : programme (filtres)
def ex10(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += chaine_filtres(["J", "C"], cor=cor, y=0.0)
    return s + "\\end{tikzpicture}"


FIGURES["en10_filtres"] = ex10()
FIGURES["ex10_cor"] = ex10(cor=True)


# ====================================================================== exercice 11 : impression CMJN
def impression(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[white] (-0.2,-0.2) rectangle (7.35,1.2);\n\\draw[otInk!40] (-0.2,-0.2) rectangle (7.35,1.2);\n"
    zones = [("C", "\\strut cyan\\\\\\strut seul"), ("CJ", "\\strut cyan\\\\\\strut $+$ jaune"), ("CM", "\\strut cyan\\\\\\strut $+$ magenta"),
             ("CMJ", "\\strut les trois\\\\\\strut encres")]
    for i, (z, lab) in enumerate(zones):
        x = 1.95 * i
        diff = set("RVB")
        for e in z:
            diff &= TRANSMET[e]
        nom = compo_vers_nom(diff)
        if cor:
            s += f"\\fill[{COUL[nom]}] ({x},0) rectangle ({x + 1.3},1.0);\n"
        else:
            s += f"\\draw[otInk!50,dash pattern=on 2pt off 1.5pt] ({x},0) rectangle ({x + 1.3},1.0);\n\\node[leg] at ({x + 0.65},0.5) {{?}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.65},-0.25) {{{lab}}};\n"
        if cor:
            s += f"\\node[legN,anchor=north] at ({x + 0.65},-1.05) {{\\strut {NOM[nom]}}};\n"
    s += (f"\\node[legG,anchor=north west,align=left] at (-0.2,{-1.55 if cor else -1.1}) "
          "{encres déposées sur un papier blanc,\\\\éclairé en lumière blanche};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en11_encres"] = impression()
FIGURES["ex11_cor"] = impression(cor=True)


# ====================================================================== exercice 12 : éclairage d'un musée
def lampes(cor=False):
    corps = "\\addplot[otOrange,line width=1.2pt,domain=400:750,samples=200] {0.95*exp(-((x-589)/6)^2)};\n"
    corps += "\\addplot[otNavy,line width=1.2pt,domain=400:750,samples=200] {0.85*exp(-((x-450)/12)^2)+0.6*exp(-((x-570)/70)^2)};\n"
    corps += "\\node[legO,anchor=west] at (axis cs:600,0.92) {lampe au sodium};\n"
    corps += "\\node[legN,anchor=south west] at (axis cs:405,1.0) {lampe à DEL blanche};\n"
    if cor:
        corps += "\\fill[cB,opacity=0.18] (axis cs:420,0) rectangle (axis cs:490,0.96);\n"
        corps += "\\node[legG,anchor=north] at (axis description cs:0.5,-0.19) {zone bleutée : bleu (420 à 490 nm),\\\\absent de la lampe au sodium};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, clip=false, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=6.2cm, height=4.8cm, xmin=400, xmax=750, ymin=0, ymax=1.25, xtick={400,450,...,750}, ytick={0,0.5,1}, "
        "yticklabels={$0$,$0{,}5$,$1$}, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$\\lambda$ (nm)}, ylabel={intensité relative}]\n" + corps + "\\end{axis}\n")


FIGURES["en12_lampes"] = lampes()
FIGURES["ex12_cor"] = lampes(cor=True)
