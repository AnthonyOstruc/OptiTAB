# -*- coding: utf-8 -*-
r"""Figures du quiz « Stratégies de synthèse organique » (physique-chimie Terminale, notion 443).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : reflux(), chaine(), montage de Dean-Stark, _rdt()). Énoncés sans réponse ;
corrigés : réactif limitant, taches de CCM, rendements et étapes en vert. Les valeurs sont dans POINTS (verif_quiz.py).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig443_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
reflux = _c.reflux


def chaine(*a, **k):
    """chaine() du cours, sans aucune césure (langue sans motifs de coupure)."""
    return _c.chaine(*a, **k).replace("{" + chr(92) + "hyphenpenalty=10000 ", "{" + chr(92) + "language=255 ")


def nombre(x, dec):
    """12.5 -> '12{,}5' (virgule décimale)."""
    return f"{x:.{dec}f}".replace(".", "{,}")


# ====================================================================== a1 : rôle du réfrigérant
_lab_a1 = [r"ballon : acide, alcool,\\acide sulfurique", r"réfrigérant\\à eau", r"entrée\\d’eau froide",
           r"sortie\\d’eau", "chauffe-ballon"]
FIGURES["a1_enonce"] = reflux(_lab_a1)
FIGURES["a1_corrige"] = reflux(_lab_a1).replace(r"\end{tikzpicture}", r"""\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.2mm]}] (0,4.35) -- (0,2.25);
\node[legV,anchor=east] at (-0.5,2.55) {les vapeurs se\\condensent et\\retombent dans\\le ballon};
\node[legV,anchor=north] at (0.4,-0.6) {chauffage prolongé à ébullition, sans perte de matière};
\end{tikzpicture}""")


# ====================================================================== quantités de matière (barres)
def barres(items, echelle=12.0, note=None):
    """items : (légende, valeur, style 'V' vert / 'N' bleu / 'G' gris, texte de valeur)."""
    l = [r"\begin{tikzpicture}"]
    for i, (leg, v, st, txt) in enumerate(items):
        y = -i * 0.72
        L = v * echelle
        fill, draw = {"V": ("otGreen!35", "otGreenDark"), "N": ("otNavy!18", "otNavy"), "G": ("otRule!60", "otMuted")}[st]
        l.append(rf"\node[leg,anchor=east] at (-0.12,{y:.2f}) {{{leg}}};")
        l.append(rf"\filldraw[fill={fill},draw={draw},line width=0.7pt] (0,{y - 0.2:.2f}) rectangle ({L:.3f},{y + 0.2:.2f});")
        sty = "legV" if st == "V" else "leg"
        l.append(rf"\node[{sty},anchor=west] at ({L + 0.1:.3f},{y:.2f}) {{{txt}}};")
    n = len(items)
    l.append(rf"\draw[otInk,line width=0.8pt] (0,0.35) -- (0,{-(n - 1) * 0.72 - 0.35:.2f});")
    if note:
        l.append(rf"\node[legV,anchor=north,align=center] at (1.2,{-(n - 1) * 0.72 - 0.5:.2f}) {{{note}}};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l)


# a4 : propanoate de 2-méthylpropyle ; 0,150 mol d'alcool, 0,300 mol d'acide ; 14,4 g d'ester (M = 130)
A4 = dict(n_alcool=0.150, n_acide=0.300, M_ester=130.0, m=14.4)
A4["n_obt"] = A4["m"] / A4["M_ester"]
A4["m_max"] = min(A4["n_alcool"], A4["n_acide"]) * A4["M_ester"]
A4["eta"] = A4["m"] / A4["m_max"]
POINTS["a4"] = A4
FIGURES["a4_corrige"] = barres([
    (r"alcool (limitant)", A4["n_alcool"], "V", r"$0{,}150$ mol"),
    (r"acide (en excès)", A4["n_acide"], "G", r"$0{,}300$ mol"),
    (r"ester attendu", A4["n_alcool"], "N", r"$0{,}150$ mol $\to$ $19{,}5$ g"),
    (r"ester obtenu", A4["n_obt"], "V", r"$14{,}4$ g"),
], note=r"$\eta = \dfrac{14{,}4}{19{,}5} \approx 74~\%$")

# a5 : isoler, purifier, identifier
A5 = [r"Arrêter le chauffage et laisser refroidir le ballon",
      r"Verser dans l’ampoule à décanter avec de l’eau ; garder la phase organique",
      r"Laver la phase organique à l’hydrogénocarbonate de sodium",
      r"Distiller la phase organique",
      r"Mesurer la température d’ébullition et faire une CCM"]
FIGURES["a5_corrige"] = chaine(
    [r"\textbf{1. Refroidir} le mélange réactionnel",
     r"\textbf{2. Séparer} : ampoule à décanter, phase organique",
     r"\textbf{3. Laver} : l’acide en excès part dans l’eau",
     r"\textbf{4. Purifier} : distillation",
     r"\textbf{5. Identifier} : température d’ébullition, CCM"],
    ["", "", "", ""], vert_idx=(0, 1, 2, 3, 4), ecart=0.45, largeur="6.9cm").replace("fleche,otNavy", "fleche,otGreenDark")

# ====================================================================== b1 : montage de Dean-Stark
_ds = _c.FIGURES["c_dean_stark"]
_ds_eau = r"\node[leg,anchor=west,text=otNavy] at (2.25,1.5) {eau piégée,\\plus dense};"
_ds_cyc = r"\node[leg,anchor=west] at (2.25,2.5) {cyclohexane\\qui reflue};"
assert _ds_eau in _ds and _ds_cyc in _ds
FIGURES["b1_enonce"] = _ds.replace(_ds_eau, r"\node[leg,anchor=west] at (2.25,1.5) {tube gradué :\\liquide inférieur};").replace(
    _ds_cyc, r"\node[leg,anchor=west] at (2.25,2.5) {liquide supérieur,\\qui reflue};").replace(r"\fill[otNavy!28]", r"\fill[otRule!70]")
FIGURES["b1_corrige"] = _ds.replace("legV", "leg,text=otGreenDark").replace(_ds_eau, r"\node[leg,text=otGreenDark,anchor=west] at (2.25,1.5) {\textbf{eau} formée, plus dense :\\piégée, retirée du milieu};").replace(
    r"\end{tikzpicture}", r"""\node[leg,text=otGreenDark,anchor=north,align=center] at (0.9,-0.6) {l’eau ne revient pas dans le ballon :\\$Q_{\mathrm{r}} < K$, l’estérification se poursuit};
