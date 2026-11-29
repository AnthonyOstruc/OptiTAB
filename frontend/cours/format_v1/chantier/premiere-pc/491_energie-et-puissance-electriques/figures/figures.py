# -*- coding: utf-8 -*-
"""Figures de la notion « Énergie et puissance électriques » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Circuits normalisés (générateur, conducteur ohmique, lampe, moteur, ampèremètre, voltmètre), caractéristique d'une
source réelle, chaînes énergétiques en bandes, diagrammes en barres. Valeurs des graphiques calculées.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  fil/.style={otInk!80,line width=0.9pt},
  vec/.style={line width=1.2pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fl(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}")


# ====================================================================== dipôles normalisés (horizontaux, centrés en x)
def generateur(x, y, lab="", vertical=True):
    """Source de tension : cercle traversé par le fil ; borne + en haut."""
    s = f"\\draw[fil] ({x:.2f},{y - 0.6:.2f}) -- ({x:.2f},{y - 0.32:.2f}) ({x:.2f},{y + 0.32:.2f}) -- ({x:.2f},{y + 0.6:.2f});\n"
    s += f"\\draw[fil,fill=white] ({x:.2f},{y:.2f}) circle (0.32);\n\\draw[fil] ({x:.2f},{y - 0.32:.2f}) -- ({x:.2f},{y + 0.32:.2f});\n"
    s += f"\\node[legR,anchor=south east] at ({x - 0.12:.2f},{y + 0.28:.2f}) {{$+$}};\n"
    if lab:
        s += f"\\node[leg,anchor=east] at ({x - 0.42:.2f},{y:.2f}) {{{lab}}};\n"
    return s


def resistance(x, y, lab="", w=0.9):
    s = f"\\draw[fil,fill=white] ({x - w / 2:.2f},{y - 0.15:.2f}) rectangle ({x + w / 2:.2f},{y + 0.15:.2f});\n"
    if lab:
        s += f"\\node[leg,anchor=south] at ({x:.2f},{y + 0.18:.2f}) {{{lab}}};\n"
    return s


def lampe(x, y, lab=""):
    r = 0.25
    s = f"\\draw[fil,fill=white] ({x:.2f},{y:.2f}) circle ({r});\n"
    s += f"\\draw[fil] ({x - 0.177:.3f},{y - 0.177:.3f}) -- ({x + 0.177:.3f},{y + 0.177:.3f}) ({x - 0.177:.3f},{y + 0.177:.3f}) -- ({x + 0.177:.3f},{y - 0.177:.3f});\n"
    if lab:
        s += f"\\node[leg,anchor=south] at ({x:.2f},{y + 0.28:.2f}) {{{lab}}};\n"
    return s


def moteur(x, y, lab=""):
    s = f"\\draw[fil,fill=white] ({x:.2f},{y:.2f}) circle (0.28);\n\\node[leg] at ({x:.2f},{y:.2f}) {{M}};\n"
    if lab:
        s += f"\\node[leg,anchor=south] at ({x:.2f},{y + 0.3:.2f}) {{{lab}}};\n"
    return s


def appareil(x, y, lettre, couleur="otNavy"):
    return (f"\\draw[fil,fill=white] ({x:.2f},{y:.2f}) circle (0.26);\n"
            f"\\node[leg,text={couleur}] at ({x:.2f},{y:.2f}) {{{lettre}}};\n")


# ====================================================================== circuit de mesure
def circuit(lettres=("A", "V"), cor=False, valeurs=None):
    """Générateur à gauche, ampèremètre en haut, conducteur ohmique à droite, voltmètre en dérivation."""
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[fil] (0,0.6) -- (0,1.6) -- (1.24,1.6) (1.76,1.6) -- (3.0,1.6) -- (3.0,0.45) (3.0,-0.45) -- (3.0,-1.0) -- (0,-1.0) -- (0,-0.6);\n"
    s += generateur(0, 0, "$G$")
    s += appareil(1.5, 1.6, lettres[0], "otNavy" if lettres[0] == "A" else "otInk")
    s += f"\\draw[fil,fill=white] (2.85,-0.45) rectangle (3.15,0.45);\n\\node[leg,anchor=west] at (3.2,0.55) {{$R$}};\n"
    s += "\\draw[fil] (3.0,0.9) -- (4.3,0.9) -- (4.3,0.26) (4.3,-0.26) -- (4.3,-0.75) -- (3.0,-0.75);\n"
    s += "\\fill[otInk] (3.0,0.9) circle (0.05) (3.0,-0.75) circle (0.05);\n"
    s += appareil(4.3, 0, lettres[1], "otNavy" if lettres[1] == "V" else "otInk")
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2mm]}] (0.65,1.6) -- (0.95,1.6);\n\\node[legN,anchor=south] at (0.8,1.72) {$I$};\n"
    if cor:
        s += "\\node[legG,anchor=south west,align=left] at (1.85,1.66) {ampèremètre :\\\\en série};\n"
        s += f"\\node[legG,anchor={'south west' if valeurs else 'west'},align=left] at (4.65,{0.05 if valeurs else 0}) {{voltmètre :\\\\en dérivation}};\n"
    if valeurs:
        s += f"\\node[legO,anchor=north] at (1.5,1.3) {{{valeurs[0]}}};\n"
        s += f"\\node[legO,anchor={'north west' if cor else 'west'}] at (4.65,{-0.05 if cor else 0}) {{{valeurs[1]}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_circuit"] = circuit(cor=True)
FIGURES["en2_circuit"] = circuit(lettres=("1", "2"), valeurs=("$0{,}25$", "$6{,}0$"))
FIGURES["ex2_cor"] = circuit(cor=True, valeurs=("$I = 0{,}25$ A", "$U = 6{,}0$ V"))


# ====================================================================== porteurs de charge dans un fil
def fil_charges(cor=False, sens=-1):
    """sens = -1 : électrons vers la gauche (courant vers la droite) ; sens = +1 : l'inverse."""
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otOrange!20] (0,0) rectangle (6.0,0.9);\n\\draw[otOrange!70!black,line width=0.7pt] (0,0) -- (6.0,0) (0,0.9) -- (6.0,0.9);\n"
    for i, (x, y) in enumerate(((0.55, 0.3), (1.3, 0.62), (2.0, 0.25), (2.8, 0.55), (3.6, 0.3), (4.3, 0.65), (5.0, 0.35), (5.55, 0.62))):
        s += f"\\shade[ball color=otNavy!70] ({x:.2f},{y:.2f}) circle (0.09);\n"
        s += f"\\draw[otNavy!70,line width=0.7pt,-{{Stealth[length=1.4mm]}}] ({x + 0.15 * sens:.2f},{y:.2f}) -- ({x + 0.5 * sens:.2f},{y:.2f});\n"
    s += "\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (3.25,-0.15) -- (3.25,1.0);\n\\node[legG,anchor=north] at (3.25,-0.18) {section du fil};\n"
    cote = "gauche" if sens < 0 else "droite"
    s += f"\\node[legN,anchor=west,align=left] at (6.2,0.45) {{électrons libres :\\\\ils se déplacent\\\\vers la {cote}}};\n"
    if cor:
        a, b = (2.65, 3.85) if sens < 0 else (3.85, 2.65)
        s += f"\\draw[red!70!black,line width=1.2pt,-{{Stealth[length=2.4mm]}}] ({a},1.18) -- ({b},1.18);\n\\node[legR,anchor=south] at (3.25,1.4) {{sens conventionnel du courant $I$}};\n"
    else:
        s += "\\node[legG,anchor=south] at (3.25,1.08) {fil de cuivre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_fil"] = fil_charges(cor=True, sens=1)
