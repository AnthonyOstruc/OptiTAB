# -*- coding: utf-8 -*-
"""Figures de la notion 243 (3e : probabilités), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>

Moteurs repris des notions 2nde 175 (arbre de dénombrement, tableau à double
entrée) et 1ère 183 (arbre pondéré : « … » dans l'énoncé, valeurs vertes dans
le corrigé ; courbe de fréquences). Valeurs vérifiées par ../verif_243.py.
"""
import random
from fractions import Fraction as Fr

PREAMBULE_EXTRA = r"""
\tikzset{
  evt/.style={font=\normalsize, text=otNavy, inner sep=2.4pt},
  branche/.style={otNavy!65, line width=0.8pt, line cap=round},
  brancheV/.style={otGreenDark, line width=1.6pt, line cap=round},
  poids/.style={font=\small, text=otInk, inner sep=1.7pt},
  poidsV/.style={poids, text=otGreenDark},
  issue/.style={font=\small, text=otMuted, anchor=west, inner sep=1.5pt},
  issueV/.style={issue, text=otGreenDark},
  racine/.style={fill=otNavy},
  titreCol/.style={font=\otRegular\fontsize{8.5}{10}\selectfont, text=otMuted, anchor=south},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt},
  legendeV/.style={font=\otMedium\fontsize{9}{10}\selectfont, text=otGreenDark, inner sep=1.5pt},
}
\pgfplotsset{otLoi/.style={
  axis lines=left,
  axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}},
  tick style={otMuted,line width=0.5pt}, major tick length=3pt, tick align=outside,
  ticklabel style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
  xticklabel style={yshift=-1pt},
  every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted,xshift=2pt},
  every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted,yshift=4pt},
  scale only axis, clip=false,
  /pgf/number format/use comma, /pgf/number format/1000 sep={\,},
}}
"""

FIGURES = {}


