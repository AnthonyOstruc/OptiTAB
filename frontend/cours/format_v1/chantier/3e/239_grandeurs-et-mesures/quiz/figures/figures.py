# -*- coding: utf-8 -*-
r"""Figures du quiz « Grandeurs et mesures » (3e, notion 239).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : solides en perspective cavalière (fuyantes
0,55 ; 0,4), arêtes cachées en pointillés, hauteurs et rayons en tirets orange, cotes grises ; chaînes de
conversion (boîtes reliées par des flèches), cases (durées, débits, achats), tableaux, graphique hauteur-durée ;
vert foncé = éléments de réponse (corrigés seulement). Tous les solides sont à l'échelle (u cm par cm).
Une figure d'énoncé (b1) : la boîte en prisme droit, sans vert.
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig239_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE = _cours._f, _cours.PETIT, _cours.ORANGE
pave, cylindre, cone, boule, _cube_unite, _cases, _route = (_cours.pave, _cours.cylindre, _cours.cone, _cours.boule,
                                                              _cours._cube_unite, _cours._cases, _cours._route)

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  flM/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
}
"""

V = "otGreenDark"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


def pile(etapes, ops=None, dy=1.2, x=0.0):
    """Calcul en colonne : boîtes reliées par des flèches, la dernière en vert ; opérations en orange à droite."""
    s = []
    for i, e in enumerate(etapes):
        c = V if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flM] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .25), f(-dy * i - dy / 2), ops[i]))
    return s


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes sur la ligne de base ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[anchor=base,text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2 - .1), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def P(p):
    return "(%s,%s)" % (f(p[0]), f(p[1]))


# ====================================================================== solides
def prisme(u, corrige):
    """Prisme droit à base triangulaire (base 6 cm, hauteur 4 cm, longueur 15 cm), triangle de face, longueur en fuyante.
    Le côté gauche du triangle (pente 4/3) est plus raide que la fuyante (pente 0,4/0,55) : la face de gauche, le
    fond et le triangle arrière sont cachés ; arêtes cachées AA', A'B', A'C'."""
    b, ht, L = 6 * u, 4 * u, 15 * u
    dx, dy = .55 * L, .4 * L
    A, B, C = (0, 0), (b, 0), (b / 2, ht)
    A2, B2, C2 = (dx, dy), (b + dx, dy), (b / 2 + dx, ht + dy)
    fond = "otGreen!30" if corrige else "otSky"
    s = [r"\fill[otSky!60] %s -- %s -- %s -- %s -- cycle;" % (P(B), P(B2), P(C2), P(C)),
         r"\fill[%s] %s -- %s -- %s -- cycle;" % (fond, P(A), P(B), P(C)),
         r"\draw[cache] %s -- %s -- %s %s -- %s;" % (P(A), P(A2), P(B2), P(A2), P(C2)),
         r"\draw[hauteur] %s -- (%s,0);" % (P(C), f(b / 2)),
         r"\draw[otOrange!85!black,line width=.5pt] (%s,0) -- (%s,.13) -- (%s,.13);" % (f(b / 2 + .13), f(b / 2 + .13), f(b / 2)),
         r"\draw[solide] %s -- %s -- %s -- cycle %s -- %s -- %s -- %s;" % (P(A), P(B), P(C), P(B), P(B2), P(C2), P(C)),
         # cotes : base, hauteur du triangle (à gauche, avec un repère pointillé), longueur (le long de la fuyante)
         r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(b),
         r"\node[anchor=north,text=otInk] at (%s,-.36) {$6$ cm};" % f(b / 2),
         r"\draw[otMuted,line width=.4pt,dash pattern=on 1.5pt off 1.5pt] (-.42,%s) -- (%s,%s);" % (f(ht), f(b / 2 - .08), f(ht)),
         r"\draw[cote] (-.3,0) -- (-.3,%s);" % f(ht),
         r"\node[anchor=east,text=otInk] at (-.36,%s) {$4$ cm};" % f(ht / 2),
         r"\draw[cote] (%s,-.12) -- (%s,%s);" % (f(b + .3), f(b + dx + .3), f(dy - .12)),
         r"\node[anchor=north west,text=otInk] at (%s,%s) {$15$ cm};" % (f(b + dx / 2 + .38), f(dy / 2 - .12))]
    return s


