# -*- coding: utf-8 -*-
"""Figures de la notion « Corps purs et mélanges » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Toutes les données (courbes de refroidissement, plaques de chromatographie, compositions, masses volumiques)
sont définies une seule fois ici et relues par verif_499.py.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  verre/.style={otInk!70,line width=0.8pt},
  rappel/.style={otMuted,line width=0.45pt},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== verrerie
def becher(x, y, liquides, nom=None, larg=1.2, haut=1.5):
    """liquides : liste (hauteur, couleur) de bas en haut ; renvoie le code TikZ."""
    s = ""
    yy = y
    for h, c in liquides:
        s += f"\\fill[{c}] ({x - larg / 2:.2f},{yy:.2f}) rectangle ({x + larg / 2:.2f},{yy + h:.2f});\n"
        yy += h
    s += f"\\draw[verre] ({x - larg / 2:.2f},{y + haut:.2f}) -- ({x - larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y + haut:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def eprouvette(x, y, v_haut, v_max=100, nom=None, couleur="otNavy!12", k=0.03, graduations=10):
    """Éprouvette graduée de 0 à v_max mL (k cm par mL), liquide jusqu'à v_haut mL."""
    s = f"\\fill[{couleur}] ({x - 0.35:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y + v_haut * k:.3f});\n"
    s += f"\\draw[verre] ({x - 0.45:.2f},{y + v_max * k + 0.25:.2f}) -- ({x - 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x - 0.35:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y:.2f}) -- ({x + 0.35:.2f},{y + v_max * k + 0.15:.2f}) -- ({x + 0.45:.2f},{y + v_max * k + 0.25:.2f});\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.6pt] ({x - 0.6:.2f},{y - 0.12:.2f}) rectangle ({x + 0.6:.2f},{y:.2f});\n"
    for v in range(graduations, v_max + 1, graduations):
        s += f"\\draw[otInk!70,line width=0.45pt] ({x + 0.35:.2f},{y + v * k:.3f}) -- ({x + 0.18:.2f},{y + v * k:.3f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.17:.2f}) {{{nom}}};\n"
    return s


