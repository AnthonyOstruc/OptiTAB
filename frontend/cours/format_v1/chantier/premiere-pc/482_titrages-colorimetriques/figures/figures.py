# -*- coding: utf-8 -*-
"""Figures de la notion « Titrages colorimétriques » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Montages de titrage, lecture de burette, couleurs avant et après l'équivalence, étiquettes,
courbes n = f(V) calculées ; lectures des corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  verre/.style={otInk!70,line width=0.8pt},
  cadre/.style={draw=otInk!45,line width=0.6pt,rounded corners=4pt},
}
"""

FIGURES = {}
LECT = r"otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt"
GRILLE = r"grid=both, minor grid style={otRule!45,line width=0.25pt}, "

VIOLET, ROSE, VERT_PALE = "violet!65", "magenta!18", "green!10"
BRUN, JAUNE_PALE, BLEU = "brown!65!orange", "yellow!30", "blue!55!black!70"
INCOLORE = "otNavy!5"


def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


# ====================================================================== verrerie
def becher(x, couleur, h=1.0, l=1.3, H=1.5, y=0.0):
    s = f"\\fill[{couleur}] ({x:.2f},{y:.2f}) rectangle ({x + l:.2f},{y + h:.2f});\n"
    s += f"\\draw[verre] ({x:.2f},{y + H:.2f}) -- ({x:.2f},{y:.2f}) -- ({x + l:.2f},{y:.2f}) -- ({x + l:.2f},{y + H:.2f});\n"
    return s


def erlen(x, couleur, y=0.0):
    """Erlenmeyer de base 1.5 cm, col 0.5 cm ; liquide jusqu'à 0.55 cm."""
    s = (f"\\fill[{couleur}] ({x + 0.21:.3f},{y + 0.55:.3f}) -- ({x:.2f},{y:.2f}) -- ({x + 1.5:.2f},{y:.2f}) -- "
         f"({x + 1.29:.3f},{y + 0.55:.3f}) -- cycle;\n")
    s += (f"\\draw[verre] ({x + 0.5:.2f},{y + 1.8:.2f}) -- ({x + 0.5:.2f},{y + 1.3:.2f}) -- ({x:.2f},{y:.2f}) -- "
          f"({x + 1.5:.2f},{y:.2f}) -- ({x + 1.0:.2f},{y + 1.3:.2f}) -- ({x + 1.0:.2f},{y + 1.8:.2f});\n")
    return s


def burette(xc, couleur, haut=5.2, bas=2.3, niveau=4.7):
    """Burette verticale centrée en xc, de bas (pointe) à haut."""
    x0, x1 = xc - 0.13, xc + 0.13
    s = f"\\fill[{couleur}] ({x0:.2f},{bas + 0.45:.2f}) rectangle ({x1:.2f},{niveau:.2f});\n"
    s += f"\\draw[verre] ({x0:.2f},{haut:.2f}) -- ({x0:.2f},{bas + 0.45:.2f});\n"
    s += f"\\draw[verre] ({x1:.2f},{haut:.2f}) -- ({x1:.2f},{bas + 0.45:.2f});\n"
    for k in range(1, 9):
        yy = haut - 0.25 - 0.27 * k
        if yy > bas + 0.55:
            s += f"\\draw[otInk!55,line width=0.4pt] ({x0:.2f},{yy:.2f}) -- ({x0 + 0.11:.2f},{yy:.2f});\n"
    s += f"\\filldraw[fill=otInk!60,draw=otInk!80] ({xc - 0.22:.2f},{bas + 0.38:.2f}) rectangle ({xc + 0.22:.2f},{bas + 0.48:.2f});\n"
    s += f"\\draw[verre] ({xc - 0.05:.2f},{bas + 0.38:.2f}) -- ({xc - 0.05:.2f},{bas:.2f});\n"
    s += f"\\draw[verre] ({xc + 0.05:.2f},{bas + 0.38:.2f}) -- ({xc + 0.05:.2f},{bas:.2f});\n"
    return s


def agitateur(x0, x1):
    return (f"\\filldraw[fill=otInk!14,draw=otInk!60,line width=0.6pt] ({x0:.2f},-0.45) rectangle ({x1:.2f},0);\n")