FIGURES["b1_enonce"] = tz(prisme(.34, False))
FIGURES["b1_corrige"] = tz(
    prisme(.34, True),
    notes(-1.0, -1.0, [(r"base : $\mathcal{B} = \dfrac{6 \times 4}{2} = 12$ cm²", "noteV"),
                       (r"$V = \mathcal{B} \times h = 12 \times 15 = 180$ cm³", "noteV")], dy=.8))
DONNEES["b1"] = {"base": 6, "hauteur_triangle": 4, "longueur": 15, "aire_base": 12, "volume": 180}


def cubes27():
    a = .5
    s = []
    _cube_unite(s, 0, 0, 0, a, 0)
    s.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.15) {arête $1$\\volume $1$};" % f(a / 2 + .1))
    ox = 1.6
    for z in (2, 1, 0):
        for y in (0, 1, 2):
            for x in (0, 1, 2):
                _cube_unite(s, x, y, z, a, ox, "otGreen!35" if (x, y, z) != (0, 0, 0) else "otSky")
    s.append(r"\node[anchor=north,text=otInk,align=center] at (%s,-.15) {arête $3$\\volume $3^3 = 27$};" % f(ox + 1.5 * a + .2))
    s += notes(3.85, 1.45, [(r"longueurs $\times 3$", "noteN"), (r"aires $\times 3^2 = 9$", "noteO"), (r"volumes $\times 3^3 = 27$", "noteV")])
    return s


FIGURES["b2_corrige"] = tz(cubes27())
DONNEES["b2"] = {"k": 3, "cubes": 27}

FIGURES["b3_corrige"] = tz(
    boule(1.2, 1.2, r"$6$ cm"),
    notes(2.75, 1.75, [(r"$V = \dfrac{4}{3}\pi \times 6^3$", "noteV"), (r"$V = 288\pi \approx 905$ cm³", "noteV")], dy=1.0))
DONNEES["b3"] = {"rayon": 6, "u": .2}

FIGURES["b4_corrige"] = tz(
    cylindre(1.2, 1.2, 2.24, vert(r"$r = 15$ cm"), r"$28$ cm"),
    [r"\draw[cote] (0,%s) -- (2.4,%s);" % (f(-.384 - .3), f(-.384 - .3)),
     r"\node[anchor=north,text=otInk] at (1.2,%s) {diamètre $30$ cm};" % f(-.384 - .36)],
    notes(-.1, -1.3, [(r"$\mathcal{B} = \pi \times 15^2 = 225\pi$ cm²", "noteV"), (r"$V = 225\pi \times 28 = 6\,300\pi$ cm³", "noteV"),
                      (r"$V \approx 19\,792$ cm³ $\approx 19{,}8$ L", "noteV")], dy=.55))
DONNEES["b4"] = {"r": 15, "h": 28, "u": .08}


def b5_tableau():
    s, y = tableau((.8, 2.5, 4.3, 5.75), 6.35, ["", "départ", "agrandi", "facteur"],
                   [["longueurs", r"$2 \times 3 \times 5$", r"$8 \times 12 \times 20$", r"$\times 4$"],
                    ["face", r"$6$", r"$96$", r"$\times 4^2$"],
                    ["volume", r"$30$", r"$1\,920$", r"$\times 4^3$"]],
                   [.62, .62, .62],
                   [["otInk", "otInk", V, "otNavy"], ["otInk", "otInk", V, ORANGE], ["otInk", "otInk", V, V]])
    s += notes(0, y - .15, [(r"en cm, cm² et cm³ ; $4^2 = 16$ et $4^3 = 64$", "noteG")])
    return s


FIGURES["b5_corrige"] = tz(b5_tableau())
DONNEES["b5"] = {"dims": (2, 3, 5), "k": 4, "face": (6, 96), "volume": (30, 1920)}

# ====================================================================== quiz 1 : conversions
FIGURES["a1_corrige"] = tz(pile([r"$4{,}6$ m²", r"$460$ dm²", r"$46\,000$ cm²"], [r"$\times 100$", r"$\times 100$"]),
                           notes(-1.2, -3.0, [(r"des m² aux cm² : $\times 100 \times 100 = \times 10\,000$", "noteV")]))
DONNEES["a1"] = {"valeurs": ("4.6", "460", "46000")}

