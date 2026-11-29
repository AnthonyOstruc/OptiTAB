# -*- coding: utf-8 -*-
"""Figures de la notion « Solutions aqueuses » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Les données (échelles de teintes, gammes d'étalonnage, volumes et masses) sont définies une seule fois ici
et relues par verif_500.py. Une solution plus concentrée est dessinée plus foncée, dans la même teinte.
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
  fl/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== verrerie
def becher(x, y, h_liq, couleur="otNavy!14", nom=None, larg=1.1, haut=1.4, depot=False):
    s = f"\\fill[{couleur}] ({x - larg / 2:.2f},{y:.2f}) rectangle ({x + larg / 2:.2f},{y + h_liq:.2f});\n" if h_liq > 0 else ""
    if depot:
        s += f"\\fill[white!70!otInk] ({x - larg / 2 + 0.05:.2f},{y:.2f}) .. controls ({x - 0.2:.2f},{y + 0.22:.2f}) and ({x + 0.2:.2f},{y + 0.22:.2f}) .. ({x + larg / 2 - 0.05:.2f},{y:.2f}) -- cycle;\n"
    s += f"\\draw[verre] ({x - larg / 2:.2f},{y + haut:.2f}) -- ({x - larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y:.2f}) -- ({x + larg / 2:.2f},{y + haut:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def fiole(x, y, couleur="otNavy!14", plein=True, nom=None, r=0.5):
    """Fiole jaugée : panse de rayon r centrée en (x, y+r), col jusqu'à y+2r+0.95 ; trait de jauge à y+2r+0.6."""
    jauge = y + 2 * r + 0.6
    s = ""
    if plein == "3/4":      # remplie aux trois quarts : liquide dans la panse seulement
        s += (f"\\begin{{scope}}\\clip ({x:.2f},{y + r:.2f}) circle ({r});\n"
              f"\\fill[{couleur}] ({x - r:.2f},{y:.2f}) rectangle ({x + r:.2f},{y + 1.45 * r:.2f});\n\\end{{scope}}\n")
    elif plein:
        s += f"\\fill[{couleur}] ({x:.2f},{y + r:.2f}) circle ({r});\n\\fill[{couleur}] ({x - 0.1:.2f},{y + 1.6 * r:.2f}) rectangle ({x + 0.1:.2f},{jauge:.2f});\n"
    s += (f"\\draw[verre] ({x - 0.1:.2f},{y + 2 * r + 0.95:.2f}) -- ({x - 0.1:.2f},{y + 2 * r - 0.01:.2f}) "
          f"arc[start angle=101.5,end angle=438.5,radius={r}] -- ({x + 0.1:.2f},{y + 2 * r + 0.95:.2f});\n")
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.18:.2f},{jauge:.2f}) -- ({x + 0.18:.2f},{jauge:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def pipette(x, y, couleur="otNavy!14", nom=None):
    """Pipette jaugée verticale, pointe en (x, y), haut en y+2,4 ; trait de jauge à y+2,0."""
    s = ""
    for sg in (-1, 1):
        s += (f"\\draw[verre] ({x + sg * 0.04:.2f},{y:.2f}) -- ({x + sg * 0.04:.2f},{y + 0.6:.2f}) -- "
              f"({x + sg * 0.14:.2f},{y + 0.8:.2f}) -- ({x + sg * 0.14:.2f},{y + 1.45:.2f}) -- "
              f"({x + sg * 0.04:.2f},{y + 1.65:.2f}) -- ({x + sg * 0.04:.2f},{y + 2.4:.2f});\n")
    # liquide de la pointe jusqu'au trait de jauge (pipette remplie au trait)
    s += (f"\\fill[{couleur}] ({x - 0.04:.2f},{y:.2f}) -- ({x - 0.04:.2f},{y + 0.6:.2f}) -- ({x - 0.14:.2f},{y + 0.8:.2f}) -- "
          f"({x - 0.14:.2f},{y + 1.45:.2f}) -- ({x - 0.04:.2f},{y + 1.65:.2f}) -- ({x - 0.04:.2f},{y + 2.0:.2f}) -- "
          f"({x + 0.04:.2f},{y + 2.0:.2f}) -- ({x + 0.04:.2f},{y + 1.65:.2f}) -- ({x + 0.14:.2f},{y + 1.45:.2f}) -- "
          f"({x + 0.14:.2f},{y + 0.8:.2f}) -- ({x + 0.04:.2f},{y + 0.6:.2f}) -- ({x + 0.04:.2f},{y:.2f}) -- cycle;\n")
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.12:.2f},{y + 2.0:.2f}) -- ({x + 0.12:.2f},{y + 2.0:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def balance(x, y, affiche, nom=None):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.9:.2f},{y:.2f}) rectangle ({x + 0.9:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.7:.2f},{y + 0.5:.2f}) rectangle ({x + 0.7:.2f},{y + 0.58:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.6:.2f},{y + 0.09:.2f}) rectangle ({x + 0.6:.2f},{y + 0.41:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.2f},{y + 0.25:.2f}) {{{affiche}}};\n"
    s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] ({x - 0.3:.2f},{y + 0.58:.2f}) -- ({x - 0.4:.2f},{y + 0.75:.2f}) -- ({x + 0.4:.2f},{y + 0.75:.2f}) -- ({x + 0.3:.2f},{y + 0.58:.2f}) -- cycle;\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def tube(x, y, couleur, nom=None, h=1.6, h_liq=1.1):
    s = f"\\fill[{couleur}] ({x - 0.2:.2f},{y + 0.2:.2f}) -- ({x - 0.2:.2f},{y + h_liq:.2f}) -- ({x + 0.2:.2f},{y + h_liq:.2f}) -- ({x + 0.2:.2f},{y + 0.2:.2f}) arc[start angle=0,end angle=-180,radius=0.2] -- cycle;\n"
    s += f"\\draw[verre] ({x - 0.2:.2f},{y + h:.2f}) -- ({x - 0.2:.2f},{y + 0.2:.2f}) arc[start angle=180,end angle=360,radius=0.2] -- ({x + 0.2:.2f},{y + h:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== cours : dissolution en cinq étapes
