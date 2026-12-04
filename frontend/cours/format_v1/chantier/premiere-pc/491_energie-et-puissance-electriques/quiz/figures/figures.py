# -*- coding: utf-8 -*-
r"""Figures du quiz « Énergie et puissance électriques » (physique-chimie Première, notion 491).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Dipôles normalisés et chaînes énergétiques repris du module du cours (../../figures/figures.py) ; caractéristiques
U = f(I) tracées à partir des valeurs ; barres, bandes et tableaux à l'échelle des valeurs calculées (POINTS, vérifiés
par verif_quiz.py). Énoncés sans vert ; corrigés en vert (otGreenDark) ; aucun texte posé sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("figures_cours_491", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)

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
  vecf/.style={line width=1.0pt,-{Stealth[length=1.7mm,width=1.5mm]}},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk,align=center,inner sep=5pt},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
  code/.style={font=\ttfamily\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1pt},
}
"""
FIGURES = {}
POINTS = {}
TOLERE = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
FLECHE = "-{Stealth[length=1.6mm]}"
OR = "otOrange!85!black"
NV = "otNavy"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def notes(x, y, lignes, pas=0.5):
    return "".join(noeud(x, y - pas * i, t, st, "north west") for i, (t, st) in enumerate(lignes))


def boite(x, y, t, w, h=0.55, verte=False, st=None, orange=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", f"cel,text={VD}"
    elif orange:
        cadre, stc = "fill=otOrange!14,draw=otOrange!80!black", "cel,text=otOrange!80!black"
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, st or stc))


def pile(items, w, ecart=0.32, lignes=None):
    s, y = "", 0.0
    for i, it in enumerate(items):
        t, v = it[0], it[1]
        h = it[2] if len(it) > 2 else 0.55
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    if lignes:
        s += notes(-w / 2, y - 0.15, lignes)
    return s


def fl(x0, y0, x1, y1, coul, style="vec"):
    return f"\\draw[{style},{coul}] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def point(x, y, coul="otInk", r=0.05):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def tiret(x0, y0, x1, y1, coul="otMuted", ep=0.5):
    return f"\\draw[{coul},line width={ep}pt,dash pattern=on 2pt off 1.5pt] ({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)});\n"


def cote_v(x, y0, y1, coul="otMuted"):
    return (f"\\draw[{coul},line width=0.6pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({f(x)},{f(y0)}) -- "
            f"({f(x)},{f(y1)});\n")


def tableau(x0, y0, larg, h, lignes, vertes=(), entete=True):
    """Grille de cellules ; lignes = liste de listes de textes ; vertes = {(i, j)} cellules en vert."""
    s = ""
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    if entete:
        s += f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = f"cel,text={VD}" if (i, j) in vertes else ("cel,text=otNavy" if entete and i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, t, st)
    return s


def chaine_boites(blocs, fleches, pertes, y=0.0, h=0.62):
    """blocs = [(x, w, texte)] ; fleches = [(i, j, texte, style)] entre blocs ; pertes = [(i, texte)] vers le bas."""
    s = ""
    for x, w, t in blocs:
        s += f"\\node[boite,minimum width={w}cm,minimum height={h}cm,inner sep=2pt] at ({f(x)},{f(y)}) {{{t}}};\n"
    for i, j, t, st in fleches:
        xa = blocs[i][0] + blocs[i][1] / 2
        xb = blocs[j][0] - blocs[j][1] / 2
        coul = VD if st == LV else NV
        s += f"\\draw[{coul},line width=1.4pt,-{{Stealth[length=2.2mm]}}] ({f(xa + 0.05)},{f(y)}) -- ({f(xb - 0.05)},{f(y)});\n"
        s += noeud((xa + xb) / 2, y + 0.12, t, st, "south")
    for i, t in pertes:
        x = blocs[i][0]
        s += f"\\draw[{OR},line width=1.4pt,-{{Stealth[length=2.2mm]}}] ({f(x)},{f(y - h / 2 - 0.05)}) -- ({f(x)},{f(y - h / 2 - 0.75)});\n"
        s += noeud(x, y - h / 2 - 0.8, t, "legO", "north")
    return s


