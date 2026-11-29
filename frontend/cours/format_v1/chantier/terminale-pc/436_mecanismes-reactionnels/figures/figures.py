# -*- coding: utf-8 -*-
"""Figures de la notion « Mécanismes réactionnels » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Schémas de Lewis dessinés en TikZ pur (une seule compilation, pas de \\chemmove) :
atomes = nœuds texte ; liaisons tracées entre nœuds (coupées au bord du texte) ;
doublets non liants = petits traits ; charges entourées ; flèches courbes calculées.
Couleurs : flèches courbes du cours en orange ; ce que l'élève ajoute dans un corrigé en vert.
"""
import math

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  atm/.style={font=\otRegular\fontsize{11.5}{13}\selectfont,text=otInk,inner sep=1.6pt},
  liaison/.style={draw=otInk,line width=0.75pt},
  dliaison/.style={draw=otInk,line width=0.75pt,double distance=2.3pt},
  doublet/.style={draw=otInk,line width=0.9pt,line cap=round},
  charge/.style={circle,draw=otInk,line width=0.45pt,inner sep=0.2pt,minimum size=3.1mm,
    font=\fontsize{7.5}{8}\selectfont},
  delta/.style={font=\fontsize{9.5}{11}\selectfont,inner sep=0.8pt},
  flecheO/.style={draw=otOrange!85!black,line width=0.9pt,-{Stealth[length=2.2mm]},shorten >=1.5pt,shorten <=1pt},
  flecheV/.style={draw=otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]},shorten >=1.5pt,shorten <=1pt},
  bilan/.style={draw=otInk,line width=0.7pt,-{Stealth[length=2.2mm]}},
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legO/.style={leg,text=otOrange!85!black},
  legG/.style={leg,text=otMuted},
  titre/.style={font=\otMedium\fontsize{9.5}{11.5}\selectfont,text=otNavy,inner sep=1.4pt},
}
"""

FIGURES = {}
L = 0.78          # longueur d'une liaison (cm)
RD = 0.29         # distance centre de l'atome - doublet non liant


class Schema:
    """Accumulateur de commandes TikZ pour un schéma de Lewis."""

    def __init__(self):
        self.pos = {}
        self.code = []

    def at(self, nom, x, y, texte):
        self.pos[nom] = (x, y)
        self.code.append(f"\\node[atm] ({nom}) at ({x:.3f},{y:.3f}) {{{texte}}};")
        return self

    def li(self, a, b, double=False):
        self.code.append(f"\\draw[{'dliaison' if double else 'liaison'}] ({a}) -- ({b});")
        return self

    def dnl(self, nom, angle, r=RD):
        """Doublet non liant : petit trait perpendiculaire à la direction « angle » (degrés)."""
        x, y = self.pos[nom]
        a = math.radians(angle)
        cx, cy = x + r * math.cos(a), y + r * math.sin(a)
        dx, dy = -0.11 * math.sin(a), 0.11 * math.cos(a)
        self.code.append(f"\\draw[doublet] ({cx - dx:.3f},{cy - dy:.3f}) -- ({cx + dx:.3f},{cy + dy:.3f});")
        return self

    def point_doublet(self, nom, angle, r=RD + 0.05):
        x, y = self.pos[nom]
        a = math.radians(angle)
        return (x + r * math.cos(a), y + r * math.sin(a))

    def ch(self, nom, signe, angle=45, r=0.36):
        x, y = self.pos[nom]
        a = math.radians(angle)
        s = "+" if signe == "+" else "-"
        self.code.append(f"\\node[charge] at ({x + r * math.cos(a):.3f},{y + r * math.sin(a):.3f}) {{${s}$}};")
        return self

    def delta(self, nom, signe, dx=0.0, dy=0.36, couleur="otNavy"):
        x, y = self.pos[nom]
        self.code.append(f"\\node[delta,text={couleur}] at ({x + dx:.3f},{y + dy:.3f}) {{$\\delta^{signe}$}};")
        return self

    def fleche(self, p0, p1, courbure=50, style="flecheO"):
        self.code.append(f"\\draw[{style}] ({p0[0]:.3f},{p0[1]:.3f}) to[bend left={courbure}] ({p1[0]:.3f},{p1[1]:.3f});")
        return self

    def milieu(self, a, b, decal=(0, 0)):
        (x1, y1), (x2, y2) = self.pos[a], self.pos[b]
        return ((x1 + x2) / 2 + decal[0], (y1 + y2) / 2 + decal[1])

    def brut(self, s):
        self.code.append(s)
        return self

    def texte(self, x, y, contenu, style="leg", ancre="center"):
        self.code.append(f"\\node[{style},anchor={ancre}] at ({x:.3f},{y:.3f}) {{{contenu}}};")
        return self

    def tikz(self):
        return "\\begin{tikzpicture}\n" + "\n".join(self.code) + "\n\\end{tikzpicture}"


def bilan(s, x0, x1, y=0.0):
    s.brut(f"\\draw[bilan] ({x0:.3f},{y:.3f}) -- ({x1:.3f},{y:.3f});")


def plus(s, x, y=0.0):
    s.texte(x, y, r"$+$", "leg")


# ====================================================================== cours : polarisation
s = Schema()
for i, (g, d, sg, sd, txt, dbl) in enumerate([
        ("C", "Cl", "+", "-", r"$\Delta\chi = 3{,}16 - 2{,}55$\\$= 0{,}61$", False),
        ("O", "H", "-", "+", r"$\Delta\chi = 3{,}44 - 2{,}20$\\$= 1{,}24$", False),
        ("C", "O", "+", "-", r"$\Delta\chi = 3{,}44 - 2{,}55$\\$= 0{,}89$", True)]):
    x = i * 2.75
    s.at(f"g{i}", x, 0, g).at(f"d{i}", x + 1.1, 0, d).li(f"g{i}", f"d{i}", dbl)
    s.delta(f"g{i}", sg, dy=0.42).delta(f"d{i}", sd, dy=0.42)
    s.texte(x + 0.55, -0.32, txt, "legG", "north")
s.texte(0.55, 1.15, r"liaison C–Cl", "titre").texte(3.3, 1.15, r"liaison O–H", "titre").texte(6.05, 1.15, r"liaison C=O", "titre")
s.texte(3.3, -1.55, r"$\delta^-$ sur l'atome le plus électronégatif,\\qui attire le doublet de la liaison", "leg", "north")
FIGURES["c_polarisation"] = s.tikz()


# ====================================================================== acte NH3 + HCl (cours et fiche)
def acte_nh3_hcl(style="flecheO", legendes=True):
    s = Schema()
    s.at("N", 0, 0, "N").at("Ha", -L, 0, "H").at("Hb", 0, L, "H").at("Hc", 0, -L, "H")
    s.li("N", "Ha").li("N", "Hb").li("N", "Hc").dnl("N", 0)
    s.at("H", 1.75, 0, "H").at("Cl", 1.75 + L, 0, "Cl").li("H", "Cl")
    for a in (90, 0, 270):
        s.dnl("Cl", a, 0.33)
    s.delta("H", "+", dy=0.42).delta("Cl", "-", dx=0.05, dy=0.62)
    s.fleche(s.point_doublet("N", 0), (1.62, 0.16), 60, style)
    s.fleche(s.milieu("H", "Cl", (0, -0.06)), (2.48, -0.42), -70, style)
    # produits, sur une seconde ligne (figure étroite, lisible sur téléphone)
    y = -2.55
    bilan(s, -1.0, -0.2, y)
    x0 = 0.9
    s.at("N2", x0, y, "N").at("H1", x0 - L, y, "H").at("H2", x0, y + L, "H").at("H3", x0, y - L, "H").at("H4", x0 + L, y, "H")
    for h in ("H1", "H2", "H3", "H4"):
        s.li("N2", h)
    s.ch("N2", "+", 45, 0.4)
    plus(s, x0 + 1.4, y)
    s.at("Cl2", x0 + 2.3, y, "Cl")
    for a in (90, 0, 270, 180):
        s.dnl("Cl2", a, 0.33)
    s.ch("Cl2", "-", 45, 0.5)
    if legendes:
        s.texte(-1.6, 0.95, "site donneur :\\\\doublet de N", "legO")
        s.texte(2.15, 1.3, "site accepteur :\\\\H ($\\delta^+$)", "legO")
    return s.tikz()


FIGURES["c_fleches"] = acte_nh3_hcl()


# ====================================================================== cycles catalytiques
def cycle(gauche, droite, haut_entree, haut_sortie, bas_entree, bas_sortie, titre_haut, titre_bas, couleur="otNavy"):
    return rf"""\begin{{tikzpicture}}