def dissolution(m_txt="la masse $m$", v_txt="$V$", titre=None):
    s = "\\begin{tikzpicture}\n"
    # étiquettes à hauteurs alternées (haut : étapes 1, 3, 5 ; bas : étapes 2, 4)
    s += balance(0, 0, m_txt if len(m_txt) < 10 else "$m$", nom="1. peser\\\\le soluté")
    s += fiole(2.0, 0, plein=False)
    s += "\\fill[otNavy!45] (2.0,0.12) ellipse (0.18 and 0.06);\n"
    s += fiole(3.75, 0, couleur="otNavy!14", plein="3/4", nom="3. eau aux 3/4,\\\\dissoudre")
    s += fiole(5.5, 0, couleur="otNavy!14")
    s += fiole(7.25, 0, couleur="otNavy!14", nom="5. boucher,\\\\agiter")
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] (7.13,1.95) rectangle (7.37,2.12);\n"
    for x, txt in ((2.0, "2. l’introduire,\\\\rincer"), (5.5, "4. compléter\\\\au trait")):
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.95) {{{txt}}};\n"
    if titre:
        s += f"\\node[legG,anchor=south west,align=left] at (-0.9,2.3) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_dissolution"] = dissolution(titre="fiole jaugée de volume $V$ :\\\\solution de concentration $C_m = \\dfrac{m}{V}$")


# ====================================================================== cours : dilution
def dilution(c0="$C_0$", v0="$V_0$", c1="$C_1$", v1="$V_1$", cor_txt=None):
    s = "\\begin{tikzpicture}\n"
    s += becher(0, 0, 0.75, couleur="otNavy!45", nom=f"solution mère\\\\{c0}")
    s += pipette(2.0, 0.3, couleur="otNavy!45")
    s += f"\\node[leg,anchor=south] at (2.0,2.75) {{pipette jaugée\\\\{v0}}};\n"
    s += "\\draw[fl] (0.6,0.9) -- (1.75,1.1);\n\\draw[fl] (2.25,1.1) -- (3.35,0.9);\n"
    s += fiole(4.0, 0, couleur="otNavy!15", nom=f"fiole jaugée {v1}\\\\solution fille {c1}")
    s += "\\draw[rappel] (4.18,1.6) -- (4.6,1.75);\n\\node[legO,anchor=west] at (4.62,1.75) {trait de jauge};\n"
    if cor_txt:
        s += f"\\node[legV,anchor=north west,align=left] at (-0.6,-1.15) {{{cor_txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_dilution"] = dilution()