# ====================================================================== quiz 1 : courant électrique et source réelle
def circuit_lampe():
    s = "\\draw[fil] (0,0.6) -- (0,1.3) -- (3.0,1.3) -- (3.0,0.25) (3.0,-0.25) -- (3.0,-0.9) -- (0,-0.9) -- (0,-0.6);\n"
    s += C.generateur(0, 0, "pile")
    s += "\\node[legR,anchor=north east] at (-0.12,-0.28) {$-$};\n"
    s += C.lampe(3.0, 0)
    s += noeud(3.32, 0, "lampe", "leg", "west")
    # sens conventionnel du courant (sur les fils)
    s += f"\\draw[{NV},line width=1.0pt,-{{Stealth[length=2mm]}}] (1.35,1.3) -- (1.65,1.3);\n" + noeud(1.5, 1.18, "$I$", "legN", "north")
    s += f"\\draw[{NV},line width=1.0pt,-{{Stealth[length=2mm]}}] (1.65,-0.9) -- (1.35,-0.9);\n" + noeud(1.5, -0.78, "$I$", "legN", "south")
    # électrons, en sens opposé, hors des fils
    s += fl(2.1, 1.58, 0.9, 1.58, VD, "vecf") + noeud(1.5, 1.66, "électrons", "legV", "south")
    s += fl(0.9, -1.18, 2.1, -1.18, VD, "vecf") + noeud(1.5, -1.26, "électrons", "legV", "north")
    return s


FIGURES["a1_corrige"] = fig(circuit_lampe() + notes(-0.9, -1.85, [(r"bleu : sens conventionnel, de $+$ vers $-$ à l’extérieur", "legN"),
                                                                    ("vert : électrons, en sens opposé ; dans le fil", LV),
                                                                    (r"relié à la borne $-$, ils vont vers la lampe", LV)], pas=0.45))

FIGURES["a2_corrige"] = fig(pile([(r"$10\,000$ mAh $= 10$ Ah", False),
                                  (r"$1$ Ah $= 1$ A $\times\ 3\,600$ s $= 3\,600$ C", False),
                                  (r"$Q = 10 \times 3\,600 = 3{,}6 \times 10^{4}$ C", True)], 5.6))

FIGURES["a3_corrige"] = fig(pile([(r"$\Delta t = 5{,}0 \times 60 = 300$ s", False),
                                  (r"$Q = I\,\Delta t = 0{,}32 \times 300 = 96$ C", False),
                                  (r"$N = \dfrac{Q}{e} = \dfrac{96}{1{,}6 \times 10^{-19}} = 6{,}0 \times 10^{20}$", True, 0.95)], 5.6))

A4 = {"E": 2.6, "Icc": 4.4, "I1": 2.0}
A4["U1"] = A4["E"] * (1 - A4["I1"] / A4["Icc"])
POINTS["a4"] = A4


def a4():
    E, Icc, I1, U1 = A4["E"], A4["Icc"], A4["I1"], A4["U1"]
    s = f"\\draw[otInk!70,line width=0.6pt,{FLECHE}] (0,0) -- (5.0,0);\n\\draw[otInk!70,line width=0.6pt,{FLECHE}] (0,0) -- (0,3.2);\n"
    s += noeud(5.08, 0, "$I$", "leg", "west") + noeud(-0.08, 3.2, "$U$", "leg", "north east")
    s += f"\\draw[{NV},line width=1.2pt] (0,{f(E)}) -- ({f(Icc)},0);\n"
    s += tiret(0, E, I1 + 0.3, E) + tiret(I1, 0, I1, U1)
    s += cote_v(I1, U1, E, VD) + noeud(I1 + 0.08, (U1 + E) / 2 + 0.15, "$r I$", "legV", "west")
    s += point(0, E, VD) + noeud(-0.1, E, "$E$", "legV", "east")
    s += point(Icc, 0, VD) + noeud(Icc, -0.1, "$I_{cc} = \\dfrac{E}{r}$", "legV", "north")
    s += point(I1, U1) + noeud(I1, -0.1, "$I$", "legG", "north")
    s += noeud(3.0, 1.05, "pente : $-r$", "legV", "south west")
    s += notes(-0.4, -1.15, [("mesures alignées sur une droite décroissante ;", "legG"),
                             ("$E$ : ordonnée à l’origine (tension à vide) ;", "legV"),
                             ("$r$ : opposé du coefficient directeur ;", "legV"),
                             ("$r I$ : tension perdue ; $I_{cc}$ : court-circuit", "legV")], pas=0.45)
    return s


FIGURES["a4_corrige"] = fig(a4())