def frac(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else rf"\dfrac{{{x.numerator}}}{{{x.denominator}}}"


# ================================================================ arbres
def N(nom, p=None, *enfants, donne=True, vert=False, droite=None):
    """Nœud : nom (LaTeX), p = probabilité de la branche (Fraction) ou None
    (arbre de dénombrement) ; donne=False : « … » dans l'énoncé, vert au corrigé."""
    return {"nom": nom, "p": p, "enfants": list(enfants), "donne": donne,
            "vert": vert, "droite": droite}


def _vert(n):
    if not n["enfants"]:
        return n["vert"]
    n["vert"] = n["vert"] or any([_vert(c) for c in n["enfants"]])
    return n["vert"]


def _placer(n, prof, y, dy, ecarts, L):
    n["x"] = prof * L
    if not n["enfants"]:
        n["y"] = y
        return y - dy
    ys = []
    for k, c in enumerate(n["enfants"]):
        if k and c["enfants"]:
            y -= ecarts.get(prof + 1, 0)
        y = _placer(c, prof + 1, y, dy, ecarts, L)
        ys.append(c["y"])
    n["y"] = (ys[0] + ys[-1]) / 2
    return y


def _tous_y(n):
    ys = [n["y"]]
    for c in n["enfants"]:
        ys += _tous_y(c)
    return ys


def arbre(enfants, mode="corrige", L=2.2, dy=0.95, ecarts=None, titres=None, produits=True):
    """mode : "enonce" (poids inconnus « … », pas d'issues), "corrige" (poids
    trouvés et chemins favorables en vert, issues à droite)."""
    racine = {"nom": None, "p": None, "enfants": enfants, "droite": None, "vert": False, "donne": True}
    if mode == "corrige":
        _vert(racine)
    _placer(racine, 0, 0.0, dy, ecarts or {}, L)
    noeuds, aretes, poids, droites = [], [], [], []
    k = [0]

    def visiter(n, parent_ref, parent_y, prod):
        for c in n["enfants"]:
            k[0] += 1
            nom = f"n{k[0]}"
            v = mode == "corrige" and c["vert"]
            noeuds.append(rf"\node[{'evt,text=otGreenDark' if v else 'evt'}] ({nom}) at ({c['x']:.3f},{c['y']:.3f}) {{${c['nom']}$}};")
            st = "brancheV" if v else "branche"
            aretes.append((st, rf"\draw[{st}] {parent_ref} -- ({nom}.west);"))
            pr = None
            if c["p"] is not None:
                ecart = c["y"] - parent_y
                anc = "south east" if ecart > 1e-6 else ("north east" if ecart < -1e-6 else "south")
                if mode == "enonce" and not c["donne"]:
                    t, sp = r"\ldots", "poids"
                else:
                    t = frac(c["p"])
                    sp = "poidsV" if (mode == "corrige" and not c["donne"]) else "poids"
                poids.append(rf"\path {parent_ref} -- ({nom}.west) node[{sp},pos=0.5,anchor={anc}] {{${t}$}};")
                pr = prod * c["p"] if prod is not None else None
            if not c["enfants"] and mode == "corrige":
                txt = c["droite"] or ""
                if produits and pr is not None:
                    txt = (txt + r"\quad " if txt else "") + "$" + frac(pr) + "$"
                if txt:
                    si = "issueV" if c["vert"] else "issue"
                    droites.append(rf"\node[{si}] at ([xshift=4pt]{nom}.east) {{{txt}}};")
            visiter(c, f"({nom}.east)", c["y"], pr)

    lignes = [r"\begin{tikzpicture}[x=1cm,y=1cm]", rf"\coordinate (r) at (0,{racine['y']:.3f});"]
    visiter(racine, "(r)", racine["y"], Fr(1))
    lignes += noeuds
    lignes += [a for s, a in aretes if s == "branche"] + [a for s, a in aretes if s == "brancheV"]
    lignes.append(r"\fill[racine] (r) circle (1.9pt);")
    lignes += poids + droites
    if titres:
        haut = max(_tous_y(racine)) + 0.45
        for i, t in enumerate(titres, start=1):
            lignes.append(rf"\node[titreCol] at ({i * L:.3f},{haut:.3f}) {{{t}}};")
    lignes.append(r"\end{tikzpicture}")
    return "\n".join(lignes)


T2 = [r"1\textsuperscript{er} tirage", r"2\textsuperscript{e} tirage"]
TL = [r"1\textsuperscript{er} lancer", r"2\textsuperscript{e} lancer"]


def deux_etapes(e1, e2, p1, p2, donnes, verts, droites=True):
    """e1, e2 : noms des issues de chaque étape ; p1[a] ; p2[a][b] (Fractions) ;
    donnes : poids donnés (('1', a) ou ('2', a, b)) ; verts : chemins (a, b)."""
    res = []
    for a in e1:
        enf = []
        for b in e2:
            enf.append(N(b, p2[a][b], donne=("2", a, b) in donnes, vert=(a, b) in verts,
                         droite=(f"${a}{b}$" if droites else None)))
        res.append(N(a, p1[a], *enf, donne=("1", a) in donnes))
    return res


def pieces(verts=()):
    return [N(a, Fr(1, 2), *[N(b, Fr(1, 2), donne=False, vert=(a + b) in verts, droite=f"${a}{b}$") for b in "PF"],
              donne=False) for a in "PF"]


FIGURES["arbre_pieces_enonce"] = arbre(pieces(), "enonce", L=2.0, dy=0.85, ecarts={1: 0.25}, titres=TL)
FIGURES["arbre_pieces"] = arbre(pieces({"PF", "FP"}), "corrige", L=2.0, dy=0.85, ecarts={1: 0.25}, titres=TL)

# 2346 / cours : 3 R et 2 B, avec remise
P1 = {"R": Fr(3, 5), "B": Fr(2, 5)}
AVEC = {"R": {"R": Fr(3, 5), "B": Fr(2, 5)}, "B": {"R": Fr(3, 5), "B": Fr(2, 5)}}
SANS = {"R": {"R": Fr(2, 4), "B": Fr(2, 4)}, "B": {"R": Fr(3, 4), "B": Fr(1, 4)}}
DON1 = {("1", "R"), ("1", "B")}
FIGURES["arbre_remise_enonce"] = arbre(deux_etapes("RB", "RB", P1, AVEC, DON1, set()), "enonce", ecarts={1: 0.3}, titres=T2)
FIGURES["arbre_remise"] = arbre(deux_etapes("RB", "RB", P1, AVEC, DON1, {("R", "B"), ("B", "R")}), "corrige", ecarts={1: 0.3}, titres=T2)
FIGURES["arbre_sans_remise_enonce"] = arbre(deux_etapes("RB", "RB", P1, SANS, DON1, set()), "enonce", ecarts={1: 0.3}, titres=T2)
FIGURES["arbre_sans_remise"] = arbre(deux_etapes("RB", "RB", P1, SANS, DON1, {("R", "R")}), "corrige", ecarts={1: 0.3}, titres=T2)

# 2353 : U1 (2 blanches, 3 noires), U2 (4 blanches, 1 noire)
U1 = {"B": Fr(2, 5), "N": Fr(3, 5)}
U2 = {a: {"B": Fr(4, 5), "N": Fr(1, 5)} for a in "BN"}
TU = [r"urne $U_1$", r"urne $U_2$"]
FIGURES["arbre_urnes_enonce"] = arbre(deux_etapes("BN", "BN", U1, U2, set(), set()), "enonce", ecarts={1: 0.3}, titres=TU)
FIGURES["arbre_urnes"] = arbre(deux_etapes("BN", "BN", U1, U2, set(), {("B", "B"), ("N", "N")}), "corrige", ecarts={1: 0.3}, titres=TU)

# 2356 : menus (dénombrement : 3 entrées, 2 plats)
ENT = [r"\text{soupe}", r"\text{melon}", r"\text{taboulé}"]
PLA = [r"\text{poisson}", r"\text{pâtes}"]


def menus():
    return [N(e, Fr(1, 3), *[N(p, Fr(1, 2), donne=False, vert=(k == 0)) for k, p in enumerate(PLA)],
              donne=False) for e in ENT]


FIGURES["arbre_menus"] = arbre(menus(), "corrige", L=2.4, dy=1.0, ecarts={1: 0.55},
                               titres=["entrée", "plat"], produits=True)


# ================================================================ tableaux à double entrée
STY = (r"\tikzset{grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt}}")


def grille(lignes, colonnes, f, verts, nom_l, nom_c, w=0.82, h=0.56):
    L = [r"\begin{tikzpicture}", STY]
    nl, nc = len(lignes), len(colonnes)
    for i, a in enumerate(lignes):
        for j, b in enumerate(colonnes):
            x0, y0 = (j + 1) * w, -(i + 1) * h
            v = (a, b) in verts
            fond = "otGreen!30" if v else "white"
            L.append(r"\draw[otRule,line width=.6pt,fill=%s] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (fond, x0, y0, x0 + w, y0 - h))
            L.append(r"\node[text=%s,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % ("otGreenDark" if v else "otInk", x0 + w / 2, y0 - h / 2, f(a, b)))
    for j, b in enumerate(colonnes):
        L.append(r"\node[text=otNavy,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % ((j + 1.5) * w, -h / 2, b))
    for i, a in enumerate(lignes):
        L.append(r"\node[text=otNavy,inner sep=0pt] at (%.3f,%.3f) {$%s$};" % (w / 2, -(i + 1.5) * h, a))
    L.append(r"\draw[otNavy,line width=.8pt] (%.3f,0.05) -- (%.3f,%.3f);" % (w, w, -(nl + 1) * h))
    L.append(r"\draw[otNavy,line width=.8pt] (-0.05,%.3f) -- (%.3f,%.3f);" % (-h, (nc + 1) * w, -h))
    L.append(r"\node[grad,anchor=south] at (%.3f,0.08) {%s};" % ((nc / 2 + 1) * w, nom_c))
    L.append(r"\node[grad,anchor=south,rotate=90] at (-0.1,%.3f) {%s};" % (-(nl / 2 + 1) * h, nom_l))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


D6 = [1, 2, 3, 4, 5, 6]
som = lambda a, b: a + b
FIGURES["tableau_sommes"] = grille(D6, D6, som, set(), "premier dé", "second dé")
FIGURES["tableau_somme7"] = grille(D6, D6, som, {(a, b) for a in D6 for b in D6 if a + b == 7}, "premier dé", "second dé")
FIGURES["tableau_somme10"] = grille(D6, D6, som, {(a, b) for a in D6 for b in D6 if a + b >= 10}, "premier dé", "second dé")
FIGURES["tableau_six"] = grille(D6, D6, som, {(a, b) for a in D6 for b in D6 if 6 in (a, b)}, "premier dé", "second dé")
C4 = [0, 1, 2, 3]
FIGURES["tableau_codes"] = grille(C4, C4, lambda a, b: f"{a}{b}", {(a, b) for a in C4 for b in C4 if a + b == 3},
                                  "premier chiffre", "second chiffre")
FIGURES["tableau_produits"] = grille(D6, D6, lambda a, b: a * b, {(a, b) for a in D6 for b in D6 if a * b % 2 == 0},
                                     "dé de Léa", "dé de Tom")
J3, R4 = [1, 2, 3], [1, 2, 3, 4]
FIGURES["tableau_kermesse"] = grille(J3, R4, som, {(a, b) for a in J3 for b in R4 if a + b == 5}, "jeton", "roue")


# ================================================================ urne, roue, dé
def urne(boules):
    """boules : liste de (couleur TikZ, nombre, texte légende)."""
    L = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    L.append(r"\draw[otNavy,line width=1pt,fill=otSky!60] (-1.9,1.9) -- (-1.9,0.25) "
             r"arc[start angle=180,end angle=360,x radius=1.9,y radius=0.45] -- (1.9,1.9);")
    pos = []
    for r in range(3):
        for c in range(4):
            pos.append((-1.2 + c * 0.8 + (0.4 if r % 2 else 0), 0.35 + r * 0.55))
    i = 0
    for col, n, _ in boules:
        for _ in range(n):
            x, y = pos[i]
            L.append(rf"\fill[{col}] ({x:.2f},{y:.2f}) circle (0.24);")
            L.append(rf"\fill[white,opacity=.55] ({x-0.08:.2f},{y+0.08:.2f}) circle (0.06);")
            i += 1
    y = -0.6
    for col, n, txt in boules:
        L.append(rf"\fill[{col}] (-1.6,{y:.2f}) circle (0.13);")
        L.append(rf"\node[anchor=west,text=otInk] at (-1.4,{y:.2f}) {{{txt}}};")
        y -= 0.45
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["urne_10"] = urne([("otRed", 5, "$5$ boules rouges"), ("otNavy", 3, "$3$ boules bleues"),
                           ("otGreen", 2, "$2$ boules vertes")])


def roue(n, R=1.7, verts=()):
    import math
    L = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    # décalage d'un demi-secteur : la flèche désigne le milieu d'un secteur, jamais une limite
    # (toutes les couleurs d'abord, puis tous les rayons : aucun rayon à moitié recouvert)
    for k in range(n):
        a = 90 + 180 / n - k * 360 / n
        b = a - 360 / n
        fond = "otGreen!30" if (k + 1) in verts else ("otSky" if k % 2 == 0 else "white")
        L.append(r"\fill[%s] (0,0) -- (%.2f:%.2f) arc[start angle=%.2f,end angle=%.2f,radius=%.2f] -- cycle;" % (fond, a, R, a, b, R))
    for k in range(n):
        a = 90 + 180 / n - k * 360 / n
        b = a - 360 / n
        L.append(r"\draw[otNavy,line width=.8pt] (0,0) -- (%.2f:%.2f);" % (a, R))
        m = (a + b) / 2
        col = "otGreenDark" if (k + 1) in verts else "otNavy"
        L.append(r"\node[text=%s,font=\large] at (%.2f:%.2f) {$%d$};" % (col, m, 0.66 * R, k + 1))
    L.append(r"\draw[otNavy,line width=1pt] (0,0) circle (%.2f);" % R)
    L.append(r"\fill[otNavy] (0,0) circle (1.6pt);")
    L.append(r"\fill[otOrange] (0,%.2f) -- (-0.17,%.2f) -- (0.17,%.2f) -- cycle;" % (R + 0.05, R + 0.38, R + 0.38))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["roue_8"] = roue(8)
FIGURES["roue_8_pairs"] = roue(8, verts=(2, 4, 6, 8))
FIGURES["roue_4"] = roue(4, R=1.3)


# ================================================================ fréquences qui se stabilisent
def simulation(p, n, graine):
    r = random.Random(graine)
    s, pts = 0, []
    for k in range(1, n + 1):
        s += r.random() < p
        if k % 20 == 0:
            pts.append((k, s / k))
    return pts


def courbe_frequence(points, cible, cible_tex, xmax, yticks, ymin, ymax, ylabel):
    coords = " ".join(f"({x},{y:.4f})" for x, y in points)
    yt = ",".join(str(v) for v, _ in yticks)
    ytl = ",".join("{$" + t + "$}" for _, t in yticks)
    return rf"""\begin{{tikzpicture}}
\begin{{axis}}[otLoi, width=6.1cm, height=4.0cm, xmin=0, xmax={xmax}, ymin={ymin}, ymax={ymax},
  scaled x ticks=false, scaled y ticks=false,
  xtick={{0,500,1000,1500,2000}}, xticklabels={{$0$,$500$,$1\,000$,$1\,500$,$2\,000$}},
  ytick={{{yt}}}, yticklabels={{{ytl}}},
  xlabel={{essais}}, ylabel={{{ylabel}}}]
\draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,{cible}) -- (axis cs:{xmax},{cible});
\node[anchor=north east, legendeV, yshift=-3pt] at (axis cs:{xmax},{cible}) {{{cible_tex}}};
\addplot[courbe, line width=1pt] coordinates {{{coords}}};
\end{{axis}}
\end{{tikzpicture}}"""


FIGURES["frequences_piece"] = courbe_frequence(simulation(0.5, 2000, 11), 0.5, r"probabilité $0{,}5$", 2000,
                                               [(0.3, "0{,}3"), (0.4, "0{,}4"), (0.5, "0{,}5"), (0.6, "0{,}6"), (0.7, "0{,}7")],
                                               0.3, 0.75, "fréquence de « face »")
FIGURES["frequences_tiers"] = courbe_frequence(simulation(1 / 3, 2000, 5), 1 / 3, r"probabilité $1/3$", 2000,
                                               [(0.2, "0{,}2"), (0.3, "0{,}3"), (0.4, "0{,}4"), (0.5, "0{,}5")],
                                               0.15, 0.55, "fréquence du succès")


# ------------------------------------------------------------------ reprise des schémas (17/11)
_PIPS_DE = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)],
            4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)],
            6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}