# ====================================================================== échelles de teintes
ECHELLE_COURS = [2, 4, 6, 8, 10]         # mg/L
INCONNU_COURS = 5                         # entre 4 et 6 mg/L (cours)
ECHELLE6 = [2, 4, 6, 8, 10]              # mg/L (exercice 6)
INCONNU6 = 7                              # entre 6 et 8 mg/L


def teinte(c):
    return f"violet!{6 * c}"


def echelle(gamme, inconnu, cor=False, legende="concentrations en mg/L"):
    s = "\\begin{tikzpicture}\n"
    for i, c in enumerate(gamme):
        s += tube(1.0 * i, 0, teinte(c), nom=f"${c}$")
    x_inc = 1.0 * len(gamme) + 0.6
    s += tube(x_inc, 0, teinte(inconnu), nom="S ?")
    s += f"\\node[legG,anchor=north west] at (-0.4,-0.55) {{{legende} ; S : solution étudiée}};\n"
    if cor:
        k = sorted(gamme + [inconnu]).index(inconnu)
        xa, xb = 1.0 * (k - 1), 1.0 * k
        s += f"\\draw[otGreenDark,line width=0.8pt] ({xa - 0.3:.2f},1.75) -- ({xa - 0.3:.2f},1.9) -- ({xb + 0.3:.2f},1.9) -- ({xb + 0.3:.2f},1.75);\n"
        s += f"\\node[legV,anchor=south] at ({(xa + xb) / 2:.2f},2.02) {{teinte de S entre ces deux tubes}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_echelle"] = echelle(ECHELLE_COURS, INCONNU_COURS, cor=True)
FIGURES["en6_echelle"] = echelle(ECHELLE6, INCONNU6)
FIGURES["ex6_cor"] = echelle(ECHELLE6, INCONNU6, cor=True)


# ====================================================================== droites d'étalonnage par masse volumique
def droite_rho(pente, points, cmax, ymax, ytick, lecture=None, xlabel="$C_m$ (g/L)", xtick="0,20,...,80"):
    corps = f"\\addplot[otNavy,line width=1.0pt,domain=0:{cmax * 0.97},samples=2] {{1+{pente}*x}};\n"
    for c, r_ in points:
        corps += f"\\fill[otNavy] (axis cs:{c},{r_}) circle (2.1pt);\n"
    if lecture:
        r_, c, txt = lecture
        corps += (f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] (axis cs:0,{r_}) -- (axis cs:{c},{r_}) -- (axis cs:{c},1);\n"
                  f"\\fill[otGreenDark] (axis cs:{c},{r_}) circle (2.2pt);\n"
                  f"\\node[legV,anchor=north west] at (axis cs:{c + cmax * 0.02:.2f},{r_ - (ymax - 1) * 0.04:.4f}) {{{txt}}};\n")
    return tikz(
        "\\begin{axis}[otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt,/pgf/number format/.cd,fixed,fixed zerofill,precision=3,use comma}, "
        f"width=6.6cm, height=4.6cm, xmin=0, xmax={cmax}, ymin=1, ymax={ymax}, xtick={{{xtick}}}, ytick={{{ytick}}}, "
        "minor x tick num=1, minor y tick num=1, "
        "grid=both, minor grid style={otRule!45,line width=0.25pt}, scaled y ticks=false, "
        "ylabel style={at={(axis description cs:0,1)},anchor=south west,rotate=0,xshift=-14pt}, "
        f"xlabel={{{xlabel}}}, ylabel={{$\\rho$ (g/mL)}}]\n" + corps + "\\end{axis}\n")


PENTE_SEL = 0.0007       # g/mL par g/L (solutions de chlorure de sodium)
GAMME_SEL = [(0, 1.000), (20, 1.014), (40, 1.028), (60, 1.042), (80, 1.056)]
FIGURES["c_masse_vol"] = droite_rho(PENTE_SEL, GAMME_SEL, 88, 1.065, "1,1.02,1.04,1.06", lecture=(1.035, 50, "$C_m = 50$ g/L"))