A5 = {"I": [0, 0.25, 0.5, 0.75, 1.0], "E": 6.0, "r": 1.6}
A5["U"] = [round(A5["E"] - A5["r"] * i, 6) for i in A5["I"]]
POINTS["a5"] = A5


def axe_caract(corps, xmax, xtick, xticklabels, larg="6.0cm", apres=""):
    opt = ("otWeb, axis lines=left, yticklabel style={anchor=east,xshift=-1.5pt}, "
           f"width={larg}, height=4.4cm, xmin=0, xmax={xmax}, ymin=0, ymax=7, xtick={{{xtick}}}, ytick={{0,2,4,6}}, "
           f"xticklabels={{{xticklabels}}}, grid=both, "
           "ylabel style={at={(axis description cs:0,1)},anchor=south east,rotate=0,xshift=-2pt}, "
           "xlabel={$I$ (A)}, ylabel={$U$ (V)}")
    return fig(f"\\begin{{axis}}[{opt}]\n" + corps + "\\end{axis}\n" + apres)


def points_a5():
    return f"\\addplot[only marks,mark=*,mark size=2pt,{OR}] coordinates {{" + " ".join(f"({i},{u})" for i, u in zip(A5["I"], A5["U"])) + "};\n"


FIGURES["a5_enonce"] = axe_caract(points_a5(), 1.4, "0,0.25,0.5,0.75,1,1.25",
                                  "$0$,$0{,}25$,$0{,}5$,$0{,}75$,$1$,$1{,}25$")


def a5_corrige():
    Icc = A5["E"] / A5["r"]
    c = f"\\addplot[{NV},line width=1.1pt,domain=0:{Icc}] {{{A5['E']}-{A5['r']}*x}};\n" + points_a5()
    c += f"\\draw[{VD},line width=0.6pt,dash pattern=on 2pt off 1.5pt] (axis cs:1.25,0) -- (axis cs:1.25,4) -- (axis cs:0,4);\n"
    c += f"\\addplot[only marks,mark=*,mark size=2.4pt,{VD}] coordinates {{(1.25,4) ({Icc},0)}};\n"
    return axe_caract(c, 4.2, "0,1,2,3,4", "$0$,$1$,$2$,$3$,$4$",
                      apres=notes(-0.3, -1.05, [(r"droite : $U = 6{,}0 - 1{,}6\,I$ ; $E = 6{,}0$ V ; $r = 1{,}6\ \Omega$", "legN"),
                                                (r"point vert : $U = 4{,}0$ V pour $I = 1{,}25$ A", LV),
                                                (r"court-circuit : $I_{cc} = \dfrac{6{,}0}{1{,}6} \approx 3{,}8$ A (et non $9{,}6$)", LV)], pas=0.5))


FIGURES["a5_corrige"] = a5_corrige()


# ====================================================================== quiz 2 : puissance, énergie et effet Joule
FIGURES["b1_corrige"] = fig(pile([(r"$\Delta t = 10$ min $= \dfrac{10}{60}$ h $\approx 0{,}167$ h", False, 0.95),
                                  (r"$P = 1\,800$ W $= 1{,}8$ kW", False),
                                  (r"$\mathcal{E} = 1{,}8 \times \dfrac{10}{60} = 0{,}30$ kWh", True, 0.95)], 5.4))

B2 = {"lampe": 8.0 * 100 / 1000, "micro": 1200 * 0.5 / 1000, "k": 3.0}
POINTS["b2"] = B2
FIGURES["b2_corrige"] = C.barres("énergie consommée", [("lampe $8{,}0$ W, $100$ h", B2["lampe"], "otGreenDark!60"),
                                                         ("micro-ondes $1\\,200$ W, $30$ min", B2["micro"], "otNavy!55")],
                                 "kWh", B2["k"], 2)

FIGURES["b3_corrige"] = fig(pile([(r"$P = U I$, donc $I = \dfrac{P}{U}$", False, 0.95),
                                  (r"$I = \dfrac{3\,680}{230} = 16$ A", True, 0.95)], 4.6,
                                 lignes=[(r"vérification : $230 \times 16 = 3\,680$ W", "legG")]))


def b4():
    w, h, xg, xd = 3.9, 0.9, 1.95, 6.15
    s = noeud(xg, 0.55, "effet Joule utile", "legV", "south") + noeud(xd, 0.55, "effet Joule nuisible", "legO", "south")
    s += boite(xg, 0, "grille-pain :\\\\il dore le pain", w, h, True)
    s += boite(xg, -1.1, "fusible : il fond\\\\si $I$ est trop grande", w, h, True)
    s += boite(xd, 0, "ligne électrique :\\\\pertes $R I^2$", w, h, orange=True)
    s += boite(xd, -1.1, "processeur :\\\\chaleur à évacuer", w, h, orange=True)
    return s


