# -*- coding: utf-8 -*-
r"""Figures du quiz « Synthèses organiques » (physique-chimie Première, notion 486).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes dessins que le cours (../../figures/figures.py) : montage à reflux, ampoule à décanter, plaque de CCM,
spectre infrarouge, diagramme de rendement ; banc Kofler, filtration sous vide et protocoles redessinés à la
largeur du téléphone (≤ 6,5 cm). Phase aqueuse en cyan pâle, phase organique en jaune pâle (corrigés seulement).
Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
Les valeurs recalculées par verif_quiz.py sont rangées dans POINTS.
"""
import importlib.util
from math import exp
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig486_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
reflux, ampoule, plaque, spectre, rendement, leader = (_cours.reflux, _cours.ampoule, _cours.plaque, _cours.spectre,
                                                       _cours.rendement, _cours.leader)
COUL = _cours.COUL

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!70!black},
  verre/.style={otInk!70,line width=0.8pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
  etap/.style={draw=#1!75!black,line width=0.7pt,fill=#1!9,rounded corners=3pt,text width=4.9cm,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=left,inner sep=4pt,execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  grp/.style={font=\otRegular\fontsize{12}{14}\selectfont,text=otInk,inner sep=1pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  tabT/.style={otMuted,line width=0.6pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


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
                stc = f"cel,text={VD}"
            elif i == 0:
                s += f"\\fill[otSky] ({f(x0)},{f(y0)}) rectangle ({f(x1)},{f(y1)});\n"
                stc = "cel,text=otNavy"
            else:
                stc = "cel"
            s += noeud((x0 + x1) / 2, (y0 + y1) / 2, t, stc)
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s += f"\\draw[tabT] (0,{f(-h * i)}) -- ({f(xs[-1])},{f(-h * i)});\n"
    for x in xs:
        s += f"\\draw[tabT] ({f(x)},0) -- ({f(x)},{f(bas)});\n"
    return s, xs[-1], bas


def boite(x, y, t, w, h=0.55, verte=False, st=None):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, h=0.55, pas=0.85, x=0.0, y=0.0):
    """Boîtes empilées reliées par des flèches ; items = [(texte, verte)]."""
    s = ""
    for i, (t, v) in enumerate(items):
        yc = y - pas * i
        s += boite(x, yc, t, w, h, v)
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(x)},{f(yc - h / 2)}) -- ({f(x)},{f(yc - pas + h / 2)});\n"
    return s


def fin(tikz, ajout):
    """Ajoute des éléments à une figure complète du cours."""
    assert tikz.count("\\end{tikzpicture}") == 1
    return tikz.replace("\\end{tikzpicture}", ajout + "\\end{tikzpicture}\n")


def etapes(textes, classes=None, tw=5.7, noms=None):
    """Protocole en étapes (cadres colorés par étape du cours si classes est donné, nom de l'étape à droite)."""
    s = ""
    for i, txt in enumerate(textes):
        c = COUL[classes[i]] if classes else "otNavy"
        pos = "at (0,0)" if i == 0 else f"at (e{i - 1}.south)"
        dec = "" if i == 0 else ",yshift=-0.34cm"
        txt = txt.replace(" ;", "~;").replace(" :", "~:")
        s += f"\\node[etap={c},text width={tw}cm,anchor=north{dec}] (e{i}) {pos} {{{txt}}};\n"
        if i:
            s += f"\\draw[otMuted,line width=0.8pt,{FLECHE}] (e{i - 1}.south) -- (e{i}.north);\n"
        if classes:
            nom = (noms or {}).get(i, classes[i])
            s += f"\\node[leg,anchor=west,text={c}!70!black,xshift=0.15cm] at (e{i}.east) {{{nom}}};\n"
    return s


# ====================================================================== banc Kofler (largeur du téléphone)
K0, K1, KL = 50, 250, 6.0


def KX(t):
    return (t - K0) / (K1 - K0) * KL