def de_contraire():
    L = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    c = 0.9
    ordre = [2, 4, 6, 1, 3, 5]
    for i, k in enumerate(ordre):
        x = i * (c + 0.28) + (0.6 if i >= 3 else 0)
        fond, bord = ("otGreen!30", "otGreenDark") if k % 2 == 0 else ("otOrange!25", "otOrange!85!black")
        L.append(r"\draw[fill=%s,draw=%s,line width=1.2pt,rounded corners=2.5pt] (%.2f,0) rectangle (%.2f,%.2f);" % (fond, bord, x, x + c, c))
        for a, b in _PIPS_DE[k]:
            L.append(r"\fill[%s] (%.3f,%.3f) circle (0.08);" % (bord, x + c / 2 + a * 0.24, c / 2 + b * 0.24))
    w3 = 3 * c + 2 * 0.28
    x2 = 3 * (c + 0.28) + 0.6
    L.append(r"\draw[decorate,decoration={brace,amplitude=5pt,mirror},otGreenDark,line width=.8pt] (0,-0.15) -- (%.2f,-0.15);" % w3)
    L.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%.2f,-0.45) {$A$ : « pair »};" % (w3 / 2))
    L.append(r"\draw[decorate,decoration={brace,amplitude=5pt,mirror},otOrange!85!black,line width=.8pt] (%.2f,-0.15) -- (%.2f,-0.15);" % (x2, x2 + w3))
    L.append(r"\node[anchor=north,text=otOrange!85!black,align=center] at (%.2f,-0.45) {non $A$ : « impair »};" % (x2 + w3 / 2))
    L.append(r"\node[anchor=north,text=otInk,align=center] at (%.2f,-1.05) {« obtenir $1$ » est dans non $A$ : il est incompatible avec $A$ ;\\« obtenir $2$ » est dans $A$ : il n'est pas incompatible avec $A$};" % ((x2 + w3) / 2))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_de_contraire"] = de_contraire()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _cases(vals, verts=(), oranges=(), w=.7, bas=None, haut=None, gap=.12):
    """Rangée de cartes/faces numérotées ; vertes = favorables."""
    s = []
    for i, v in enumerate(vals):
        x = i * (w + gap)
        if v in verts:
            fond, bord, tx = "otGreen!35", "otGreenDark", "otGreenDark"
        elif v in oranges:
            fond, bord, tx = "otOrange!20", ORANGE, ORANGE
        else:
            fond, bord, tx = "white", "otNavy", "otInk"
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,0) rectangle (%s,%s);" % (fond, bord, _f(x), _f(x + w), _f(w * 1.15)))
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (tx, _f(x + w / 2), _f(w * .575), v))
    L = len(vals) * (w + gap) - gap
    if haut:
        s.append(r"\node[anchor=south,text=otNavy,font=%s] at (%s,%s) {%s};" % (PETIT, _f(L / 2), _f(w * 1.15 + .08), haut))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.12) {%s};" % (_f(L / 2), bas))
    return _tz(*s)