RHO_SAUMURE = 1.049      # exercice 11 (saumure)
FIGURES["en11_saumure"] = droite_rho(PENTE_SEL, GAMME_SEL, 88, 1.065, "1,1.02,1.04,1.06")
FIGURES["ex11_cor"] = droite_rho(PENTE_SEL, GAMME_SEL, 88, 1.065, "1,1.02,1.04,1.06", lecture=(RHO_SAUMURE, 70, "$C_m = 70$ g/L"))


# ====================================================================== exercice 1 : solvant et soluté
VERRES1 = [("eau\\\\sucrée", "otNavy!10"), ("eau\\\\salée", "otNavy!12"), ("sirop de\\\\menthe\\\\dilué", "green!25"),
           ("eau\\\\gazeuse", "otNavy!8"), ("dissolvant\\\\de vernis", "pink!35")]
COR1 = ["eau / sucre", "eau / sel", "eau / sucre,\\\\colorant…", "eau / dioxyde\\\\de carbone", "acétone /\\\\vernis"]


def verres(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, ((nom, c), rep) in enumerate(zip(VERRES1, COR1)):
        x = 1.85 * i
        s += becher(x, 0, 0.9, couleur=c, nom="\\strut " + nom, larg=0.9, haut=1.2)
        if i == 3:
            for dx, dy in ((-0.2, 0.2), (0.1, 0.45), (0.25, 0.15), (-0.05, 0.7), (0.2, 0.75)):
                s += f"\\draw[otInk!50,line width=0.4pt] ({x + dx:.2f},{dy:.2f}) circle (0.05);\n"
        if cor:
            s += f"\\node[legV,anchor=south] at ({x:.2f},{1.3 + 0.95 * (i % 2):.2f}) {{{rep}}};\n"
    if cor:
        s += "\\node[legG,anchor=north west] at (-0.6,-1.45) {en vert : solvant / soluté(s)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en1_verres"] = verres()
FIGURES["ex1_cor"] = verres(cor=True)


# ====================================================================== exercice 2 : concentration en masse
M2, V2 = 5.0, 250.0       # g, mL