def balance(x, y, affiche, nom="balance"):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 1.0:.2f},{y:.2f}) rectangle ({x + 1.0:.2f},{y + 0.55:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.8:.2f},{y + 0.55:.2f}) rectangle ({x + 0.8:.2f},{y + 0.63:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.7:.2f},{y + 0.1:.2f}) rectangle ({x + 0.7:.2f},{y + 0.45:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.2f},{y + 0.275:.3f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== cours 1 : corps pur, mélange homogène, mélange hétérogène
FIGURES["c_melanges"] = tikz(
    becher(0, 0, [(1.0, "otNavy!10")], nom="eau distillée\\\\corps pur"),
    becher(2.6, 0, [(1.0, "otNavy!14")], nom="eau salée\\\\mélange\\\\homogène"),
    becher(5.2, 0, [(0.6, "otNavy!14"), (0.4, "yellow!45")], nom="eau et huile\\\\mélange\\\\hétérogène"),
    "\\draw[rappel] (5.85,0.8) -- (6.3,1.05);\n\\node[leg,anchor=west] at (6.32,1.05) {huile};\n",
    "\\draw[rappel] (5.85,0.3) -- (6.3,0.3);\n\\node[leg,anchor=west] at (6.32,0.3) {eau};\n",
    "\\node[legG,anchor=north west,align=left] at (-0.6,-1.4) {l’huile, moins dense que l’eau et non miscible avec elle,\\\\forme une couche au-dessus de l’eau};\n")


# ====================================================================== courbes de refroidissement (cours et exercice 4)
EAU_PURE = [(0, 20), (4, 0), (10, 0), (13, -8)]                  # (min, °C) : palier à 0 °C
EAU_SALEE = [(0, 20), (4.4, -2), (10, -6), (13, -12)]            # pas de palier : la température baisse pendant la solidification
CYCLO = [(0, 25), (3, 6.5), (9, 6.5), (12, -2)]                  # exercice 4 : palier à 6,5 °C


def courbe(pts, couleur, style=""):
    return f"\\addplot[{couleur},line width=1.3pt,{style}] coordinates {{" + " ".join(f"({t},{T})" for t, T in pts) + "};\n"


def axe_refroid(corps, ymin, ymax, yticks, xmax=13.5, largeur=6.6):
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, clip=false, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        f"width={largeur}cm, height=4.6cm, xmin=0, xmax={xmax}, ymin={ymin}, ymax={ymax}, xtick={{0,2,...,12}}, ytick={{{yticks}}}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}, "
        "xlabel={$t$ (min)}, ylabel={$\\theta$ (°C)}]\n"
        f"\\draw[otInk!40,line width=0.5pt] (axis cs:0,0) -- (axis cs:{xmax},0);\n" + corps + "\\end{axis}\n")


FIGURES["c_palier"] = axe_refroid(
    courbe(EAU_PURE, "otNavy") + courbe(EAU_SALEE, "otOrange!85!black", "dash pattern=on 4pt off 2pt")
    + "\\node[legN,anchor=south west,align=left] at (axis cs:5.4,1.2) {eau pure :\\\\palier à $0$ °C};\n"
    + "\\node[legO,anchor=north east] at (axis cs:9.6,-7.6) {eau salée : pas de palier};\n",
    -14, 22, "-10,0,10,20")

FIGURES["en4_refroidissement"] = axe_refroid(courbe(CYCLO, "otNavy"), -4, 28, "0,10,20")
FIGURES["ex4_cor"] = axe_refroid(
    courbe(CYCLO, "otNavy")
    + "\\draw[otGreenDark,line width=0.6pt,dash pattern=on 3pt off 2pt] (axis cs:0,6.5) -- (axis cs:3,6.5);\n"
    + "\\node[legV,anchor=south] at (axis cs:6,7.2) {palier : $6{,}5$ °C};\n"
    + "\\draw[otGreenDark,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (axis cs:3,3) -- (axis cs:9,3);\n"
    + "\\node[legV,anchor=north] at (axis cs:6,2.6) {solidification};\n",
    -4, 28, "0,10,20")


# ====================================================================== chromatographie sur couche mince
def plaque(depots, front, noms, k=0.55, cor=False, notes=None):
    """depots : liste de listes de hauteurs de taches (cm) ; front : hauteur du front (cm) ; k : cm de dessin par cm réel."""
    larg = 1.0 * len(depots) + 0.6
    H = front + 1.2
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (0,0) rectangle ({larg:.2f},{H * k:.3f});\n"
    s += f"\\draw[otInk!60,line width=0.5pt] (0.15,{0.0 + 1.0 * k:.3f}) -- ({larg - 0.15:.2f},{1.0 * k:.3f});\n"
    s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,{(1.0 + front) * k:.3f}) -- ({larg:.2f},{(1.0 + front) * k:.3f});\n"
    for i, (taches, nom) in enumerate(zip(depots, noms)):
        x = 0.8 + 1.0 * i
        s += f"\\fill[otInk!70] ({x:.2f},{1.0 * k:.3f}) circle (0.04);\n"
        for h in taches:
            s += f"\\fill[violet!55] ({x:.2f},{(1.0 + h) * k:.3f}) ellipse (0.2 and 0.1);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{{nom}}};\n"
    s += f"\\draw[rappel] ({larg:.2f},{(1.0 + front) * k:.3f}) -- ({larg + 0.3:.2f},{(1.0 + front) * k:.3f});\n"
    s += f"\\node[legN,anchor=west] at ({larg + 0.32:.2f},{(1.0 + front) * k:.3f}) {{front de l’éluant}};\n"
    s += f"\\draw[rappel] ({larg:.2f},{1.0 * k:.3f}) -- ({larg + 0.3:.2f},{1.0 * k:.3f});\n"
    s += f"\\node[leg,anchor=west] at ({larg + 0.32:.2f},{1.0 * k:.3f}) {{ligne de dépôt}};\n"
    if notes:
        s += notes
    return s + "\\end{tikzpicture}"