def _jeu32(verts, oranges=(), bas=None):
    """Le jeu de 32 cartes : 4 couleurs (lignes) × 8 hauteurs (colonnes)."""
    haut = ["7", "8", "9", "10", "V", "D", "R", "A"]
    coul = [(r"$\heartsuit$", "otRed!80!black"), (r"$\diamondsuit$", "otRed!80!black"), (r"$\spadesuit$", "otInk"), (r"$\clubsuit$", "otInk")]
    s, w, h = [], .58, .5
    for j, hv in enumerate(haut):
        s.append(r"\node[text=otMuted,font=%s] at (%s,.25) {%s};" % (PETIT, _f(.7 + j * w + w / 2), hv))
    for i, (sym, c) in enumerate(coul):
        y = -i * h - h
        s.append(r"\node[text=%s] at (.35,%s) {%s};" % (c, _f(y + h / 2), sym))
        for j, hv in enumerate(haut):
            x = .7 + j * w
            k = (i, j)
            fond = "otGreen!40" if k in verts else ("otOrange!30" if k in oranges else "white")
            s.append(r"\filldraw[fill=%s,draw=otNavy!50,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (fond, _f(x), _f(y), _f(x + w), _f(y + h)))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,%s) {%s};" % (_f(.7 + 4 * w), _f(-4 * h - .12), bas))
    return _tz(*s)