\node[atm,draw={couleur},line width=0.8pt,rounded corners=3pt,inner sep=4pt] (G) at (0,0) {{{gauche}}};
\node[atm,draw={couleur},line width=0.8pt,rounded corners=3pt,inner sep=4pt] (D) at (4.6,0) {{{droite}}};
\draw[draw={couleur},line width=0.9pt,-{{Stealth[length=2.4mm]}}] (G.north) to[bend left=50] (D.north);
\draw[draw={couleur},line width=0.9pt,-{{Stealth[length=2.4mm]}}] (D.south) to[bend left=50] (G.south);
\node[titre] at (2.3,1.95) {{{titre_haut}}};
\node[leg] at (2.3,0.62) {{{haut_entree}\\{haut_sortie}}};
\node[leg] at (2.3,-0.62) {{{bas_entree}\\{bas_sortie}}};
\node[titre] at (2.3,-1.95) {{{titre_bas}}};
\end{{tikzpicture}}"""


FIGURES["c_cycle"] = cycle(r"\cm{I-}", r"\cm{IO-}",
                           r"$+$ \cm{H2O2}", r"$-$ \cm{H2O}",
                           r"$+$ \cm{H2O2}", r"$-$ \cm{H2O}, \cm{O2}",
                           r"acte 1 : le catalyseur est consommé", r"acte 2 : le catalyseur est régénéré")
FIGURES["ex9_cycle"] = cycle(r"\cm{2 Fe^2+}", r"\cm{2 Fe^3+}",
                             r"$+$ \cm{S2O8^2-}", r"$-$ \cm{2 SO4^2-}",
                             r"$+$ \cm{2 I-}", r"$-$ \cm{I2}",
                             r"étape 1 : \cm{Fe^2+} consommés", r"étape 2 : \cm{Fe^2+} régénérés", "otGreenDark")
FIGURES["ex11_cycle"] = cycle(r"\cm{Cl}", r"\cm{ClO}",
                              r"$+$ \cm{O3}", r"$-$ \cm{O2}",
                              r"$+$ \cm{O}", r"$-$ \cm{O2}",
                              r"acte 1 : Cl consommé", r"acte 2 : Cl régénéré", "otGreenDark")


# ====================================================================== cours : concentration et chocs
def boite(x0, points, titre, sous_titre):
    out = [f"\\draw[otMuted,line width=0.7pt,rounded corners=3pt] ({x0},0) rectangle ({x0 + 3.0},2.4);"]
    for (x, y, c) in points:
        col = "otNavy" if c == "a" else "otOrange!85!black"
        out.append(f"\\fill[{col}] ({x0 + x:.2f},{y:.2f}) circle (0.11);")
    out.append(f"\\node[titre] at ({x0 + 1.5},2.75) {{{titre}}};")
    out.append(f"\\node[leg] at ({x0 + 1.5},-0.45) {{{sous_titre}}};")
    return "\n".join(out)


PEU = [(0.5, 0.6, "a"), (2.3, 1.7, "a"), (1.4, 1.2, "b"), (0.7, 1.9, "b")]
BEAUCOUP = PEU + [(1.0, 0.4, "a"), (2.5, 0.5, "b"), (1.9, 2.0, "a"), (0.4, 1.3, "a"), (2.6, 1.15, "b"),
                  (1.6, 0.6, "b"), (1.1, 1.75, "a"), (2.0, 1.3, "b")]
FIGURES["c_chocs"] = ("\\begin{tikzpicture}\n" + boite(0, PEU, "faible concentration", "chocs rares")
                      + "\n" + boite(4.0, BEAUCOUP, "forte concentration", "chocs plus fréquents")
                      + "\n\\end{tikzpicture}")


# ====================================================================== exercice 2 : polarités (corrigé)
def methyle(s, p, x, y):
    """Groupe CH3 développé : C en (x, y), H à gauche, en haut et en bas."""
    s.at(p + "C", x, y, "C").at(p + "h1", x - L, y, "H").at(p + "h2", x, y + L, "H").at(p + "h3", x, y - L, "H")
    s.li(p + "C", p + "h1").li(p + "C", p + "h2").li(p + "C", p + "h3")


s = Schema()
V = "otGreenDark"
# chlorométhane
methyle(s, "a", 0.8, 3.0)
s.at("aCl", 0.8 + L, 3.0, "Cl").li("aC", "aCl")
for a in (90, 0, 270):
    s.dnl("aCl", a, 0.33)
s.delta("aC", "+", dx=0.36, dy=0.36, couleur=V).delta("aCl", "-", dx=0.5, dy=0.45, couleur=V)
s.texte(1.0, 1.75, "chlorométhane", "legG")
# méthanol
methyle(s, "b", 4.4, 3.0)
s.at("bO", 4.4 + L, 3.0, "O").at("bH", 4.4 + 2 * L, 3.0, "H").li("bC", "bO").li("bO", "bH")
s.dnl("bO", 90).dnl("bO", 270)
s.delta("bC", "+", dx=0.36, dy=0.36, couleur=V).delta("bO", "-", dx=0.36, dy=0.42, couleur=V).delta("bH", "+", dy=0.4, couleur=V)
s.texte(4.95, 1.75, "méthanol", "legG")
# bromure d'hydrogène
s.at("cH", 0.4, 0, "H").at("cBr", 0.4 + L, 0, "Br").li("cH", "cBr")
for a in (90, 0, 270):
    s.dnl("cBr", a, 0.34)
s.delta("cH", "+", dy=0.4, couleur=V).delta("cBr", "-", dx=0.5, dy=0.45, couleur=V)
s.texte(0.9, -1.0, "bromure d'hydrogène", "legG")
# méthylamine
methyle(s, "d", 4.4, 0)
s.at("dN", 4.4 + L, 0, "N").at("dH1", 4.4 + 2 * L, 0, "H").at("dH2", 4.4 + L, -L, "H")
s.li("dC", "dN").li("dN", "dH1").li("dN", "dH2").dnl("dN", 90)
s.delta("dC", "+", dx=0.36, dy=0.36, couleur=V).delta("dN", "-", dx=0.38, dy=0.36, couleur=V).delta("dH1", "+", dy=0.4, couleur=V)
s.texte(4.95, -1.25, "méthylamine", "legG")
FIGURES["ex2_polarites"] = s.tikz()


# ====================================================================== exercice 3 : HO- + NH4+ (énoncé)
s = Schema()
s.at("O", 0, 0, "O").at("Ho", -L, 0, "H").li("O", "Ho")
for a in (90, 270, 0):
    s.dnl("O", a)
s.ch("O", "-", 135, 0.42)
x0 = 1.75
s.at("H", x0, 0, "H").at("N", x0 + L, 0, "N").at("N2", x0 + 2 * L, 0, "H").at("N3", x0 + L, L, "H").at("N4", x0 + L, -L, "H")
for h in ("H", "N2", "N3", "N4"):
    s.li("N", h)
s.ch("N", "+", 45, 0.4)
s.fleche(s.point_doublet("O", 0), (x0 - 0.13, 0.16), 60, "flecheO")
s.fleche(s.milieu("H", "N", (0, -0.06)), (x0 + L - 0.1, -0.2), -75, "flecheO")
s.texte(-0.35, -1.0, "ion hydroxyde", "legG").texte(x0 + L, -1.45, "ion ammonium", "legG")
FIGURES["ex3_acte"] = s.tikz()


# ====================================================================== exercice 4 : orientation des chocs
def chlorometh(x, y, arrivee, efficace):
    """Modèle compact de CH3Cl et d'un ion HO- qui arrive par la gauche ou par la droite."""
    o = []
    o.append(f"\\fill[otNavy!80] ({x},{y}) circle (0.27);")                         # C
    o.append(f"\\fill[otGreen!70!black] ({x + 0.62},{y}) circle (0.36);")            # Cl
    for (dx, dy) in ((-0.3, 0.3), (-0.3, -0.3), (-0.05, 0.4)):
        o.append(f"\\filldraw[draw=otMuted,fill=white,line width=0.5pt] ({x + dx},{y + dy}) circle (0.14);")
    if arrivee == "gauche":
        ox = x - 1.55
    else:
        ox = x + 1.75
    o.append(f"\\fill[otOrange!85!black] ({ox},{y}) circle (0.3);")                  # O
    hx = ox - 0.38 if arrivee == "gauche" else ox + 0.38
    o.append(f"\\filldraw[draw=otMuted,fill=white,line width=0.5pt] ({hx},{y}) circle (0.14);")
    if arrivee == "gauche":
        o.append(f"\\draw[bilan] ({ox + 0.38},{y - 0.6}) -- ({x - 0.55},{y - 0.6});")
    else:
        o.append(f"\\draw[bilan] ({ox - 0.38},{y - 0.6}) -- ({x + 1.1},{y - 0.6});")
    return "\n".join(o)