def montage(c_bur, c_bec, etiquettes, recipient="becher", bain=False, numeros=False):
    """etiquettes : dict burette, titrante, recipient, prise, agitateur → texte (ou numéro)."""
    s = "\\begin{tikzpicture}\n"
    if bain:
        s += "\\fill[otNavy!12] (-0.55,0) rectangle (2.05,0.75);\n"
        s += "\\draw[verre] (-0.55,1.0) -- (-0.55,0) -- (2.05,0) -- (2.05,1.0);\n"
        s += erlen(0, c_bec, y=0.05)
        s += "\\draw[otInk!60,line width=1.0pt] (-0.3,0.2) -- (-0.3,1.6);\n\\fill[red!70] (-0.3,0.2) circle (0.06);\n"
        s += agitateur(-0.75, 2.25)
        xc = 0.75
    elif recipient == "erlen":
        s += erlen(0, c_bec)
        s += agitateur(-0.25, 1.75)
        xc = 0.75
    else:
        s += becher(0.1, c_bec)
        s += agitateur(-0.25, 1.75)
        xc = 0.75
    if not bain:
        s += f"\\fill[otInk!70] ({xc - 0.22:.2f},0.06) rectangle ({xc + 0.22:.2f},0.13);\n"
    s += burette(xc, c_bur)
    pos = {  # point visé, point du texte, ancre
        "burette": ((xc + 0.13, 4.95), (1.55, 5.15), "west"),
        "titrante": ((xc + 0.13, 3.9), (1.55, 3.95), "west"),
        "recipient": ((1.45 if recipient != "erlen" else 1.2, 1.25), (2.3, 1.6), "west"),
        "prise": ((1.2 if recipient != "erlen" else 1.15, 0.5), (2.3, 0.6), "west"),
        "agitateur": ((1.75 if not bain else 2.25, -0.25), (2.3, -0.3), "west"),
    }
    if bain:
        pos["recipient"] = ((2.05, 0.85), (2.5, 1.25), "west")
        pos["prise"] = ((1.05, 0.35), (2.5, 2.2), "west")
        pos["agitateur"] = ((2.25, -0.25), (2.5, -0.3), "west")
    for cle, txt in etiquettes.items():
        (xa, ya), (xt, yt), anc = pos[cle]
        if numeros:
            s += f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt - 0.12:.2f},{yt:.2f});\n"
            s += f"\\node[draw=otNavy,circle,inner sep=1.2pt,font=\\otRegular\\fontsize{{9}}{{10}}\\selectfont,text=otNavy,anchor=west] at ({xt - 0.1:.2f},{yt:.2f}) {{{txt}}};\n"
        else:
            s += f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt - 0.04:.2f},{yt:.2f});\n"
            s += f"\\node[leg,anchor={anc},align=left] at ({xt:.2f},{yt:.2f}) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


NOMS = {"burette": "burette graduée", "titrante": "solution titrante :\\\\permanganate, $c_2$ connue",
        "recipient": "bécher", "prise": "prise d’essai $V_1$ :\\\\ions fer(II) + barreau aimanté",
        "agitateur": "agitateur magnétique"}
FIGURES["c_montage"] = montage(VIOLET, VERT_PALE, NOMS)
FIGURES["en1_montage"] = montage(VIOLET, VERT_PALE, {"burette": "1", "titrante": "2", "recipient": "3", "prise": "4",
                                                      "agitateur": "5"}, numeros=True)
FIGURES["ex1_cor"] = montage(VIOLET, VERT_PALE, {"burette": "1. burette graduée", "titrante": "2. solution titrante",
                                                  "recipient": "3. bécher", "prise": "4. prise d’essai\\\\et barreau aimanté",
                                                  "agitateur": "5. agitateur magnétique"})
FIGURES["en5_montage"] = montage(INCOLORE, BRUN, {"titrante": "thiosulfate de sodium,\\\\incolore, $c_2$",
                                                  "prise": "$V_1 = 20{,}0$ mL de\\\\solution de diiode, brune"})
FIGURES["en9_vin"] = montage("brown!45!orange", "yellow!18", {"titrante": "diiode, $c_2$",
                                                               "prise": "$V_1 = 25{,}0$ mL de vin blanc\\\\+ empois d’amidon"},
                             recipient="erlen")
FIGURES["en12_bainmarie"] = montage(VIOLET, INCOLORE, {"titrante": "permanganate\\\\de potassium",
                                                        "recipient": "bain-marie vers 60 °C",
                                                        "prise": "acide oxalique\\\\acidifié, $V_1 = 10{,}0$ mL"},
                                    bain=True)