def prep2(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$5{,}0$ g", nom="sucre pesé")
    s += "\\draw[fl] (1.0,0.6) -- (2.0,0.8);\n"
    s += fiole(2.9, 0, couleur="otNavy!12", nom="fiole jaugée\\\\$250{,}0$ mL", r=0.6)
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (3.7,1.2) {$C_m = \\dfrac{5{,}0}{0{,}2500}$\\\\$C_m = 20$ g/L};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_preparation"] = prep2()
FIGURES["ex2_cor"] = prep2(cor=True)


# ====================================================================== exercice 3 : concentration ou masse volumique
M3_SOL, M3_SEL, V3 = 1035.0, 50.0, 1.00     # g, g, L


def eau_salee3(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$50{,}0$ g", nom="sel dissous")
    s += balance(3.0, 0, "$1\\,035$ g", nom="solution seule\\\\(fiole tarée)")
    s += fiole(3.0, 0.75, couleur="otNavy!16", r=0.65)
    s += "\\node[leg,anchor=west,align=left] at (3.8,1.75) {$1{,}00$ L de\\\\solution};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.9,-1.05) {$C_m = \\dfrac{50{,}0}{1{,}00} = 50{,}0$ g/L ;\\quad $\\rho = 1\\,035$ g/L $= 1{,}035$ g/mL};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_eau_salee"] = eau_salee3()
FIGURES["ex3_cor"] = eau_salee3(cor=True)


# ====================================================================== exercice 4 : étapes d'une dissolution
ETAPES4 = ["compléter au trait de jauge", "peser $1{,}5$ g de glucose", "boucher et agiter",
           "introduire dans la fiole\\\\avec un entonnoir, rincer", "remplir aux trois quarts\\\\et dissoudre"]
ORDRE4 = [4, 1, 5, 2, 3]   # rang de chaque étape ci-dessus (A à E) dans le bon ordre : B, D, E, A, C


def etapes4(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (txt, rg) in enumerate(zip(ETAPES4, ORDRE4)):
        y = -1.05 * i
        s += f"\\node[draw=otNavy,line width=0.7pt,fill=otNavy!6,rounded corners=3pt,font=\\otRegular\\fontsize{{9.5}}{{11.5}}\\selectfont,align=center,minimum width=5.2cm,minimum height=0.62cm] at (0,{y:.2f}) {{{txt}}};\n"
        s += f"\\node[leg,anchor=east] at (-2.75,{y:.2f}) {{{'ABCDE'[i]}}};\n"
        if cor:
            s += f"\\node[legV,anchor=west] at (2.75,{y:.2f}) {{étape {rg}}};\n"
    if cor:
        s += "\\node[legV,anchor=north west] at (-2.9,-4.75) {ordre : B, D, E, A, C};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en4_etapes"] = etapes4()
FIGURES["ex4_cor"] = etapes4(cor=True)


# ====================================================================== exercice 5 : dilution
C5_MERE, C5_FILLE, V5_FILLE = 50.0, 5.0, 100.0
FIGURES["en5_dilution"] = dilution(c0="$C_0 = 50$ g/L", v0="$V_0 = \\ ?$", c1="$C_1 = 5{,}0$ g/L", v1="$100{,}0$ mL")
FIGURES["ex5_cor"] = dilution(c0="$C_0 = 50$ g/L", v0="$V_0 = 10{,}0$ mL", c1="$C_1 = 5{,}0$ g/L", v1="$100{,}0$ mL",
                              cor_txt="$F = \\dfrac{50}{5{,}0} = 10$ ;\\quad $V_0 = \\dfrac{100{,}0}{10} = 10{,}0$ mL")


# ====================================================================== exercice 7 : solubilité
SOLUB_SEL, SOLUB_SUCRE = 360.0, 2000.0    # g par litre d'eau, 20 °C
V7_EAU, M7_SEL = 0.250, 100.0


def saturation(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += becher(0, 0, 1.0, couleur="otNavy!14", nom="$250$ mL d’eau et\\\\$100$ g de sel,\\\\après agitation", larg=1.4, haut=1.5, depot=True)
    # trait de rappel sorti par l'ouverture du bécher (il ne coupe pas la paroi)
    s += "\\draw[rappel] (0.3,0.1) -- (0.55,1.75);\n\\node[leg,anchor=west] at (0.57,1.8) {sel non dissous};\n"
    if cor:
        s += "\\node[legV,anchor=west,align=left] at (1.0,0.75) {au plus $90$ g dissous ;\\\\$10$ g restent au fond :\\\\solution saturée};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_saturation"] = saturation()
FIGURES["ex7_cor"] = saturation(cor=True)


# ====================================================================== exercice 8 : dissolution puis dilution
C8_MERE, V8_MERE, C8_FILLE, V8_FILLE = 1.00, 100.0, 0.020, 50.0     # g/L, mL, g/L, mL


def chaine8(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$m = \\ ?$" if not cor else "$0{,}100$ g", nom="permanganate\\\\solide")
    s += "\\draw[fl] (1.0,0.6) -- (1.9,0.8);\n"
    s += fiole(2.7, 0, couleur="violet!55", nom="solution mère\\\\$100{,}0$ mL\\\\$1{,}00$ g/L")
    s += "\\draw[fl] (3.4,1.0) -- (4.6,1.0);\n"
    s += f"\\node[legV,anchor=south] at (4.0,1.05) {{{'$V_0 = 1{,}00$ mL' if cor else '$V_0 = \\ ?$'}}};\n"
    s += fiole(5.5, 0, couleur="violet!12", nom="solution fille\\\\$50{,}0$ mL\\\\$0{,}020$ g/L")
    if cor:
        s += "\\node[legV,anchor=north west] at (-0.9,-1.45) {facteur de dilution : $F = \\dfrac{1{,}00}{0{,}020} = 50$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_chaine"] = chaine8()
FIGURES["ex8_cor"] = chaine8(cor=True)


# ====================================================================== exercice 9 : gamme d'étalons (programme)
CM9, VF9 = 100.0, 50.0
GAMME9 = [10.0, 20.0, 40.0, 60.0]


def gamme9(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += becher(0, 0, 0.8, couleur="otOrange!60", nom="solution mère\\\\$100$ g/L")
    for i, c in enumerate(GAMME9):
        x = 1.9 + 1.5 * i
        s += fiole(x, 0, couleur=f"otOrange!{int(c * 0.6)}", r=0.42, nom=f"${fr(c, 0)}$ g/L")
        v0 = c * VF9 / CM9
        s += f"\\node[{'legV' if cor else 'leg'},anchor=south] at ({x:.2f},2.25) {{{'$' + fr(v0, 1) + '$ mL' if cor else '?'}}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.6,-0.95) {étalons de $50{,}0$ mL ;\\\\en haut : volume de solution mère à prélever};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_gamme"] = gamme9()
FIGURES["ex9_cor"] = gamme9(cor=True)


# ====================================================================== exercice 10 : sirop
C10_SIROP, F10, V10_VERRE = 880.0, 8, 240.0     # g/L, facteur, mL


def sirop(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=green!45,draw=otInk!70,line width=0.8pt,rounded corners=5pt] (0,0) rectangle (1.1,2.2);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (0.35,2.2) rectangle (0.75,2.5);\n"
    s += "\\node[leg,anchor=north] at (0.55,-0.05) {sirop\\\\$880$ g/L\\\\de sucre};\n"
    # verre : 1 volume de sirop pour 7 volumes d'eau
    x0, h, w = 3.0, 2.0, 1.2
    s += f"\\fill[green!12] ({x0},0) rectangle ({x0 + w},{h});\n"
    s += f"\\fill[green!45] ({x0},0) rectangle ({x0 + w},{h / 8:.3f});\n"
    s += f"\\draw[verre] ({x0 - 0.05},{h + 0.25}) -- ({x0},0) -- ({x0 + w},0) -- ({x0 + w + 0.05},{h + 0.25});\n"
    s += f"\\draw[rappel] ({x0 + w + 0.05:.2f},{h / 16:.3f}) -- ({x0 + w + 0.4:.2f},{h / 16:.3f});\n\\node[leg,anchor=west] at ({x0 + w + 0.42:.2f},{h / 16:.3f}) {{1 volume de sirop}};\n"
    s += f"\\draw[rappel] ({x0 + w + 0.03:.2f},{h * 0.6:.3f}) -- ({x0 + w + 0.4:.2f},{h * 0.6:.3f});\n\\node[leg,anchor=west] at ({x0 + w + 0.42:.2f},{h * 0.6:.3f}) {{7 volumes d’eau}};\n"
    s += f"\\node[leg,anchor=north] at ({x0 + w / 2:.2f},-0.05) {{verre de $240$ mL\\\\(volumes avant mélange)}};\n"
    if cor:
        s += f"\\node[legV,anchor=north west,align=left] at (-0.6,-1.5) {{$F = 8$ : $C_m = \\dfrac{{880}}{{8}} = 110$ g/L ;\\\\$30$ mL de sirop, soit $26{{,}}4$ g de sucre}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_sirop"] = sirop()