def kofler(tf, lab, coul):
    s = f"\\shade[left color=yellow!25,right color=red!45] (0,0) rectangle ({f(KL)},0.6);\n"
    s += f"\\draw[otInk!70,line width=0.7pt] (0,0) rectangle ({f(KL)},0.6);\n"
    for t in range(K0, K1 + 1, 25):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(KX(t))},0) -- ({f(KX(t))},-0.12);\n"
        if t % 50 == 0:
            s += noeud(KX(t), -0.12, f"${t}$", "leg", "north")
    s += noeud(KL / 2, -0.55, "température (°C)", "legG", "north")
    xf = KX(tf)
    s += f"\\fill[white] (0.25,0.62) rectangle ({f(xf)},0.78);\n"
    for k in range(int((xf - 0.3) / 0.12)):
        s += f"\\fill[otInk!45] ({f(0.31 + 0.12 * k)},0.7) circle (0.04);\n"
    s += f"\\fill[otNavy!25] ({f(xf)},0.6) rectangle ({f(xf + 1.5)},0.68);\n"
    s += f"\\draw[{coul},line width=1.0pt] ({f(xf)},-0.05) -- ({f(xf)},1.7);\n"
    s += noeud(xf, 1.72, lab, f"leg,text={coul}", "south")
    s += f"\\draw[otMuted,line width=0.4pt] ({f(xf / 2 + 0.05)},0.76) -- ({f(xf / 2)},1.0);\n" + noeud(xf / 2, 1.0, "poudre", "leg", "south")
    s += (f"\\draw[otMuted,line width=0.4pt] ({f(xf + 0.8)},0.69) -- ({f(xf + 0.62)},1.0);\n"
          + noeud(xf + 0.5, 1.0, "gouttes de liquide", "leg", "south west"))
    return s


# ====================================================================== filtration sous vide (étiquettes au choix)
def buchner(etiq):
    s = "\\fill[yellow!15] (0.21,0.55) -- (0,0) -- (1.8,0) -- (1.59,0.55) -- cycle;\n"
    s += "\\draw[verre] (0.6,2.0) -- (0.6,1.4) -- (0,0) -- (1.8,0) -- (1.2,1.4) -- (1.2,2.0);\n"
    s += "\\draw[verre] (1.2,1.75) -- (1.85,1.75) (1.2,1.6) -- (1.85,1.6);\n"
    s += "\\draw[otInk!60,line width=1.6pt,-{Stealth[length=2mm]}] (1.9,1.675) -- (2.6,1.675);\n"
    s += "\\fill[otInk!60] (0.55,1.95) rectangle (1.25,2.2);\n"
    s += "\\draw[verre] (0.82,1.9) -- (0.82,2.25) (0.98,1.9) -- (0.98,2.25);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (0.82,2.25) -- (0.3,2.35) -- (0.3,3.0) -- (1.5,3.0) -- (1.5,2.35) -- (0.98,2.25) -- cycle;\n"
    s += "\\draw[otInk!50,line width=1.0pt] (0.32,2.42) -- (1.48,2.42);\n"
    s += "\\fill[otInk!12] (0.34,2.44) rectangle (1.46,2.6);\n"
    for x in (0.45, 0.65, 0.85, 1.05, 1.25):
        s += f"\\fill[white] ({x:.2f},2.52) circle (0.045);\n\\draw[otInk!40,line width=0.3pt] ({x:.2f},2.52) circle (0.045);\n"
    pos = {"buchner": (1.5, 2.85, 2.0, 3.2), "cristaux": (1.46, 2.52, 2.0, 2.55), "fiole": (1.45, 0.9, 2.0, 0.85),
           "filtrat": (1.3, 0.3, 2.0, 0.2)}
    for cle, (txt, st) in etiq.items():
        xa, ya, xt, yt = pos[cle]
        s += leader(xa, ya, xt, yt, txt, "west", st)
    s += noeud(2.65, 1.675, "vers la trompe à eau", "legG", "west")
    return s


# ====================================================================== quiz 1
FIGURES["a1_corrige"] = fig(pile([("1. Transformation", False), ("2. Isolement : produit brut", False),
                                  ("3. Purification : sécher, filtrer", True), ("4. Analyse", False)], 5.6)
                            + notes(-2.8, -3.05, [("déjà séparé de l'eau :", LV),
                                                  ("on retire seulement les traces d'eau", LV)]))

_et = {"refrigerant": "réfrigérant\\\\à boules", "entree": "entrée de\\\\l’eau froide", "sortie": "sortie\\\\de l’eau",
       "ballon": "ballon"}
FIGURES["a2_corrige"] = fin(reflux(_et),
                            f"\\draw[{VD},line width=0.9pt,{FLECHE}] (0,5.95) -- (0,5.45);\n"
                            + noeud(0, 6.0, "haut ouvert : la\\\\pression ne monte pas", LV, "south")
                            + noeud(0, -0.75, "les vapeurs se condensent\\\\et retombent dans le ballon", LV, "north"))

_ops = ["a. reflux : aniline + anhydride éthanoïque", "b. eau glacée, filtration sous vide",
        "c. minimum d'eau bouillante, refroidir, filtrer", "d. température de fusion (Kofler)"]