# ====================================================================== lecture de la burette
def zoom(v0, lecture, titre, couleur=VIOLET, oeil=False, x=0.0):
    """Portion de burette de v0 à v0 + 1,5 mL ; 0,1 mL = 0,25 cm ; les graduations croissent vers le bas."""
    k = 2.5
    yv = lambda v: -(v - v0) * k
    xg, xd = x, x + 0.9
    s = ""
    ys, yb = yv(lecture - 0.05), yv(lecture)
    s += (f"\\fill[{couleur}] ({xg:.2f},{ys:.3f}) .. controls ({xg + 0.2:.2f},{yb:.3f}) and ({xd - 0.2:.2f},{yb:.3f}) .. "
          f"({xd:.2f},{ys:.3f}) -- ({xd:.2f},{yv(v0 + 1.5):.3f}) -- ({xg:.2f},{yv(v0 + 1.5):.3f}) -- cycle;\n")
    s += f"\\draw[otInk!70,line width=0.5pt] ({xg:.2f},{ys:.3f}) .. controls ({xg + 0.2:.2f},{yb:.3f}) and ({xd - 0.2:.2f},{yb:.3f}) .. ({xd:.2f},{ys:.3f});\n"
    s += f"\\draw[verre] ({xg:.2f},0.15) -- ({xg:.2f},{yv(v0 + 1.5):.3f});\n\\draw[verre] ({xd:.2f},0.15) -- ({xd:.2f},{yv(v0 + 1.5):.3f});\n"
    for i in range(16):
        v = round(v0 + 0.1 * i, 2)
        L = 0.42 if i % 10 == 0 else (0.3 if i % 5 == 0 else 0.18)
        s += f"\\draw[otInk,line width=0.45pt] ({xg:.2f},{yv(v):.3f}) -- ({xg + L:.2f},{yv(v):.3f});\n"
        if i % 10 == 0:
            s += f"\\node[leg,anchor=east] at ({xg - 0.06:.2f},{yv(v):.3f}) {{{int(round(v))}}};\n"
    s += f"\\node[legN,anchor=south] at ({(xg + xd) / 2:.2f},0.2) {{{titre}}};\n"
    if oeil:
        s += f"\\draw[{LECT}] ({xg - 0.2:.2f},{yb:.3f}) -- ({xd + 1.6:.2f},{yb:.3f});\n"
        s += (f"\\draw[otInk,line width=0.7pt] ({xd + 1.95:.2f},{yb + 0.17:.3f}) .. controls ({xd + 1.7:.2f},{yb + 0.05:.3f}) and "
              f"({xd + 1.7:.2f},{yb - 0.05:.3f}) .. ({xd + 1.95:.2f},{yb - 0.17:.3f});\n")
        s += f"\\fill[otInk] ({xd + 1.8:.2f},{yb:.3f}) circle (0.05);\n"
        s += f"\\node[legV,anchor=west,align=left] at ({xd + 2.05:.2f},{yb:.3f}) {{œil à la hauteur\\\\du bas du ménisque}};\n"
    return s


FIGURES["c_menisque"] = tikz(zoom(8.0, 8.35, "lecture : $8{,}35$ mL", oeil=True))
FIGURES["en3_burette"] = tikz(zoom(0.0, 0.60, "au début"), zoom(12.0, 12.80, "à l’équivalence", x=2.6))


# ====================================================================== couleurs avant / après
def bechers(liste, ecart=2.4):
    """liste de (couleur, légende, goutte) ; goutte = couleur d'une goutte qui tombe ou None."""
    s = "\\begin{tikzpicture}\n"
    for i, (coul, leg, goutte) in enumerate(liste):
        x = i * ecart
        s += becher(x, coul)
        if goutte:
            s += f"\\fill[{goutte}] ({x + 0.65:.2f},1.25) circle (0.07);\n"
            s += f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({x + 0.65:.2f},1.95) -- ({x + 0.65:.2f},1.42);\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.65:.2f},-0.08) {{{leg}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_couleurs"] = bechers([(VERT_PALE, "avant : la goutte\\\\violette se\\\\décolore", VIOLET),
                                 (ROSE, "équivalence :\\\\rose pâle\\\\persistant", None),
                                 ("violet!45", "après : violet,\\\\permanganate\\\\en excès", None)], ecart=2.75)