CCM_COURS = dict(depots=[[1.5], [1.5, 3.5], [3.5]], front=5.0, noms=["A", "M", "B"])
FIGURES["c_ccm"] = plaque(**CCM_COURS, notes="\\node[legG,anchor=north west,align=left] at (-0.2,-0.6) {A et B : espèces pures ; M : mélange.\\\\M contient A et B : ses taches sont à leur hauteur};\n")

CCM5 = dict(depots=[[2.4], [2.4, 3.9], [3.9]], front=6.0, noms=["C", "D", "P"])   # caféine, médicament, paracétamol


def ccm5(cor=False):
    k = 0.55
    notes = ""
    if cor:
        xg = 0.8 + 1.0 * len(CCM5["depots"]) + 0.6 + 0.32
        for h, txt in ((2.4, "$d = 2{,}4$ cm : $R_f = 0{,}40$"), (3.9, "$d = 3{,}9$ cm : $R_f = 0{,}65$")):
            y = (1.0 + h) * k
            notes += f"\\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.6,{y:.3f}) -- (3.6,{y:.3f});\n"
            notes += f"\\node[legV,anchor=west] at (3.92,{y:.3f}) {{{txt}}};\n"
        notes += "\\draw[otInk!70,line width=0.5pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (-0.3,%.3f) -- (-0.3,%.3f);\n" % (1.0 * k, 7.0 * k)
        notes += "\\node[leg,anchor=east] at (-0.35,%.3f) {$6{,}0$ cm};\n" % (4.0 * k)
    else:
        notes += "\\node[legG,anchor=north west,align=left] at (-0.2,-0.6) {C : caféine pure ; P : paracétamol pur ;\\\\D : médicament étudié};\n"
    return plaque(**CCM5, k=k, notes=notes)


FIGURES["en5_ccm"] = ccm5()
FIGURES["ex5_cor"] = ccm5(cor=True)


# ====================================================================== barres de composition (étiquettes hors des couleurs)
def barres(lignes, largeur=6.0, legende=None):
    """lignes : liste (nom de la barre, [(étiquette, pourcentage, couleur, côté)]) ; côté = 'haut' ou 'bas'."""
    s = "\\begin{tikzpicture}\n"
    for i, (nom, parts) in enumerate(lignes):
        y = -1.8 * i
        cum = 0.0
        for etiq, p, c, cote in parts:
            x0, x1 = largeur * cum / 100, largeur * (cum + p) / 100
            s += f"\\fill[{c}] ({x0:.3f},{y}) rectangle ({max(x1, x0 + 0.03):.3f},{y + 0.45});\n"
            xm = (x0 + x1) / 2
            if cote == "haut":
                s += f"\\draw[rappel] ({xm:.3f},{y + 0.45}) -- ({xm:.3f},{y + 0.62});\n\\node[leg,anchor=south] at ({xm:.3f},{y + 0.62}) {{{etiq}}};\n"
            elif cote == "bas":
                s += f"\\draw[rappel] ({xm:.3f},{y}) -- ({xm:.3f},{y - 0.17});\n\\node[leg,anchor=north] at ({xm:.3f},{y - 0.17}) {{{etiq}}};\n"
            elif cote == "droite":
                s += f"\\draw[rappel] ({xm:.3f},{y + 0.225}) -- ({largeur + 0.25:.3f},{y + 0.225});\n\\node[leg,anchor=west] at ({largeur + 0.27:.3f},{y + 0.225}) {{{etiq}}};\n"
            cum += p
        s += f"\\draw[otInk!60,line width=0.4pt] (0,{y}) rectangle ({largeur},{y + 0.45});\n"
        if nom:
            s += f"\\node[leg,anchor=east] at (-0.1,{y + 0.225}) {{{nom}}};\n"
    if legende:
        s += f"\\node[legG,anchor=north west,align=left] at (-0.1,{-1.8 * (len(lignes) - 1) - 0.75}) {{{legende}}};\n"
    return s + "\\end{tikzpicture}"