FIGURES["a2_corrige"] = tz(_cases(10, .6, [""] * 10, ["otGreen!40"] * 6 + ["white"] * 4,
                                  haut=(0, 10, r"$1$ h $= 60$ min : $10$ parts de $6$ min", "otNavy"),
                                  bas=[(0, 6, r"$36$ min $= 6 \times 6$ min $= 0{,}6$ h", V)]),
                           notes(0, -1.05, [(r"$2$ h $36$ min $= 2{,}6$ h, et non $2{,}36$ h", "noteV")]))
DONNEES["a2"] = {"parts": 10, "vertes": 6}

FIGURES["a3_corrige"] = tz(pile([r"$0{,}014$ m³", r"$14$ dm³ $= 14$ L", r"$1\,400$ cL", r"$56$ flacons"],
                                [r"$\times 1\,000$", r"$\times 100$", r"$\div 25$"]))
DONNEES["a3"] = {"valeurs": ("0.014", "14", "1400", "56"), "flacon": 25}


def a4_tableau():
    s, y = tableau((1.0, 3.0), 4.0, ["quantité", "égale à"],
                   [[r"$0{,}38$ dm³", vert(r"$0{,}38$ L")], [r"$38$ cm³", vert(r"$38$ mL")],
                    [r"$0{,}38$ m³", vert(r"$380$ L")], [r"$380$ kg", vert(r"$0{,}38$ t")]],
                   [.6] * 4, [["otInk", V]] * 4)
    s += notes(4.3, -.45, [(r"$1$ dm³ $= 1$ L", "noteN"), (r"$1$ cm³ $= 1$ mL", "noteN"), (r"$1$ m³ $= 1\,000$ L", "noteN"),
                           (r"$1$ t $= 1\,000$ kg", "noteN")], dy=.6)
    return s


FIGURES["a4_corrige"] = tz(a4_tableau())


def a5_aires():
    unites = ["m²", "dm²", "cm²"]
    cw, hh = 1.6, .7
    W = len(unites) * cw
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(hh)),
         r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(-hh), f(W), f(hh)),
         r"\draw[otNavy,line width=.6pt] (0,0) -- (%s,0);" % f(W)]
    for i, u in enumerate(unites):
        x = i * cw
        if i:
            s.append(r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x), f(-hh), f(x), f(hh)))
        s.append(r"\draw[otRule,line width=.5pt] (%s,%s) -- (%s,0);" % (f(x + cw / 2), f(-hh), f(x + cw / 2)))
        s.append(r"\node[text=otNavy,font=\otMedium\small] at (%s,%s) {%s};" % (f(x + cw / 2), f(hh / 2), u))
    # 3 200 cm² : chiffres 3 2 | 0 0 dans dm² et cm² ; 0, dans la colonne des unités de m²
    for k, c, col in ((1, "0{,}", V), (2, "3", "otInk"), (3, "2", "otInk"), (4, "0", "otInk"), (5, "0", "otInk")):
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (col, f(k * cw / 2 + cw / 4), f(-hh / 2), c))
    s += notes(0, -hh - .15, [(r"deux colonnes par unité d'aire :", "noteN"),
                              (r"$3\,200$ cm² $= 32$ dm² $= 0{,}32$ m²", "noteV"), (r"(et non $32$ m²)", "noteV")])
    return s


FIGURES["a5_corrige"] = tz(a5_aires())
DONNEES["a5"] = {"chiffres": "0,3200"}

# ====================================================================== quiz 3 : grandeurs composées
FIGURES["c1_corrige"] = tz(_route(6.0, r"durée : $1$ h $40$ min $= \dfrac{5}{3}$ h", r"$55$ km", None, None),
                           notes(.2, -.85, [(r"$v = \dfrac{d}{t} = 55 \div \dfrac{5}{3} = 55 \times \dfrac{3}{5}$", "noteV"),
                                            (r"$v = 33$ km/h", "noteV")], dy=.85))
DONNEES["c1"] = {"d": 55, "t": "5/3", "v": 33}