FIGURES["en1_fil"] = fil_charges()
FIGURES["ex1_cor"] = fil_charges(cor=True)


# ====================================================================== caractéristique d'une source réelle
I4 = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
U4 = [4.50, 4.20, 3.90, 3.60, 3.30, 3.00]


def caracteristique(points=True, droite=True, E=4.5, r=1.5, notes=False):
    corps = ""
    if droite:
        corps += f"\\addplot[otNavy,line width=1.1pt,domain=0:1.2] {{{E}-{r}*x}};\n"
    if points:
        corps += "\\addplot[only marks,mark=*,mark size=2pt,otOrange] coordinates {" + " ".join(f"({i},{u})" for i, u in zip(I4, U4)) + "};\n"
    if notes:
        corps += "\\node[legN,anchor=south west,fill=white,inner sep=1pt] at (axis cs:0.02,4.62) {$E = 4{,}5$ V (à vide)};\n"
        corps += "\\draw[otGreenDark,line width=0.6pt] (axis cs:0.2,4.2) -- (axis cs:0.8,4.2) -- (axis cs:0.8,3.3);\n"
        corps += "\\node[legV,anchor=south,inner sep=1pt] at (axis cs:0.5,4.22) {$\\Delta I = 0{,}60$ A};\n"
        corps += "\\node[legV,anchor=west,fill=white,inner sep=1pt] at (axis cs:0.82,3.75) {$\\Delta U = -0{,}90$ V};\n"
        corps += "\\node[legO,anchor=north east,align=right,fill=white,inner sep=1pt] at (axis cs:1.18,2.6) {$U = E - r I$\\\\$r = \\dfrac{0{,}90}{0{,}60} = 1{,}5\\ \\Omega$};\n"
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
        "width=7cm, height=4.8cm, xmin=0, xmax=1.2, ymin=0, ymax=5.2, xtick={0,0.2,...,1.2}, ytick={0,1,...,5}, "
        "xticklabels={$0$,$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$,$1{,}0$,$1{,}2$}, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
        "xlabel={$I$ (A)}, ylabel={$U$ (V)}]\n" + corps + "\\end{axis}\n")