def _barre(parts, W=8.0, h=.6, haut=None, bas=None):
    """parts = [(nombre, couleur, texte)], largeur proportionnelle (minimum lisible)."""
    tot = sum(p for p, _, _ in parts)
    s, x = [], 0.0
    for p, c, t in parts:
        w = W * p / tot
        s.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (c, _f(x), _f(x + w), _f(h)))
        if t:
            s.append(r"\node[anchor=north,text=otInk,font=%s,align=center] at (%s,-.08) {%s};" % (PETIT, _f(x + w / 2), t))
        x += w
    if haut:
        s.append(r"\node[anchor=south,text=otNavy,font=%s] at (%s,%s) {%s};" % (PETIT, _f(W / 2), _f(h + .08), haut))
    if bas:
        s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.65) {%s};" % (_f(W / 2), bas))
    return _tz(*s)


# ---------------------------------------------------------------- cours
_s = [r"\draw[otMuted,line width=.8pt] (0,0) -- (8,0);"]
for _x, _t, _p in ((0, r"impossible", "0"), (4, r"une chance sur deux", r"\dfrac{1}{2}"), (8, r"certain", "1")):
    _s += [r"\draw[otNavy,line width=.8pt] (%s,-.12) -- (%s,.12);" % (_f(_x), _f(_x)),
           r"\node[anchor=north,text=otNavy] at (%s,-.15) {$%s$};" % (_f(_x), _p),
           r"\node[anchor=south,text=otMuted,font=%s] at (%s,.18) {%s};" % (PETIT, _f(_x), _t)]