AIR = [("diazote $78\\ \\%$", 78, "otNavy!40", "haut"), ("dioxygène $21\\ \\%$", 21, "otGreen!55", "bas"),
       ("argon et autres $1\\ \\%$", 1, "otInk!35", "droite")]
FIGURES["c_air"] = barres([("", AIR)], legende="composition en volume de l’air sec")

# exercice 7 : air inspiré et air expiré (pourcentages en volume)
INSPIRE = {"N2": 78, "O2": 21, "CO2": 0.04, "autres": 0.96}
EXPIRE = {"N2": 78, "O2": 16, "CO2": 4, "autres": 2}
VOL7 = 0.50     # L d'air par respiration
FREQ7 = 15      # respirations par minute


def air7(cor=False):
    def parts(d):
        return [(f"diazote ${d['N2']}\\ \\%$", d["N2"], "otNavy!40", "haut"), (f"dioxygène ${d['O2']}\\ \\%$", d["O2"], "otGreen!55", "bas"),
                (f"dioxyde de\\\\carbone ${fr(d['CO2'], 2 if d['CO2'] < 1 else 0)}\\ \\%$", d["CO2"], "otOrange!70", "droite"),
                ("", d["autres"], "otInk!25", None)]
    lig = [("air\\\\inspiré", parts(INSPIRE)), ("air\\\\expiré", parts(EXPIRE))]
    leg = "pourcentages en volume ;\\\\autres : argon, vapeur d’eau…"
    if cor:
        leg = ("par respiration ($0{,}50$ L) : $0{,}105$ L\\\\de dioxygène inspiré, $0{,}080$ L rejeté,\\\\"
               "soit $25$ mL retenus par les poumons")
    return barres(lig, largeur=5.0, legende=leg)


FIGURES["en7_air"] = air7()
FIGURES["ex7_cor"] = air7(cor=True)


# ====================================================================== exercice 1 : six récipients
def recipients(cor=False):
    s = "\\begin{tikzpicture}\n"
    items = [
        ("eau\\\\distillée", [(1.0, "otNavy!8")], None, "corps pur"),
        ("jus d’orange\\\\avec pulpe", [(1.0, "orange!35")], "pulpe", "hétérogène"),
        ("eau\\\\minérale", [(1.0, "otNavy!14")], None, "homogène"),
        ("vinaigrette", [(0.55, "red!25"), (0.45, "yellow!45")], None, "hétérogène"),
    ]
    for i, (nom, liq, extra, rep) in enumerate(items):
        x = 1.75 * i
        s += becher(x, 0, liq, nom=nom, larg=1.0, haut=1.4)
        if extra == "pulpe":
            for dx, dy in ((-0.25, 0.25), (0.1, 0.55), (0.3, 0.2), (-0.1, 0.8), (0.25, 0.85), (-0.3, 0.6)):
                s += f"\\fill[orange!80!black] ({x + dx:.2f},{dy:.2f}) circle (0.045);\n"
        if cor:   # hauteurs alternées : deux étiquettes voisines ne se touchent jamais
            s += f"\\node[legV,anchor=south] at ({x:.2f},{1.5 + 0.42 * (i % 2):.2f}) {{{rep}}};\n"
    # ballon d'air et bouteille de dioxygène
    x = 7.1
    s += f"\\draw[verre] ({x:.2f},0.6) circle (0.6);\n\\draw[verre] ({x - 0.12:.2f},1.18) -- ({x - 0.12:.2f},1.45) ({x + 0.12:.2f},1.18) -- ({x + 0.12:.2f},1.45);\n"
    s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{air\\\\(ballon)}};\n"
    x = 8.8
    s += f"\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,rounded corners=4pt] ({x - 0.35:.2f},0) rectangle ({x + 0.35:.2f},1.25);\n"
    s += f"\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] ({x - 0.1:.2f},1.25) rectangle ({x + 0.1:.2f},1.45);\n"
    s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{dioxygène\\\\(bouteille)}};\n"
    if cor:
        s += "\\node[legV,anchor=south] at (7.1,1.5) {homogène};\n\\node[legV,anchor=south] at (8.8,1.92) {corps pur};\n"
        s += "\\node[legG,anchor=north west,align=left] at (-0.6,-1.05) {homogène, hétérogène : mélanges ;\\\\corps pur : une seule espèce chimique};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_recipients"] = recipients()