FIGURES["ex4_chocs"] = ("\\begin{tikzpicture}\n"
                        + chlorometh(0, 0, "gauche", True) + "\n" + chlorometh(5.3, 0, "droite", False) + "\n"
                        + r"\node[titre] at (-0.3,1.0) {situation A};" + "\n"
                        + r"\node[titre] at (5.9,1.0) {situation B};" + "\n"
                        + r"\node[leg] at (-0.3,-1.15) {\cm{HO-} arrive du côté\\opposé à l'atome de chlore};" + "\n"
                        + r"\node[leg] at (5.9,-1.15) {\cm{HO-} arrive du côté\\de l'atome de chlore};" + "\n"
                        + r"\node[legG,anchor=west] at (-1.9,-2.1) {C : bleu ; Cl : vert ; O : orange ; H : blanc};" + "\n"
                        + "\\end{tikzpicture}")


# ====================================================================== exercice 5 : deux actes acide-base
def acte_ethanoique(s, y, style):
    s.at("m1", 0, y, r"H$_3$C").at("c1", 1.05, y, "C").at("o1", 1.05, y + L, "O").at("o2", 1.05 + L, y, "O").at("h1", 1.05 + 2 * L, y, "H")
    s.li("m1", "c1").li("c1", "o1", True).li("c1", "o2").li("o2", "h1")
    s.dnl("o1", 0).dnl("o1", 180).dnl("o2", 90).dnl("o2", 270)
    x = 4.15
    s.at("ob", x, y, "O").at("hb", x + L, y, "H").li("ob", "hb")
    for a in (90, 180, 270):
        s.dnl("ob", a)
    s.ch("ob", "-", 228, 0.44)
    if style:
        s.fleche(s.point_doublet("ob", 180), (2.76, y + 0.3), -60, style)
        s.fleche(s.milieu("o2", "h1", (0, -0.06)), (1.83, y - 0.42), 70, style)