FIGURES["c_caracteristique"] = caracteristique(points=False, notes=True)
FIGURES["en4_points"] = caracteristique(droite=False)
FIGURES["ex4_cor"] = caracteristique(notes=True)


# ====================================================================== chaînes énergétiques (bandes)
def bandes(total, utile, lab_t, lab_u, lab_p, k, couleur_u="otGreenDark!65"):
    H, Hu = total * k, utile * k
    L, r = H - Hu, 0.3
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otNavy!45] (0,0) rectangle (2,{H:.3f});\n"
    s += (f"\\fill[{couleur_u}] (2,{L:.3f}) -- (4.6,{L:.3f}) -- (4.6,{L - 0.15:.3f}) -- (5.2,{L + Hu / 2:.3f}) -- "
          f"(4.6,{H + 0.15:.3f}) -- (4.6,{H:.3f}) -- (2,{H:.3f}) -- cycle;\n")
    if L > 0.02:
        s += (f"\\fill[otOrange!60] (2,0) -- (2,{L:.3f}) arc[start angle=90,end angle=0,radius={L + r:.3f}] -- ++(0,-0.7) -- "
              f"++(0.15,0) -- ({2 + r + L / 2:.3f},{-r - 0.7 - 0.55:.3f}) -- ({2 + r - 0.15:.3f},{-r - 0.7:.3f}) -- ({2 + r:.3f},{-r - 0.7:.3f}) -- "
              f"({2 + r:.3f},{-r:.3f}) arc[start angle=0,end angle=90,radius={r:.3f}] -- cycle;\n")
        s += f"\\node[legO,anchor=north,align=center] at ({2 + r + L / 2:.3f},{-r - 1.3:.3f}) {{{lab_p}}};\n"
    s += f"\\node[legN,anchor=south,align=center] at (1,{H + 0.08:.3f}) {{{lab_t}}};\n"
    s += f"\\node[legV,anchor=west,align=left] at (5.3,{L + Hu / 2:.3f}) {{{lab_u}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_chaine"] = bandes(100, 80, "énergie électrique\\\\reçue : $100\\ \\%$", "énergie mécanique\\\\utile : $80\\ \\%$",
                             "énergie thermique perdue\\\\(effet Joule, frottements) : $20\\ \\%$", 0.016)