FIGURES["c2_corrige"] = tz(
    r"\filldraw[fill=otGreen!30,draw=otNavy,line width=.9pt] (0,0) rectangle (4.2,1.8);",
    r"\node[text=otGreenDark,align=center] at (2.1,.9) {$E = P \times t$\\$E = 3 \times 1{,}4 = 4{,}2$ kWh};",
    r"\draw[cote] (0,-.3) -- (4.2,-.3);", r"\node[anchor=north,text=otInk] at (2.1,-.36) {$t = 1$ h $24$ min $= 1{,}4$ h};",
    r"\draw[cote] (-.3,0) -- (-.3,1.8);", r"\node[anchor=east,text=otInk] at (-.36,.9) {$P = 3$ kW};")
DONNEES["c2"] = {"P": 3, "t": "1.4", "largeur": 4.2, "hauteur": 1.8}

FIGURES["c3_corrige"] = tz(_cases(20, .3, [""] * 20, ["otGreen!45"] + ["otSky"] * 19,
                                  haut=(0, 20, r"$0{,}32$ m³ $= 320$ L", "otNavy")),
                           notes(0, -.45, [(r"en $1$ min : $16$ L (une case)", "noteV"),
                                           (r"$320 \div 16 = 20$ cases : $t = 20$ min", "noteV")]))
DONNEES["c3"] = {"cases": 20, "L": 320, "debit": 16}

FIGURES["c4_corrige"] = tz(
    pave(0, 3.2, .8, 2.0, r"$80$ cm $= 0{,}8$ m", r"$50$ cm", r"$20$ cm"),
    notes(-.9, -.95, [(r"en mètres : $0{,}8$ ; $0{,}5$ ; $0{,}2$", "noteN"),
                      (r"$V = 0{,}8 \times 0{,}5 \times 0{,}2 = 0{,}08$ m³", "noteV"),
                      (r"$m = 2\,300 \times 0{,}08 = 184$ kg", "noteV")]))
DONNEES["c4"] = {"dims_cm": (80, 50, 20), "u": .04, "rho": 2300, "V": "0.08", "m": 184}


def carrelage():
    w, n = .32, 19
    s = _cases(n, w, [""] * n, ["otSky"] * 18 + ["otGreen!45"],
               bas=[(0, 18, r"$18$ paquets : $22{,}5$ m²", ORANGE)])
    x23 = 23 / 1.25 * w
    s += [r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.72) -- (%s,.72);" % f(x23),
          r"\node[anchor=south,text=otNavy] at (%s,.95) {$23$ m² à carreler};" % f(x23 / 2),
          r"\draw[otNavy,line width=.9pt,dash pattern=on 2.5pt off 1.5pt] (%s,-.05) -- (%s,.65);" % (f(x23), f(x23))]
    s += notes(0, -1.0, [(r"$23 \div 1{,}25 = 18{,}4$ : $18$ paquets ne suffisent pas", "noteN"),
                         (r"on arrondit au-dessus : $19$ paquets ($23{,}75$ m²)", "noteV")])
    return s


FIGURES["c5_corrige"] = tz(carrelage())
DONNEES["c5"] = {"paquets": 19, "aire_paquet": "1.25", "aire": 23}

# ====================================================================== épreuve : l'atelier de bougies
U = .2   # échelle des bougies : 0,2 cm sur la figure pour 1 cm

FIGURES["x1_corrige"] = tz(pile([r"$0{,}036$ m³", r"$36$ dm³", r"$36$ L"], [r"$\times 1\,000$", r"$1$ dm³ $= 1$ L"]))
DONNEES["x1"] = {"valeurs": ("0.036", "36", "36")}

FIGURES["x2_corrige"] = tz(
    cylindre(4 * U, 4 * U, 15 * U, r"$4$ cm", r"$15$ cm", "colonne"),
    notes(3.2, 2.4, [(r"$V = \pi r^2 h$", "noteV"), (r"$V = \pi \times 4^2 \times 15$", "noteV"),
                      (r"$V = 240\pi$ cm³", "noteV"), (r"$V \approx 754$ cm³", "noteV")], dy=.55))
DONNEES["x2"] = {"r": 4, "h": 15, "u": U}

FIGURES["x3_corrige"] = tz(
    cone(3 * U, 3 * U, 14 * U, r"$3$ cm", r"$14$ cm", "pointe", dehors=True),
    notes(3.65, 2.75, [(r"$V = \dfrac{\pi r^2 h}{3}$", "noteV"), (r"$V = \dfrac{\pi \times 3^2 \times 14}{3}$", "noteV"),
                     (r"$V = 42\pi \approx 132$ cm³", "noteV")], dy=1.0))