def acte_methylamine(s, y, style):
    s.at("m2", 0, y, r"H$_3$C").at("n2", 1.05, y, "N").at("hn1", 1.05, y + L, "H").at("hn2", 1.05, y - L, "H")
    s.li("m2", "n2").li("n2", "hn1").li("n2", "hn2").dnl("n2", 0)
    x = 2.75
    s.at("h3", x, y, "H").at("o3", x + L, y, "O").at("h4", x + L, y + L, "H").at("h5", x + L, y - L, "H")
    s.li("h3", "o3").li("o3", "h4").li("o3", "h5").dnl("o3", 0)
    s.ch("o3", "+", 45, 0.42)
    if style:
        s.fleche(s.point_doublet("n2", 0), (x - 0.13, y + 0.16), 60, style)
        s.fleche(s.milieu("h3", "o3", (0, -0.06)), (x + L - 0.12, y - 0.2), -75, style)


def ex5(style):
    s = Schema()
    acte_ethanoique(s, 2.2, style)
    acte_methylamine(s, -0.6, style)
    s.texte(-0.45, 3.45, "acte 1 : acide éthanoïque et ion hydroxyde", "titre", "west")
    s.texte(-0.45, 0.65, "acte 2 : méthylamine et ion oxonium", "titre", "west")
    return s.tikz()


FIGURES["ex5_actes"] = ex5(None)
FIGURES["ex5_actes_cor"] = ex5("flecheV")


# ====================================================================== exercice 7 : propène + HBr
def ex7(style):
    s = Schema()
    y = 1.7
    s.at("m", 0, y, r"H$_3$C").at("ca", 1.05, y, "C").at("ha", 1.05, y + L, "H").at("cb", 1.05 + L + 0.12, y, r"CH$_2$")
    s.li("m", "ca").li("ca", "ha").li("ca", "cb", True)
    s.at("H", 3.65, y, "H").at("Br", 3.65 + L, y, "Br").li("H", "Br")
    for a in (90, 0, 270):
        s.dnl("Br", a, 0.34)
    # acte 2
    y2 = -0.9
    s.at("m2", 0, y2, r"H$_3$C").at("c2", 1.05, y2, "C").at("h2", 1.05, y2 + L, "H").at("m3", 2.1, y2, r"CH$_3$")
    s.li("m2", "c2").li("c2", "h2").li("c2", "m3").ch("c2", "+", 300, 0.42)
    s.at("Br2", 3.6, y2, "Br")
    for a in (90, 0, 270, 180):
        s.dnl("Br2", a, 0.34)
    s.ch("Br2", "-", 45, 0.52)
    s.texte(-0.45, 2.95, "acte 1", "titre", "west").texte(-0.45, 0.35, "acte 2", "titre", "west")
    if style:
        s.fleche(s.milieu("ca", "cb", (0.05, -0.12)), (3.52, y - 0.12), -45, style)
        s.fleche(s.milieu("H", "Br", (0, 0.06)), (4.43, y + 0.42), 70, style)
        s.fleche(s.point_doublet("Br2", 180), (1.22, y2 - 0.16), 40, style)
    return s.tikz()


FIGURES["ex7_actes"] = ex7(None)
FIGURES["ex7_actes_cor"] = ex7("flecheV")