FIGURES["ex7_cor"] = bandes(30, 24, "électrique reçue :\\\\$30$ W", "mécanique utile :\\\\$24$ W", "pertes thermiques : $6{,}0$ W", 0.06)
FIGURES["ex8_cor"] = bandes(4.5, 4.0, "puissance totale\\\\$E I = 4{,}5$ W", "reçue par $R$ :\\\\$4{,}0$ W",
                            "effet Joule dans la pile :\\\\$r I^2 = 0{,}50$ W", 0.36)
FIGURES["ex9_cor"] = bandes(18.1, 15.4, "fournie par le\\\\chargeur : $18{,}1$ Wh", "stockée dans la\\\\batterie : $15{,}4$ Wh",
                            "pertes thermiques : $2{,}7$ Wh", 0.09)
FIGURES["ex11_cor"] = bandes(396, 334, "électrique reçue :\\\\$396$ kJ", "reçue par l’eau :\\\\$334$ kJ",
                             "pertes : $62$ kJ", 0.0045)


# ====================================================================== barres
def barres(titre, lignes, unite, k, d=0):
    """d : nombre de décimales, commun ou une valeur par ligne ; une ligne peut porter un commentaire en 4e position."""
    s = "\\begin{tikzpicture}\n"
    for i, (nom, v, c, *note) in enumerate(lignes):
        y = -0.6 * i
        di = d[i] if isinstance(d, (list, tuple)) else d
        s += f"\\fill[{c}] (0,{y - 0.2:.2f}) rectangle ({v * k:.3f},{y + 0.2:.2f});\n"
        s += f"\\node[leg,anchor=east] at (-0.08,{y:.2f}) {{{nom}}};\n"
        s += f"\\node[leg,anchor=west] at ({v * k + 0.06:.3f},{y:.2f}) {{${fl(v, di)}$ {unite}{(' ' + note[0]) if note else ''}}};\n"
    s += f"\\draw[otInk!60,line width=0.6pt] (0,0.32) -- (0,{-0.6 * (len(lignes) - 1) - 0.32:.2f});\n"
    s += f"\\node[legN,anchor=south west] at (-0.08,0.42) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex3_cor"] = barres("énergie consommée par utilisation", [("bouilloire, $4$ min", 0.147, "otNavy!55"),
                                                                    ("four, $1$ h", 2.0, "otOrange!70"),
                                                                    ("téléviseur, $4$ h", 0.40, "otGreenDark!60")], "kWh", 2.0, [3, 1, 2])
FIGURES["ex6_cor"] = barres("pertes par effet Joule dans la ligne", [("sous $20$ kV", 12.5, "otOrange!70"),
                                                                     ("sous $400$ kV", 0.031, "otGreenDark!60", "($400$ fois moins)")],
                            "kW", 0.32, [1, 3])
FIGURES["ex10_cor"] = barres("énergie consommée en un an ($1\\,000$ h)", [("halogène $50$ W", 50, "otOrange!70"),
                                                                         ("LED $7$ W", 7, "otGreenDark!60")], "kWh", 0.08, 0)
FIGURES["en10_lampes"] = barres("puissance électrique pour le même éclairement", [("halogène", 50, "otOrange!70"),
                                                                                   ("LED", 7, "otGreenDark!60")], "W", 0.08, 0)