\end{tikzpicture}""")


# ====================================================================== plaques de CCM
def ccm(pistes, taches, H=6.0, echelle=0.6, cotes=(), vert=(), note=None, legende=None):
    """pistes : étiquettes ; taches : {piste: [h en cm]} ; cotes : [(piste, h, texte)] en vert ; vert : pistes en vert."""
    n = len(pistes)
    w = 0.85 * n + 0.5
    y0, yf = 0.6, 0.6 + H * echelle
    l = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
         rf"\filldraw[fill=otRule!25,draw=otInk!70,line width=0.7pt] (0,0) rectangle ({w:.2f},{yf + 0.45:.2f});",
         rf"\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 2pt] (0.15,{y0}) -- ({w - 0.15:.2f},{y0});",
         rf"\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0.15,{yf:.2f}) -- ({w - 0.15:.2f},{yf:.2f});"]
    for i, p in enumerate(pistes):
        x = 0.5 + 0.85 * i
        l.append(rf"\fill[otMuted] ({x:.2f},{y0}) circle (1.4pt);")
        for h in taches.get(p, []):
            l.append(rf"\fill[otNavy] ({x:.2f},{y0 + h * echelle:.3f}) ellipse (0.16 and 0.11);")
        l.append(rf"\node[{'legV' if p in vert else 'leg'},anchor=north] at ({x:.2f},-0.05) {{{p}}};")
    l.append(rf"\draw[repere] ({w:.2f},{yf:.2f}) -- ({w + 0.35:.2f},{yf:.2f}); \node[leg,anchor=west] at ({w + 0.4:.2f},{yf:.2f}) {{front de l’éluant}};")
    l.append(rf"\draw[repere] ({w:.2f},{y0}) -- ({w + 0.35:.2f},{y0}); \node[leg,anchor=west] at ({w + 0.4:.2f},{y0}) {{ligne de dépôt}};")
    for k, (p, h, txt) in enumerate(cotes):
        x = -0.35 - 0.85 * k
        yh = y0 + h * echelle
        l.append(rf"\draw[otGreenDark,line width=0.8pt,{{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({x:.2f},{y0}) -- ({x:.2f},{yh:.3f});")
        l.append(rf"\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({x:.2f},{yh:.3f}) -- (0,{yh:.3f});")
        l.append(rf"\node[legV,anchor=east] at ({x - 0.05:.2f},{y0 + 0.3 * (yh - y0):.3f}) {{{txt}}};")
    if note:
        l.append(rf"\node[legV,anchor=west,align=left] at ({w + 0.4:.2f},{(y0 + yf) / 2 + 0.2:.2f}) {{{note}}};")
    if legende:
        l.append(rf"\node[legG,anchor=north,align=center] at ({w / 2:.2f},-0.55) {{{legende}}};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l)


# b3 : A alcool (réactif), B produit brut, E ester pur ; h(alcool) = 1,8 cm ; h(ester) = 3,3 cm ; H = 6,0 cm
B3 = dict(H=6.0, h_alcool=1.8, h_ester=3.3)
POINTS["b3"] = B3
_t3 = {"A": [B3["h_alcool"]], "B": [B3["h_alcool"], B3["h_ester"]], "E": [B3["h_ester"]]}
_l3 = r"A : alcool (réactif) ; B : produit brut ;\\E : ester pur du commerce"
FIGURES["b3_enonce"] = ccm(["A", "B", "E"], _t3, legende=_l3)
FIGURES["b3_corrige"] = ccm(["A", "B", "E"], _t3, vert=("B",), legende=_l3,
                            cotes=[("E", B3["h_ester"], r"$3{,}3$"), ("A", B3["h_alcool"], r"$1{,}8$")],
                            note=r"B : deux taches,\\à la hauteur de A\\et de E : il reste\\de l’alcool\\$R_f(\text{ester}) = 0{,}55$\\$R_f(\text{alcool}) = 0{,}30$")

# ====================================================================== b5 : excès d'alcool, K = 4,0
B5 = dict(K=4.0, r=2.0)
B5["x"] = _c._rdt(B5["r"], B5["K"])
POINTS["b5"] = B5
_pts = " ".join(f"({r:.3f},{100 * _c._rdt(r):.3f})" for r in [1 + 4 * i / 100 for i in range(101)])
FIGURES["b5_corrige"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.4cm, height=5.0cm, xmin=0.8, xmax=5.3, ymin=60, ymax=104,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={1,2,...,5}, ytick={60,70,...,100},
  xlabel={$\dfrac{n(\text{alcool})}{n(\text{acide})}$}, ylabel={rendement (\%)}, clip=false]
""" + f"\\addplot[otNavy,line width=1.3pt,smooth] coordinates {{{_pts}}};\n" + rf"""\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (axis cs:2,60) -- (axis cs:2,{100 * B5['x']:.3f}) -- (axis cs:0.8,{100 * B5['x']:.3f});
\addplot[only marks, mark=*, mark size=2.4pt, otGreenDark] coordinates {{(2,{100 * B5['x']:.3f})}};
\node[legV,anchor=east] at (axis cs:0.62,{100 * B5['x']:.3f}) {{$84{{,}}5$}};
\node[legV,anchor=south east] at (rel axis cs:1,1.02) {{alcool doublé : rendement de $84{{,}}5~\%$}};
\end{{axis}}
\end{{tikzpicture}}"""

