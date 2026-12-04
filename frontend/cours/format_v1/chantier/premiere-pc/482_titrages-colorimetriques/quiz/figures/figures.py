# -*- coding: utf-8 -*-
r"""Figures du quiz « Titrages colorimétriques » (physique-chimie Première, notion 482).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Montage de titrage et verrerie repris des figures du cours (../../figures/figures.py) ; tableaux, chaînes de calcul et
barres recalculés ici et relus par verif_quiz.py (POINTS).
Énoncés sans vert ; corrigés en vert (otGreenDark) ; largeur ≤ 6,5 cm (téléphone) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig482_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
becher_c, burette, agitateur = _cours.becher, _cours.burette, _cours.agitateur
VIOLET, ROSE, VERT_PALE, BRUN, JAUNE_PALE, BLEU, INCOLORE = (_cours.VIOLET, _cours.ROSE, _cours.VERT_PALE, _cours.BRUN,
                                                             _cours.JAUNE_PALE, _cours.BLEU, _cours.INCOLORE)
DIIODE = "brown!45!orange"
ROUGE_FERROINE = "red!55"
BLEU_PALE = "cyan!18"

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  verre/.style={otInk!70,line width=0.8pt},
  cadre/.style={draw=otInk!45,line width=0.6pt,rounded corners=4pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
  fl/.style={otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
OR = "otOrange!80!black"
LV = f"leg,text={VD}"
LO = f"leg,text={OR}"


def f(v):
    return f"{v:.3f}"


def V(t):
    """Texte vert dans une étiquette du montage du cours (style leg)."""
    return f"\\textcolor{{{VD}}}{{{t}}}"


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


def bvert(x, y, t, w, h=0.55, st="cel"):
    return boite(x, y, t, "otGreen!20", VD, f"{st},text={VD}", w, h)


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


def tableau(lignes, larg, h=0.5, verts=(), st="cel"):
    xs = [0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = ""
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            if (i, j) in verts:
                s += f"\\fill[otGreen!16] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"{st},text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = f"{st},text=otNavy"
            else:
                stc = st
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def barres(lignes, echelle, x0=1.55):
    """Barres horizontales comparées : [(étiquette, valeur, texte de la valeur, vert ?), …] ; valeur écrite après la barre."""
    s = ""
    for k, (lab, v, t, vert) in enumerate(lignes):
        y = -0.62 * k
        s += noeud(x0 - 0.12, y, lab, "cel", "east")
        rem, cont, st = ("otGreen!35", VD, f"cel,text={VD}") if vert else ("otNavy!12", "otNavy", "cel,text=otNavy")
        s += f"\\fill[{rem}] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
        s += f"\\draw[{cont},line width=0.6pt] ({f(x0)},{f(y - 0.18)}) rectangle ({f(x0 + v * echelle)},{f(y + 0.18)});\n"
        s += noeud(x0 + v * echelle + 0.1, y, t, st, "west")
    return s, -0.62 * (len(lignes) - 1) - 0.3


def goutte(x, y, couleur):
    """Goutte qui tombe de la burette (hors champ) dans le bécher."""
    return (f"\\fill[{couleur}] ({f(x)},{f(y)}) circle (0.07);\n"
            f"\\draw[otInk!60,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(x)},{f(y + 0.7)}) -- ({f(x)},{f(y + 0.17)});\n")


def bechers(liste, ecart=2.3):
    """[(couleur du liquide, légende, couleur de la goutte ou None, style de la légende[, tache locale]), …]."""
    s = ""
    for i, (coul, leg, gt, st, *tache) in enumerate(liste):
        x = i * ecart
        s += becher_c(x, coul)
        if tache:
            s += f"\\fill[{tache[0]}] ({f(x + 0.65)},0.84) ellipse (0.3 and 0.13);\n"
        if gt:
            s += goutte(x + 0.65, 1.25, gt)
        s += noeud(x + 0.65, -0.08, leg, st, "north")
    return s


def montage(c_bur, c_bec, etiquettes):
    """Montage du cours, resserré : la pointe de la burette arrive juste au-dessus du bord du bécher (1,5 cm)."""
    s = "\\begin{tikzpicture}\n" + becher_c(0.1, c_bec) + agitateur(-0.25, 1.75)
    s += "\\fill[otInk!70] (0.53,0.06) rectangle (0.97,0.13);\n"
    s += burette(0.75, c_bur, haut=4.45, bas=1.62, niveau=4.05)
    pos = {"titrante": ((0.88, 3.3), (1.55, 3.35)), "prise": ((1.2, 0.5), (2.3, 0.6))}
    for cle, txt in etiquettes.items():
        (xa, ya), (xt, yt) = pos[cle]
        s += f"\\draw[otMuted,line width=0.4pt] ({xa:.2f},{ya:.2f}) -- ({xt - 0.04:.2f},{yt:.2f});\n"
        s += f"\\node[leg,anchor=west,align=left] at ({xt:.2f},{yt:.2f}) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


# ====================================================================== quiz 1
# a1 : cérium(IV) dans la burette, fer(II) dans le bécher
FIGURES["a1_enonce"] = montage(JAUNE_PALE, VERT_PALE, {"titrante": "ions cérium(IV)\\\\$c_2$ connue",
                                                        "prise": "ions fer(II)\\\\(sel de Mohr)"})
FIGURES["a1_corrige"] = montage(JAUNE_PALE, VERT_PALE, {"titrante": V("solution titrante :") + "\\\\cérium(IV), $c_2$",
                                                         "prise": V("solution titrée :") + "\\\\fer(II), volume $V_1$"})

# a2 : les trois qualités de la réaction support
_s = ""
for _k, (_mot, _sens) in enumerate((("rapide", "chaque goutte réagit aussitôt"), ("totale", "le réactif limitant disparaît"),
                                     ("unique", "le titrant ne réagit qu'avec le titré"))):
    _s += bvert(2.95, -1.0 * _k, f"\\textbf{{{_mot}}}\\\\{_sens}", 5.9, 0.82)
FIGURES["a2_corrige"] = fig(_s + notes(-0.05, -2.55, [(r"lente : la couleur persisterait trop tôt", LO)]))

# a3 : c1 V1 = c2 VE
A3 = {"c2": 0.0500, "VE": 13.6, "V1": 20.0}
A3["c1"] = A3["c2"] * A3["VE"] / A3["V1"]
_s, _b = chaine([(r"$c_1\,V_1 = c_2\,V_{\mathrm{E}}$ (1 pour 1)", False, r"$\div\,V_1$"),
                 (r"$c_1 = \dfrac{0{,}0500 \times 13{,}6}{20{,}0}$", False, None),
                 (r"$c_1 = 0{,}0340\ \mathrm{mol\cdot L^{-1}}$", True, None)], w=4.8, h=0.95, pas=1.4)
FIGURES["a3_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"$V_1 > V_{\mathrm{E}}$, donc $c_1 < c_2$ : cohérent", "legG")]))
POINTS["a3"] = A3

# a4 : avant, à et après l'équivalence (quantités en mmol)
_n0 = A3["c1"] * A3["V1"]
_lig = [["$V$ (mL)", r"$\cm{Fe^2+}$", r"$\cm{Ce^4+}$", "état"]]
A4 = []
for _v, _etat in ((0.0, "départ"), (5.0, r"$\cm{Ce^4+}$ limitant"), (13.6, "équivalence"), (20.0, r"$\cm{Ce^4+}$ en excès")):
    _fe = max(_n0 - A3["c2"] * _v, 0.0)
    _ce = max(A3["c2"] * _v - _n0, 0.0)
    A4.append((_v, round(_fe, 3), round(_ce, 3)))
    _fr = lambda x: f"{x:.3f}".replace(".", "{,}") if abs(x) > 1e-9 else "0"
    _lig.append([f"{_v:.1f}".replace(".", "{,}") if _v else "0", _fr(_fe), _fr(_ce), _etat])
_t, _w, _b = tableau(_lig, [1.35, 1.2, 1.2, 2.55], verts={(3, 3)}, h=0.5)
FIGURES["a4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"quantités restantes en mmol ; $n_0(\cm{Fe^2+}) = 0{,}680$ mmol", "legG")]))
POINTS["a4"] = {"n0": _n0, "lignes": A4}

# a5 : facteur 6
A5 = {"c2": 1.00e-2, "VE": 14.5e-3, "V1": 10.0e-3}
A5["nE"] = A5["c2"] * A5["VE"]
A5["nFe"] = 6 * A5["nE"]
A5["c1"] = A5["nFe"] / A5["V1"]
_s, _b = chaine([(r"$n_{\mathrm{E}} = 1{,}45 \times 10^{-4}$ mol", False, r"$\times\,6$ (6 $\cm{Fe^2+}$ pour 1 $\cm{Cr2O7^2-}$)"),
                 (r"$n_0(\cm{Fe^2+}) = 8{,}70 \times 10^{-4}$ mol", False, r"$\div\,10{,}0$ mL"),
                 (r"$c_1 = 8{,}70 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$", True, None)], w=4.6, pas=1.2)
FIGURES["a5_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"sans le facteur 6 : six fois trop petit", LO)]))
POINTS["a5"] = A5

# ====================================================================== quiz 2
# b1 : le permanganate titré disparaît
FIGURES["b1_corrige"] = fig(bechers([(VIOLET, "avant : violet\\\\$\\cm{MnO4-}$ en excès", "green!25", "leg"),
                                     (INCOLORE, "équivalence :\\\\incolore", None, LV)], ecart=3.0))

# b2 : teinte fugace / persistante (permanganate titrant, comme une goutte colorée)
FIGURES["b2_corrige"] = fig(bechers([(VERT_PALE, "avant : la teinte\\\\disparaît en\\\\agitant", VIOLET, "leg"),
                                     (ROSE, "équivalence :\\\\la teinte\\\\persiste", VIOLET, LV)], ecart=3.0))

# b3 : volume équivalent attendu
B3 = {"c1": 0.0150, "V1": 20.0, "c2": 0.0250}
B3["VE"] = B3["c1"] * B3["V1"] / B3["c2"]
_s, _b = chaine([(r"$c_1\,V_1 = c_2\,V_{\mathrm{E}}$ (1 pour 1)", False, r"$\div\,c_2$"),
                 (r"$V_{\mathrm{E}} = \dfrac{0{,}0150 \times 20{,}0}{0{,}0250}$", False, None),
                 (r"$V_{\mathrm{E}} = 12{,}0$ mL", True, None)], w=4.6, h=0.95, pas=1.4)
FIGURES["b3_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"entre $10$ et $20$ mL : bien placé", "legG")]))
POINTS["b3"] = B3

# b4 : thiosulfate titré par le diiode, avec amidon
FIGURES["b4_corrige"] = fig(bechers([(INCOLORE, "1. incolore", DIIODE, "leg"),
                                     (INCOLORE, "2. bleu\\\\fugace", DIIODE, "leg", "blue!40"),
                                     (BLEU, "3. bleu\\\\persistant", None, LV)], ecart=2.2))

# b5 : ferroïne
FIGURES["b5_corrige"] = fig(bechers([(ROUGE_FERROINE, "avant : rouge\\\\(ferroïne)", "yellow!75!orange", "leg"),
                                     (BLEU_PALE, "équivalence :\\\\bleu pâle", None, LV)], ecart=3.0)
                            + notes(-0.2, -1.25, [(r"le 1\textsuperscript{er} excès de $\cm{Ce^4+}$ oxyde la ferroïne", LV)]))

# ====================================================================== quiz 3
# c1 : écart relatif
C1 = {"ref": 0.100, "mes": 0.0962}
C1["ecart"] = abs(C1["mes"] - C1["ref"]) / C1["ref"]
_s, _b = barres([("étiquette", 0.100, r"$0{,}100$", False), ("titrage", 0.0962, r"$0{,}0962$", True)], 32, x0=1.6)
FIGURES["c1_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"écart $= \frac{0{,}0038}{0{,}100} = 3{,}8\ \%$", LV),
                                                       (r"on divise par la valeur de référence", "legG")], pas=0.62))
POINTS["c1"] = C1

# c2 : dilution 25 fois
C2 = {"c": 0.0122, "F": 25}
C2["c0"] = C2["c"] * C2["F"]
_s, _b = chaine([(r"$c = 0{,}0122\ \mathrm{mol\cdot L^{-1}}$ (diluée)", False, r"$\times\,25$"),
                 (r"$c_0 = 0{,}305\ \mathrm{mol\cdot L^{-1}}$", True, None)], w=4.9)
FIGURES["c2_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"la solution d'origine est plus concentrée", "legG")]))
POINTS["c2"] = C2

# c3 : erreur relative d'une goutte
C3 = {"goutte": 0.05, "petit": 0.05 / 4.0, "grand": 0.05 / 16.0}
_s, _b = barres([(r"$V_{\mathrm{E}} = 4{,}0$ mL", 1.25, r"$1{,}3\ \%$", False),
                 (r"$V_{\mathrm{E}} = 16{,}0$ mL", 0.3125, r"$0{,}3\ \%$", True)], 2.0, x0=2.35)
FIGURES["c3_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"erreur d'une goutte ($0{,}05$ mL)", "legG"),
                                                       (r"on vise $V_{\mathrm{E}}$ entre $10$ et $20$ mL", LV)], pas=0.55))
POINTS["c3"] = C3

# c4 : repères de l'équivalence
_t, _w, _b = tableau([["titrage", "à l'équivalence"],
                      [r"$\cm{S2O3^2-}$ par $\cm{I2}$", "le bleu apparaît"],
                      [r"$\cm{I2}$ par $\cm{S2O3^2-}$", "le bleu disparaît"],
                      [r"$\cm{Fe^2+}$ par $\cm{Ce^4+}$", "rouge → bleu pâle"],
                      [r"$\cm{Br-}$ par $\cm{Ag+}$", "rouge brique"]], [3.0, 3.35], h=0.52, verts={(i, 1) for i in range(1, 5)})
FIGURES["c4_corrige"] = fig(_t + notes(-0.1, _b - 0.12, [(r"titrant coloré : sa couleur apparaît", "legG"),
                                                       (r"titré coloré : sa couleur disparaît", "legG")], pas=0.48))

# c5 : engrais anti-chlorose
C5 = {"c2": 0.0300, "VE": 11.8e-3, "F": 100.0 / 20.0, "M": 55.8, "m": 5.00, "annonce": 2.00}
C5["nE"] = C5["c2"] * C5["VE"]
C5["nFe"] = C5["nE"] * C5["F"]
C5["mFe"] = C5["nFe"] * C5["M"]
C5["teneur"] = 100 * C5["mFe"] / C5["m"]
C5["ecart"] = abs(C5["teneur"] - C5["annonce"]) / C5["annonce"]
_s, _b = chaine([(r"$n_{\mathrm{E}} = 3{,}54 \times 10^{-4}$ mol", False, r"$\times\,5$ (fiole $100{,}0$ / prise $20{,}0$)"),
                 (r"$n(\cm{Fe}) = 1{,}77 \times 10^{-3}$ mol", False, r"$\times\,55{,}8\ \mathrm{g\cdot mol^{-1}}$"),
                 (r"$m(\cm{Fe}) \approx 98{,}8$ mg", False, r"$\div\,5{,}00$ g"),
                 (r"teneur $\approx 1{,}98\ \%$ ; écart $1{,}2\ \%$", True, None)], w=5.1, pas=1.15)
FIGURES["c5_corrige"] = fig(_s)
POINTS["c5"] = C5

# ====================================================================== épreuve
EP = {"V0": 5.0, "Vf": 100.0, "V1": 10.0, "c2": 2.50e-2, "VE": 12.4, "M": 158.1, "t_annonce": 200.0}
EP["F"] = EP["Vf"] / EP["V0"]
EP["nE"] = EP["c2"] * EP["VE"]                     # mmol
EP["n1"] = 2 * EP["nE"]                            # mmol
EP["c1"] = EP["n1"] / EP["V1"]                     # mol/L
EP["c0"] = EP["F"] * EP["c1"]
EP["t0"] = EP["c0"] * EP["M"]
EP["ecart"] = abs(EP["t0"] - EP["t_annonce"]) / EP["t_annonce"]
POINTS["epreuve"] = EP

FIGURES["ex_enonce"] = montage(DIIODE, INCOLORE, {"titrante": "diiode\\\\$c_2 = 2{,}50 \\times 10^{-2}$ mol/L",
                                                  "prise": "$V_1 = 10{,}0$ mL de $S_1$\\\\+ empois d’amidon"})

# x1 : pipette jaugée
_s = ""
_s += "\\draw[verre] (0.95,0) -- (0.95,1.2);\n\\draw[verre] (1.05,0) -- (1.05,1.2);\n"
_s += "\\draw[verre] (0.95,1.2) .. controls (0.7,1.35) and (0.7,2.25) .. (0.95,2.4);\n"
_s += "\\draw[verre] (1.05,1.2) .. controls (1.3,1.35) and (1.3,2.25) .. (1.05,2.4);\n"
_s += "\\draw[verre] (0.95,2.4) -- (0.95,3.6);\n\\draw[verre] (1.05,2.4) -- (1.05,3.6);\n"
_s += "\\fill[otNavy!12] (0.95,0.02) rectangle (1.05,1.2);\n"
_s += "\\fill[otNavy!12] (0.95,1.2) .. controls (0.7,1.35) and (0.7,2.25) .. (0.95,2.4) -- (1.05,2.4) .. controls (1.3,2.25) and (1.3,1.35) .. (1.05,1.2) -- cycle;\n"
_s += "\\fill[otNavy!12] (0.95,2.4) rectangle (1.05,3.05);\n"
_s += f"\\draw[{VD},line width=0.9pt] (0.88,3.05) -- (1.12,3.05);\n"
_s += "\\draw[otMuted,line width=0.4pt] (1.14,3.05) -- (1.7,3.05);\n"
_s += noeud(1.75, 3.05, "trait de jauge", LV, "west")
_s += "\\draw[otMuted,line width=0.4pt] (1.27,1.8) -- (1.7,1.8);\n"
_s += noeud(1.75, 1.8, r"pipette jaugée\\$10{,}0$ mL", "leg", "west")
_s += noeud(1.75, 0.6, r"à $0{,}02$ mL près", LV, "west")
FIGURES["x1_corrige"] = fig(_s + notes(-0.1, -0.25, [(r"éprouvette : environ $0{,}5$ mL près", LO)]))

# x2 : rôle de l'amidon
FIGURES["x2_corrige"] = fig(bechers([(INCOLORE, "avant : incolore\\\\diiode consommé", DIIODE, "leg"),
                                     (BLEU, "équivalence :\\\\bleu foncé\\\\(diiode + amidon)", None, LV)], ecart=3.0))

# x3 : nE
_s, _b = chaine([(r"$n_{\mathrm{E}} = c_2 \times V_{\mathrm{E}}$", False, r"$\mathrm{mol\cdot L^{-1}} \times \mathrm{mL} = \mathrm{mmol}$"),
                 (r"$2{,}50 \times 10^{-2} \times 12{,}4$", False, None),
                 (r"$n_{\mathrm{E}} = 0{,}310$ mmol", True, None)], w=3.8)
FIGURES["x3_corrige"] = fig(_s)

# x4 : relation à l'équivalence
_s, _b = chaine([(r"$1\,\cm{I2} + 2\,\cm{S2O3^2-}$", False, "proportions stœchiométriques"),
                 (r"$\dfrac{n_1}{2} = \dfrac{n_{\mathrm{E}}}{1}$", False, None),
                 (r"$n_1 = 2\,n_{\mathrm{E}} = 0{,}620$ mmol", True, None)], w=4.0, h=0.95, pas=1.4)
FIGURES["x4_corrige"] = fig(_s)

# x5 : retour au fixateur
_s, _b = chaine([(r"$c_1 = \dfrac{0{,}620\ \mathrm{mmol}}{10{,}0\ \mathrm{mL}} = 0{,}0620\ \mathrm{mol\cdot L^{-1}}$", False,
                  r"$\times\,20$ (dilution)"),
                 (r"$c_0 = 1{,}24\ \mathrm{mol\cdot L^{-1}}$", True, None)], w=5.6, h=0.95, pas=1.45)
FIGURES["x5_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"$S_1$ est $20$ fois moins concentrée que $S_0$", "legG")]))

# x6 : concentration en masse
_s, _b = chaine([(r"$c_0 = 1{,}24\ \mathrm{mol\cdot L^{-1}}$", False, r"$\times\,158{,}1\ \mathrm{g\cdot mol^{-1}}$"),
                 (r"$t_0 \approx 196\ \mathrm{g\cdot L^{-1}}$", True, None)], w=3.8)
FIGURES["x6_corrige"] = fig(_s + notes(-0.1, _b - 0.12, [(r"masse molaire : on multiplie", "legG")]))

# x7 : conformité
_s, _b = barres([("étiquette", 200, r"$200\ \mathrm{g\cdot L^{-1}}$", False), ("titrage", 196, r"$196\ \mathrm{g\cdot L^{-1}}$", True)],
                0.0145, x0=1.6)
FIGURES["x7_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"écart $= \frac{4}{200} = 2{,}0\ \% < 5\ \%$", LV),
                                                       ("conforme", LV)], pas=0.6))

# x8 : nécessité de la dilution
_s, _b = barres([("burette", 25, r"$25$ mL", False), ("sans dilution", 248, r"$248$ mL", False),
                 ("avec dilution", 12.4, r"$12{,}4$ mL", True)], 0.011, x0=2.25)
FIGURES["x8_corrige"] = fig(_s + notes(-0.1, _b - 0.15, [(r"une goutte : $\frac{0{,}05}{12{,}4} \approx 0{,}4\ \%$", LV),
                                                       (r"l'eau ajoutée ne change pas $n_1$, ni $V_{\mathrm{E}}$", "legG")], pas=0.6))
POINTS["x8"] = {"sans": EP["F"] * EP["VE"], "goutte": 0.05 / EP["VE"]}