FIGURES["ex5_cor"] = bechers([(BRUN, "1. brun\\\\diiode", None),
                              (JAUNE_PALE, "2. jaune pâle\\\\peu de diiode", None),
                              (BLEU, "3. bleu foncé\\\\+ amidon", None),
                              (INCOLORE, "4. incolore\\\\équivalence", None)], ecart=2.4)
FIGURES["ex9_cor"] = bechers([("yellow!18", "avant :\\\\jaune pâle\\\\(couleur du vin)", "brown!45!orange"),
                              ("blue!40!black!45", "après : bleu\\\\persistant, diiode\\\\en excès", None)], ecart=3.4)
FIGURES["ex11_cor"] = bechers([("orange!55", "avant : orangé,\\\\vitamine C\\\\en excès", "brown!45!orange"),
                               ("brown!55!green!60!black", "après : brun-vert\\\\sombre, diiode\\\\en excès", None)], ecart=3.4)


def ex10_cor():
    s = "\\begin{tikzpicture}\n"
    for i, (coul, ppt, leg) in enumerate((("yellow!45", "white", "avant : précipité blanc\\\\dans la solution jaune"),
                                          ("orange!45!red!60", "red!55!brown", "après : teinte\\\\rouge brique"))):
        x = 3.2 * i
        s += becher(x, coul)
        s += f"\\fill[{ppt}] ({x:.2f},0) rectangle ({x + 1.3:.2f},0.22);\n\\draw[otInk!40,line width=0.3pt] ({x:.2f},0.22) -- ({x + 1.3:.2f},0.22);\n"
        for px, py in ((0.25, 0.5), (0.55, 0.75), (0.9, 0.45), (1.1, 0.8), (0.4, 0.95)):
            s += f"\\filldraw[fill={ppt},draw=otInk!35,line width=0.3pt] ({x + px:.2f},{py:.2f}) circle (0.045);\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.65:.2f},-0.08) {{{leg}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_cor"] = ex10_cor()


# ====================================================================== bandes de couleurs (exercice 7)
def ex7_cor():
    cas = [("1. $\\mathrm{H_2O_2}$ + permanganate", INCOLORE, ROSE),
           ("2. diiode + thiosulfate", BLEU, INCOLORE),
           ("3. vitamine C + diiode", INCOLORE, BLEU),
           ("4. fer(II) + dichromate", "green!45!black!55", "olive!70!orange")]
    s = "\\begin{tikzpicture}\n"
    s += "\\node[legN] at (4.75,0.45) {avant};\n\\node[legN] at (5.95,0.45) {après};\n"
    for i, (nom, av, ap) in enumerate(cas):
        y = -0.7 * i
        s += f"\\node[leg,anchor=west] at (0,{y:.2f}) {{{nom}}};\n"
        s += f"\\filldraw[fill={av},draw=otInk!45,line width=0.5pt] (4.3,{y - 0.22:.2f}) rectangle (5.2,{y + 0.22:.2f});\n"
        s += f"\\filldraw[fill={ap},draw=otInk!45,line width=0.5pt] (5.5,{y - 0.22:.2f}) rectangle (6.4,{y + 0.22:.2f});\n"
    s += "\\node[legG,anchor=north] at (3.0,-2.45) {cas 4 : changement peu net, un indicateur est utile};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex7_cor"] = ex7_cor()