DONNEES["x3"] = {"r": 3, "h": 14, "u": U}

FIGURES["x4_corrige"] = tz(pile([r"$V = 240\pi$ cm³", r"$m = 0{,}9 \times 240\pi$", r"$m = 216\pi \approx 679$ g"],
                                [r"$m = \rho \times V$", ""]),
                           notes(-1.6, -3.0, [(r"$1$ cm³ de cire : $0{,}9$ g", "noteG")]))
DONNEES["x4"] = {"rho": "0.9"}

U5 = .18
FIGURES["x5_corrige"] = tz(
    cylindre(4 * U5, 4 * U5, 15 * U5, r"$4$ cm", r"$15$ cm", "colonne"),
    cylindre(3.55, 2 * U5, 7.5 * U5, r"$2$ cm", r"$7{,}5$ cm", "mini"),
    notes(-.1, -.5, [(r"rapport $k = \dfrac{1}{2}$ : volumes $\times \dfrac{1}{8}$", "noteV"),
                     (r"$240\pi \times \dfrac{1}{8} = 30\pi \approx 94$ cm³", "noteV")], dy=.75))
DONNEES["x5"] = {"grand": (4, 15), "petit": (2, 7.5), "u": U5}

FIGURES["x6_corrige"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, gm, width=4.6cm, height=4.3cm, xmin=0, xmax=56, ymin=0, ymax=17,
  xtick={10,20,30,40,50}, ytick={3,6,9,12,15}, xlabel={durée (h)}, ylabel={hauteur (cm)}]
  \addplot[courbe, domain=0:50] {15-0.3*x};
  \draw[guide] (axis cs:30,0) -- (axis cs:30,6) -- (axis cs:0,6);
  \fill[otGreenDark] (axis cs:30,6) circle (2.1pt);
  \fill[otGreenDark] (axis cs:50,0) circle (2.1pt);
\end{axis}
\node[noteV] at ([xshift=-.2cm,yshift=-.75cm]current axis.south west) {après $30$ h : $15 - 30 \times 0{,}3 = 6$ cm\\bougie finie après $15 \div 0{,}3 = 50$ h};
\end{tikzpicture}"""
DONNEES["x6"] = {"h0": 15, "baisse": "0.3", "points": ((30, 6), (50, 0))}


def remplissage():
    w, n = .3, 19
    s = _cases(n, w, [""] * n, ["otGreen!45"] * 18 + ["white"],
               haut=(0, 19, r"$14$ L $= 14\,000$ cm³", "otNavy"),
               bas=[(0, 18, r"$18$ bougies pleines", V)])
    s += [r"\fill[otOrange!40] (%s,.03) rectangle (%s,.57);" % (f(18 * w + .02), f(18 * w + .57 * w)),
          r"\draw[otNavy,line width=.6pt] (%s,0) rectangle (%s,.6);" % (f(18 * w), f(19 * w))]
    s += notes(0, -1.0, [(r"une case : une bougie de $754$ cm³", "noteN"), (r"$14\,000 \div 754 \approx 18{,}57$", "noteN"),
                         (r"la $19^{\text{e}}$ n'est remplie qu'à $57\ \%$", "noteO")])
    return s


FIGURES["x7_corrige"] = tz(remplissage())
DONNEES["x7"] = {"cases": 19, "pleines": 18, "reste": "0.57"}


def sacs():
    w = .85
    s = _cases(7, w, [r"$5$ kg"] * 7, ["otSky"] * 7, haut=(0, 7, r"$7$ sacs $= 35$ kg", V))
    L = 33.93 / 5 * w
    s += [r"\filldraw[fill=otOrange!35,draw=%s,line width=.6pt] (0,-.62) rectangle (%s,-.2);" % (ORANGE, f(L)),
          r"\node[text=otInk] at (%s,-.41) {cire nécessaire : $33{,}9$ kg};" % f(L / 2)]
    s += notes(0, -.85, [(r"$50 \times 216\pi \approx 33\,929$ g $\approx 33{,}9$ kg", "noteN"),
                         (r"$6$ sacs $= 30$ kg : pas assez ; il faut $7$ sacs", "noteV")])
    return s


FIGURES["x8_corrige"] = tz(sacs())
DONNEES["x8"] = {"sacs": 7, "kg": 5, "besoin": "33.93"}