FIGURES["ex1_cor"] = recipients(cor=True)


# ====================================================================== exercice 2 : masse volumique d'un liquide
M2, V2 = 39.5, 50.0
RHO_TABLE = {"eau": 1.00, "éthanol": 0.79, "huile d’olive": 0.92, "glycérol": 1.26, "acide éthanoïque": 1.05}


def mesure2(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += eprouvette(0, 0, V2, v_max=100, nom="éprouvette", k=0.028)
    s += "\\draw[rappel] (0.4,1.4) -- (0.85,1.4);\n\\node[leg,anchor=west] at (0.87,1.4) {$50{,}0$ mL};\n"
    s += balance(4.0, 0, "$39{,}5$ g", nom="masse du liquide seul")
    if cor:
        s += "\\node[legV,anchor=south,align=center] at (4.0,1.0) {$\\rho = \\dfrac{39{,}5}{50{,}0} = 0{,}790$ g/mL\\\\: éthanol};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_masse"] = mesure2()
FIGURES["ex2_cor"] = mesure2(cor=True)


# ====================================================================== exercice 3 : tests chimiques
def tests(cor=False):
    s = "\\begin{tikzpicture}\n"
    panneaux = [
        ("sulfate\\\\de cuivre\\\\anhydre", "blanc\\\\$\\to$ bleu", "eau"),
        ("gaz dans\\\\l’eau\\\\de chaux", "eau de chaux\\\\troublée", "dioxyde\\\\de carbone"),
        ("bûchette\\\\incandescente", "bûchette\\\\rallumée", "dioxygène"),
        ("flamme\\\\approchée", "petite\\\\détonation", "dihydrogène"),
    ]
    for i, (test, obs, esp) in enumerate(panneaux):
        x = 2.4 * i
        # tube à essais
        s += f"\\draw[verre] ({x - 0.22:.2f},1.6) -- ({x - 0.22:.2f},0.35) arc[start angle=180,end angle=360,radius=0.22] -- ({x + 0.22:.2f},1.6);\n"
        if i == 0:
            s += f"\\fill[blue!45] ({x - 0.2:.2f},0.35) -- ({x + 0.2:.2f},0.35) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
        elif i == 1:
            s += f"\\fill[otInk!18] ({x - 0.2:.2f},0.75) -- ({x + 0.2:.2f},0.75) -- ({x + 0.2:.2f},0.35) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
            s += f"\\draw[otInk!70,line width=0.6pt] ({x + 0.05:.2f},1.9) -- ({x + 0.05:.2f},0.45);\n"
        elif i == 2:
            s += f"\\draw[otOrange!85!black,line width=1.2pt] ({x:.2f},1.9) -- ({x:.2f},1.1);\n\\fill[otOrange] ({x:.2f},1.08) circle (0.06);\n"
        else:
            s += f"\\fill[otOrange!70] ({x:.2f},1.85) ellipse (0.08 and 0.16);\n\\draw[otInk!70,line width=0.8pt] ({x:.2f},1.69) -- ({x:.2f},2.1);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},0.05) {{{test}}};\n"
        s += f"\\node[legN,anchor=north] at ({x:.2f},-1.2) {{{obs}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-2.15) {{{esp}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_tests"] = tests()
FIGURES["ex3_cor"] = tests(cor=True)


# ====================================================================== exercice 6 : eau de mer
M6_EAU, M6_SELS, M6_NACL = 1025.0, 35.0, 27.0     # g pour 1,00 L