FIGURES["ex12_cor"] = barres("autonomie de la batterie ($360$ Wh)", [("assistance $120$ W", 3.0, "otGreenDark!60"),
                                                                     ("assistance $150$ W", 2.4, "otNavy!55"),
                                                                     ("assistance $250$ W", 1.4, "otOrange!70")], "h", 1.2, 1)


# ====================================================================== situations des exercices
def plaque(lignes, titre):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!8,draw=otInk!70,line width=0.8pt,rounded corners=3pt] (0,0) rectangle (3.4,2.0);\n"
    s += f"\\node[legN,anchor=south] at (1.7,2.05) {{{titre}}};\n"
    for i, l in enumerate(lignes):
        s += f"\\node[leg,anchor=west] at (0.25,{1.65 - 0.43 * i:.2f}) {{{l}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_plaque"] = plaque(["bouilloire", "$230$ V $\\sim$ $50$ Hz", "$2\\,200$ W", "capacité : $1{,}7$ L"], "plaque signalétique")
FIGURES["en11_plaque"] = plaque(["bouilloire", "$230$ V $\\sim$ $50$ Hz", "$2\\,200$ W", "capacité : $1{,}0$ L"], "plaque signalétique")


def radiateur():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[fil] (0,0.6) -- (0,1.3) -- (3.0,1.3) -- (3.0,0.45) (3.0,-0.45) -- (3.0,-0.9) -- (0,-0.9) -- (0,-0.6);\n"
    s += "\\draw[fil] (0,-0.6) -- (0,0.6);\n\\draw[fil,fill=white] (0,0) circle (0.32);\n\\node[leg] at (0,0) {$\\sim$};\n"
    s += "\\node[leg,anchor=east] at (-0.4,0) {secteur $230$ V};\n"
    s += "\\draw[fil,fill=white] (2.85,-0.45) rectangle (3.15,0.45);\n\\node[leg,anchor=west,align=left] at (3.25,0) {résistance\\\\chauffante\\\\$R = 26{,}5\\ \\Omega$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_radiateur"] = radiateur()
FIGURES["ex5_cor"] = bandes(2000, 2000, "électrique reçue :\\\\$2\\,000$ W", "thermique :\\\\$2\\,000$ W", "", 0.0008)


def ligne_ht():
    s = "\\begin{tikzpicture}\n"
    s += "\\node[boite,text width=1.8cm] (c) at (0,0) {centrale\\\\$1{,}0$ MW};\n"
    s += "\\node[boite,text width=1.8cm] (v) at (6.0,0) {ville};\n"
    s += "\\draw[fil] (c.east) -- (v.west);\n"
    s += "\\draw[fil,fill=white] (2.6,-0.15) rectangle (3.4,0.15);\n\\node[leg,anchor=south] at (3.0,0.2) {ligne : $R = 5{,}0\\ \\Omega$};\n"
    s += "\\node[legG,anchor=north,align=center] at (3.0,-0.3) {tension de transport :\\\\$20$ kV ou $400$ kV};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en6_ligne"] = ligne_ht()


def moteur_charge():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[fil] (0,0.6) -- (0,1.3) -- (2.5,1.3) -- (2.5,0.28) (2.5,-0.28) -- (2.5,-0.9) -- (0,-0.9) -- (0,-0.6);\n"
    s += generateur(0, 0, "$12$ V")
    s += moteur(2.5, 0)
    s += "\\draw[otInk!70,line width=0.8pt] (2.78,0) -- (3.4,0);\n\\filldraw[fill=otInk!25,draw=otInk!70] (3.4,0) circle (0.22);\n"
    s += "\\draw[otInk!70,line width=0.7pt] (3.62,0) -- (3.62,-1.0);\n\\filldraw[fill=otOrange!40,draw=otInk!70] (3.4,-1.0) rectangle (3.84,-1.5);\n"
    s += "\\node[leg,anchor=west] at (3.95,-1.25) {charge soulevée};\n"
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2mm]}] (1.1,1.3) -- (1.4,1.3);\n\\node[legN,anchor=south] at (1.25,1.45) {$I = 2{,}5$ A};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_moteur"] = moteur_charge()