FIGURES["ex10_cor"] = sirop(cor=True)


# ====================================================================== exercice 12 : sérum physiologique
C12, V12_POCHE = 9.0, 500.0
C12_STOCK, V12_EVAP, M12_RESIDU = 90.0, 20.0, 0.18


def serum(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0,3.0) -- (0,2.7);\n"
    s += "\\filldraw[fill=otNavy!8,draw=otInk!70,line width=0.8pt,rounded corners=6pt] (-0.75,0) rectangle (0.75,2.7);\n"
    s += "\\fill[otNavy!14,rounded corners=5pt] (-0.7,0.05) rectangle (0.7,2.1);\n"
    s += "\\node[leg,align=center] at (0,1.2) {NaCl\\\\$9{,}0$ g/L};\n\\draw[otInk!70,line width=0.8pt] (0,0) -- (0,-0.5);\n"
    s += "\\node[leg,anchor=west,align=left] at (0.95,2.1) {poche de\\\\$500$ mL};\n"
    # après évaporation : plus de liquide, seulement le sel solide au fond
    s += becher(3.4, 0, 0, nom="après évaporation\\\\de $20{,}0$ mL", larg=1.2, haut=0.8, depot=True)
    s += "\\draw[rappel] (3.5,0.12) -- (3.75,1.05);\n\\node[leg,anchor=west] at (3.77,1.1) {résidu : $0{,}18$ g};\n"
    if cor:
        s += "\\node[legV,anchor=north west,align=left] at (-0.8,-1.35) {poche : $9{,}0 \\times 0{,}500 = 4{,}5$ g de sel ;\\\\contrôle : $\\dfrac{0{,}18}{0{,}0200} = 9{,}0$ g/L, conforme};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_serum"] = serum()
