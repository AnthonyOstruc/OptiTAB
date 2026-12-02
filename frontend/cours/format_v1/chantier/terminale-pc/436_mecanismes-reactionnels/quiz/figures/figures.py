# -*- coding: utf-8 -*-
"""Figures du quiz « Mécanismes réactionnels » (physique-chimie Terminale, notion 436).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : classe Schema pour les schémas de Lewis et les flèches courbes,
cycle(), boite(), profil()). Énoncés sans flèche ni réponse ; dans les corrigés, ce que l'élève trouve est en vert.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig436_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
TOLERE = {}
Schema, L, bilan, plus, produits = _c.Schema, _c.L, _c.bilan, _c.plus, _c.produits


# ---------------------------------------------------------------- somme d'actes avec ratures (a3 : N2O5 ; x5 : saponification)
def somme(lignes, ratures, legendes):
    """Actes empilés, titre au-dessus de chaque équation ; espèces placées l'une après l'autre (pas de chevauchement).

    lignes : [(titre, [espèce | '+' | '->'])] ; ratures : [(ligne, rang de l'élément, couleur)].
    """
    c = [r"\begin{tikzpicture}"]
    y = 0.0
    for i, (lab, items) in enumerate(lignes):
        if i == len(lignes) - 1:
            c.append(r"\draw[otMuted,line width=0.6pt] (0,%.2f) -- (6.6,%.2f);" % (y + 0.25, y + 0.25))
            y -= 0.35
        c.append(r"\node[titre,anchor=west] at (0,%.2f) {%s};" % (y, lab))
        prec = None
        for j, it in enumerate(items):
            txt = r"$\longrightarrow$" if it == "->" else (r"$+$" if it == "+" else r"\cm{%s}" % it)
            pos = "at (0.25,%.2f)" % (y - 0.5) if prec is None else "at ([xshift=1.2mm]%s.east)" % prec
            nom = "n%d_%d" % (i, j)
            c.append(r"\node[leg,anchor=west] (%s) %s {%s};" % (nom, pos, txt))
            prec = nom
        y -= 1.15
    for i, j, coul in ratures:
        c.append(r"\draw[%s,line width=1pt] (n%d_%d.south west) -- (n%d_%d.north east);" % (coul, i, j, i, j))
    for k, (txt, st) in enumerate(legendes):
        c.append(r"\node[%s,anchor=west] at (0,%.2f) {%s};" % (st, y - 0.42 * k, txt))
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


# a3 : décomposition de N2O5 (acte 1 compté deux fois)
POINTS["a3"] = {"actes": [("N2O5", "NO2 + NO3", 2), ("NO2 + NO3", "NO + O2 + NO2", 1), ("NO + NO3", "2 NO2", 1)],
                "bilan": "2 N2O5 -> 4 NO2 + O2"}
VO = "otOrange!85!black"
FIGURES["a3_corrige"] = somme(
    [(r"acte 1, compté deux fois", ["2 N2O5", "->", "2 NO2", "+", "2 NO3"]),
     (r"acte 2", ["NO2", "+", "NO3", "->", "NO", "+", "O2", "+", "NO2"]),
     (r"acte 3", ["NO", "+", "NO3", "->", "2 NO2"]),
     (r"bilan", ["2 N2O5", "->", "4 NO2", "+", "O2"])],
    [(0, 4, "otGreenDark"), (1, 2, "otGreenDark"), (1, 4, "otGreenDark"), (2, 0, "otGreenDark"), (2, 2, "otGreenDark"),
     (1, 0, VO), (1, 8, VO)],
    [(r"barrés en vert : \cm{NO3} et \cm{NO}, intermédiaires", "legV"),
     (r"barrés en orange : un \cm{NO2} consommé puis reformé", "legO")])
TOLERE["a3_corrige"] = "ratures volontaires sur les espèces simplifiées (comme ex1_somme_cor du cours)"


# ---------------------------------------------------------------- b2 : éthylamine, doublet non liant de N (site donneur)
s = Schema()
s.at("Ca", 0, 0, r"H$_3$C").at("Cb", 1.05, 0, r"CH$_2$").at("N", 1.05 + 1.0, 0, "N")
s.at("Nh1", 2.05 + L, 0, "H").at("Nh2", 2.05, -L, "H")
s.li("Ca", "Cb").li("Cb", "N").li("N", "Nh1").li("N", "Nh2")
s.brut(r"\draw[otGreenDark,line width=1.1pt,line cap=round] (1.94,0.31) -- (2.16,0.31);")
s.texte(2.05, 0.85, r"doublet non liant : site donneur", "legV")
s.texte(1.0, -1.25, "éthylamine", "legG")
FIGURES["b2_corrige"] = s.tikz()


# ---------------------------------------------------------------- b3, b4 : HO- + CH3-CH2-Cl -> CH3-CH2-OH + Cl-
def substitution_ethyle(style=None):
    s = Schema()
    s.at("O", 0, 0, "O").at("Ho", -L, 0, "H").li("O", "Ho")
    for a in (90, 270, 0):
        s.dnl("O", a)
    s.ch("O", "-", 135, 0.42)
    xc = 1.85
    s.at("C", xc, 0, "C").at("Cl", xc + L, 0, "Cl").li("C", "Cl")
    s.at("H1", xc, -L, "H").at("H2", xc - 0.55, 0.58, "H").at("Me", xc + 0.1, 0.92, r"CH$_3$")
    s.li("C", "H1").li("C", "H2").li("C", "Me")
    for a in (0, 270, 45):
        s.dnl("Cl", a, 0.33)
    if style:
        s.delta("C", "+", dx=-0.36, dy=-0.36, couleur="otGreenDark").delta("Cl", "-", dx=0.28, dy=0.52, couleur="otGreenDark")
        s.fleche(s.point_doublet("O", 0), (xc - 0.17, -0.06), 25, style)
        s.fleche(s.milieu("C", "Cl", (0, -0.06)), (xc + L + 0.05, -0.45), -70, style)
        s.texte(-0.2, 0.95, "donneur :\\\\O de \\cm{HO-}", "legV")
        s.texte(xc + 1.55, 1.15, "accepteur :\\\\C ($\\delta^+$)", "legV")
        y = -1.95
        bilan(s, -0.6, 0.3, y)
        s.texte(1.75, y, r"\cm{CH3-CH2-OH}", "leg")
        plus(s, 3.1, y)
        s.texte(3.7, y, r"\cm{Cl-}", "leg")
    else:
        s.texte(0.0, -1.0, r"ion hydroxyde", "legG")
        s.texte(xc + 0.4, -1.45, r"chloroéthane", "legG")
    return s.tikz()


FIGURES["b3_enonce"] = substitution_ethyle()
FIGURES["b3_corrige"] = substitution_ethyle("flecheV")


# ---------------------------------------------------------------- b5 : H2O + HBr -> H3O+ + Br-
s = Schema()
s.at("O", 0, 0, "O").at("Oh1", -L, 0, "H").at("Oh2", 0, -L, "H").li("O", "Oh1").li("O", "Oh2")
s.dnl("O", 90).dnl("O", 0)
x0 = 1.75
s.at("H", x0, 0, "H").at("Br", x0 + L, 0, "Br").li("H", "Br")
for a in (90, 0, 270):
    s.dnl("Br", a, 0.34)
s.delta("H", "+", dy=0.42, couleur="otGreenDark").delta("Br", "-", dx=0.05, dy=0.66, couleur="otGreenDark")
s.fleche(s.point_doublet("O", 0), (x0 - 0.13, 0.16), 60, "flecheV")
s.fleche(s.milieu("H", "Br", (0, -0.06)), (x0 + L + 0.05, -0.45), -70, "flecheV")
s.texte(-0.3, -1.35, "eau", "legG").texte(x0 + 0.45, -1.35, "bromure d'hydrogène", "legG")
y = -2.6
bilan(s, -0.6, 0.3, y)
s.texte(1.0, y, r"\cm{H3O+}", "leg")
plus(s, 1.85, y)
s.texte(2.5, y, r"\cm{Br-}", "leg")
s.texte(1.1, y - 0.65, r"charge : $0$ avant, $+1 - 1 = 0$ après", "legV")
FIGURES["b5_corrige"] = s.tikz()


# ---------------------------------------------------------------- c3 : cycle catalytique NO / NO2 (destruction de l'ozone)
FIGURES["c3_corrige"] = _c.cycle(r"\cm{NO}", r"\cm{NO2}",
                                  r"$+$ \cm{O3}", r"$-$ \cm{O2}",
                                  r"$+$ \cm{O}", r"$-$ \cm{O2}",
                                  r"acte 1 : \cm{NO} consommé", r"acte 2 : \cm{NO} régénéré", "otGreenDark")


# ---------------------------------------------------------------- c4 : dilution 4 fois -> chocs A-B divisés par 16
_avant = [(0.3, 0.4, "a"), (0.8, 1.9, "a"), (1.4, 0.9, "a"), (2.1, 2.05, "a"), (2.6, 0.45, "a"), (0.55, 1.25, "a"),
          (1.95, 1.35, "a"), (2.55, 1.6, "a"),
          (0.65, 0.75, "b"), (1.15, 1.55, "b"), (1.6, 0.35, "b"), (2.35, 0.95, "b"), (1.05, 2.1, "b"), (2.75, 2.15, "b"),
          (0.3, 2.0, "b"), (1.75, 1.85, "b")]
_apres = [(0.6, 0.6, "a"), (2.2, 1.7, "a"), (1.5, 1.2, "b"), (0.8, 1.9, "b")]
POINTS["c4"] = (len([p for p in _avant if p[2] == "a"]), len([p for p in _avant if p[2] == "b"]),
                len([p for p in _apres if p[2] == "a"]), len([p for p in _apres if p[2] == "b"]))
FIGURES["c4_corrige"] = ("\\begin{tikzpicture}\n"
                         + _c.boite(0, _avant, "avant : 8 A et 8 B", "8 × 8 = 64 paires A–B")
                         + "\n" + _c.boite(3.8, _apres, "après dilution : 2 A et 2 B", "2 × 2 = 4 paires A–B")
                         + "\n\\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}] (3.08,1.2) -- (3.72,1.2);"
                         + "\n\\node[legV] at (3.4,-1.05) {chocs $16$ fois moins fréquents};"
                         + "\n\\end{tikzpicture}")

# ---------------------------------------------------------------- c5 : profil d'énergie avec et sans catalyseur (cours)
FIGURES["c5_corrige"] = _c.profil()


# ---------------------------------------------------------------- épreuve : saponification de l'éthanoate d'éthyle
def ester_ho(style=None):
    """Acte 1 : HO- s'additionne sur le carbone du groupe C=O de l'ester."""
    s = Schema()
    s.at("Oh", 0, 0, "O").at("Hh", -L, 0, "H").li("Oh", "Hh")
    for a in (90, 270, 0):
        s.dnl("Oh", a)
    s.ch("Oh", "-", 135, 0.42)
    xc = 1.95
    s.at("C", xc, 0, "C").at("Od", xc, 0.95, "O").li("C", "Od", True)
    s.dnl("Od", 45).dnl("Od", 135)
    s.at("Me", xc, -0.9, r"CH$_3$").li("C", "Me")
    s.at("Os", xc + L + 0.05, 0, "O").at("Et", xc + L + 0.05 + 1.05, 0, r"C$_2$H$_5$").li("C", "Os").li("Os", "Et")
    s.dnl("Os", 90).dnl("Os", 270)
    if style:
        s.delta("C", "+", dx=-0.38, dy=-0.36, couleur="otGreenDark").delta("Od", "-", dx=-0.42, dy=-0.12, couleur="otGreenDark")
        s.fleche(s.point_doublet("Oh", 0), (xc - 0.17, -0.06), 25, style)
        s.fleche(s.milieu("C", "Od", (0.09, 0)), (xc + 0.2, 1.1), -60, style)
        s.texte(-0.2, 0.95, "donneur :\\\\O de \\cm{HO-}", "legV")
        s.texte(xc + 2.75, 1.4, "la double liaison\\\\cède un doublet à O", "legV")
    else:
        s.texte(-0.3, -1.0, "ion hydroxyde", "legG")
        s.texte(xc + 0.9, -1.6, "éthanoate d'éthyle", "legG")
    return s.tikz()


FIGURES["x3_enonce"] = ester_ho()
FIGURES["x3_corrige"] = ester_ho("flecheV")

# x5 : somme des trois actes (intermédiaires barrés en vert)
POINTS["ex"] = {"actes": [("CH3COOC2H5 + HO-", "I"), ("I", "CH3COOH + C2H5O-"), ("CH3COOH + C2H5O-", "CH3COO- + C2H5OH")],
                "I": "C4H9O3-", "bilan": "CH3COOC2H5 + HO- -> CH3COO- + C2H5OH"}
FIGURES["x5_corrige"] = somme(
    [("acte 1", ["CH3COOC2H5", "+", "HO-", "->", "I"]),
     ("acte 2", ["I", "->", "CH3COOH", "+", "C2H5O-"]),
     ("acte 3", ["CH3COOH", "+", "C2H5O-", "->", "CH3COO-", "+", "C2H5OH"]),
     ("bilan", ["CH3COOC2H5", "+", "HO-", "->", "CH3COO-", "+", "C2H5OH"])],
    [(0, 4, "otGreenDark"), (1, 0, "otGreenDark"), (1, 2, "otGreenDark"), (1, 4, "otGreenDark"),
     (2, 0, "otGreenDark"), (2, 2, "otGreenDark")],
    [(r"barrés en vert : les 3 intermédiaires,", "legV"), (r"I, \cm{CH3COOH} et \cm{C2H5O-}", "legV")])
TOLERE["x5_corrige"] = "ratures volontaires sur les espèces simplifiées (comme ex1_somme_cor du cours)"


# x6 : acte 3, transfert d'un ion H+ de l'acide éthanoïque vers l'ion éthanolate
def acte3(style="flecheV"):
    s = Schema()
    s.at("Me", 0, 0, r"H$_3$C").at("C", 1.0, 0, "C").at("Od", 1.0, 0.95, "O").li("Me", "C").li("C", "Od", True)
    s.dnl("Od", 45).dnl("Od", 135)
    s.at("O", 1.0 + L, 0, "O").at("H", 1.0 + 2 * L, 0, "H").li("C", "O").li("O", "H")
    s.dnl("O", 270).dnl("O", 90)
    s.delta("H", "+", dy=0.42, couleur="otGreenDark")
    xe = 3.65
    s.at("Oe", xe, 0, "O").at("Et", xe + 1.05, 0, r"C$_2$H$_5$").li("Oe", "Et")
    for a in (90, 180, 270):
        s.dnl("Oe", a)
    s.ch("Oe", "-", 45, 0.46)
    s.fleche(s.point_doublet("Oe", 180), (1.0 + 2 * L + 0.13, 0.16), -60, style)
    s.fleche(s.milieu("O", "H", (0, -0.06)), (1.0 + L + 0.1, -0.38), 70, style)
    s.texte(1.3, -1.25, "acide éthanoïque", "legG").texte(xe + 0.5, -1.25, "ion éthanolate", "legG")
    s.texte(xe + 0.45, 1.05, "donneur : doublet de O", "legV")
    return s.tikz()


FIGURES["x6_corrige"] = acte3()