def source_reelle():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (-0.75,-1.25) rectangle (0.75,1.35);\n"
    s += "\\node[legG,anchor=east,align=right] at (-0.82,0) {pile\\\\réelle};\n"
    s += "\\node[legR,anchor=south east] at (-0.12,0.26) {$+$};\n"
    s += "\\draw[fil] (0,1.7) -- (0,0.95) (0,0.35) -- (0,0.32) (0,-0.32) -- (0,-1.6);\n"
    s += "\\draw[fil,fill=white] (-0.12,0.35) rectangle (0.12,0.95);\n\\node[leg,anchor=west] at (0.15,0.65) {$r$};\n"
    s += "\\draw[fil,fill=white] (0,0) circle (0.32);\n\\draw[fil] (0,-0.32) -- (0,0.32);\n\\node[leg,anchor=west] at (0.35,0) {$E$};\n"
    s += "\\draw[fil] (0,1.7) -- (2.8,1.7) -- (2.8,0.55) (2.8,-0.55) -- (2.8,-1.6) -- (0,-1.6);\n"
    s += "\\draw[fil,fill=white] (2.65,-0.55) rectangle (2.95,0.55);\n\\node[leg,anchor=west] at (3.0,0) {$R = 16\\ \\Omega$};\n"
    s += "\\draw[otNavy,line width=1.0pt,-{Stealth[length=2mm]}] (1.2,1.7) -- (1.5,1.7);\n\\node[legN,anchor=south] at (1.35,1.82) {$I$};\n"
    s += "\\node[legG,anchor=north,align=center] at (1.2,-1.7) {$E = 9{,}0$ V ; $r = 2{,}0\\ \\Omega$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_circuit"] = source_reelle()


def telephone():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!80,draw=otInk,rounded corners=4pt] (3.0,-0.2) rectangle (3.9,1.5);\n\\fill[otSky] (3.07,0.0) rectangle (3.83,1.3);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,rounded corners=3pt] (0,0.2) rectangle (0.9,1.0);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.9,0.6) .. controls (1.8,0.6) and (2.2,-0.5) .. (3.45,-0.2);\n"
    s += "\\node[leg,anchor=north,align=center] at (0.45,0.15) {chargeur\\\\$5$ V ; $2$ A};\n"
    s += "\\node[leg,anchor=west,align=left] at (4.05,0.65) {batterie :\\\\$4\\,000$ mAh\\\\sous $3{,}85$ V};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_telephone"] = telephone()


def velo():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=1.2pt] (0,0) circle (0.6) (2.4,0) circle (0.6);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (0,0) -- (0.9,1.0) -- (2.0,1.0) -- (2.4,0) (0.9,1.0) -- (1.2,0) -- (0,0) (1.2,0) -- (2.0,1.0);\n"
    s += "\\draw[otInk!80,line width=1.4pt] (0.9,1.0) -- (0.8,1.3) (2.0,1.0) -- (2.1,1.45) -- (2.35,1.45);\n"
    s += "\\filldraw[fill=otGreenDark!50,draw=otInk!80] (0.95,0.7) rectangle (1.75,0.92);\n"
    s += "\\filldraw[fill=otNavy!40,draw=otInk!80] (2.4,0) circle (0.16);\n"
    s += "\\draw[otMuted,line width=0.4pt] (1.35,0.92) -- (1.6,1.9);\n\\node[leg,anchor=south,align=center] at (1.6,1.9) {batterie : $36$ V, $10$ Ah};\n"
    s += "\\draw[otMuted,line width=0.4pt] (2.5,-0.1) -- (3.4,-0.6);\n\\node[leg,anchor=west] at (3.4,-0.6) {moteur dans le moyeu};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_velo"] = velo()