FIGURES["ex12_cor"] = serum(cor=True)


# ====================================================================== reprise du 27/11 (audit) : schémas de cours et de corrigé ajoutés
def dissoudre_saturer():
    """Cours I : soluté et solvant, solution (tout dissous), solution saturée (excès au fond)."""
    s = "\\begin{tikzpicture}\n"
    s += becher(0, 0, 0.9, couleur="otNavy!8", nom="eau (solvant)\\\\+ sucre (soluté)")
    for dx, dy in ((-0.3, 0.06), (-0.12, 0.05), (0.05, 0.07), (0.22, 0.05), (0.35, 0.06), (-0.22, 0.14), (0.12, 0.15)):
        s += f"\\filldraw[fill=white,draw=otInk!60,line width=0.3pt] ({dx - 0.04:.2f},{dy - 0.04:.2f}) rectangle ({dx + 0.04:.2f},{dy + 0.04:.2f});\n"
    s += "\\draw[fl] (0.75,0.7) -- (2.25,0.7);\n\\node[legV,anchor=south] at (1.5,0.75) {agiter};\n"
    s += becher(3.0, 0, 0.9, couleur="otNavy!14", nom="solution :\\\\tout dissous")
    s += becher(5.9, 0, 0.9, couleur="otNavy!14", nom="solution saturée :\\\\excès au fond", depot=True)
    return s + "\\end{tikzpicture}"


def conc_rho(m_solute, m_solution, nd, nom_solute="sel", titre_v="$1{,}00$ L de\\\\solution"):
    """Concentration en masse (soluté seul) et masse volumique (toute la solution) d'un litre de solution."""
    ms = fr(m_solute, nd)
    msol = f"{m_solution:.0f}"
    msol = msol[0] + "\\," + msol[1:] if len(msol) == 4 else msol
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=white!85!otInk,draw=otInk!60,line width=0.5pt] (-0.55,0.0) arc[start angle=180,end angle=360,x radius=0.55,y radius=0.25] -- cycle;\n"
    s += "\\fill[white!70!otInk] (0,0.0) ellipse (0.3 and 0.07);\n"
    s += f"\\node[leg,anchor=north] at (0,-0.35) {{${ms}$ g de {nom_solute}\\\\(soluté)}};\n"
    s += "\\draw[fl] (0.75,0.4) -- (1.85,0.4);\n\\node[legV,anchor=south] at (1.3,0.45) {+ eau};\n"
    s += fiole(2.9, -0.35, couleur="otNavy!16", r=0.55)
    s += f"\\node[leg,anchor=north] at (2.9,-0.45) {{{titre_v}}};\n"
    s += balance(5.6, -0.35, f"${msol}$ g", nom="masse de la\\\\solution")
    s += (f"\\node[legO,anchor=north west] at (-0.9,-1.35) {{concentration en masse : $C_m = {ms}$ g/L "
          f"(soluté seul)}};\n")
    s += (f"\\node[legN,anchor=north west] at (-0.9,-1.8) {{masse volumique : $\\rho = {msol}$ g/L "
          f"(toute la solution)}};\n")
    return s + "\\end{tikzpicture}"