# ====================================================================== exercice 8 : acte 2 de l'hydratation de l'éthène (corrigé)
s = Schema()
s.at("m", 0, 0, r"H$_3$C").at("c", 1.05, 0, "C").at("h1", 1.05, L, "H").at("h2", 1.05, -L, "H")
s.li("m", "c").li("c", "h1").li("c", "h2").ch("c", "+", 45, 0.42)
x = 2.75
s.at("o", x, 0, "O").at("ha", x + L, 0, "H").at("hb", x, -L, "H").li("o", "ha").li("o", "hb")
s.dnl("o", 180).dnl("o", 90)
s.fleche(s.point_doublet("o", 180), (1.22, -0.16), 40, "flecheV")
s.texte(0.9, -1.45, r"carbocation : C$^+$ site accepteur", "legV").texte(x + 0.2, 1.25, r"site donneur : doublet de O", "legV")
FIGURES["ex8_acte2"] = s.tikz()


# ====================================================================== exercice 12 : pot catalytique (énoncé)
FIGURES["ex12_surface"] = r"""\begin{tikzpicture}
\fill[otMuted!35] (0,0) rectangle (8.2,0.45);
\draw[otMuted,line width=0.6pt] (0,0.45) -- (8.2,0.45);
\node[legG] at (4.1,-0.3) {surface du métal (platine, palladium, rhodium)};
% sites libres
\foreach \x in {0.55,7.65}{\node[atm,text=otMuted] at (\x,0.72) {$\ast$};}
% CO adsorbé
\node[atm] (c1) at (1.5,0.95) {C}; \node[atm] (o1) at (1.5,1.75) {O};
\draw[dliaison] (c1) -- (o1); \draw[liaison,otMuted] (1.5,0.45) -- (c1);
% NO adsorbé
\node[atm] (n1) at (2.9,0.95) {N}; \node[atm] (o2) at (2.9,1.75) {O};
\draw[dliaison] (n1) -- (o2); \draw[liaison,otMuted] (2.9,0.45) -- (n1);
% N et O adsorbés
\node[atm] (n2) at (4.2,0.95) {N}; \draw[liaison,otMuted] (4.2,0.45) -- (n2);
\node[atm] (o3) at (5.2,0.95) {O}; \draw[liaison,otMuted] (5.2,0.45) -- (o3);
% produits qui quittent la surface
\node[atm] (p1) at (6.15,2.25) {CO$_2$}; \draw[bilan,otMuted] (6.15,1.05) -- (6.15,1.95);
\node[atm] (p2) at (7.25,2.25) {N$_2$}; \draw[bilan,otMuted] (7.25,1.05) -- (7.25,1.95);
\node[legG] at (0.55,1.25) {site\\libre};
\node[legG] at (4.7,1.75) {atomes fixés};
\end{tikzpicture}"""

FIGURES["ex6_cycle"] = cycle(r"\cm{2 NO}", r"\cm{2 NO2}",
                             r"$+$ \cm{O2}", r"",
                             r"$+$ \cm{2 SO2}", r"$-$ \cm{2 SO3}",
                             r"étape 1 : NO consommé", r"étape 2 ($\times 2$) : NO régénéré", "otGreenDark")


# ====================================================================== cours : repérer les sites (méthanal, éthène, HO-)
s = Schema()
XT = 2.75  # début des étiquettes, à droite des molécules
# méthanal
y = 0
s.at("mC", 0, y, "C").at("mO", L + 0.1, y, "O").li("mC", "mO", True)
s.at("mH1", -0.6, y + 0.55, "H").at("mH2", -0.6, y - 0.55, "H").li("mC", "mH1").li("mC", "mH2")
s.dnl("mO", 60).dnl("mO", -60)
s.delta("mC", "+", dx=0.12, dy=0.45).delta("mO", "-", dx=0.48, dy=0.0)
s.texte(XT, y + 0.25, "méthanal", "legG", "west")
s.texte(XT, y - 0.3, r"C ($\delta^+$) : accepteur\\O ($\delta^-$) : donneur", "legO,align=left", "west")
# éthène
y = -2.0
s.at("eC1", 0, y, "C").at("eC2", L + 0.1, y, "C").li("eC1", "eC2", True)
s.at("eH1", -0.6, y + 0.55, "H").at("eH2", -0.6, y - 0.55, "H").li("eC1", "eH1").li("eC1", "eH2")
s.at("eH3", L + 0.7, y + 0.55, "H").at("eH4", L + 0.7, y - 0.55, "H").li("eC2", "eH3").li("eC2", "eH4")
s.texte(XT, y + 0.25, "éthène", "legG", "west")
s.texte(XT, y - 0.2, r"liaison C=C : donneur", "legO", "west")
# ion hydroxyde
y = -3.9
s.at("hO", 0.6, y, "O").at("hH", 0.6 - L, y, "H").li("hO", "hH")
for a in (90, 0, 270):
    s.dnl("hO", a)
s.ch("hO", "-", 135, 0.42)
s.texte(XT, y + 0.25, "ion hydroxyde", "legG", "west")
s.texte(XT, y - 0.2, r"O : donneur", "legO", "west")
FIGURES["c_sites"] = s.tikz()