# ====================================================================== courbes n = f(V)
def courbes(nFe0, VE, c2, vmax, ymax, yticks, xticks, points=None, largeur=7.0):
    """Ions fer(II) restants, ions fer(III) formés et permanganate en excès (mmol) ; un MnO4- pour cinq Fe2+."""
    corps = (f"\\addplot[otNavy,line width=1.3pt,domain=0:{VE},samples=2] {{{nFe0} - 5*{c2}*x}};\n"
             f"\\addlegendentry{{$\\mathrm{{Fe^{{2+}}}}$ restants}}\n"
             f"\\addplot[otNavy,line width=1.3pt,domain={VE}:{vmax},samples=2,forget plot] {{0}};\n"
             f"\\addplot[otGreenDark!70,line width=1.1pt,domain=0:{VE},samples=2] {{5*{c2}*x}};\n"
             f"\\addlegendentry{{$\\mathrm{{Fe^{{3+}}}}$ formés}}\n"
             f"\\addplot[otGreenDark!70,line width=1.1pt,domain={VE}:{vmax},samples=2,forget plot] {{{nFe0}}};\n"
             f"\\addplot[violet!80,line width=1.3pt,domain=0:{VE},samples=2] {{0}};\n"
             f"\\addlegendentry{{$\\mathrm{{MnO_4^{{-}}}}$ en excès}}\n"
             f"\\addplot[violet!80,line width=1.3pt,domain={VE}:{vmax},samples=2,forget plot] {{{c2}*(x-{VE})}};\n"
             f"\\draw[{LECT}] (axis cs:{VE},0) -- (axis cs:{VE},{ymax * 0.97:.3f});\n"
             f"\\node[legV,anchor=north east,fill=white,inner sep=1pt] at (axis cs:{VE},{ymax * 0.97:.3f}) "
             f"{{$V_{{\\mathrm{{E}}}} = {str(VE).replace('.', '{,}')}$ mL}};\n")
    if points:
        for v, n, coul in points:
            corps += f"\\fill[{coul}] (axis cs:{v},{n}) circle (2.2pt);\n"
    return tikz(axe(
        f"width={largeur}cm, height=4.8cm, xmin=0, xmax={vmax}, ymin=0, ymax={ymax}, xtick={{{xticks}}}, "
        f"ytick={{{yticks}}}, minor x tick num=1, minor y tick num=1, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, "
        r"legend style={font=\otRegular\fontsize{9}{10.5}\selectfont, draw=otRule, fill=white, cells={anchor=west}, "
        r"at={(0.99,0.45)}, anchor=east}, xlabel={$V$ (mL)}, ylabel={$n$ (mmol)}", corps))


FIGURES["c_quantites"] = courbes(1.25, 12.5, 0.02, 20, 1.65, "0,0.2,...,1.2", "0,5,...,20")
FIGURES["ex2_cor"] = courbes(1.00, 10.0, 0.02, 20, 1.2, "0,0.2,...,1", "0,5,...,20",
                             points=[(5, 0.5, "otNavy"), (15, 0.1, "violet!80")])
FIGURES["ex8_cor"] = courbes(1.25, 12.5, 0.02, 20, 1.65, "0,0.2,...,1.2", "0,5,...,20",
                             points=[(0, 1.25, "otNavy"), (5, 0.75, "otNavy"), (10, 0.25, "otNavy"),
                                     (15, 0.05, "violet!80"), (20, 0.15, "violet!80")])


# ====================================================================== dilutions
def chaine(etapes, fleches):
    """etapes : liste de (dessin, légende) ; fleches : légendes des flèches."""
    s = "\\begin{tikzpicture}\n"
    x = 0
    for i, (dessin, leg) in enumerate(etapes):
        s += dessin(x)
        s += f"\\node[leg,anchor=north] at ({x + 0.6:.2f},-0.08) {{{leg}}};\n"
        if i < len(fleches):
            s += f"\\draw[otNavy,line width=1.0pt,-{{Stealth[length=2.2mm]}}] ({x + 1.6:.2f},0.75) -- ({x + 2.65:.2f},0.75);\n"
            s += f"\\node[legN,anchor=south] at ({x + 2.12:.2f},0.8) {{{fleches[i]}}};\n"
        x += 3.0
    return s + "\\end{tikzpicture}"


def flacon(coul):
    return lambda x: (f"\\fill[{coul}] ({x + 0.15:.2f},0) rectangle ({x + 1.05:.2f},1.0);\n"
                      f"\\draw[verre,rounded corners=2pt] ({x + 0.15:.2f},1.35) -- ({x + 0.15:.2f},0) -- ({x + 1.05:.2f},0) -- ({x + 1.05:.2f},1.35) -- ({x + 0.85:.2f},1.5) -- ({x + 0.85:.2f},1.75) -- ({x + 0.35:.2f},1.75) -- ({x + 0.35:.2f},1.5) -- cycle;\n")


def fiole(coul):
    return lambda x: (f"\\fill[{coul}] ({x + 0.6:.2f},0.45) circle (0.45);\n"
                      f"\\fill[{coul}] ({x + 0.5:.2f},0.8) rectangle ({x + 0.7:.2f},1.55);\n"
                      f"\\draw[verre] ({x + 0.5:.2f},1.9) -- ({x + 0.5:.2f},0.86) arc[start angle=103,end angle=437,radius=0.46] -- ({x + 0.7:.2f},1.9);\n"
                      f"\\draw[otInk,line width=0.6pt] ({x + 0.46:.2f},1.55) -- ({x + 0.74:.2f},1.55);\n")