def fiole_becher():
    """Ex. 4 Q3 : la fiole jaugée donne un volume précis, le bécher un volume approximatif."""
    s = "\\begin{tikzpicture}\n"
    s += fiole(0, 0, couleur="otNavy!14", r=0.55)
    s += "\\draw[rappel] (0.2,1.7) -- (0.65,1.95);\n\\node[legO,anchor=west] at (0.67,1.95) {trait de jauge};\n"
    s += "\\node[legV,anchor=north] at (0,-0.08) {fiole jaugée :\\\\$100{,}0$ mL, précis};\n"
    x = 4.2
    s += becher(x, 0, 1.0, couleur="otNavy!14", larg=1.3, haut=1.5)
    for y, v in ((0.5, "50"), (1.0, "100")):
        s += f"\\draw[otInk!70,line width=0.5pt] ({x - 0.65:.2f},{y:.2f}) -- ({x - 0.45:.2f},{y:.2f});\n"
        s += f"\\node[legG,anchor=east] at ({x - 0.7:.2f},{y:.2f}) {{{v}}};\n"
    s += f"\\node[legG,anchor=north] at ({x:.2f},-0.08) {{bécher : graduations\\\\indicatives, « environ » $100$ mL}};\n"
    return s + "\\end{tikzpicture}"


def epaisseur6():
    """Ex. 6 Q1 : même solution, la teinte paraît plus foncée quand la lumière traverse une plus grande épaisseur."""
    s = "\\begin{tikzpicture}\n"
    c = teinte(6)
    c2 = "violet!60"
    s += tube(0, 0, c, h=1.8, h_liq=1.3)
    s += f"\\fill[{c2}] (2.2,0.05) rectangle (3.6,1.3);\n"
    s += "\\draw[verre] (2.2,1.8) -- (2.2,0.05) -- (3.6,0.05) -- (3.6,1.8);\n"
    for x1, x2 in ((-0.75, 0.75), (1.45, 4.35)):
        s += f"\\draw[otOrange!85!black,line width=0.8pt,-{{Stealth[length=2mm]}}] ({x1:.2f},0.75) -- ({x2:.2f},0.75);\n"
    s += "\\node[leg,anchor=north] at (0,-0.08) {tube fin :\\\\teinte claire};\n"
    s += "\\node[leg,anchor=north] at (2.9,-0.08) {bécher large :\\\\teinte plus foncée};\n"
    s += "\\node[legG,anchor=south] at (1.45,1.9) {même solution, même concentration};\n"
    s += "\\node[legO,anchor=north west] at (-0.9,-1.0) {flèches : lumière qui traverse la solution};\n"
    return s + "\\end{tikzpicture}"


ECHELLE6_FINE = [6, 6.5, 7, 7.5, 8]


def echelle_fine():
    """Ex. 6 Q5 : étalons plus rapprochés autour de la teinte de S."""
    s = "\\begin{tikzpicture}\n"
    for i, c in enumerate(ECHELLE6_FINE):
        s += tube(1.0 * i, 0, f"violet!{6 * c:.0f}", nom=f"${fr(c, 1 if c % 1 else 0)}$")
    s += tube(5.6, 0, teinte(INCONNU6), nom="S")
    k = ECHELLE6_FINE.index(INCONNU6)
    s += f"\\draw[otGreenDark,line width=0.8pt] ({k - 0.3:.2f},1.75) -- ({k - 0.3:.2f},1.9) -- ({k + 0.3:.2f},1.9) -- ({k + 0.3:.2f},1.75);\n"
    s += f"\\node[legV,anchor=south] at ({k:.2f},2.0) {{même teinte que S}};\n"
    s += "\\node[legG,anchor=north west] at (-0.4,-0.55) {étalons tous les $0{,}5$ mg/L, entre $6$ et $8$ mg/L};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_solution"] = dissoudre_saturer()
FIGURES["c_concentration"] = conc_rho(30, 1021, 0)
FIGURES["ex3_cor2"] = conc_rho(50.0, 1035, 1)
FIGURES["ex4_cor2"] = fiole_becher()
FIGURES["ex6_cor0"] = epaisseur6()
FIGURES["ex6_cor2"] = echelle_fine()
FIGURES["ex12_cor0"] = dissolution(m_txt="$9{,}0$ g", titre="fiole jaugée de $1{,}00$ L : $9{,}0$ g de sel dissous,\\\\complétée au trait")
FIGURES["ex12_cor2"] = dilution(c0="$C_0 = 90$ g/L", v0="$V_0 = 25{,}0$ mL", c1="$C_1 = 9{,}0$ g/L", v1="$250{,}0$ mL")