def eau_de_mer(cor=False):
    if not cor:
        return tikz(becher(0, 0.8, [(1.0, "otNavy!16")], nom=None, larg=1.4, haut=1.4),
                    "\\node[leg,anchor=west,align=left] at (0.85,1.4) {$1{,}00$ L\\\\d’eau de mer};\n",
                    balance(0, 0, "$1\\,025$ g", nom="masse de l’eau de mer seule"))
    w = M6_SELS / M6_EAU * 100
    return barres([("", [("eau", 100 - w, "otNavy!30", "haut"), (f"sels dissous ${fr(w, 1)}\\ \\%$", w, "otOrange!70", "droite")])],
                  legende="composition en masse de l’eau de mer ;\\\\chlorure de sodium : $27$ g sur les $35$ g de sels,\\\\soit $77\\ \\%$ des sels")


FIGURES["en6_eau_de_mer"] = eau_de_mer()
FIGURES["ex6_cor"] = eau_de_mer(cor=True)


# ====================================================================== exercice 8 : identifier un métal
CUBE8 = (2.00, 21.6)          # arête (cm), masse (g)
OBJET8 = (89.6, 50.0, 60.0)   # masse (g), volume d'eau avant et après immersion (mL)
METAUX = {"aluminium": 2.70, "zinc": 7.13, "fer": 7.87, "cuivre": 8.96, "plomb": 11.3}


def metal(cor=False):
    s = "\\begin{tikzpicture}\n"
    # cube en perspective cavalière
    a = 1.0
    s += f"\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.7pt] (0,0) rectangle ({a},{a});\n"
    s += f"\\filldraw[fill=otInk!5,draw=otInk!70,line width=0.7pt] (0,{a}) -- (0.35,{a + 0.3}) -- ({a + 0.35},{a + 0.3}) -- ({a},{a}) -- cycle;\n"
    s += f"\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt] ({a},0) -- ({a + 0.35},0.3) -- ({a + 0.35},{a + 0.3}) -- ({a},{a}) -- cycle;\n"
    s += "\\draw[otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-0.2) -- (1.0,-0.2);\n\\node[leg,anchor=north] at (0.5,-0.25) {$2{,}00$ cm};\n"
    s += balance(3.0, 0, "$21{,}6$ g", nom="masse du cube")
    # objet immergé : éprouvette avant / après
    k = 0.04
    s += eprouvette(5.9, 0, OBJET8[1], v_max=70, nom="avant", k=k)
    s += eprouvette(7.3, 0, OBJET8[2], v_max=70, nom="après", k=k)
    s += f"\\filldraw[fill=orange!60!brown,draw=otInk!70,line width=0.5pt] (7.15,0.05) -- (7.45,0.08) -- (7.4,0.32) -- (7.18,0.28) -- cycle;\n"
    s += f"\\draw[rappel] (5.55,{50 * k:.2f}) -- (5.25,{50 * k:.2f});\n\\node[leg,anchor=east] at (5.23,{50 * k:.2f}) {{$50{{,}}0$ mL}};\n"
    s += f"\\draw[rappel] (7.65,{60 * k:.2f}) -- (7.9,{60 * k:.2f});\n\\node[leg,anchor=west] at (7.92,{60 * k:.2f}) {{$60{{,}}0$ mL}};\n"
    s += "\\node[legG,anchor=south] at (6.6,3.2) {objet de forme quelconque};\n"
    if cor:
        s += "\\node[legV,anchor=north west] at (0,-0.9) {cube : $\\rho = \\dfrac{21{,}6}{8{,}00} = 2{,}70$ g/cm³ : aluminium ;};\n"
        s += "\\node[legV,anchor=north west] at (0,-1.85) {objet : $\\rho = \\dfrac{89{,}6}{10{,}0} = 8{,}96$ g/cm³ : cuivre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_metal"] = metal()
FIGURES["ex8_cor"] = metal(cor=True)


# ====================================================================== exercice 9 : parfum
V9, RHO9 = 50.0, 0.82
COMPO9 = {"éthanol": 80, "eau": 12, "essences": 8}