# ====================================================================== c1 : rendement global de trois étapes
C1 = [0.92, 0.75, 0.88]
POINTS["c1"] = C1


def cascade(rdts, depart=100.0):
    l = [r"\begin{tikzpicture}"]
    v, x = depart, 0.0
    vals = [v]
    for r in rdts:
        v *= r
        vals.append(v)
    for i, v in enumerate(vals):
        y = -i * 0.95
        L = v / 100 * 4.0
        st = ("otGreen!35", "otGreenDark") if i == len(vals) - 1 else ("otNavy!14", "otNavy")
        l.append(rf"\filldraw[fill={st[0]},draw={st[1]},line width=0.7pt] (0,{y - 0.22:.2f}) rectangle ({L:.3f},{y + 0.22:.2f});")
        txt = nombre(v, 0 if i < 2 else 1).replace("{,}0", "") + r"~\%"
        l.append(rf"\node[{'legV' if i == len(vals) - 1 else 'leg'},anchor=west] at ({L + 0.1:.3f},{y:.2f}) {{${txt}$}};")
        if i:
            l.append(rf"\node[legN,anchor=east] at (-0.1,{y + 0.47:.2f}) {{étape {i} : $\times\,{nombre(rdts[i - 1], 2)}$}};")
    l.append(rf"\node[legV,anchor=north] at (2.0,{-(len(vals) - 1) * 0.95 - 0.4:.2f}) {{$\eta = 0{{,}}92 \times 0{{,}}75 \times 0{{,}}88 \approx 0{{,}}61$}};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l), vals


FIGURES["c1_corrige"], POINTS["c1_vals"] = cascade(C1)

# ====================================================================== c3 : économie d'atomes d'une substitution
C3 = dict(M_alcool=74.0, M_HBr=80.9, M_produit=136.9, M_eau=18.0)
C3["EA"] = C3["M_produit"] / (C3["M_alcool"] + C3["M_HBr"])
POINTS["c3"] = C3
_k = 0.03
FIGURES["c3_corrige"] = rf"""\begin{{tikzpicture}}
\filldraw[fill=otNavy!14,draw=otNavy,line width=0.7pt] (0,0) rectangle ({C3['M_alcool'] * _k:.3f},0.55);
\filldraw[fill=otNavy!28,draw=otNavy,line width=0.7pt] ({C3['M_alcool'] * _k:.3f},0) rectangle ({(C3['M_alcool'] + C3['M_HBr']) * _k:.3f},0.55);
\node[leg] at ({C3['M_alcool'] * _k / 2:.3f},0.275) {{butan-1-ol}};
\node[leg] at ({(C3['M_alcool'] + C3['M_HBr'] / 2) * _k:.3f},0.275) {{\cm{{HBr}}}};
\node[leg,anchor=west] at ({(C3['M_alcool'] + C3['M_HBr']) * _k + 0.1:.3f},0.275) {{$154{{,}}9$}};
\node[legN,anchor=south west] at (0,0.6) {{réactifs ($\mathrm{{g\cdot mol^{{-1}}}}$)}};
\filldraw[fill=otGreen!35,draw=otGreenDark,line width=0.7pt] (0,-1.15) rectangle ({C3['M_produit'] * _k:.3f},-0.6);
\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.7pt] ({C3['M_produit'] * _k:.3f},-1.15) rectangle ({(C3['M_produit'] + C3['M_eau']) * _k:.3f},-0.6);
\node[legV] at ({C3['M_produit'] * _k / 2:.3f},-0.875) {{1-bromobutane : $136{{,}}9$}};
\node[leg,anchor=west,text=otOrange!80!black] at ({(C3['M_produit'] + C3['M_eau']) * _k + 0.1:.3f},-0.875) {{\cm{{H2O}} : $18{{,}}0$}};
\node[legV,anchor=north] at (2.3,-1.35) {{$\mathrm{{EA}} = \dfrac{{136{{,}}9}}{{154{{,}}9}} \approx 88~\%$ : l’eau est un sous-produit}};
\end{{tikzpicture}}"""

# ====================================================================== c4 : protéger le groupe hydroxyle
C4 = r"HO-[:-30]-[:30](-[:60])(-[:120])-[:-30]=[:30]O"
POINTS["c4"] = C4
FIGURES["c4_enonce"] = (
    r"\newsavebox{\molX}\sbox{\molX}{\setchemfig{atom sep=2.9em}\chemfig{" + C4 + r"}}" "\n"
    r"\begin{tikzpicture}" "\n"
    r"\node[inner sep=1pt] (m) at (0,0) {\usebox{\molX}};" "\n"
    r"\node[leg,anchor=north] at (m.south) {à gauche, groupe hydroxyle ;\\à droite, groupe aldéhyde};" "\n"
    r"\end{tikzpicture}")
FIGURES["c4_corrige"] = chaine(
    [r"molécule de départ : \cm{-OH} et \cm{-CHO}",
     r"\cm{-OH} protégé, \cm{-CHO} libre",
     r"\cm{-OH} protégé, \cm{-COOH} formé",
     r"\cm{-OH} retrouvé, \cm{-COOH} formé : acide purifié"],
    ["1. protection", "2. oxydation", "3. déprotection"], vert_idx=(3,), ecart=0.75, largeur="6.6cm").replace(
    "\\node[legN", "\\node[legV").replace("fleche,otNavy", "fleche,otGreenDark")

# ====================================================================== c5 : deux voies de synthèse
C5 = dict(voie1=[0.90, 0.80, 0.70], voie2=[0.85, 0.75])
POINTS["c5"] = C5


def voies(vert=False):
    l = [r"\begin{tikzpicture}"]
    cols = [("voie 1", C5["voie1"], r"solvant chloré, $80~^\circ\mathrm{C}$", 0.0),
            ("voie 2", C5["voie2"], r"eau, catalyseur, $25~^\circ\mathrm{C}$", 4.1)]
    for j, (nom, rd, cond, x) in enumerate(cols):
        l.append(rf"\node[leg,font=\otMedium\fontsize{{9.5}}{{11.5}}\selectfont] at ({x},0.55) {{{nom}}};")
        l.append(rf"\node[boite,text width=3.0cm] (v{j}0) at ({x},0) {{réactif}};")
        for k, r in enumerate(rd, start=1):
            txt = "produit" if k == len(rd) else f"intermédiaire {k}"
            l.append(rf"\node[boite,text width=3.0cm,anchor=north] (v{j}{k}) at ($(v{j}{k - 1}.south)+(0,-0.62)$) {{{txt}}};")
            l.append(rf"\draw[fleche,otNavy] (v{j}{k - 1}.south) -- (v{j}{k}.north);")
            l.append(rf"\node[legN,anchor=west] at ($(v{j}{k - 1}.south)!0.5!(v{j}{k}.north)+(0.12,0)$) {{${nombre(r * 100, 0)}~\%$}};")
        last = f"v{j}{len(rd)}"
        l.append(rf"\node[legG,anchor=north] (c{j}) at ($({last}.south)+(0,-0.15)$) {{{cond}}};")
        if vert:
            g = math.prod(rd)
            l.append(rf"\node[legV,anchor=north] at ($(c{j}.south)+(0,-0.1)$) {{$\eta \approx {nombre(100 * g, 0)}~\%$}};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l)


FIGURES["c5_enonce"] = voies()
FIGURES["c5_corrige"] = voies(vert=True).replace("legV", "leg,text=otGreenDark")

# ====================================================================== épreuve : éthanoate de benzyle (arôme de jasmin)
EX = dict(m_alcool=10.8, M_alcool=108.0, n_acide=0.30, M_acide=60.0, M_ester=150.0, M_eau=18.0, m=11.4,
          H=6.0, h_alcool=2.1, h_ester=3.7)
EX["n_alcool"] = EX["m_alcool"] / EX["M_alcool"]
EX["m_max"] = min(EX["n_alcool"], EX["n_acide"]) * EX["M_ester"]
EX["eta"] = EX["m"] / EX["m_max"]
EX["EA"] = EX["M_ester"] / (EX["M_acide"] + EX["M_alcool"])
POINTS["ex"] = EX
FIGURES["ex_enonce"] = reflux([r"ballon : acide éthanoïque,\\alcool benzylique, \cm{H2SO4}", r"réfrigérant\\à eau",
                               r"entrée\\d’eau froide", r"sortie\\d’eau", "chauffe-ballon"])
FIGURES["x4_corrige"] = barres([
    (r"alcool benzylique", EX["n_alcool"], "V", r"$0{,}100$ mol : limitant"),
    (r"acide éthanoïque", EX["n_acide"], "G", r"$0{,}30$ mol"),
    (r"ester attendu", EX["n_alcool"], "N", r"$0{,}100$ mol $\to$ $15{,}0$ g"),
], note=r"$m_{\max} = 0{,}100 \times 150 = 15{,}0$ g")
_tx = {"B": [EX["h_alcool"]], "P1": [EX["h_alcool"], EX["h_ester"]], "P2": [EX["h_ester"]], "E": [EX["h_ester"]]}
_lx = r"B : alcool benzylique ; P1 : produit brut ;\\P2 : produit purifié ; E : ester pur"
FIGURES["x6_enonce"] = ccm(["B", "P1", "P2", "E"], _tx, legende=_lx)
FIGURES["x6_corrige"] = ccm(["B", "P1", "P2", "E"], _tx, vert=("P1", "P2"), legende=_lx,
                            cotes=[("E", EX["h_ester"], r"$3{,}7$")],
                            note=r"P1 : il reste\\de l’alcool\\P2 : une seule tache,\\à la hauteur de E\\$R_f = \dfrac{3{,}7}{6{,}0} \approx 0{,}62$")