FIGURES["b4_corrige"] = fig(b4())


def b5_enonce():
    s = "\\node[boite,text width=1.5cm] (c) at (0,0) {centrale\\\\$200$ kW};\n"
    s += "\\node[boite,text width=1.4cm] (v) at (5.4,0) {village};\n"
    s += "\\draw[fil] (c.east) -- (v.west);\n"
    s += C.resistance(2.7, 0, "ligne : $R = 2{,}5\\ \\Omega$", 0.8)
    s += noeud(2.7, -0.75, "tension de transport : $5{,}0$ kV ou $50$ kV", "legG", "north")
    return s


FIGURES["b5_enonce"] = fig(b5_enonce())

B5 = {"R": 2.5, "P": 2.0e5, "U": (5.0e3, 5.0e4)}
B5["I"] = [B5["P"] / u for u in B5["U"]]
B5["PJ"] = [B5["R"] * i ** 2 for i in B5["I"]]
POINTS["b5"] = B5
FIGURES["b5_corrige"] = fig(tableau(0, 0, (1.6, 1.4, 2.9), 0.8,
                                    [["tension", r"$I = \dfrac{P}{U}$", r"pertes $R I^2$"],
                                     [r"$5{,}0$ kV", r"$40$ A", r"$4{,}0$ kW ($2{,}0\ \%$)"],
                                     [r"$50$ kV", r"$4{,}0$ A", r"$40$ W"]], {(1, 1), (1, 2), (2, 1), (2, 2)})
                            + notes(-0.1, -2.6, [(r"tension $\times 10$ : intensité $\div 10$,", "legG"),
                                                  (r"pertes $\div 10^2 = 100$", LV)], pas=0.45))


# ====================================================================== quiz 3 : bilan, rendement et programmes
FIGURES["c1_corrige"] = C.bandes(600, 420, "électrique reçue :\\\\$600$ W", "mécanique utile :\\\\$420$ W\\\\$\\eta = 0{,}70$",
                                 "pertes thermiques : $180$ W", 0.004)
FIGURES["c2_corrige"] = C.bandes(100, 88, "convertie par\\\\la pile : $E I$", "fournie au circuit :\\\\$U I$ (utile)",
                                 "perdue dans la pile :\\\\$r I^2$ (effet Joule)", 0.022)
C3 = {"E": 12.0, "r": 0.40, "R": 5.6}
C3["I"] = C3["E"] / (C3["R"] + C3["r"])
C3["Pu"], C3["Pt"], C3["Pj"] = C3["R"] * C3["I"] ** 2, C3["E"] * C3["I"], C3["r"] * C3["I"] ** 2
POINTS["c3"] = C3
FIGURES["c3_corrige"] = C.bandes(24, 22.4, "convertie :\\\\$E I = 24$ W", "reçue par $R$ :\\\\$R I^2 = 22{,}4$ W\\\\$\\eta \\approx 93\\ \\%$",
                                 "perdue dans la batterie :\\\\$r I^2 = 1{,}6$ W", 0.1)


def c4():
    w, h, e = 6.0, 0.95, 0.32
    items = [(r"\texttt{total = 0}", "la somme part de zéro"),
             (r"\texttt{for nom, P in veilles:}", "un appareil à la fois"),
             (r"\texttt{total = total + P * 8760 / 1000}", "énergie d’une année, en kWh"),
             (r'\texttt{print(round(total, 1), "kWh")}', "affiche 184.0 kWh")]
    s, y, cy = "", 0.0, []
    for i, (code, role) in enumerate(items):
        yc = y - h / 2
        cy.append(yc)
        s += (f"\\filldraw[fill=white,draw=otNavy!60,line width=0.6pt,rounded corners=2pt] ({f(-w / 2)},{f(yc - h / 2)}) "
              f"rectangle ({f(w / 2)},{f(yc + h / 2)});\n")
        s += noeud(0, yc + 0.2, code, "code") + noeud(0, yc - 0.2, role, LV)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - e)});\n"
            y -= e
    xb = w / 2 + 0.35
    s += (f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(w / 2)},{f(cy[2])}) -- ({f(xb)},{f(cy[2])}) -- ({f(xb)},{f(cy[1])}) "
          f"-- ({f(w / 2)},{f(cy[1])});\n")
    s += noeud(xb + 0.05, (cy[1] + cy[2]) / 2, "boucle", "legG", "west")
    s += notes(-w / 2, y - 0.15, [(r"$8\,760$ h $= 365 \times 24$ h ; $21$ W en veille $\to$ $184$ kWh par an", "legG")])
    return s