_s.append(r"\shade[left color=otSky,right color=otGreen!50] (0,-.05) rectangle (8,.05);")
FIGURES["tr_cours_echelle"] = _tz(*_s)
FIGURES["tr_cours_incompatibles"] = _tz(
    r"\draw[otNavy,line width=.9pt,fill=otSky,fill opacity=.6] (0,0) ellipse (1.0 and .7);", r"\node[text=otNavy] at (0,0) {$A$};",
    r"\draw[%s,line width=.9pt,fill=otOrange!25,fill opacity=.6] (2.4,0) ellipse (1.0 and .7);" % ORANGE, r"\node[text=%s] at (2.4,0) {$B$};" % ORANGE,
    r"\node[anchor=north,text=otGreenDark,font=%s,align=center] at (1.2,-.85) {incompatibles :\\aucune issue commune};" % PETIT,
    r"\draw[otNavy,line width=.9pt,fill=otSky,fill opacity=.6] (5.4,0) ellipse (1.0 and .7);",
    r"\draw[%s,line width=.9pt,fill=otOrange!25,fill opacity=.6] (6.6,0) ellipse (1.0 and .7);" % ORANGE,
    r"\node[text=otNavy] at (5.0,0) {$A$};", r"\node[text=%s] at (7.0,0) {$B$};" % ORANGE,
    r"\node[anchor=north,text=%s,font=%s,align=center] at (6.0,-.85) {pas incompatibles :\\une partie commune};" % (ORANGE, PETIT))
