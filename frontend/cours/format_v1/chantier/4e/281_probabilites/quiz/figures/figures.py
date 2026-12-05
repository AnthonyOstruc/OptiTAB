# -*- coding: utf-8 -*-
r"""Figures du quiz « Probabilités » (4e, notion 281).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : situation en bleu marine et en couleurs, issues
favorables des corrigés entourées de vert (les autres estompées), pièges en orange. Boîte de 20 jetons, tickets,
bocal de billes, roues, dé, bandes de probabilité, arbres. Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig281_cours", _dir / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
boule, bocal, roue, faces, arbre, N = _cours.boule, _cours.bocal, _cours.roue, _cours.faces, _cours.arbre, _cours.N
_bande, _cases, _ajoute = _cours._bande, _cours._cases, _cours._ajoute
VERT, ORANGE = "otGreenDark", "otOrange!85!black"

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\definecolor{otGold}{HTML}{D9A21B}
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,text height=1.6ex,text depth=.3ex,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
  tk/.style={draw=otNavy,line width=.7pt,rounded corners=1.5pt,minimum width=.62cm,minimum height=.5cm,inner sep=0pt,font=\fontsize{9.5}{11}\selectfont},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out.extend(c)
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round]", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), entete_col=False):
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif i == 0 or (entete_col and j == 0):
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-h * len(lignes))))
    return "\n".join(s), xs[-1], -h * len(lignes)


# ================================================================== épreuve : la boîte de 20 jetons
DONNEES["jetons"] = [("jaune", 9), ("bleue", 6), ("rouge", 4), ("doré", 1)]
NOMS = {"jaune": "jaunes", "bleue": "bleus", "rouge": "rouges", "doré": "doré"}
_S = .52


def jeton(x, y, c, etat):
    if c != "doré":
        return boule(x, y, c, etat=etat)
    op = ",opacity=0.28" if etat == "pale" else ""
    L = [r"\filldraw[fill=otGold,draw=otGold!70!black,line width=0.5pt%s] (%s,%s) circle (0.2);" % (op, f(x), f(y)),
         r"\node[text=white,font=\small,inner sep=0pt%s] at (%s,%s) {$\star$};" % (op, f(x), f(y))]
    if etat == "favorable":
        L.append(r"\draw[otGreenDark,line width=1.5pt] (%s,%s) circle (0.26);" % (f(x), f(y)))
    return L


def boite(favorables=(), tous=False, legende=True, notes_=()):
    seq = [c for c, n in DONNEES["jetons"] for _ in range(n)]
    cols = 5
    W = cols * _S / 2 + .22
    rows = (len(seq) + cols - 1) // cols
    H = .1 + rows * _S + .3
    L = [bocal(W, H)]
    for k, c in enumerate(seq):
        i, j = divmod(k, cols)
        x, y = (j - (cols - 1) / 2) * _S, .36 + i * _S
        etat = "favorable" if (tous or c in favorables) else ("pale" if favorables else "normal")
        L += jeton(x, y, c, etat)
    if legende:
        y = H - .2
        for c, n in DONNEES["jetons"]:
            v = tous or c in favorables
            L += jeton(W + .45, y, c, "normal")
            L.append(r"\node[cel,anchor=west%s] at (%s,%s) {$%d$ %s};" % (",text=otGreenDark" if v else "", f(W + .75), f(y), n, NOMS[c]))
            y -= .55
    if notes_:
        L.append(notes(-W, -.25, notes_))
    return tz(L)


FIGURES["x_contexte"] = boite()
FIGURES["x1_corrige"] = boite(tous=True, notes_=[(r"les $20$ jetons réalisent l'événement : certain", "noteV"),
                                                 (r"aucun jeton vert : « vert » est impossible", "noteN")])
FIGURES["x2_corrige"] = boite(("rouge",), notes_=[(r"$4$ jetons rouges : $4$ issues favorables", "noteV")])
FIGURES["x3_corrige"] = boite(("jaune",), notes_=[(r"$9$ jetons jaunes sur $20$ : $P = \dfrac{9}{20}$", "noteV")])
FIGURES["x4_corrige"] = boite(("rouge", "doré"), notes_=[(r"$4 + 1 = 5$ jetons sur $20$", "noteN"),
                                                        (r"$P = \dfrac{5}{20} = \dfrac{1}{4} = 0{,}25$", "noteV")])

_L = 6.4
FIGURES["x5_corrige"] = tz(
    r"\draw[fill=otOrange!35,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,.55);" % f(_L / 20),
    r"\draw[fill=otGreen!40,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.55);" % (f(_L / 20), f(_L)),
    r"\node[cel] at (%s,.275) {pas doré : $19$ jetons sur $20$};" % f(_L * 10.5 / 20),
    r"\draw[otOrange!85!black,line width=.7pt] (%s,-.05) -- (%s,-.4);" % (f(_L / 40), f(_L / 40)),
    r"\node[cel,text=otOrange!85!black,anchor=north west] at (-.05,-.42) {doré : $\dfrac{1}{20} = 0{,}05$};",
    r"\draw[otMuted,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] (0,.65) -- (%s,.65);" % f(_L),
    r"\node[cel,anchor=south] at (%s,.9) {les $20$ jetons : probabilité totale $1$};" % f(_L / 2),
    notes(-.05, -1.35, [(r"$P(\text{pas doré}) = 1 - 0{,}05 = 0{,}95$", "noteV")]))

_U = 60.0   # cm par unité de probabilité (0 → 0,1 sur 6 cm)
_ax6 = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % f(.105 * _U)]
for k in range(0, 11, 2):
    x = k / 100 * _U
    _ax6.append(r"\draw[otMuted,line width=.6pt] (%s,-.07) -- (%s,.07);" % (f(x), f(x)))
    _ax6.append(r"\node[grad,anchor=north] at (%s,-.12) {$%s$};" % (f(x), ("0" if k == 0 else "0{,}%02d" % k).replace("0{,}10", "0{,}1")))
_ax6 += [
    r"\fill[otNavy] (%s,0) circle (2.6pt);" % f(.05 * _U),
    r"\draw[otNavy,line width=.6pt] (%s,.1) -- (%s,1.05);" % (f(.05 * _U), f(.05 * _U)),
    r"\node[cel,text=otNavy,anchor=south east] at (%s,1.05) {probabilité $0{,}05$};" % f(.05 * _U + .05),
    r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % f(.055 * _U),
    r"\draw[otGreenDark,line width=.6pt] (%s,.1) -- (%s,.55);" % (f(.055 * _U), f(.055 * _U)),
    r"\node[cel,text=otGreenDark,anchor=south west] at (%s,.55) {fréquence $0{,}055$};" % f(.055 * _U - .05),
]
FIGURES["x6_corrige"] = tz(_ax6, notes(-.1, -.65, [(r"$22 \div 400 = 0{,}055$ : écart de $0{,}005$ seulement", "noteV"),
                                                  (r"la probabilité reste $\dfrac{1}{20} = 0{,}05$", "noteN")], dy=.6))

_b7 = []
for i, t in enumerate(("11", "12", "13")):
    x = i * 2.15
    _b7 += [r"\draw[otNavy,line width=.8pt,rounded corners=2pt,fill=otSky!60] (%s,0) rectangle (%s,1.0);" % (f(x), f(x + 1.75)),
            r"\node[cel] at (%s,.7) {tirage $%s$};" % (f(x + .875), t),
            r"\node[cel,text=otGreenDark] at (%s,.3) {doré : $0{,}05$};" % f(x + .875)]
    if i < 2:
        _b7.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (%s,.5) -- (%s,.5);" % (f(x + 1.8), f(x + 2.1)))
FIGURES["x7_corrige"] = tz(_b7, notes(-.05, -.15, [(r"même boîte, même chance à chaque tirage", "noteN"),
                                                  (r"beaucoup de tirages : fréquence proche de $0{,}05$", "noteV")]))


def _roue2(verts=()):
    return [N(a, *[N(b, vert=(a + b) in verts, droite=f"${a}{b}$") for b in "ELS"]) for a in "ELS"]


FIGURES["x8_corrige"] = _ajoute(
    arbre(_roue2({"EE", "LL", "SS"}), "corrige", Lx=1.8, dy=.5, ecarts={1: .2},
          titres=[r"1\textsuperscript{er} tour", r"2\textsuperscript{e} tour"]),
    notes(-.3, -4.75, [(r"E : étoile, L : lune, S : soleil", "noteN"),
                       (r"$3$ chemins gagnants sur $9$ : $\dfrac{3}{9} = \dfrac{1}{3}$", "noteV")]))

# ================================================================== quiz 1 : vocabulaire et probabilité


def tickets(verts=(), oranges=()):
    L = []
    for k in range(1, 16):
        i, j = divmod(k - 1, 8)
        x, y = j * .78, -i * .7
        st = "tk,fill=otGreen!25,draw=otGreenDark,text=otGreenDark" if k in verts else (
            "tk,fill=otOrange!20,text=otInk" if k in oranges else "tk,fill=white,text=otInk")
        L.append(r"\node[%s] at (%s,%s) {%d};" % (st, f(x), f(y), k))
    return L


FIGURES["a1_corrige"] = tz(tickets(oranges=(7, 14)),
                           notes(-.35, -1.15, [(r"« supérieur à $15$ » : aucun ticket, impossible", "noteV"),
                                               (r"multiples de $7$ : $7$ et $14$, possible", "noteO"),
                                               (r"inférieur à $16$ : tous les tickets, certain", "noteN")]))
FIGURES["a2_corrige"] = tz(tickets(verts=(5, 10, 15)),
                           notes(-.35, -1.15, [(r"multiples de $5$ : $5$, $10$ et $15$", "noteV"),
                                               (r"$20$ dépasse $15$", "noteN")]))

DONNEES["billes"] = [("bleue", 6), ("rouge", 4), ("blanche", 2)]
_seq = [c for c, n in DONNEES["billes"] for _ in range(n)]
_W3 = 4 * .56 / 2 + .22
_a3 = [bocal(_W3, .1 + 3 * .56 + .4)]
for k, c in enumerate(_seq):
    i, j = divmod(k, 4)
    _a3 += boule((j - 1.5) * .56, .36 + i * .56, c)
FIGURES["a3_corrige"] = tz(_a3, notes(_W3 + .35, 2.25, [(r"$12$ billes équiprobables", "noteN"),
                                                       (r"bleue : $\dfrac{6}{12} = \dfrac{1}{2}$", "noteV"),
                                                       (r"rouge : $\dfrac{4}{12} = \dfrac{1}{3}$", "noteV"),
                                                       (r"blanche : $\dfrac{2}{12} = \dfrac{1}{6}$", "noteV"),
                                                       (r"noire : $\dfrac{0}{12} = 0$", "noteV")], dy=.62))

DONNEES["roue_a4"] = [("rouge", 135), ("bleu", 90), ("jaune", 135)]
_FA4 = {"rouge": "otRed!25", "bleu": "otBlue!35", "jaune": "otYellow!55"}


def roue_a4(vert=False):
    sect = [{"angle": a, "fond": _FA4[c], "txt": r"$%d^\circ$" % a, "txt_ext": c,
             "col_ext": "otGreenDark" if (vert and c == "rouge") else "otNavy"} for c, a in DONNEES["roue_a4"]]
    return roue(sect, R=1.5, contour_vert=(1,) if vert else (), interieur=.58, exterieur=.85)


FIGURES["a4"] = roue_a4()
FIGURES["a4_corrige"] = _ajoute(roue_a4(True), notes(-2.1, -2.7, [(r"$P(\text{rouge}) = \dfrac{135}{360} = \dfrac{3}{8} = 0{,}375$", "noteV"),
                                                                  (r"contrôle : $135 + 90 + 135 = 360$", "noteN")], dy=.85))

_L5 = 6.0
_a5 = [r"\fill[otSky] (0,-0.09) rectangle (%s,0.09);" % f(_L5), r"\draw[otNavy,line width=0.8pt] (0,-0.09) rectangle (%s,0.09);" % f(_L5)]
for v, t in ((0, "0"), (.5, "0{,}5"), (1, "1")):
    _a5 += [r"\draw[otNavy,line width=.8pt] (%s,-.2) -- (%s,.2);" % (f(v * _L5), f(v * _L5)),
            r"\node[grad,anchor=north] at (%s,-.24) {$%s$};" % (f(v * _L5), t)]
_a5 += [r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(.2 * _L5), r"\node[cel,text=otNavy,anchor=south] at (%s,.22) {$0{,}2$};" % f(.2 * _L5 - .12),
        r"\fill[otGreenDark] (%s,0) circle (2.4pt);" % f(.25 * _L5), r"\node[cel,text=otGreenDark,anchor=south west] at (%s,.22) {$25\ \%% = 0{,}25$};" % f(.25 * _L5),
        r"\draw[otOrange!85!black,line width=.8pt,-{Stealth[length=2mm]}] (%s,.55) -- (%s,.55);" % (f(_L5 - .6), f(_L5 + .45)),
        r"\node[cel,text=otOrange!85!black,anchor=south east] at (%s,.62) {$1{,}2$ : hors de l'échelle};" % f(_L5 + .45)]
FIGURES["a5_corrige"] = tz(_a5, notes(-.1, -.65, [(r"une probabilité est entre $0$ et $1$", "noteN"),
                                                  (r"$P(C) = 1 - 0{,}5 - 0{,}3 = 0{,}2$", "noteV"),
                                                  (r"dé à $12$ faces : $\dfrac{1}{12}$ par face", "noteV")], dy=.6))

# ================================================================== quiz 2 : événement contraire
_b1 = []
for k in range(1, 11):
    x = (k - 1) * .7
    st = "tk,fill=otOrange!25,text=otInk" if k < 4 else "tk,fill=otGreen!25,draw=otGreenDark,text=otGreenDark"
    _b1.append(r"\node[%s] at (%s,0) {%d};" % (st, f(x), k))
_b1 += [r"\draw[otOrange!85!black,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (-.3,-.38) -- (%s,-.38);" % f(1.4 + .3),
        r"\node[cel,text=otOrange!85!black,anchor=north] at (.7,-.55) {inférieur à $4$};",
        r"\draw[otGreenDark,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,-.38) -- (%s,-.38);" % (f(2.1 - .3), f(6.3 + .3)),
        r"\node[cel,text=otGreenDark,anchor=north] at (4.2,-.55) {contraire : supérieur ou égal à $4$};"]
FIGURES["b1_corrige"] = tz(_b1, notes(-.3, -1.15, [(r"$3 + 7 = 10$ : toutes les issues, sans doublon", "noteN")]))

FIGURES["b2_corrige"] = _bande([(45, r"$A$ : $0{,}45$", "otSky"), (55, r"non $A$ : $0{,}55$", "otGreen!40")],
                               total=r"probabilité totale : $1$", bas=r"$P(\text{non } A) = 1 - 0{,}45 = 0{,}55$")

FIGURES["b3_corrige"] = _ajoute(_cases(28, 7, ["otOrange!45"] * 7 + ["otGreen!35"] * 21),
                                notes(3.3, -.05, [(r"$7$ à lunettes", "noteO"), (r"$21$ sans lunettes", "noteV"),
                                                  (r"$\dfrac{21}{28} = \dfrac{3}{4}$", "noteV"), (r"$= 1 - \dfrac{1}{4}$", "noteV")], dy=.5))

FIGURES["b4_corrige"] = _bande([(30, r"$30$", "otOrange!30"), (220, r"$220$ perdants", "otGreen!40")],
                               total=r"$250$ billets", bas=r"$P(\text{perdant}) = 1 - \dfrac{30}{250} = 1 - 0{,}12 = 0{,}88$")

FIGURES["b5_corrige"] = _ajoute(faces(verts=(1, 2)).replace(r"\begin{tikzpicture}[x=1cm,y=1cm]", r"\begin{tikzpicture}[x=.9cm,y=.9cm]"),
                                notes(-.05, -.6, [(r"« au moins $3$ » : $3$, $4$, $5$, $6$", "noteN"),
                                                  (r"contraire : $1$ ou $2$ (en vert)", "noteV"),
                                                  (r"$P(A) + P(\text{non } A) = 1$", "noteV")]))

# ================================================================== quiz 3 : fréquence et deux épreuves
FIGURES["c1_corrige"] = _bande([(18, r"$18$ debout", "otGreen!40"), (32, r"$32$ autres", "otSky")],
                               total=r"$50$ lancers", bas=r"$f = \dfrac{18}{50} = \dfrac{36}{100} = 0{,}36$")

FIGURES["c2_corrige"] = _ajoute(
    roue([{"angle": 90, "fond": "otRed!45", "txt_ext": "rouge"}] + [{"angle": 90, "fond": f_} for f_ in ("otSky", "white", "otSky")],
         R=1.3, exterieur=.6),
    notes(-1.9, -1.75, [(r"à chaque tour : $P(\text{rouge}) = \dfrac{1}{4}$", "noteV"),
                        (r"la roue n'a pas de mémoire", "noteN")], dy=.8))


def _piece_de(verts=()):
    return [N(a, *[N(str(b), vert=f"{a}{b}" in verts, droite=f"${a}{b}$") for b in range(1, 5)]) for a in "PF"]


FIGURES["c3_corrige"] = _ajoute(
    arbre(_piece_de({"P1", "P2", "P3"}), "corrige", Lx=1.8, dy=.45, ecarts={1: .25}, titres=["pièce", "dé"]),
    notes(-.3, -3.75, [(r"$2 \times 4 = 8$ chemins équiprobables", "noteN"),
                       (r"pile puis au plus $3$ : $3$ chemins, $\dfrac{3}{8}$", "noteV")], dy=.6))

_t, _w, _b = tableau([["formule", "affiche"], [r"{\ttfamily =NB.SI(A1:A800;1)}", r"$136$"]], [4.2, 1.6], verts={(1, 1)})
FIGURES["c4_corrige"] = tz(_t, notes(0, _b - .2, [(r"$800$ lancers simulés, $136$ fois le $1$", "noteN"),
                                                  (r"fréquence : $136 \div 800 = 0{,}17$", "noteV"),
                                                  (r"probabilité : $\dfrac{1}{6} \approx 0{,}167$", "noteN")], dy=.6))

_t, _w, _b = tableau([["nombre d'essais", "fréquence observée"],
                      [r"$10$", "très variable, peu fiable"],
                      [r"$10\,000$", "proche de la probabilité"]], [2.4, 4.0], verts={(2, 1)})
FIGURES["c5_corrige"] = tz(_t, notes(0, _b - .2, [(r"une estimation demande beaucoup d'essais", "noteV"),
                                                  (r"la fréquence change d'une série à l'autre", "noteN")]))