# ====================================================================== cours : substitution HO- + CH3Cl
def substitution(style="flecheO"):
    s = Schema()
    s.at("O", 0, 0, "O").at("Ho", -L, 0, "H").li("O", "Ho")
    for a in (90, 270, 0):
        s.dnl("O", a)
    s.ch("O", "-", 135, 0.42)
    xc = 1.85
    s.at("C", xc, 0, "C").at("Cl", xc + L, 0, "Cl").li("C", "Cl")
    s.at("H1", xc, L, "H").at("H2", xc, -L, "H").at("H3", xc + 0.42, 0.62, "H")
    s.li("C", "H1").li("C", "H2").li("C", "H3")
    for a in (0, 270, 45):
        s.dnl("Cl", a, 0.33)
    s.delta("C", "+", dx=-0.36, dy=-0.36).delta("Cl", "-", dx=0.25, dy=0.5)
    s.fleche(s.point_doublet("O", 0), (xc - 0.17, -0.06), 25, style)
    s.fleche(s.milieu("C", "Cl", (0, -0.06)), (xc + L + 0.05, -0.45), -70, style)
    s.texte(-0.2, 0.95, "site donneur :\\\\O de \\cm{HO-}", "legO")
    s.texte(xc + 1.35, 1.25, "site accepteur :\\\\C ($\\delta^+$)", "legO")
    y = -1.95
    bilan(s, -0.6, 0.3, y)
    s.texte(1.55, y, r"\cm{CH3-OH}", "leg")
    plus(s, 2.65, y)
    s.texte(3.25, y, r"\cm{Cl-}", "leg")
    return s.tikz()


FIGURES["c_substitution"] = substitution()


# ====================================================================== exercice 3 : NH3 + H2O (corrigé)
s = Schema()
s.at("N", 0, 0, "N").at("Na", -L, 0, "H").at("Nb", 0, L, "H").at("Nc", 0, -L, "H")
s.li("N", "Na").li("N", "Nb").li("N", "Nc").dnl("N", 0)
x0 = 1.75
s.at("H", x0, 0, "H").at("O", x0 + L, 0, "O").at("Hb", x0 + L, -L, "H").li("H", "O").li("O", "Hb")
s.dnl("O", 90).dnl("O", 0)
s.delta("H", "+", dy=0.42, couleur="otGreenDark").delta("O", "-", dx=0.38, dy=0.42, couleur="otGreenDark")
s.fleche(s.point_doublet("N", 0), (x0 - 0.13, 0.16), 60, "flecheV")
s.fleche(s.milieu("H", "O", (0, -0.06)), (x0 + L - 0.15, -0.38), -75, "flecheV")
s.texte(-0.35, -1.15, "ammoniac", "legG").texte(x0 + 0.55, -1.25, "eau", "legG")
s.texte(-0.55, 1.45, "donneur :\\\\doublet de N", "legV").texte(x0 + 1.15, 1.25, r"accepteur :\\H ($\delta^+$)", "legV")
FIGURES["ex3_inverse_cor"] = s.tikz()


# ====================================================================== reprise du 19/11 : schémas ajoutés
def tertio(s, nom, x, y):
    """Groupe (CH3)3C : carbone central `nom`, méthyles à gauche, en haut et en bas."""
    s.at(nom, x, y, "C")
    s.at(nom + "a", x - L - 0.24, y, r"H$_3$C").li(nom + "a", nom)
    s.at(nom + "b", x, y + L, r"CH$_3$").li(nom, nom + "b")
    s.at(nom + "c", x, y - L, r"CH$_3$").li(nom, nom + "c")


def eau(s, nom, x, y, doublets=(90, 180)):
    s.at(nom, x, y, "O").at(nom + "h1", x + L, y, "H").at(nom + "h2", x, y - L, "H")
    s.li(nom, nom + "h1").li(nom, nom + "h2")
    for a in doublets:
        s.dnl(nom, a)


def produits(s, x, y, contenu):
    s.brut(f"\\node[leg,anchor=west,align=left] at ({x:.3f},{y:.3f}) {{{contenu}}};")


# ---------------------------------------------------------------- cours : addition de HBr sur l'éthène
def addition(style="flecheO"):
    s = Schema()
    y = 0.0
    s.texte(-0.45, 1.0, "acte 1 : la double liaison cède un doublet", "titre", "west")
    s.at("c1", 0, y, r"H$_2$C").at("c2", 1.05, y, r"CH$_2$").li("c1", "c2", True)
    s.at("H", 2.55, y, "H").at("Br", 2.55 + L, y, "Br").li("H", "Br")
    for a in (90, 0, 270):
        s.dnl("Br", a, 0.34)
    s.delta("H", "+", dy=0.42).delta("Br", "-", dx=0.05, dy=0.66)
    s.fleche(s.milieu("c1", "c2", (0.05, -0.12)), (2.42, y - 0.12), -45, style)
    s.fleche(s.milieu("H", "Br", (0, -0.06)), (2.55 + L + 0.05, y - 0.45), -70, style)
    bilan(s, 3.95, 4.6, y)
    produits(s, 4.7, y, r"\cm{CH3-CH2+}\\$+$ \cm{Br-}")
    y = -2.45
    s.texte(-0.45, y + 1.15, "acte 2 : l’ion bromure se lie au carbocation", "titre", "west")
    s.at("m", 0, y, r"H$_3$C").at("c", 1.05, y, "C").at("h1", 1.05, y + L, "H").at("h2", 1.05, y - L, "H")
    s.li("m", "c").li("c", "h1").li("c", "h2").ch("c", "+", 330, 0.47)
    s.at("Br2", 2.6, y, "Br")
    for a in (90, 0, 270, 180):
        s.dnl("Br2", a, 0.34)
    s.ch("Br2", "-", 45, 0.52)
    s.fleche(s.point_doublet("Br2", 180), (1.22, y + 0.12), -40, style)
    bilan(s, 3.35, 4.0, y)
    produits(s, 4.1, y, r"\cm{CH3-CH2-Br}")
    return s.tikz()


FIGURES["c_addition"] = addition()