FIGURES["a3_corrige"] = fig(etapes(_ops, ["transformation", "isolement", "purification", "analyse"], tw=3.6))

FIGURES["a4_corrige"] = fig(pile([("1. réactifs et pierre ponce", False), ("2. réfrigérant à boules, vertical", False),
                                  ("3. ouvrir l'eau : entrée en bas", True), ("4. chauffer (chauffe-ballon)", False),
                                  ("5. abaisser le support : arrêt", False)], 6.0)
                            + notes(-3.0, -4.0, [("l'eau circule AVANT le chauffage :", LV),
                                                  ("vapeurs condensées dès le début", LV)]))

_t, _w, _b = tableau([["élément", "rôle"], ["chauffage", "transformation\\\\plus rapide"],
                      ["réfrigérant", "condense les\\\\vapeurs"], ["pierre ponce", "ébullition\\\\régulière"],
                      ["acide sulfurique", "catalyseur, non\\\\consommé"], ["chauffe-ballon", "pas de flamme :\\\\inflammables"]],
                     [3.1, 3.3], h=0.9, verts={(i, 1) for i in range(1, 6)})
FIGURES["a5_corrige"] = fig(_t)

# ====================================================================== quiz 2
FIGURES["b1_corrige"] = fig(buchner({"buchner": ("entonnoir Büchner", "leg"), "cristaux": ("cristaux d'acétanilide", "legV"),
                                     "fiole": ("fiole à vide", "leg"), "filtrat": ("filtrat", "leg")})
                            + notes(0.0, -0.15, [("solide dans un liquide :", LV), ("filtration sous vide", LV)]))

FIGURES["b2_corrige"] = fin(ampoule("yellow!30", "cyan!12", "phase organique :\\\\ester, $d = 0{,}92$", "eau salée"),
                            notes(-1.0, -0.2, [("l'ester est encore moins soluble", LV), ("dans l'eau salée : relargage", LV)]))

FIGURES["b3_corrige"] = fig(pile([(r"à $100$ °C : $50 \times 0{,}070 = 3{,}5$ g $> 3{,}0$ g", False),
                                  (r"à $0$ °C : $4{,}0 \times 0{,}070 = 0{,}28$ g dissous", False),
                                  (r"cristaux : $3{,}0 - 0{,}28 = 2{,}72$ g", True)], 6.2))
POINTS["b3"] = {"m": 3.0, "V": 0.070, "s_chaud": 50.0, "s_froid": 4.0}

_t, _w, _b = tableau([["mélange", "technique"], ["cristaux dans\\\\l'eau glacée", "filtration\\\\sous vide"],
                      ["deux liquides\\\\non miscibles", "décantation"], ["miscibles :\\\\$81$ et $111$ °C", "distillation"],
                      ["phase organique\\\\+ traces d'eau", "desséchant\\\\puis filtration"]],
                     [3.3, 3.2], h=0.9, verts={(i, 1) for i in range(1, 5)})
FIGURES["b4_corrige"] = fig(_t)

FIGURES["b5_corrige"] = fin(ampoule("cyan!12", "yellow!30", "phase aqueuse :\\\\ions benzoate", "phase organique :\\\\ester, $d = 1{,}09$"),
                            notes(-1.0, -0.2, [(r"$1{,}09 > 1{,}03$ : l'ester est en bas", LV),
                                               (r"dégazer : du $\cm{CO2}$ se dégage", LV)]))
POINTS["b5"] = {"d_ester": 1.09, "d_eau": 1.03}

# ====================================================================== quiz 3
FIGURES["c1_enonce"] = fig(kofler(107, "limite : $107$ °C", "otNavy"))
FIGURES["c1_corrige"] = fig(kofler(107, "limite : $107$ °C", VD)
                            + notes(-0.1, -1.1, [(r"$107$ °C $<$ $114$ °C (acétanilide pur)", LV),
                                                  ("solide impur : le recristalliser", LV)]))
POINTS["c1"] = {"lu": 107, "pur": 114}

_p, _wp = plaque(0, [("P", [1.5, 2.6]), ("R", [1.5])], None, front=4.4, h=5.0)
_c2 = _p + noeud(_wp + 0.1, 4.4, "front de l’éluant", "legN", "west") + noeud(_wp + 0.1, 0.8, "ligne de dépôt", "legG", "west")
_c2 += noeud(-0.3, -0.55, "P : produit synthétisé\\\\R : référence", "legG,align=left", "north west")
FIGURES["c2_enonce"] = fig(_c2)
FIGURES["c2_corrige"] = fig(_c2 + leader(0.81, 3.4, _wp + 0.35, 3.55, "seconde tache :\\\\impureté", "west", "legR")
                            + leader(1.51, 2.3, _wp + 0.35, 2.15, "même hauteur que R :\\\\même espèce", "west", LV))