FIGURES["tr_cours_sans_remise"] = urne([("otRed", 2, "$2$ boules rouges"), ("otNavy", 2, "$2$ boules bleues")]).replace(
    r"\end{tikzpicture}", r"\node[anchor=west,text=otGreenDark,font=\otRegular\fontsize{9}{10}\selectfont,align=left] at (2.2,1.1) {après une rouge\\non remise :\\il reste $4$ boules};" + "\n" + r"\end{tikzpicture}")

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2338"] = _cases([1, 2, 3, 4, 5, 6], haut=r"les six faces du dé, équiprobables")
FIGURES["tr_en2340"] = _cases(list(range(1, 13)), w=.58, gap=.1, haut=r"douze cartes numérotées de $1$ à $12$")
FIGURES["tr_en2349"] = urne([("otRed", 6, "$6$ boules rouges"), ("otMuted!50", 4, "$b$ boules bleues (nombre inconnu)")])
FIGURES["tr_en2355"] = _barre([(1, "otGreen!60", ""), (4, "otGreen!45", ""), (15, "otGreen!30", ""), (180, "white", "")],
                              haut=r"$200$ billets : $1$ vélo, $4$ livres, $15$ stylos, les autres perdants")
FIGURES["tr_en2357"] = _tz(r"\filldraw[fill=otOrange!20,draw=%s,line width=.9pt,rounded corners=3pt] (0,0) rectangle (1.0,1.0);" % ORANGE,
                           r"\node[text=%s] at (.5,.5) {$6$};" % ORANGE, r"\node[anchor=north,text=%s] at (.5,-.08) {$\dfrac{1}{4}$};" % ORANGE,
                           *[r"\filldraw[fill=white,draw=otNavy,line width=.8pt,rounded corners=3pt] (%s,0) rectangle (%s,1.0);" % (_f(1.4 + k * 1.15), _f(2.4 + k * 1.15)) for k in range(5)],
                           *[r"\node[text=otNavy] at (%s,.5) {$%d$};" % (_f(1.9 + k * 1.15), k + 1) for k in range(5)],
                           r"\node[anchor=north,text=otNavy,font=\otRegular\fontsize{9}{10}\selectfont] at (4.275,-.12) {même probabilité chacune};")

# ---------------------------------------------------------------- corrigés
FIGURES["tr2338_q2"] = _cases([1, 2, 3, 4, 5, 6], verts=(2, 4, 6), bas=r"$3$ faces paires sur $6$ : $\dfrac{3}{6} = \dfrac{1}{2}$")
FIGURES["tr2338_q4"] = _cases([1, 2, 3, 4, 5, 6], verts=(2, 3, 5), bas=r"premiers : $2$, $3$, $5$ ($1$ n’est pas premier) : $\dfrac{3}{6}$")
_balls = [("otRed", "R")] * 5 + [("otNavy", "B")] * 3 + [("otGreen", "V")] * 2
FIGURES["tr2339_q2"] = _tz(*[r"\fill[%s] (%s,0) circle (.25);" % (c, _f(i * .62)) for i, (c, _) in enumerate(_balls)],
                           r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (-.25,-.35) -- (2.73,-.35);",
                           r"\node[anchor=north,text=otGreenDark] at (2.8,-.65) {$5$ rouges sur $10$ boules : $\dfrac{5}{10} = \dfrac{1}{2}$};")
# 30/11 : \strut (mots alignés) et 5 pt entre le mot et la fraction, qui se touchaient
FIGURES["tr2339_q5"] = _barre([(5, "otRed!45", r"\strut rouge\\[5pt]$\dfrac{5}{10}$"), (3, "otNavy!35", r"\strut bleue\\[5pt]$\dfrac{3}{10}$"),
                               (2, "otGreen!45", r"\strut verte\\[5pt]$\dfrac{2}{10}$")],
                              haut=r"ce sont les $10$ boules qui sont équiprobables", bas=r"\\[26pt]trois couleurs, mais pas trois parts égales")
FIGURES["tr2340_q1"] = _cases(list(range(1, 13)), verts=(2, 4, 6, 8, 10, 12), w=.58, gap=.1, bas=r"$A$ : les $6$ nombres pairs (en vert)")
FIGURES["tr2340_q4"] = _cases(list(range(1, 13)), verts=(5, 10), oranges=(3, 6, 9, 12), w=.58, gap=.1,
                              bas=r"$B$ (vert) et $C$ (orange) n’ont aucune carte commune : incompatibles")
FIGURES["tr2342_q5"] = arbre(pieces({"PF", "FP", "FF"}), "corrige", L=2.0, dy=0.85, ecarts={1: 0.25}, titres=TL)
FIGURES["tr2343_q1"] = _barre([(46, "otGreen!40", r"face : $46$"), (54, "otSky", r"pile : $54$")], haut=r"$100$ lancers",
                              bas=r"\\[14pt]fréquence $0{,}46$, proche de la probabilité $0{,}5$")