def erl(coul):
    return lambda x: erlen(x - 0.15, coul)


def gelule(x):
    return (f"\\filldraw[fill=red!45,draw=red!45!black,line width=0.6pt,rounded corners=0.18cm] ({x + 0.2:.2f},0.55) rectangle ({x + 0.65:.2f},0.95);\n"
            f"\\filldraw[fill=otInk!15,draw=otInk!60,line width=0.6pt,rounded corners=0.18cm] ({x + 0.6:.2f},0.55) rectangle ({x + 1.05:.2f},0.95);\n")


FIGURES["ex4_cor"] = chaine([(flacon("otNavy!8"), "solution\\\\commerciale, $c_0$"),
                             (fiole("otNavy!6"), "solution diluée\\\\$10$ fois : $c_1 = c_0 / 10$"),
                             (erl("otNavy!6"), "prise d’essai\\\\$V_1 = 10{,}0$ mL")],
                            ["dilution", "pipette"])
FIGURES["ex6_cor"] = chaine([(gelule, "une gélule"),
                             (fiole("green!8"), "fiole de\\\\$100{,}0$ mL"),
                             (erl("green!8"), "prise d’essai\\\\$10{,}0$ mL, un dixième")],
                            ["dissolution", "pipette"])


# ====================================================================== documents et étiquettes
def etiquette(lignes, titre, couleur="otNavy", largeur=5.6):
    s = "\\begin{tikzpicture}\n"
    h = 0.78 + 0.42 * len(lignes)
    s += f"\\filldraw[fill={couleur}!6,draw={couleur},line width=0.9pt,rounded corners=5pt] (0,0) rectangle ({largeur:.2f},{-h:.2f});\n"
    s += f"\\draw[{couleur},line width=0.7pt] (0.15,-0.56) -- ({largeur - 0.15:.2f},-0.56);\n"
    s += f"\\node[leg,text={couleur},anchor=center] at ({largeur / 2:.2f},-0.28) {{{titre}}};\n"
    for i, l in enumerate(lignes):
        s += f"\\node[leg,anchor=west] at (0.25,{-0.85 - 0.42 * i:.2f}) {{{l}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_etiquette"] = etiquette(["Fer : 80 mg par gélule", "(sous forme d’ions fer(II))", "Vitamine C : 30 mg par gélule"],
                                     "Complément alimentaire", couleur="otGreenDark")
FIGURES["en10_etiquette"] = etiquette(["Calcium : 80 mg/L", "Magnésium : 26 mg/L", "Sodium : 7 mg/L",
                                       "Chlorures : 45 mg/L", "Hydrogénocarbonates : 360 mg/L"],
                                      "Eau minérale : composition", largeur=6.4)
FIGURES["en11_jus"] = etiquette(["Pur jus d’orange, sans sucres ajoutés", "Vitamine C : 40 mg pour 100 mL",
                                 "À conserver au frais après ouverture"], "Jus d’orange", couleur="orange!85!black", largeur=7.0)


def en4_flacon():
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!6] (0,0) rectangle (2.0,2.0);\n"
    s += "\\draw[verre,rounded corners=3pt] (0,2.4) -- (0,0) -- (2.0,0) -- (2.0,2.4) -- (1.4,2.65) -- (1.4,3.0) -- (0.6,3.0) -- (0.6,2.65) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otNavy,line width=0.7pt] (0.12,0.4) rectangle (1.88,1.8);\n"
    s += "\\node[legN] at (1.0,1.42) {Eau};\n\\node[legN] at (1.0,1.06) {oxygénée};\n"
    s += "\\node[leg,text=red!70!black] at (1.0,0.7) {10 vol.};\n"
    s += "\\node[legG,anchor=west,align=left] at (2.3,1.6) {« 10 volumes » : un litre\\\\libère 10 L de dioxygène};\n"
    s += "\\node[legG,anchor=west,align=left] at (2.3,0.7) {(mesurés à 0 °C, sous la\\\\pression atmosphérique)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_flacon"] = en4_flacon()