POINTS["c2"] = {"P": [1.5, 2.6], "R": [1.5]}

_k = 0.8
_H, _h = 5.0, 1.8
_p, _wp = plaque(0, [("produit", [_h * _k])], None, front=0.8 + _H * _k, h=0.8 + _H * _k + 0.6)
_c3 = _p + noeud(_wp + 0.1, 0.8 + _H * _k, "front de\\\\l’éluant", "legN", "west")
_c3 += f"\\draw[otNavy,line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (-0.35,0.8) -- (-0.35,{f(0.8 + _H * _k)});\n"
_c3 += noeud(-0.4, 0.8 + _H * _k / 2, "$H = 5{,}0$ cm", "legN", "east")
_c3 += f"\\draw[otOrange!85!black,line width=0.7pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f(_wp + 0.3)},0.8) -- ({f(_wp + 0.3)},{f(0.8 + _h * _k)});\n"
_c3 += noeud(_wp + 0.35, 0.8 + _h * _k / 2, "$h = 1{,}8$ cm", "legO", "west")
_c3 += noeud(_wp / 2, -0.55, "distances mesurées depuis\\\\la ligne de dépôt", "legG", "north")
FIGURES["c3_enonce"] = fig(_c3)
FIGURES["c3_corrige"] = fig(_c3 + noeud(_wp / 2, -1.55, r"$R_f = \dfrac{h}{H} = \dfrac{1{,}8}{5{,}0} = 0{,}36$", LV, "north"))
POINTS["c3"] = {"h_dessin": _h * _k, "H_dessin": _H * _k, "h": _h, "H": _H}

FIGURES["c4_corrige"] = fig(pile([(r"1. $n = m / M$ pour chaque réactif", False), ("2. réactif limitant (équation)", False),
                                  (r"3. $n_{\max}$ du produit", False), (r"4. $m_{\max} = n_{\max} \times M$", False),
                                  (r"5. $\eta = m_{\text{exp}} / m_{\max}$", True)], 5.4))

FIGURES["c5_corrige"] = rendement(7.40, 5.25, titre="$\\eta = \\dfrac{5{,}25}{7{,}40} \\approx 0{,}71$\\\\soit $71\\ \\%$") + "\n"
POINTS["c5"] = {"m_max": 7.40, "m_exp": 5.25}

# ====================================================================== épreuve
_PROTO = [r"a. Ballon : $9{,}2$ mL d'acide butanoïque, $17{,}5$ mL d'éthanol, $1$ mL d'acide sulfurique, pierre ponce ; reflux $45$ min.",
          r"b. Refroidir ; verser dans $50$ mL d'eau salée glacée ; décanter ; garder la phase qui contient l'ester.",
          "c. Laver avec une solution d'hydrogénocarbonate de sodium ; sécher avec du sulfate de magnésium anhydre ; filtrer.",
          "d. Relever le spectre infrarouge du liquide obtenu."]
FIGURES["ex_enonce"] = fig(etapes(_PROTO, tw=5.6))

FIGURES["x1_corrige"] = fig(etapes(["a. reflux", "b. eau salée, décantation", "c. lavage, séchage, filtration",
                                    "d. spectre infrarouge"],
                                   ["transformation", "isolement", "purification", "analyse"], tw=3.3,
                                   noms={1: "isolement :\\\\produit brut", 2: "purification :\\\\produit purifié"}))

_x2 = boite(0, 0, "acide butanoïque + éthanol", 5.2, verte=False)
_x2 += f"\\draw[otNavy,line width=1.0pt,{FLECHE}] (0,-0.35) -- (0,-1.15);\n"
_x2 += noeud(0.15, -0.75, "$\\cm{H2SO4}$ : catalyseur", LV, "west")
_x2 += boite(0, -1.5, "butanoate d'éthyle + eau", 5.2)
_x2 += notes(-2.6, -2.0, [("absent de l'équation, présent", LV), ("au début et à la fin : non consommé", LV)])
FIGURES["x2_corrige"] = fig(_x2)

FIGURES["x3_corrige"] = fig(pile([(r"$m_1 = \rho V = 0{,}96 \times 9{,}2 = 8{,}83$ g", False),
                                  (r"$n_1 = m_1 / M = 8{,}83 / 88{,}0$", False),
                                  (r"$n_1 = 0{,}100$ mol", True)], 5.6))