FIGURES["tr2348_q5"] = grille(D6, D6, som, {(a, b) for a in D6 for b in D6 if (a == 6) != (b == 6)}, "premier dé", "second dé")
FIGURES["tr2349_q3"] = _tz(r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (p0) at (0,0) {$\dfrac{6}{6 + b} = \dfrac{2}{5}$};",
                           r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (p1) at (0,-1.6) {$6 \times 5 = 2(6 + b)$, soit $30 = 12 + 2b$};",
                           r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (p2) at (0,-3.0) {$2b = 18$, donc $b = 9$};",
                           r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p0.south) -- (p1.north);",
                           r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p1.south) -- (p2.north);",
                           r"\node[anchor=west,text=%s,font=%s] at (.25,-.82) {produits en croix};" % (ORANGE, PETIT))
FIGURES["tr2350_q2"] = grille(C4, C4, lambda a, b: f"{a}{b}", {(a, b) for a in C4 for b in C4 if a != b}, "premier chiffre", "second chiffre")
FIGURES["tr2351_q2"] = _jeu32({(i, j) for i in range(4) for j in (6, 7)}, bas=r"$4$ rois $+$ $4$ as $= 8$ cartes : $\dfrac{8}{32} = \dfrac{1}{4}$")
FIGURES["tr2351_q4"] = _jeu32({(2, j) for j in range(8)} | {(i, 7) for i in range(4)},
                              bas=r"$8$ piques $+$ $4$ as $-$ l’as de pique compté deux fois : $\dfrac{11}{32}$")
FIGURES["tr2352_q5"] = grille(D6, D6, som, {(a, b) for a in D6 for b in D6 if (a + b) % 2 == 0}, "dé de Léa", "dé de Tom")
FIGURES["tr2355_q3"] = _barre([(20, "otGreen!45", r"gagnants : $20$"), (180, "white", r"perdants : $180$")], haut=r"$200$ billets",
                              bas=r"\\[14pt]$1 + 4 + 15 = 20$ gagnants : $\dfrac{20}{200} = \dfrac{1}{10}$")
FIGURES["tr2357_q2"] = _barre([(5, "otOrange!40", r"$6$\\$\dfrac{1}{4}$")] + [(3, "otSky", r"$%d$\\$\dfrac{3}{20}$" % k) for k in range(1, 6)],
                              haut=r"total $= 1$ : $\dfrac{1}{4} + 5 \times \dfrac{3}{20} = \dfrac{5}{20} + \dfrac{15}{20}$")
FIGURES["tr2357_q5"] = _tz(r"\node[anchor=east,text=otInk] at (-.15,.2) {attendu};", r"\fill[otNavy!55] (0,0) rectangle (6.0,.42);",
                           r"\node[anchor=west,text=otInk,font=%s] at (6.1,.2) {$100$};" % PETIT,
                           r"\node[anchor=east,text=otInk] at (-.15,-.55) {obtenu};", r"\fill[otGreen!70] (0,-.75) rectangle (5.88,-.33);",
                           r"\node[anchor=west,text=otInk,font=%s] at (6.0,-.55) {$98$};" % PETIT,
                           r"\node[anchor=north,text=otGreenDark] at (3.0,-.95) {$\dfrac{98}{400} = 0{,}245$, très proche de $0{,}25$ : cohérent};")

_s = [r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.6pt] (0,0) rectangle (2.0,.7);", r"\node[text=%s] at (1.0,.35) {face $6$};" % ORANGE,
      r"\node[anchor=north,text=%s] at (1.0,-.08) {$\dfrac{1}{4} = \dfrac{5}{20}$};" % ORANGE]
for _k in range(5):
    _x = 2.0 + _k * 1.2
    _s += [r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,.7);" % (_f(_x), _f(_x + 1.2)),
           r"\node[text=otNavy] at (%s,.35) {$%d$};" % (_f(_x + .6), _k + 1),
           r"\node[anchor=north,text=otNavy] at (%s,-.08) {$\dfrac{3}{20}$};" % _f(_x + .6)]
_s.append(r"\node[anchor=north,text=otGreenDark] at (4.0,-1.0) {$\dfrac{5}{20} + 5 \times \dfrac{3}{20} = \dfrac{20}{20} = 1$ : le total fait bien $1$};")
FIGURES["tr2357_q2"] = _tz(*_s)