# ---------------------------------------------------------------- cours : hydrolyse du chlorure de tertiobutyle (3 actes)
def sn1(style="flecheO"):
    s = Schema()
    # acte 1
    y = 0.0
    s.texte(-0.85, 1.35, "acte 1 (lent) : la liaison C–Cl se rompt", "titre", "west")
    tertio(s, "C1", 1.25, y)
    s.at("Cl", 1.25 + L, y, "Cl").li("C1", "Cl")
    for a in (90, 0, 270):
        s.dnl("Cl", a, 0.34)
    s.fleche(s.milieu("C1", "Cl", (0, -0.06)), (1.25 + L + 0.06, y - 0.45), -70, style)
    bilan(s, 2.75, 3.4, y)
    produits(s, 3.5, y, r"\cm{(CH3)3C+}\\$+$ \cm{Cl-}")
    # acte 2
    y = -3.0
    s.texte(-0.85, y + 1.35, "acte 2 : l’eau se lie au carbocation", "titre", "west")
    tertio(s, "C2", 1.25, y)
    s.ch("C2", "+", 22, 0.45)
    eau(s, "O2", 2.75, y)
    s.fleche(s.point_doublet("O2", 180), (1.42, y - 0.08), 30, style)
    bilan(s, 3.95, 4.6, y)
    produits(s, 4.7, y, r"\cm{(CH3)3C-OH2+}")
    # acte 3
    y = -6.0
    s.texte(-0.85, y + 1.35, "acte 3 : l’eau capte un ion \\cm{H+}", "titre", "west")
    s.at("R3", 0.35, y, r"(CH$_3$)$_3$C").at("O3", 1.75, y, "O")
    s.at("O3h", 1.75, y + L, "H").at("O3d", 1.75 + L, y, "H")
    s.li("R3", "O3").li("O3", "O3h").li("O3", "O3d").dnl("O3", 270)
    s.ch("O3", "+", 135, 0.43)
    eau(s, "O4", 3.75, y)
    s.fleche(s.point_doublet("O4", 180), (1.75 + L + 0.1, y + 0.17), -60, style)
    s.fleche(s.milieu("O3", "O3d", (0, -0.07)), (1.86, y - 0.33), 70, style)
    bilan(s, 4.95, 5.6, y)
    produits(s, 5.7, y, r"\cm{(CH3)3C-OH}\\$+$ \cm{H3O+}")
    return s.tikz()


FIGURES["c_sn1"] = sn1()


# ---------------------------------------------------------------- cours : profil d'énergie avec et sans catalyseur
def profil():
    import math as m
    base = lambda x: 0.3 + 0.7 / (1 + m.exp(1.6 * (x - 5)))  # noqa: E731
    sans = lambda x: base(x) + 2.8 * m.exp(-(x - 5) ** 2 / 1.4)  # noqa: E731
    avec = lambda x: (base(x) + 1.5 * m.exp(-(x - 3.4) ** 2 / 0.55) + 1.2 * m.exp(-(x - 6.6) ** 2 / 0.55)  # noqa: E731
                      + 0.6 * m.exp(-(x - 5) ** 2 / 2.5))
    X, Y = 0.62, 0.9
    pts = lambda f: " -- ".join(f"({x * X:.3f},{f(x) * Y:.3f})" for x in [0.3 + 9.4 * i / 160 for i in range(161)])  # noqa: E731
    c = [r"\begin{tikzpicture}[line join=round]",
         r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (6.4,0);",
         r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,3.75);",
         r"\node[legG,anchor=south west] at (0.05,3.75) {énergie};",
         r"\node[legG,anchor=north east] at (6.4,-0.08) {déroulement de la réaction};",
         r"\draw[otNavy,line width=1.3pt] " + pts(sans) + ";",
         r"\draw[otGreenDark,line width=1.3pt,dash pattern=on 4pt off 2pt] " + pts(avec) + ";",
         r"\node[leg,anchor=north west] at (0.15,%.3f) {réactifs};" % (1.0 * Y - 0.08),
         r"\node[leg,anchor=south east] at (6.3,%.3f) {produits};" % (0.3 * Y + 0.18),
         r"\node[leg,text=otNavy,anchor=west] at (4.2,3.1) {sans catalyseur :};",
         r"\node[leg,text=otNavy,anchor=west] at (4.2,2.8) {un acte difficile};",
         r"\node[legV,anchor=west] at (4.2,2.2) {avec catalyseur :};",
         r"\node[legV,anchor=west] at (4.2,1.9) {deux actes plus faciles};",
         r"\end{tikzpicture}"]
    return "\n".join(c)


FIGURES["c_profil"] = profil()