FIGURES["c4_corrige"] = fig(c4())

C5 = {"P": (400, 1200)}
C5["R"] = [230 ** 2 / p for p in C5["P"]]
C5["I"] = [230 / r for r in C5["R"]]
POINTS["c5"] = C5
FIGURES["c5_corrige"] = fig(tableau(0, 0, (1.3, 1.7, 1.5, 1.6), 0.85,
                                    [[r"$P$", r"$R = \dfrac{U^2}{P}$", r"$I = \dfrac{U}{R}$", r"$U \times I$"],
                                     [r"$400$ W", r"$132\ \Omega$", r"$1{,}7$ A", r"$\approx 400$ W"],
                                     [r"$1\,200$ W", r"$44\ \Omega$", r"$5{,}2$ A", r"$\approx 1\,200$ W"]],
                                    {(2, 2), (1, 3), (2, 3)})
                            + notes(-0.1, -2.75, [(r"puissance $\times 3$ : résistance $\div 3$", LV),
                                                  ("le programme n’affiche aucune énergie", "legG")], pas=0.45))


# ====================================================================== épreuve : un robot tondeuse
def circuit_tondeuse(cor=False):
    s = "\\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (-0.75,-1.25) rectangle (0.75,1.35);\n"
    s += noeud(-0.82, 0.05, "batterie\\\\(modèle)", "legG", "east")
    s += "\\node[legR,anchor=south east] at (-0.12,0.26) {$+$};\n"
    s += "\\draw[fil] (0,1.7) -- (0,0.95) (0,0.35) -- (0,0.32) (0,-0.32) -- (0,-1.6);\n"
    s += "\\draw[fil,fill=white] (-0.12,0.35) rectangle (0.12,0.95);\n" + noeud(0.17, 0.65, "$r$", "leg", "west")
    s += "\\draw[fil,fill=white] (0,0) circle (0.32);\n\\draw[fil] (0,-0.32) -- (0,0.32);\n" + noeud(0.37, 0, "$E$", "leg", "west")
    s += "\\draw[fil] (0,1.7) -- (2.8,1.7) -- (2.8,0.28) (2.8,-0.28) -- (2.8,-1.6) -- (0,-1.6);\n"
    s += C.moteur(2.8, 0) + noeud(3.14, 0, "moteur\\\\de la lame", "leg", "west")
    s += f"\\draw[{NV},line width=1.0pt,-{{Stealth[length=2mm]}}] (1.25,1.7) -- (1.55,1.7);\n" + noeud(1.4, 1.58, "$I$", "legN", "north")
    if cor:
        s += f"\\draw[{NV},line width=1.0pt,-{{Stealth[length=2mm]}}] (1.55,-1.6) -- (1.25,-1.6);\n" + noeud(1.4, -1.48, "$I$", "legN", "south")
        s += fl(1.95, 1.98, 0.85, 1.98, VD, "vecf") + noeud(1.4, 2.06, "électrons", "legV", "south")
        s += fl(0.85, -1.88, 1.95, -1.88, VD, "vecf") + noeud(1.4, -1.96, "électrons", "legV", "north")
    return s


FIGURES["ex_enonce"] = fig(circuit_tondeuse() + notes(-0.8, -1.85, [(r"$E = 24$ V ; $r = 0{,}25\ \Omega$ ; capacité $5{,}0$ Ah", "legG"),
                                                                      (r"$I = 8{,}0$ A pendant la tonte", "legG")], pas=0.45))
FIGURES["x1_corrige"] = fig(circuit_tondeuse(cor=True) + notes(-0.8, -2.55, [("cuivre : électrons libres ;", LV),
                                                                               (r"ils vont de $-$ vers $+$ à l’extérieur", LV),
                                                                               (r"$I$ (bleu) : de $+$ vers $-$ à l’extérieur", "legN")], pas=0.45))

FIGURES["x2_corrige"] = fig(pile([(r"$5{,}0$ Ah : $5{,}0$ A pendant $3\,600$ s", False),
                                  (r"$Q = 5{,}0 \times 3\,600 = 18\,000$ C", False),
                                  (r"$Q = 1{,}8 \times 10^{4}$ C", True)], 5.2))