FIGURES["x4_enonce"] = ampoule("otInk!5", "otInk!14", "phase 1", "phase 2") + "\n"
FIGURES["x4_corrige"] = fin(ampoule("yellow!30", "cyan!12", "phase 1 : ester,\\\\$d = 0{,}88$", "phase 2 : eau\\\\salée, $d = 1{,}1$"),
                            notes(-1.0, -0.2, [(r"$0{,}88 < 1{,}1$ : l'ester est au-dessus", LV)]))
POINTS["x4"] = {"d_ester": 0.88, "d_eau": 1.1}

_t, _w, _b = tableau([["impureté", "éliminée par"], ["éthanol, acide\\\\sulfurique", "l'eau salée\\\\(étape b)"],
                      ["acide\\\\butanoïque", "le lavage\\\\($\\cm{HCO3-}$)"], ["traces d'eau", "le desséchant\\\\($\\cm{MgSO4}$)"]],
                     [3.0, 3.2], h=0.9, verts={(i, 1) for i in range(1, 4)})
FIGURES["x5_corrige"] = fig(_t)

SP_ANANAS = [(2965, 58, 35), (2880, 34, 25), (1735, 82, 20), (1465, 24, 14), (1375, 26, 10), (1185, 74, 28), (1095, 32, 18)]
S0, S1, SW, SH = 4000, 500, 5.4, 1.9


def SX(s):
    return (S0 - s) / (S0 - S1) * SW


def ST(bandes, s):
    return 96 - sum(p * exp(-((s - c) / w) ** 2) for c, p, w in bandes)


def spectre_q(bandes):
    """Spectre infrarouge sans grille (même modèle que le cours : creux gaussiens sous une ligne de base à 96 %)."""
    s = f"\\draw[otInk!45,line width=0.5pt] (0,0) rectangle ({f(SW)},{f(SH)});\n"
    for sg in (4000, 3000, 2000, 1500, 1000, 500):
        s += f"\\draw[otInk!45,line width=0.5pt] ({f(SX(sg))},0) -- ({f(SX(sg))},-0.07);\n"
        if sg in (4000, 3000, 2000, 1000):
            s += noeud(SX(sg), -0.09, str(sg), "legG", "north")
    pts = " -- ".join(f"({f(SX(sg))},{f(ST(bandes, sg) / 100 * SH)})" for sg in range(S0, S1 - 1, -4))
    s += f"\\draw[otNavy,line width=0.8pt,line join=round] {pts};\n"
    s += noeud(-0.08, SH / 2, "$T$ (\\%)", "legG", "east")
    s += noeud(SW, -0.42, r"$\sigma$ (cm$^{-1}$)", "legG", "north east")
    return s


def repere_q(bandes, sg, texte):
    ymin = ST(bandes, sg) / 100 * SH
    s = f"\\draw[{VD},line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({f(SX(sg))},{f(SH + 0.12)}) -- ({f(SX(sg))},{f(ymin + 0.06)});\n"
    return s + noeud(SX(sg), SH + 0.12, texte, LV, "south")


FIGURES["x6_enonce"] = fig(spectre_q(SP_ANANAS))
FIGURES["x6_corrige"] = fig(spectre_q(SP_ANANAS) + repere_q(SP_ANANAS, 2965, "C–H") + repere_q(SP_ANANAS, 1735, "C=O")
                            + noeud(0.12, 0.95, "pas de\\\\O–H", LV, "west")
                            + notes(-0.4, -0.95, [("rien de large vers 3 300 ni vers 2 700 cm$^{-1}$", "legG"),
                                                  ("bande C=O fine : l'ester ; ni acide, ni alcool", LV)]))
POINTS["x6"] = SP_ANANAS

FIGURES["x7_corrige"] = rendement(11.64, 7.92, titre="$\\eta = \\dfrac{7{,}92}{11{,}64} \\approx 0{,}68$\\\\soit $68\\ \\%$") + "\n"
POINTS["x7"] = {"m_max": 11.64, "m_exp": 7.92}

_x8 = boite(0, 0, "ester perdu ou non formé :\\\\$m_{\\text{exp}}$ trop petite, $\\eta$ baisse", 5.6, h=0.95)
_x8 += boite(0, -1.3, "ester humide : on pèse de l'eau,\\\\$m_{\\text{exp}}$ trop grande, $\\eta$ monte", 5.6, h=0.95, verte=True)
FIGURES["x8_corrige"] = fig(_x8)