# ---------------------------------------------------------------- exercice 1 : somme des actes (corrigé)
def somme_actes():
    lignes = [("acte 1 :", ["NO2", "+", "NO2", "->", "NO3", "+", "NO"]),
              ("acte 2 :", ["NO3", "+", "CO", "->", "NO2", "+", "CO2"]),
              ("bilan :", ["NO2", "+", "CO", "->", "NO", "+", "CO2"])]
    xs = [1.6, 2.25, 2.9, 3.55, 4.25, 4.9, 5.55]
    c = [r"\begin{tikzpicture}"]
    for i, (lab, items) in enumerate(lignes):
        y = -0.85 * i - (0.35 if i == 2 else 0)
        c.append(r"\node[titre,anchor=west] at (-0.1,%.2f) {%s};" % (y, lab))
        for j, it in enumerate(items):
            if it == "->":
                c.append(r"\draw[bilan] (%.2f,%.2f) -- (%.2f,%.2f);" % (xs[j] - 0.3, y, xs[j] + 0.3, y))
            elif it == "+":
                c.append(r"\node[leg] at (%.2f,%.2f) {$+$};" % (xs[j], y))
            else:
                c.append(r"\node[leg] (n%d%d) at (%.2f,%.2f) {\cm{%s}};" % (i, j, xs[j], y, it))
    for n, coul in (("n04", "otGreenDark"), ("n10", "otGreenDark"), ("n02", "otOrange!85!black"), ("n14", "otOrange!85!black")):
        c.append(r"\draw[%s,line width=1pt] (%s.south west) -- (%s.north east);" % (coul, n, n))
    c.append(r"\draw[otMuted,line width=0.6pt] (-0.1,-1.3) -- (6.0,-1.3);")
    c.append(r"\node[legV,anchor=west] at (-0.1,-2.6) {barrés en vert : l’intermédiaire \cm{NO3}};")
    c.append(r"\node[legO,anchor=west] at (-0.1,-3.0) {barrés en orange : un \cm{NO2} reformé};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


FIGURES["ex1_somme_cor"] = somme_actes()


# ---------------------------------------------------------------- exercice 10 : les deux mécanismes (corrigé)
def deux_mecanismes(style="flecheV"):
    s = Schema()
    # mécanisme A : bromométhane, un acte
    y = 0.0
    s.texte(-0.95, 1.3, "mécanisme A (bromométhane) : un seul acte", "titre", "west")
    s.at("O", 0, y, "O").at("Ho", -L, y, "H").li("O", "Ho")
    for a in (90, 270, 0):
        s.dnl("O", a)
    s.ch("O", "-", 135, 0.42)
    xc = 1.85
    s.at("C", xc, y, "C").at("Br", xc + L, y, "Br").li("C", "Br")
    s.at("H1", xc - 0.4, y + 0.68, "H").at("H2", xc, y - L, "H").at("H3", xc + 0.4, y + 0.68, "H")
    s.li("C", "H1").li("C", "H2").li("C", "H3")
    for a in (0, 270, 45):
        s.dnl("Br", a, 0.34)
    s.fleche(s.point_doublet("O", 0), (xc - 0.17, y - 0.06), 25, style)
    s.fleche(s.milieu("C", "Br", (0, -0.06)), (xc + L + 0.05, y - 0.45), -70, style)
    bilan(s, 3.55, 4.2, y)
    produits(s, 4.3, y, r"\cm{CH3-OH}\\$+$ \cm{Br-}")
    # mécanisme B : 2-bromo-2-méthylpropane, deux actes
    y = -3.1
    s.brut(r"\node[titre,anchor=west,align=left] at (-0.95,%.3f) {mécanisme B (2-bromo-2-méthylpropane)\\acte 1 (lent)};" % (y + 1.55))
    tertio(s, "T1", 1.25, y)
    s.at("Br1", 1.25 + L, y, "Br").li("T1", "Br1")
    for a in (90, 0, 270):
        s.dnl("Br1", a, 0.34)
    s.fleche(s.milieu("T1", "Br1", (0, -0.06)), (1.25 + L + 0.06, y - 0.45), -70, style)
    bilan(s, 2.75, 3.4, y)
    produits(s, 3.5, y, r"\cm{(CH3)3C+}\\$+$ \cm{Br-}")
    y = -6.1
    s.texte(-0.95, y + 1.35, "acte 2 (rapide)", "titre", "west")
    tertio(s, "T2", 1.25, y)
    s.ch("T2", "+", 22, 0.45)
    s.at("O2", 2.8, y, "O").at("O2h", 2.8 + L, y, "H").li("O2", "O2h")
    for a in (90, 270, 180):
        s.dnl("O2", a)
    s.ch("O2", "-", 45, 0.56)
    s.fleche(s.point_doublet("O2", 180), (1.42, y - 0.08), 30, style)
    bilan(s, 3.95, 4.6, y)
    produits(s, 4.7, y, r"\cm{(CH3)3C-OH}")
    return s.tikz()


FIGURES["ex10_mecanismes_cor"] = deux_mecanismes()


TOLERE = {"ex1_somme_cor": "les traits sur les formules sont des ratures volontaires (espèces simplifiées)"}


# ====================================================================== reprise du 27/11 : un schéma par question (5862)
# Question 2 : la figure avec les charges partielles ; question 1 : les mêmes schémas de Lewis, sans les charges.
FIGURES["ex2_polarites_cor"] = FIGURES["ex2_polarites"]
_delta_orig = Schema.delta
Schema.delta = lambda self, *a, **k: self
s = Schema()
methyle(s, "a", 0.8, 3.0)
s.at("aCl", 0.8 + L, 3.0, "Cl").li("aC", "aCl")
for a in (90, 0, 270):
    s.dnl("aCl", a, 0.33)
s.texte(1.0, 1.75, "chlorométhane", "legG")
methyle(s, "b", 4.4, 3.0)
s.at("bO", 4.4 + L, 3.0, "O").at("bH", 4.4 + 2 * L, 3.0, "H").li("bC", "bO").li("bO", "bH")
s.dnl("bO", 90).dnl("bO", 270)
s.texte(4.95, 1.75, "méthanol", "legG")
s.at("cH", 0.4, 0, "H").at("cBr", 0.4 + L, 0, "Br").li("cH", "cBr")
for a in (90, 0, 270):
    s.dnl("cBr", a, 0.34)
s.texte(0.9, -1.0, "bromure d'hydrogène", "legG")
methyle(s, "d", 4.4, 0)
s.at("dN", 4.4 + L, 0, "N").at("dH1", 4.4 + 2 * L, 0, "H").at("dH2", 4.4 + L, -L, "H")
s.li("dC", "dN").li("dN", "dH1").li("dN", "dH2").dnl("dN", 90)
s.texte(4.95, -1.25, "méthylamine", "legG")
FIGURES["ex2_polarites"] = s.tikz()
Schema.delta = _delta_orig