X3 = {"E": 24.0, "r": 0.25, "I": 8.0, "k": 0.125}
X3["U"] = X3["E"] - X3["r"] * X3["I"]
POINTS["x3"] = X3


def x3():
    k = X3["k"]
    hU, hE = X3["U"] * k, X3["E"] * k
    s = f"\\filldraw[fill=otGreen!30,draw={VD},line width=0.6pt] (0,0) rectangle (1.0,{f(hU)});\n"
    s += f"\\filldraw[fill=otOrange!35,draw=otOrange!80!black,line width=0.6pt] (0,{f(hU)}) rectangle (1.0,{f(hE)});\n"
    s += cote_v(-0.3, 0, hE, "otMuted") + noeud(-0.38, hE / 2, "$E = 24$ V", "leg", "east")
    s += noeud(1.12, hU / 2, "$U = 22$ V : aux bornes,\\\\reçue par le moteur", "legV", "west")
    s += f"\\draw[otOrange!80!black,line width=0.5pt] (1.0,{f((hU + hE) / 2)}) -- (1.35,{f(hE + 0.35)});\n"
    s += noeud(1.38, hE + 0.35, "$r I = 0{,}25 \\times 8{,}0 = 2{,}0$ V : perdue", "legO", "west")
    s += notes(-1.9, -0.25, [(r"$U = E - r I = 24 - 2{,}0 = 22$ V", LV), (r"échelle : 1 cm pour $8$ V", "legG")], pas=0.48)
    return s


FIGURES["x3_corrige"] = fig(x3())

FIGURES["x4_corrige"] = fig(pile([(r"$P = U \times I$, avec $U = 22$ V aux bornes", False),
                                  (r"$P = 22 \times 8{,}0 = 176$ W", True)], 5.6,
                                 lignes=[(r"$E I = 192$ W : puissance convertie, pas reçue", "legG")]))

FIGURES["x5_corrige"] = fig(pile([(r"$\Delta t = \dfrac{5{,}0\ \mathrm{Ah}}{8{,}0\ \mathrm{A}} = 0{,}625$ h ($37{,}5$ min)", False, 0.95),
                                  (r"$\mathcal{E} = P \times \Delta t = 176 \times 0{,}625$", False),
                                  (r"$\mathcal{E} = 110$ Wh", True)], 5.4))

X6 = {"EI": 192.0, "UI": 176.0, "rI2": 16.0, "k": 0.0125}
POINTS["x6"] = X6
FIGURES["x6_corrige"] = C.bandes(X6["EI"], X6["UI"], "convertie :\\\\$E I = 192$ W", "fournie au moteur :\\\\$U I = 176$ W",
                                 "effet Joule dans la batterie :\\\\$r I^2 = 16$ W (et $64$ W à $16$ A)", X6["k"])

X7 = {"EI": 192.0, "UI": 176.0, "Pm": 132.0}
POINTS["x7"] = X7
FIGURES["x7_corrige"] = fig(noeud(0.8, 0.55, "$E I = 192$ W", "legN", "south")
                            + chaine_boites([(0.8, 1.6, "batterie"), (3.6, 1.6, "moteur"), (6.4, 1.6, "lame")],
                                            [(0, 1, "$176$ W", "legN"), (1, 2, "$132$ W", LV)],
                                            [(0, "$16$ W\\\\(chaleur)"), (1, "$44$ W\\\\(chaleur)")])
                            + notes(-0.1, -2.0, [(r"$\eta = \dfrac{132}{192} \approx 0{,}69$ : $69\ \%$", LV),
                                                  (r"$= 0{,}92$ (batterie) $\times\ 0{,}75$ (moteur)", "legG")], pas=0.7))

FIGURES["x8_corrige"] = fig(pile([(r"$E_r = \dfrac{E_{bat}}{\eta} = \dfrac{0{,}12}{0{,}80} = 0{,}15$ kWh", False, 0.95),
                                  (r"pertes : $0{,}15 - 0{,}12 = 0{,}03$ kWh", False),
                                  (r"$c = 0{,}15 \times 0{,}20 \times 120 = 3{,}6$ euros", True)], 5.8,
                                 lignes=[("par recharge : 0,15 kWh pris au réseau ;", "legG"), ("par an : 3,60 euros", LV)]))