def parfum(cor=False):
    if not cor:
        return (r"""\begin{tikzpicture}
\filldraw[fill=violet!8,draw=otInk!70,line width=0.8pt,rounded corners=6pt] (0,0) rectangle (1.6,2.0);
\filldraw[fill=otInk!25,draw=otInk!70,line width=0.7pt] (0.55,2.0) rectangle (1.05,2.35);
\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (0.45,2.35) rectangle (1.15,2.75);
\node[leg,align=center] at (0.8,1.0) {$50$ mL};
\node[leg,anchor=west,align=left] at (1.8,1.6) {masse volumique :\\$0{,}82$ g/mL};
\node[legG,anchor=west,align=left] at (1.8,0.5) {en masse : éthanol $80\ \%$,\\eau $12\ \%$, essences $8\ \%$};
\end{tikzpicture}""")
    m = V9 * RHO9
    parts = [(f"éthanol ${fr(m * 0.80, 1)}$ g", 80, "otNavy!35", "haut"), (f"eau ${fr(m * 0.12, 1)}$ g", 12, "otNavy!15", "bas"),
             (f"essences ${fr(m * 0.08, 1)}$ g", 8, "violet!35", "droite")]
    return barres([("", parts)], legende=f"masse du parfum : $m = {fr(V9, 0)} \\times {fr(RHO9)} = {fr(m, 0)}$ g")


FIGURES["en9_parfum"] = parfum()
FIGURES["ex9_cor"] = parfum(cor=True)


# ====================================================================== exercice 10 : masses volumiques (programme)
RHO10 = {"éthanol": 0.79, "huile": 0.92, "eau": 1.00, "glycérol": 1.26}
M10, V10 = 46.0, 50.0


def rho10(cor=False):
    s = "\\begin{tikzpicture}\n"
    k = 4.0   # cm par g/mL
    for i, (nom, r_) in enumerate(RHO10.items()):
        y = -0.6 * i
        s += f"\\fill[otNavy!35] (0,{y - 0.18:.2f}) rectangle ({r_ * k:.3f},{y + 0.18:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom} : ${fr(r_)}$}};\n"
    yb = -0.6 * (len(RHO10) - 1) - 0.35
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,{yb:.2f}) -- ({1.4 * k:.2f},{yb:.2f});\n"
    for v in (0, 0.5, 1.0):
        s += f"\\draw[otInk!70,line width=0.5pt] ({v * k:.2f},{yb:.2f}) -- ({v * k:.2f},{yb - 0.08:.2f});\n\\node[leg,anchor=north] at ({v * k:.2f},{yb - 0.1:.2f}) {{${fr(v, 1 if v else 0)}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({1.4 * k + 0.05:.2f},{yb - 0.1:.2f}) {{g/mL}};\n"
    if cor:
        r_ = M10 / V10
        s += f"\\draw[otGreenDark,line width=1.0pt,dash pattern=on 3pt off 2pt] ({r_ * k:.3f},0.45) -- ({r_ * k:.3f},{yb:.2f});\n"
        s += f"\\node[legV,anchor=south] at ({r_ * k:.3f},0.47) {{mesure : $\\rho = {fr(r_)}$ g/mL}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_rho"] = rho10()
FIGURES["ex10_cor"] = rho10(cor=True)


# ====================================================================== exercice 11 : eau minérale
ETIQUETTE11 = [("calcium", 80), ("magnésium", 26), ("sodium", 6.5), ("hydrogénocarbonates", 400), ("sulfates", 130)]
RESIDU11 = 600    # mg/L
V11 = 1.5         # L


