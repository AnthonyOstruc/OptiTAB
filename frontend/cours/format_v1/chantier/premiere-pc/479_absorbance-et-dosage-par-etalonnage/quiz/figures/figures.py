# -*- coding: utf-8 -*-
r"""Figures du quiz « Absorbance et dosage par étalonnage » (physique-chimie Première, notion 479).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Axes et conductimètre repris des figures du cours (../../figures/figures.py) ; spectres, cercle chromatique,
droites d'étalonnage et lectures recalculés ici et relus par verif_quiz.py (POINTS).
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig479_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
axe, GRILLE, conductimetre = _cours.axe, _cours.GRILLE, _cours.conductimetre

PREAMBULE_EXTRA = r"""
\colorlet{sol}{otNavy!22}
\colorlet{solpale}{otNavy!9}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  verre/.style={otInk!70,line width=0.8pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = f"leg,text={VD}"
LO = f"leg,text={OR}"
LECT = f"{VD},line width=0.8pt,dash pattern=on 3pt off 2pt"


def f(v):
    return f"{v:.3f}"


def notes(x, y, lignes, pas=0.5):
    return "".join(f"\\node[{st},anchor=north west] at ({f(x)},{f(y - pas * i)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, rem="white", cont="otNavy", st="cel", w=0.95, h=0.55):
    return (f"\\draw[{cont},fill={rem},line width=0.7pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) "
            f"rectangle ({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st))


def bvert(x, y, t, w, h=0.55):
    return boite(x, y, t, "otGreen!20", VD, f"cel,text={VD}", w, h)


def fleche_bas(x, y0, y1, t=None):
    s = f"\\draw[fl] ({f(x)},{f(y0)}) -- ({f(x)},{f(y1)});\n"
    if t:
        s += noeud(x + 0.12, (y0 + y1) / 2, t, "petit,text=otNavy", "west")
    return s


def chaine(etapes, w=3.4, h=0.55, pas=1.2):
    """Chaîne verticale : [(texte, vert ?, texte de la flèche suivante ou None), …]."""
    s = ""
    for k, (t, v, op) in enumerate(etapes):
        y = -pas * k
        s += bvert(w / 2, y, t, w, h) if v else boite(w / 2, y, t, w=w, h=h)
        if k < len(etapes) - 1:
            s += fleche_bas(w / 2, y - h / 2 - 0.04, y - pas + h / 2 + 0.04, op)
    return s, -pas * (len(etapes) - 1) - h / 2


def tableau(lignes, larg, h=0.5, verts=()):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                st = "cel,text=otNavy"
            else:
                st = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, st)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


# ---------------------------------------------------------------------- verrerie (même dessin que le chapitre 478)
def fiole(x, y, couleur="solpale", nom=None, h_liq=1.55):
    s = ""
    if h_liq >= 1.0:
        s += f"\\fill[{couleur}] ({x:.2f},{y + 0.55:.2f}) circle (0.55);\n"
        s += f"\\fill[{couleur}] ({x - 0.12:.2f},{y + 0.9:.2f}) rectangle ({x + 0.12:.2f},{y + h_liq:.2f});\n"
    s += (f"\\draw[verre] ({x - 0.12:.2f},{y + 2.2:.2f}) -- ({x - 0.12:.2f},{y + 1.06:.2f}) "
          f"arc[start angle=102,end angle=438,radius=0.55] -- ({x + 0.12:.2f},{y + 2.2:.2f});\n")
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.2:.2f},{y + 1.85:.2f}) -- ({x + 0.2:.2f},{y + 1.85:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def becher(x, y, couleur="sol", nom=None):
    s = f"\\fill[{couleur}] ({x - 0.5:.2f},{y:.2f}) rectangle ({x + 0.5:.2f},{y + 0.7:.2f});\n"
    s += f"\\draw[verre] ({x - 0.5:.2f},{y + 1.1:.2f}) -- ({x - 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y:.2f}) -- ({x + 0.5:.2f},{y + 1.1:.2f});\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


def pipette(x, y):
    s = ""
    for sg in (-1, 1):
        s += (f"\\draw[verre] ({x + sg * 0.04:.2f},{y + 0.1:.2f}) -- ({x + sg * 0.04:.2f},{y + 0.7:.2f}) -- "
              f"({x + sg * 0.15:.2f},{y + 0.9:.2f}) -- ({x + sg * 0.15:.2f},{y + 1.6:.2f}) -- "
              f"({x + sg * 0.04:.2f},{y + 1.8:.2f}) -- ({x + sg * 0.04:.2f},{y + 2.6:.2f});\n")
    s += f"\\fill[sol] ({x - 0.13:.2f},{y + 0.92:.2f}) rectangle ({x + 0.13:.2f},{y + 1.58:.2f});\n"
    s += f"\\draw[otOrange!85!black,line width=0.9pt] ({x - 0.12:.2f},{y + 2.2:.2f}) -- ({x + 0.12:.2f},{y + 2.2:.2f});\n"
    return s


def dilution(mere, v0, fille):
    s = becher(0.0, 0.0, nom=mere) + pipette(2.0, 0.3)
    s += noeud(2.0, 2.95, rf"$V_0 = {v0}$ mL", f"petit,text={VD}", "south")
    s += "\\draw[fl] (0.6,0.9) -- (1.75,1.15);\n\\draw[fl] (2.25,1.15) -- (3.35,0.95);\n"
    s += fiole(4.0, 0.0, nom=fille)
    return s


# ---------------------------------------------------------------------- spectres, cercle, graphes
def spectre(lmax, amax, larg, ymax, yticks, lecture=False, titre=None):
    """Spectre d'absorption ; le titre et la valeur de λmax sont écrits au-dessus du cadre, hors de la grille."""
    corps = f"\\addplot[otNavy,line width=1.3pt,domain=400:750,samples=150] {{{amax}*exp(-((x-{lmax})/{larg})^2)}};\n"
    corps += f"\\coordinate (haut) at (axis cs:{lmax},{ymax});\n\\coordinate (coin) at (axis cs:750,{ymax});\n"
    apres = ""
    if lecture:
        corps += f"\\draw[{LECT}] (axis cs:{lmax},0) -- (axis cs:{lmax},{amax});\n"
        apres += f"\\node[legV,anchor=south] at ([yshift=2pt]haut) {{$\\lambda_{{\\max}} = {lmax}$ nm}};\n"
    if titre:
        apres += f"\\node[legG,anchor=south east] at ([yshift=2pt]coin) {{{titre}}};\n"
    return ("\\begin{tikzpicture}\n" + axe(
        f"width=6.4cm, height=4.2cm, xmin=400, xmax=750, ymin=0, ymax={ymax}, xtick={{400,450,...,750}}, "
        f"ytick={{{yticks}}}, minor y tick num=1, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xlabel={$\lambda$ (nm)}, ylabel={$A$}", corps) + apres + "\\end{tikzpicture}\n")


COULEURS = [(0, "red!80", "rouge", "west"), (60, "yellow!85!orange", "jaune", "south west"),
            (120, "green!60!black", "vert", "south east"), (180, "cyan!85!blue", "cyan", "east"),
            (240, "blue!75", "bleu", "north east"), (300, "magenta!85", "magenta", "north west")]


def cercle(a_abs, a_vu, absorbee, percue):
    """Cercle chromatique du cours ; flèche verte de la couleur absorbée vers la couleur perçue (opposée)."""
    s = ""
    for a, col, nom, anc in COULEURS:
        s += f"\\fill[{col}] (0,0) -- ({a - 30}:1.25) arc[start angle={a - 30},end angle={a + 30},radius=1.25] -- cycle;\n"
    s += "\\draw[white,line width=1.2pt] (0,0) circle (1.25);\n"
    for a, col, nom, anc in COULEURS:
        s += f"\\node[leg,anchor={anc}] at ({a}:1.38) {{{nom}}};\n"
    s += "\\fill[white] (0,0) circle (0.5);\n"
    s += f"\\fill[{OR}] ({a_abs}:0.36) circle (0.07);\n"
    s += f"\\draw[{VD},line width=1.1pt,-{{Stealth[length=2.2mm]}}] ({a_abs}:0.36) -- ({a_vu}:0.42);\n"
    return fig(s + notes(-2.1, -1.75, [(f"absorbée : {absorbee}", LO), (f"perçue : {percue} (couleur opposée)", LV)]))


def graphe(xmax, ymax, xticks, yticks, xlabel, ylabel, corps, w=6.2, h=4.2, extra=""):
    return ("\\begin{tikzpicture}\n" + axe(
        f"width={w}cm, height={h}cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, xtick={{{xticks}}}, ytick={{{yticks}}}, "
        "minor x tick num=1, minor y tick num=1, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xticklabel style={/pgf/number format/fixed}, "
        f"xlabel={{{xlabel}}}, ylabel={{{ylabel}}}" + extra, corps) + "\\end{tikzpicture}\n")


def droite(k, x1):
    return f"\\addplot[otNavy,line width=1.0pt,domain=0:{x1},samples=2] {{{k}*x}};\n"


def points(pts):
    return "".join(f"\\fill[otNavy] (axis cs:{x},{y}) circle (2.1pt);\n" for x, y in pts)


def lecture(xa, ya):
    return (f"\\draw[{LECT}] (axis cs:0,{ya}) -- (axis cs:{xa},{ya}) -- (axis cs:{xa},0);\n"
            f"\\fill[{VD}] (axis cs:{xa},{ya}) circle (2.3pt);\n")


def txt(x, y, t, st=LV, ancre="south west"):
    return f"\\node[{st},anchor={ancre},fill=white] at (axis cs:{x},{y}) {{{t}}};\n"


# ====================================================================== quiz 1
# a1 : jaune de quinoléine, λmax = 420 nm
FIGURES["a1_enonce"] = spectre(420, 0.90, 42, 1.1, "0,0.2,...,1", titre="jaune de quinoléine")
FIGURES["a1_corrige"] = cercle(240, 60, r"bleu, vers $420$ nm", "jaune")
POINTS["a1"] = {"lmax": 420, "absorbe": "bleu", "percu": "jaune"}

# a2 : sulfate de cuivre bleu, absorbe le rouge-orangé
FIGURES["a2_corrige"] = cercle(30, 210, "rouge-orangé", "bleu-cyan")
POINTS["a2"] = {"absorbe": 30, "percu": 210}

# a3 : c = A / (ε ℓ)
_s, _b = chaine([(r"$A = 0{,}72$", False, r"$\div\,(\varepsilon\,\ell) = \div\,2{,}4 \times 10^{4}$"),
                 (r"$c = 3{,}0 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}}$", True, r"$\times\,10^{6}$ ($\mu$mol par mol)"),
                 (r"$c = 30\ \mu\mathrm{mol\cdot L^{-1}}$", True, None)], w=3.6)
FIGURES["a3_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"$\ell = 1{,}00$ cm : $\varepsilon\,\ell = 2{,}4 \times 10^{4}\ \mathrm{L\cdot mol^{-1}}$", "legG")]))
POINTS["a3"] = {"c": 0.72 / (2.4e4 * 1.00), "c_umol": 0.72 / 2.4e4 * 1e6}

# a4 : unités
_t, _w, _b = tableau([["grandeur", "unité"], [r"$A$", "sans unité"], [r"$\varepsilon$", r"$\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$"],
                      [r"$\ell$", r"$\mathrm{cm}$"], [r"$c$", r"$\mathrm{mol\cdot L^{-1}}$"]], [2.0, 3.4], h=0.5,
                     verts={(i, 1) for i in range(1, 5)})
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [
    (r"$\varepsilon = \frac{A}{\ell\,c}$ : unité $\frac{1}{\mathrm{cm} \times \mathrm{mol\cdot L^{-1}}}$", "legG")], pas=0.6))
POINTS["a4"] = {"lignes": 4}

# a5 : lumière transmise pour A = 0, 1, 2
_W = 3.4
_X0 = 1.35
_c = noeud(_X0 + _W / 2, 0.55, "lumière transmise", "petit,text=otMuted")
for _k, (_A, _frac, _lab) in enumerate([(0, 1.0, r"$100\ \%$"), (1, 0.1, r"$10\ \%$"), (2, 0.01, r"$1\ \%$")]):
    _y = -0.6 * _k
    _c += noeud(_X0 - 0.15, _y, rf"$A = {_A}$", "cel", "east")
    _c += f"\\fill[yellow!70!orange] ({f(_X0)},{f(_y - 0.18)}) rectangle ({f(_X0 + max(_W * _frac, 0.04))},{f(_y + 0.18)});\n"
    _c += f"\\draw[otMuted,line width=0.5pt] ({f(_X0)},{f(_y - 0.18)}) rectangle ({f(_X0 + _W)},{f(_y + 0.18)});\n"
    _c += noeud(_X0 + _W + 0.12, _y, _lab, f"petit,text={VD}", "west")
FIGURES["a5_corrige"] = fig(_c + notes(0.0, -1.55, [
    (r"$A = 1$ : un dixième passe, pas la moitié", LO),
    (r"$A = \varepsilon\,\ell\,c$ : $\ell \div 2 \Rightarrow A \div 2$ ; $c \div 4 \Rightarrow A \div 4$", LV)], pas=0.55))
POINTS["a5"] = {"transmis": [1.0, 0.1, 0.01]}

# ====================================================================== quiz 2
# b1 : le blanc
_c = f"\\draw[yellow!70!orange,line width=2.2pt] (0.25,0) -- (3.9,0);\n"
_c += "\\filldraw[fill=yellow!40,draw=otInk!70,line width=0.6pt] (0,0) circle (0.26);\n" + noeud(0, -0.33, "lampe", "petit", "north")
_c += "\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.6pt] (0.75,-0.3) rectangle (1.85,0.3);\n" + noeud(1.3, -0.36, r"choix de\\$\lambda$", "petit", "north")
_c += "\\filldraw[fill=otNavy!6,draw=otInk!70,line width=0.6pt] (2.6,-0.42) rectangle (3.0,0.42);\n" + noeud(2.8, -0.48, r"solvant\\seul", f"petit,text={VD}", "north")
_c += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (3.9,-0.28) rectangle (4.3,0.28);\n" + noeud(4.1, 0.34, "détecteur", "petit", "south")
_c += "\\draw[otInk!60,line width=0.6pt] (4.3,0) -- (4.75,0);\n"
_c += f"\\filldraw[fill=otGreen!12,draw={VD},line width=0.7pt] (4.75,-0.28) rectangle (5.75,0.28);\n" + noeud(5.25, 0, r"$0{,}000$", f"cel,text={VD}")
_c += noeud(5.25, -0.34, "affichage", "petit", "north")
FIGURES["b1_corrige"] = fig(_c + notes(-0.3, -1.25, [(r"blanc : cuve de solvant, réglage à $A = 0$", LV),
                                                     (r"ensuite, seule l'espèce dosée compte", "legG")]))
POINTS["b1"] = {"A": 0}

# b2 : doubler c double A
_corps = droite(0.4, 2.3) + lecture(1, 0.4) + lecture(2, 0.8)
_corps += txt(0.08, 0.86, r"$2c \Rightarrow 2A$", LV, "south west")
FIGURES["b2_corrige"] = graphe(2.5, 1.05, "1,2", "0.4,0.8", r"$c$", r"$A$", _corps, w=5.6, h=4.0,
                               extra=", xticklabels={$c$,$2c$}, yticklabels={$A$,$2A$}, minor x tick num=0, minor y tick num=0")
POINTS["b2"] = {"k": 0.4, "rapport": 0.8 / 0.4}

# b3 : préparer un étalon de 40 µmol/L
FIGURES["b3_corrige"] = fig(dilution(r"mère\\$800\ \mu$mol/L", "5{,}0", r"$100{,}0$ mL\\$40\ \mu$mol/L") + notes(-0.6, -1.05, [
    (r"$V_0 = \frac{40 \times 100{,}0}{800} = 5{,}0$ mL", LV),
    (r"facteur de dilution : $\frac{800}{40} = 20$", "legG")], pas=0.65))
POINTS["b3"] = {"V0": 40 * 100.0 / 800, "F": 800 / 40}

# b4 : les cinq étapes
_e = [r"$1$. gamme d'étalons (dilutions)", r"$2$. $\lambda_{\max}$, puis blanc (solvant)", r"$3$. absorbance des étalons",
      r"$4$. droite $A = f(c)$", r"$5$. échantillon : $c = \frac{A}{k}$"]
_s, _b = chaine([(t, True, None) for t in _e], w=5.5, h=0.5, pas=0.82)
FIGURES["b4_corrige"] = fig(_s)
POINTS["b4"] = {"etapes": len(_e)}

# b5 : colorant rouge, k = 0,016 L/µmol
PTS_B5 = [(10, 0.16), (20, 0.32), (30, 0.48), (40, 0.64), (50, 0.80)]
K_B5 = 0.016
_base = droite(K_B5, 52) + points(PTS_B5)
FIGURES["b5_enonce"] = graphe(60, 1.0, "0,10,...,60", "0,0.2,...,1", r"$c$ ($\mu$mol/L)", r"$A$", _base)
_corps = f"\\fill[otOrange!12] (axis cs:50.5,0) rectangle (axis cs:60,1.0);\n" + _base
_corps += txt(55.2, 0.18, r"hors\\gamme", LO, "south") + lecture(35, 0.56) + lecture(25, 0.40)
_corps += txt(2, 0.97, r"$A = 0{,}56 \Rightarrow c = 35$", LV, "north west")
FIGURES["b5_corrige"] = graphe(60, 1.0, "0,10,...,60", "0,0.2,...,1", r"$c$ ($\mu$mol/L)", r"$A$", _corps)
POINTS["b5"] = {"k": 0.80 / 50, "c_056": 0.56 / K_B5, "A_25": K_B5 * 25, "pts": PTS_B5}

# ====================================================================== quiz 3
# c1 : mS/cm → S/m
_s, _b = chaine([(r"$1\ \mathrm{mS\cdot cm^{-1}} = \frac{10^{-3}\ \mathrm{S}}{10^{-2}\ \mathrm{m}}$", False, None),
                 (r"$1\ \mathrm{mS\cdot cm^{-1}} = 0{,}1\ \mathrm{S\cdot m^{-1}}$", False, r"$\times\,0{,}64$"),
                 (r"$0{,}64\ \mathrm{mS\cdot cm^{-1}} = 0{,}064\ \mathrm{S\cdot m^{-1}}$", True, None)], w=4.4, h=0.7, pas=1.25)
FIGURES["c1_corrige"] = fig(_s)
POINTS["c1"] = {"facteur": 1e-3 / 1e-2, "sigma": 0.64 * 0.1}

# c2 : conductimètre à 0,57 mS/cm ; c = σ / k
FIGURES["c2_enonce"] = fig(conductimetre(r"$0{,}57$ mS/cm").replace("\\begin{tikzpicture}\n", "").replace("\\end{tikzpicture}", ""))
_corps = droite(0.150, 5.3) + lecture(3.8, 0.57)
_corps += txt(0.15, 0.6, r"$\sigma = 0{,}57$", LV, "south west") + txt(3.9, 0.04, r"$c = 3{,}8$", LV, "south west")
FIGURES["c2_corrige"] = graphe(5.5, 0.85, "0,1,...,5", "0,0.2,...,0.8", r"$c$ (mmol/L)", r"$\sigma$ (mS/cm)", _corps)
POINTS["c2"] = {"c": 0.57 / 0.150}

# c3 : facteur de dilution 10
_s, _b = chaine([(r"droite : $42\ \mu$mol/L (diluée)", False, r"$\times\,10$ (dilution)"),
                 (r"échantillon : $420\ \mu$mol/L", True, None)], w=5.0)
FIGURES["c3_corrige"] = fig(_s + notes(0.0, _b - 0.12, [(r"échantillon $=$ solution diluée $\times\,10$", "legG")]))
POINTS["c3"] = {"c": 42 * 10}

# c4 : choisir la méthode
_r4 = [("colorant bleu", r"spectrophotométrie"), ("chlorure de potassium", "conductimétrie"),
       ("ions fer(III)", r"complexe coloré, puis\\\phantom{$\rightarrow$} spectrophotométrie"), ("saumure très salée", r"dilution, puis conductimétrie")]
_c = ""
_y = 0.0
for _k, (_g, _d) in enumerate(_r4):
    _c += boite(2.0, _y, _g, "otSky", "otNavy", "cel,text=otNavy", w=4.0, h=0.5)
    _n = _d.count("\\\\") + 1
    _c += f"\\node[leg,text={VD},anchor=north west,align=left] at (0.25,{f(_y - 0.3)}) {{$\\rightarrow$ {_d}}};\n"
    _y -= 0.25 + 0.45 * _n + 0.55
FIGURES["c4_corrige"] = fig(_c + notes(0.0, _y + 0.3, [(r"coloré : $A$ ; ionique : $\sigma$", "legG")]))
POINTS["c4"] = {"lignes": len(_r4)}

# c5 : hydroponie diluée 50 fois
_s, _b = chaine([(r"$\sigma = 0{,}51\ \mathrm{mS\cdot cm^{-1}}$ (diluée)", False, r"$\div\,0{,}150$"),
                 (r"$c = 3{,}4\ \mathrm{mmol\cdot L^{-1}}$ (diluée)", False, r"$\times\,50$"),
                 (r"$170\ \mathrm{mmol\cdot L^{-1}} = 0{,}17\ \mathrm{mol\cdot L^{-1}}$", True, r"$\times\,74{,}6\ \mathrm{g\cdot mol^{-1}}$"),
                 (r"$t \approx 12{,}7\ \mathrm{g\cdot L^{-1}}$, environ $13$", True, None)], w=4.4, pas=1.05)
FIGURES["c5_corrige"] = fig(_s)
POINTS["c5"] = {"c_dil": 0.51 / 0.150, "c": 50 * 0.51 / 0.150, "t": 50 * 0.51 / 0.150 * 1e-3 * 74.6}

# ====================================================================== épreuve : bétanine
FIGURES["ex_enonce"] = spectre(535, 1.0, 40, 1.2, "0,0.2,...,1.2", titre="bétanine")
POINTS["epreuve"] = {"lmax": 535, "c0": 80, "Vf": 100.0, "pts": [(4.0, 0.24), (8.0, 0.48), (16.0, 0.96), (20.0, 1.20)],
                     "F": 20, "A": 0.84, "M": 550.5}

FIGURES["x1_corrige"] = cercle(120, 300, r"vert, vers $535$ nm", "magenta")
POINTS["x1"] = {"absorbe": "vert", "percu": "magenta"}

FIGURES["x2_corrige"] = spectre(535, 1.0, 40, 1.2, "0,0.2,...,1.2", lecture=True).replace(
    "\\end{tikzpicture}", "\\node[legG,anchor=north] at ([yshift=-4pt]current axis.outer south) {au sommet du pic : $A$ maximale};\n\\end{tikzpicture}")
POINTS["x2"] = {"lmax": 535}

FIGURES["x3_corrige"] = fig(dilution(r"mère\\$80\ \mu$mol/L", "20{,}0", r"$100{,}0$ mL\\$16{,}0\ \mu$mol/L") + notes(-0.6, -1.05, [
    (r"$V_0 = \frac{16{,}0 \times 100{,}0}{80} = 20{,}0$ mL", LV)], pas=0.65))
POINTS["x3"] = {"V0": 16.0 * 100.0 / 80}

PTS_X = POINTS["epreuve"]["pts"]
K_X = 1.20 / 20.0
_base = droite(K_X, 22) + points(PTS_X)
_corps = _base + lecture(20, 1.20) + txt(7.0, 0.04, r"$k = \frac{1{,}20}{20{,}0} = 0{,}060$", LV, "south west")
FIGURES["x4_corrige"] = graphe(24, 1.4, "0,4,...,24", "0,0.2,...,1.4", r"$c$ ($\mu$mol/L)", r"$A$", _corps)
POINTS["x4"] = {"k": K_X, "ks": [a / c for c, a in PTS_X]}

_corps = _base + lecture(14, 0.84) + txt(1, 1.36, r"$A = 0{,}84 \Rightarrow c = 14{,}0$", LV, "north west")
FIGURES["x5_corrige"] = graphe(24, 1.4, "0,4,...,24", "0,0.2,...,1.4", r"$c$ ($\mu$mol/L)", r"$A$", _corps)
POINTS["x5"] = {"c": 0.84 / K_X}

_s, _b = chaine([(r"$14{,}0\ \mu$mol/L (diluée)", False, r"$\times\,20$"),
                 (r"$280\ \mu$mol/L (boisson)", True, r"$\times\,10^{-6}$"),
                 (r"$2{,}80 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$", True, None)], w=3.8)
FIGURES["x6_corrige"] = fig(_s)
POINTS["x6"] = {"c": 20 * 14.0}

_s, _b = chaine([(r"$k = 0{,}060\ \mathrm{L}\cdot\mu\mathrm{mol^{-1}}$", False, r"$\times\,10^{6}$"),
                 (r"$k = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}}$", False, r"$\div\,\ell = 1{,}00$ cm"),
                 (r"$\varepsilon = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$", True, None)], w=4.4)
FIGURES["x7_corrige"] = fig(_s)
POINTS["x7"] = {"eps": K_X * 1e6 / 1.00}

# x8 : absorbances comparées (même échelle)
_E = 0.22
_c = ""
_rows = [("dernier étalon", 1.20, r"$1{,}20$"), ("boisson diluée", 0.84, r"$0{,}84$"), ("boisson pure", 0.060 * 280, r"$16{,}8$")]
for _k, (_lab, _A, _t) in enumerate(_rows):
    _y = -0.6 * _k
    _c += noeud(2.25, _y, _lab, "petit", "east")
    _col = "otOrange!55" if _k == 2 else "otNavy!35"
    _c += f"\\fill[{_col}] (2.4,{f(_y - 0.17)}) rectangle ({f(2.4 + _A * _E)},{f(_y + 0.17)});\n"
    _c += noeud(2.4 + 1.2 * _E + 0.14, _y, _t, "petit", "west") if _k < 2 else noeud(2.4 + _A * _E / 2, _y, _t, "petit")
_c += f"\\draw[{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({f(2.4 + 1.2 * _E)},0.35) -- ({f(2.4 + 1.2 * _E)},-1.5);\n"
_c += noeud(2.4 + 1.2 * _E + 0.1, 0.32, "fin de la gamme", f"petit,text={VD}", "west")
FIGURES["x8_corrige"] = fig(_c + notes(0.0, -1.65, [
    (r"$A = 0{,}060 \times 280 = 16{,}8$ : il faut diluer", LV),
    (r"$t = 2{,}80 \times 10^{-4} \times 550{,}5 \approx 0{,}154\ \mathrm{g\cdot L^{-1}}$", LV)], pas=0.55))
POINTS["x8"] = {"A_pure": 0.060 * 280, "t": 2.80e-4 * 550.5}

for _n, _src in FIGURES.items():
    if _n.endswith("_enonce"):
        assert "otGreen" not in _src and "legV" not in _src, _n