def eau_minerale(cor=False):
    s = "\\begin{tikzpicture}\n"
    if not cor:
        s += "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.8pt,rounded corners=8pt] (0,0) rectangle (1.3,3.2);\n"
        s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (0.45,3.2) rectangle (0.85,3.5);\n"
        s += "\\node[leg,align=center] at (0.65,1.6) {$1{,}5$ L};\n"
        s += "\\filldraw[fill=white,draw=otInk!60,line width=0.6pt] (1.7,0.0) rectangle (6.6,3.2);\n"
        s += "\\node[legN,anchor=north] at (4.15,3.15) {composition (mg/L)};\n"
        for i, (nom, v) in enumerate(ETIQUETTE11):
            y = 2.55 - 0.42 * i
            s += f"\\node[leg,anchor=west] at (1.85,{y:.2f}) {{{nom}}};\n\\node[leg,anchor=east] at (6.45,{y:.2f}) {{${fr(v, 1 if v % 1 else 0)}$}};\n"
        s += "\\node[leg,anchor=west] at (1.85,0.3) {résidu sec à $180$ °C};\n\\node[leg,anchor=east] at (6.45,0.3) {$600$};\n"
    else:
        k = 0.012   # cm par mg/L
        for i, (nom, v) in enumerate(ETIQUETTE11):
            y = -0.55 * i
            s += f"\\fill[otNavy!35] (0,{y - 0.17:.2f}) rectangle ({v * k:.3f},{y + 0.17:.2f});\n"
            s += f"\\node[leg,anchor=east] at (-0.1,{y:.2f}) {{{nom}}};\n\\node[leg,anchor=west] at ({v * k + 0.08:.3f},{y:.2f}) {{${fr(v, 1 if v % 1 else 0)}$ mg/L}};\n"
        s += "\\node[legV,anchor=north west,align=left] at (-2.6,-2.75) {dans $1{,}5$ L : $120$ mg de calcium ;\\\\résidu sec : $900$ mg de matières dissoutes};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_eau_minerale"] = eau_minerale()
FIGURES["ex11_cor"] = eau_minerale(cor=True)


# ====================================================================== exercice 12 : contrôle d'un miel
M12, V12 = 27.6, 20.0
MIEL_MIN, MIEL_MAX = 1.40, 1.45


def miel(cor=False):
    if not cor:
        return tikz(eprouvette(0, 0, V12, v_max=25, nom="miel", couleur="orange!30", k=0.07, graduations=5),
                    "\\draw[rappel] (0.4,1.4) -- (0.85,1.4);\n\\node[leg,anchor=west] at (0.87,1.4) {$20{,}0$ mL};\n",
                    balance(3.6, 0, "$27{,}6$ g", nom="masse du miel seul"))
    k = 30.0   # cm par g/mL
    v0 = 1.30
    X = lambda v: (v - v0) * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otGreen!30] ({X(MIEL_MIN):.2f},0) rectangle ({X(MIEL_MAX):.2f},0.5);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({X(1.50) + 0.3:.2f},0);\n"
    for i in range(0, 21, 5):
        v = v0 + i / 100
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.2f},0) -- ({X(v):.2f},-0.08);\n\\node[leg,anchor=north] at ({X(v):.2f},-0.1) {{${fr(v)}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({X(1.50) + 0.35:.2f},-0.1) {{g/mL}};\n"
    s += f"\\node[legV,anchor=south] at ({X((MIEL_MIN + MIEL_MAX) / 2):.2f},0.55) {{miel conforme}};\n"
    r_ = M12 / V12
    s += f"\\fill[otOrange!85!black] ({X(r_):.2f},0.25) circle (0.08);\n"
    s += f"\\draw[rappel] ({X(r_):.2f},0.33) -- ({X(r_):.2f},1.15);\n\\node[legO,anchor=south] at ({X(r_):.2f},1.15) {{mesure : ${fr(r_)}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_miel"] = miel()
FIGURES["ex12_cor"] = miel(cor=True)


# ====================================================================== exercice 4, question 5 : un mélange n’a pas de palier (consigne du 23/11)
MELANGE4 = [(0, 25), (3.4, 4.5), (9, 1.0), (12, -5)]   # la solidification commence plus bas et la température continue de baisser
FIGURES["ex4_cor2"] = axe_refroid(
    courbe(CYCLO, "otInk!45", "dash pattern=on 4pt off 2pt") + courbe(MELANGE4, "otOrange!85!black")
    + "\\node[legG,anchor=north west] at (axis cs:-1.5,-15) {tirets gris : corps pur, palier à $6{,}5$ °C};\n"
    + "\\node[legO,anchor=north west] at (axis cs:-1.5,-19.5) {trait orange : mélange, pas de palier};\n",
    -8, 28, "0,10,20")
