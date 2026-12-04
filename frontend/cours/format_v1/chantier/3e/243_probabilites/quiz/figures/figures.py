# -*- coding: utf-8 -*-
r"""Figures du quiz « Probabilités » (3e, notion 243).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : données en bleu marine, issues favorables et chemins
favorables en vert (corrigés), alertes en orange. Cartes et jetons en cases, urnes, roue colorée, arbres (poids posés
à côté des branches, jamais dessus), tableau à double entrée du cours, barres de probabilités de 0 à 1.
Petit texte sans empattement réservé aux en-têtes (titres des colonnes, noms des dés du tableau).
Figures d'énoncé (sans vert, sans réponse) : a4 (cartes de 11 à 20), b1 (sac de 12 boules), c3 (boîte de 7 jetons),
x_roue (contexte de l'épreuve).
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig243_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE = _cours._f, _cours.PETIT, _cours.ORANGE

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
JAUNE = "yellow!70!orange"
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
    s, yy = [], y
    for t, st in lignes:
        s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(yy), t))
        yy -= (.8 if r"\dfrac" in t else dy)
    return s


def avec_notes(code, *corps):
    """Ajoute des éléments à une figure du cours (avant \\end{tikzpicture})."""
    ajout = []
    for c in corps:
        ajout += c if isinstance(c, list) else [c]
    return code.replace(r"\end{tikzpicture}", "\n".join(ajout) + "\n" + r"\end{tikzpicture}")


def pile(etapes, ops=None, dy=1.2, x=0.0):
    s = []
    for i, e in enumerate(etapes):
        c = V if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[flM] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .25), f(-dy * i - dy / 2), ops[i]))
    return s


def cases(vals, x0=0.0, y0=0.0, w=.52, h=.6, gap=.1, verts=(), oranges=(), par_ligne=None, dyl=.75):
    """Cartes ou jetons numérotés ; verts = favorables, oranges = autre événement."""
    s = []
    for i, v in enumerate(vals):
        r, c = divmod(i, par_ligne) if par_ligne else (0, i)
        x, y = x0 + c * (w + gap), y0 - r * dyl
        if v in verts:
            fd, dr, tx = "otGreen!35", V, V
        elif v in oranges:
            fd, dr, tx = "otOrange!20", ORANGE, ORANGE
        else:
            fd, dr, tx = "white", "otNavy", "otInk"
        s += [r"\filldraw[fill=%s,draw=%s,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fd, dr, f(x), f(y), f(x + w), f(y + h)),
              r"\node[text=%s] at (%s,%s) {$%s$};" % (tx, f(x + w / 2), f(y + h / 2), v)]
    return s


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris (petit texte), filet, lignes ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, hh) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - hh / 2), t))
        y -= hh
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def echelle(parts, W=6.0, h=.55, y0=0.0):
    """Barre de 0 à 1 : parts = [(probabilité, fond, contour, texte sous la part, couleur du texte)]."""
    s, x = [], 0.0
    for p, fd, dr, t, ct in parts:
        w = W * p
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (fd, dr, f(x), f(y0), f(x + w), f(y0 + h)))
        if t:
            s.append(r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (ct, f(x + w / 2), f(y0 - .08), t))
        x += w
    s += [r"\node[anchor=south,text=otMuted,font=%s] at (0,%s) {0};" % (PETIT, f(y0 + h + .06)),
          r"\node[anchor=south,text=otMuted,font=%s] at (%s,%s) {1};" % (PETIT, f(W), f(y0 + h + .06))]
    return s


def arbre(niv1, niv2, verts=(), oranges=(), L=1.9, dy=.55, feuille=None, titres=None, pos2=.62, ecart=0.0):
    """Arbre à deux niveaux. niv1 = [(nom, poids)] ; niv2[nom] = [(nom2, poids)] ; poids = texte LaTeX ;
    verts / oranges = chemins (nom, nom2) ; feuille(n1, n2) = texte écrit au bout du chemin.
    Poids posés à côté des branches (au-dessus si la branche monte ou est horizontale, au-dessous si elle descend)."""
    s, ys1, k = [], [], 0
    feuilles = []
    for g, (a, pa) in enumerate(niv1):
        ys = []
        for b, pb in niv2[a]:
            ys.append(-k * dy - g * ecart)
            feuilles.append((a, pa, b, pb, -k * dy - g * ecart))
            k += 1
        ys1.append((a, pa, sum(ys) / len(ys)))
    y0 = sum(y for _, _, y in ys1) / len(ys1)
    coul = lambda ch: V if ch in verts else (ORANGE if ch in oranges else None)
    sous_vert = {a for a, b in verts}
    sous_or = {a for a, b in oranges}

    def anc(dy_):
        return "south east" if dy_ > 1e-6 else ("north east" if dy_ < -1e-6 else "south")

    s.append(r"\coordinate (r) at (0,%s);" % f(y0))
    for i, (a, pa, y) in enumerate(ys1):
        c = V if a in sous_vert else (ORANGE if a in sous_or else None)
        s.append(r"\node[text=%s,inner sep=2.4pt] (n%d) at (%s,%s) {%s};" % (c or "otNavy", i, f(L), f(y), a))
        st = "otGreenDark,line width=1.5pt" if c == V else ("%s,line width=1.3pt" % ORANGE if c else "otNavy!65,line width=.8pt")
        s.append(r"\draw[%s] (r) -- (n%d.west);" % (st, i))
        s.append(r"\path (r) -- (n%d.west) node[pos=.5,anchor=%s,font=\small,text=otInk,inner sep=1.7pt] {%s};" % (i, anc(y - y0), pa))
    for j, (a, pa, b, pb, y) in enumerate(feuilles):
        i = [t[0] for t in ys1].index(a)
        c = coul((a, b))
        s.append(r"\node[text=%s,inner sep=2.4pt] (m%d) at (%s,%s) {%s};" % (c or "otNavy", j, f(2 * L), f(y), b))
        st = "otGreenDark,line width=1.5pt" if c == V else ("%s,line width=1.3pt" % ORANGE if c else "otNavy!65,line width=.8pt")
        s.append(r"\draw[%s] (n%d.east) -- (m%d.west);" % (st, i, j))
        s.append(r"\path (n%d.east) -- (m%d.west) node[pos=%s,anchor=%s,font=\small,text=otInk,inner sep=1.7pt] {%s};"
                 % (i, j, f(pos2), anc(y - ys1[i][2]), pb))
        if feuille:
            s.append(r"\node[anchor=west,text=%s,inner sep=1.5pt] at ([xshift=4pt]m%d.east) {%s};" % (c or "otMuted", j, feuille(a, b)))
    s.append(r"\fill[otNavy] (r) circle (1.9pt);")
    if titres:
        haut = .45
        for i, t in enumerate(titres, start=1):
            s.append(r"\node[anchor=south,text=otMuted,font=%s] at (%s,%s) {%s};" % (PETIT, f(i * L), f(haut), t))
    return s, -(k - 1) * dy - (len(niv1) - 1) * ecart


# ====================================================================== quiz 1 : vocabulaire
_s, _y = tableau((1.45, 3.85, 5.55), 6.3, ["expérience", "résultat", "aléatoire ?"],
                 [["tirer une carte", "imprévisible", "oui"], [r"mesurer la table", "le même", "non"],
                  [r"calculer $7 \times 8$", r"$56$", "non"], [r"lire l'heure", "celle affichée", "non"]],
                 [.62] * 4, [[V, V, V], ["otNavy", "otInk", "otInk"], ["otNavy", "otInk", "otInk"], ["otNavy", "otInk", "otInk"]])
FIGURES["a1_corrige"] = tz(_s, notes(0, _y - .2, [(r"aléatoire : on connaît les résultats possibles,", "noteV"),
                                                  (r"mais on ne peut pas prévoir lequel sortira", "noteV")]))

D8 = list(range(1, 9))
FIGURES["a2_corrige"] = tz(cases(D8, w=.6, gap=.12, verts=(4, 8), oranges=(1, 3, 5, 7)),
                           notes(0, -.2, [(r"multiples de $4$ : $4$ ; $8$", "noteV"), (r"impairs : $1$ ; $3$ ; $5$ ; $7$", "noteO"),
                                          (r"aucune issue commune : incompatibles", "noteV"),
                                          (r"$2$ et $6$ ne sont dans aucun des deux :", "noteG"), (r"pas contraires", "noteG")]))
DONNEES["de8"] = D8

J16 = list(range(1, 17))
PREM16 = [2, 3, 5, 7, 11, 13]
FIGURES["a3_corrige"] = tz(cases(J16, w=.6, gap=.12, par_ligne=8, verts=[v for v in J16 if v not in PREM16], oranges=PREM16),
                           notes(0, -.95, [(r"premiers : $2$ ; $3$ ; $5$ ; $7$ ; $11$ ; $13$ (6 issues)", "noteO"),
                                           (r"contraire : $16 - 6 = 10$ issues", "noteV"), (r"$1$ n'est pas premier : il est dans le contraire", "noteG")]))
DONNEES["jetons16"] = (J16, PREM16)

C10 = list(range(11, 21))
FIGURES["a4_enonce"] = tz(cases(C10, w=.55, gap=.1, h=.75))
_s, _y = tableau((1.75, 4.95), 6.3, ["événements", "conclusion"],
                 [[r"au plus $14$ / au moins $15$", "contraires"], [r"$17$ / pair", "incompatibles"],
                  [r"multiple de $5$ / pair", r"$20$ commun"], [r"un seul chiffre", "impossible"]],
                 [.62] * 4, [["otNavy", V], ["otNavy", V], ["otNavy", ORANGE], ["otNavy", V]])
FIGURES["a4_corrige"] = tz(_s, notes(0, _y - .2, [(r"$11$ à $14$, puis $15$ à $20$ : toutes les cartes,", "noteV"),
                                                  (r"chacune une seule fois", "noteV"),
                                                  (r"$17$ et pair : rien en commun,", "noteG"), (r"mais $12$ n'est dans aucun des deux", "noteG")]))
DONNEES["cartes"] = C10


def matrice():
    A, B, C = [2, 3, 5, 7], [0, 3, 6, 9], [8, 9]
    w, x0 = .5, .7
    s = [r"\node[text=otMuted,font=%s] at (%s,.25) {%d};" % (PETIT, f(x0 + k * w + w / 2), k) for k in range(10)]
    for r, (nom, ens) in enumerate((("A", A), ("B", B), ("C", C))):
        y = -r * .55 - .55
        s.append(r"\node[text=otNavy] at (.3,%s) {$%s$};" % (f(y + .275), nom))
        for k in range(10):
            dedans = k in ens
            if dedans and k == 9 and nom in "BC":
                fd = "otGreen!45"
            elif dedans and k == 3 and nom in "AB":
                fd = "otOrange!40"
            elif dedans:
                fd = "otNavy!30"
            else:
                fd = "white"
            s.append(r"\filldraw[fill=%s,draw=otNavy!45,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (fd, f(x0 + k * w), f(y), f(x0 + (k + 1) * w), f(y + .55)))
    DONNEES["de10"] = {"A": A, "B": B, "C": C}
    return s


FIGURES["a5_corrige"] = tz(matrice(), notes(0, -1.85, [(r"$A$ et $C$ : aucune colonne commune,", "noteV"), (r"donc incompatibles", "noteV"),
                                                        (r"$A$ et $B$ : la colonne $3$ est commune", "noteO"),
                                                        (r"$9$ est dans $B$ et dans $C$ ; non $C$ : de $0$ à $7$", "noteV"),
                                                        (r"$B$ : $4$ issues, $0$ compris", "noteG")]))

# ====================================================================== quiz 2 : calculer
_U = _cours.urne([(JAUNE, 5, "$5$ boules jaunes"), ("otInk!80", 7, "$7$ boules noires")])
FIGURES["b1_enonce"] = _U
FIGURES["b1_corrige"] = avec_notes(_U, notes(-1.9, -1.55, [(r"$12$ boules équiprobables", "noteN"),
                                                           (r"$P(\text{jaune}) = \dfrac{5}{12}$", "noteV")]))
DONNEES["sac"] = (5, 7)
FIGURES["b2_corrige"] = tz(echelle([(.27, "otSky", "otNavy", r"$P(A)$\\$0{,}27$", "otNavy"),
                                    (.73, "otGreen!30", V, r"$P(\text{non } A)$\\$0{,}73$", V)]),
                           notes(0, -1.15, [(r"$1 - 0{,}27 = 0{,}73$ : les deux parts font $1$", "noteV")]))


def classe():
    s = []
    for k in range(25):
        r, c = divmod(k, 5)
        g = k < 4
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.6pt] (%s,%s) circle (.17);" % ("otOrange!35" if g else "otGreen!35", ORANGE if g else V,
                                                                                       f(c * .5), f(-r * .5)))
    return s


FIGURES["b3_corrige"] = tz(classe(), notes(2.55, .2, [(r"$4$ gauchers", "noteO"), (r"$21$ non gauchers", "noteV"),
                                                       (r"$\dfrac{21}{25} = 0{,}84$", "noteV"), (r"$1 - \dfrac{4}{25} = \dfrac{21}{25}$", "noteN")]))
DONNEES["classe"] = (25, 4)
J30 = list(range(1, 31))
FIGURES["b4_corrige"] = tz(cases(J30, w=.5, gap=.1, h=.5, par_ligne=10, dyl=.62, verts=(7, 14, 21, 28)),
                           notes(0, -1.45, [(r"$30$ jetons équiprobables ; $4$ multiples de $7$", "noteN"),
                                            (r"$P = \dfrac{4}{30} = \dfrac{2}{15}$", "noteV")]))
DONNEES["jetons30"] = J30
BONBONS = [("fraise", 14, "otSky"), ("citron", 18, "otGreen!30"), ("menthe", 8, "otGreen!30")]


def sachet():
    W, h, x, s = 6.0, .6, 0.0, []
    for nom, n, fd in BONBONS:
        w = W * n / 40
        s += [r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,%s);" % (fd, f(x), f(x + w), f(h)),
              r"\node[text=otInk] at (%s,%s) {$%d$};" % (f(x + w / 2), f(h / 2), n),
              r"\node[anchor=south,text=otNavy] at (%s,%s) {%s};" % (f(x + w / 2), f(h + .05), nom),
              r"\node[anchor=north,text=%s] at (%s,-.08) {$%s$};" % ("otInk", f(x + w / 2), _cours._f(n / 40).replace(".", "{,}"))]
        x += w
    a = W * 14 / 40
    s += [r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otGreenDark,line width=.8pt] (%s,-.55) -- (%s,-.55);" % (f(a), f(W)),
          r"\node[anchor=north,text=otGreenDark] at (%s,-.8) {citron ou menthe : $0{,}45 + 0{,}2 = 0{,}65$};" % f((a + W) / 2 - .4)]
    return s


FIGURES["b5_corrige"] = tz(sachet(), notes(0, -1.4, [(r"fraise : $\dfrac{14}{40} = 0{,}35$", "noteV"),
                                                      (r"non citron : $1 - 0{,}45 = 0{,}55$", "noteV"),
                                                      (r"menthe : $\dfrac{8}{40} = 0{,}2$, et non $0{,}08$", "noteO")]))
DONNEES["bonbons"] = [(n, k) for n, k, _ in BONBONS]

# ====================================================================== quiz 3 : deux épreuves, fréquence
_s, _yb = arbre([("$P$", ""), ("$F$", "")], {a: [("$%d$" % k, "") for k in range(1, 5)] for a in ("$P$", "$F$")},
                L=1.6, dy=.42, feuille=lambda a, b: "$%s%s$" % (a.strip("$"), b.strip("$")), titres=["pièce", "dé"])
FIGURES["c1_corrige"] = tz(_s, notes(-.3, _yb - .35, [(r"$2$ branches, puis $4$ au bout de chacune", "noteN"),
                                                      (r"$2 \times 4 = 8$ issues", "noteV")]))


def comparaison():
    W = 6.0
    X = lambda v: v / .3 * W
    s = [r"\draw[otMuted,line width=.6pt] (0,0) -- (%s,0);" % f(W)]
    for v in (0, .1, .2, .3):
        s += [r"\draw[otMuted,line width=.5pt] (%s,0) -- (%s,-.08);" % (f(X(v)), f(X(v))),
              r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.1) {%s};" % (PETIT, f(X(v)), ("%g" % v).replace(".", ","))]
    s += [r"\filldraw[fill=otOrange!30,draw=%s,line width=.6pt] (0,.95) rectangle (%s,1.4);" % (ORANGE, f(X(.28))),
          r"\node[anchor=south west,text=%s] at (0,1.42) {fréquence sur $50$ lancers : $0{,}28$};" % ORANGE,
          r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt] (0,.2) rectangle (%s,.65);" % f(X(1 / 6)),
          r"\node[anchor=west,text=otNavy] at (%s,.42) {$\dfrac{1}{6} \approx 0{,}17$};" % f(X(1 / 6) + .1)]
    return s


FIGURES["c2_corrige"] = tz(comparaison(), notes(0, -.6, [(r"$50$ lancers, c'est peu : la fréquence fluctue", "noteO"),
                                                          (r"sur des milliers de lancers d'un dé équilibré,", "noteV"),
                                                          (r"elle se rapprocherait de $\dfrac{1}{6}$", "noteV")]))
_B = _cours.urne([("otNavy", 5, "$5$ jetons bleus ($B$)"), (JAUNE, 2, "$2$ jetons jaunes ($J$)")])
FIGURES["c3_enonce"] = _B
_s, _yb = arbre([("$B$", r"$\dfrac{5}{7}$"), ("$J$", r"$\dfrac{2}{7}$")],
                {"$B$": [("$B$", r"$\dfrac{4}{6}$"), ("$J$", r"$\dfrac{2}{6}$")], "$J$": [("$B$", r"$\dfrac{5}{6}$"), ("$J$", r"$\dfrac{1}{6}$")]},
                verts={("$B$", "$B$")}, L=1.9, dy=.95, ecart=.7, feuille=lambda a, b: "$%s%s$" % (a.strip("$"), b.strip("$")),
                titres=[r"1\textsuperscript{er} jeton", r"2\textsuperscript{e} jeton"])
FIGURES["c3_corrige"] = tz(_s, notes(-.3, _yb - .4, [(r"après un bleu : $4$ bleus sur $6$ jetons", "noteN"),
                                                     (r"$P(BB) = \dfrac{5}{7} \times \dfrac{4}{6} = \dfrac{20}{42} = \dfrac{10}{21}$", "noteV")]))
DONNEES["boite"] = (5, 2)
D6, D4 = [1, 2, 3, 4, 5, 6], [1, 2, 3, 4]
_G = _cours.grille(D6, D4, lambda a, b: abs(a - b), {(a, b) for a in D6 for b in D4 if abs(a - b) == 1}, "dé à 6 faces", "dé à 4 faces")
FIGURES["c4_corrige"] = avec_notes(_G, notes(-.3, -4.15, [(r"$6 \times 4 = 24$ cases équiprobables", "noteN"),
                                                          (r"écart $1$ : $7$ cases, $P = \dfrac{7}{24}$", "noteV")]))
FIGURES["c5_corrige"] = tz(echelle([(.62, "otGreen!30", V, r"pointe en haut\\$620$ : $0{,}62$", V),
                                    (.38, "otSky", "otNavy", r"pointe en bas\\$380$ : $0{,}38$", "otNavy")]),
                           notes(0, -1.25, [(r"$1\,000$ lancers : fréquence $0{,}62$", "noteN"),
                                            (r"probabilité estimée à environ $0{,}6$", "noteV"),
                                            (r"une autre série donnera un nombre", "noteG"), (r"proche de $620$, pas forcément $620$", "noteG")]))

# ====================================================================== épreuve : la roue de la fête
ROUE = ["R", "J", "B", "J", "B", "B", "J", "B", "J", "B"]
FOND = {"R": "otRed!28", "J": "yellow!45", "B": "otNavy!16"}


def roue(R=1.45, cadre=()):
    s, n = [], len(ROUE)
    for k, c in enumerate(ROUE):
        a = 90 + 18 - k * 36
        s.append(r"\fill[%s] (0,0) -- (%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;" % (FOND[c], f(a), f(R), f(a), f(a - 36), f(R)))
    for k, c in enumerate(ROUE):
        a = 90 + 18 - k * 36
        s += [r"\draw[white,line width=1.2pt] (0,0) -- (%s:%s);" % (f(a), f(R)),
              r"\node[text=otInk] at (%s:%s) {$%s$};" % (f(a - 18), f(.66 * R), c)]
    for k, c in enumerate(ROUE):
        if c in cadre:
            a = 90 + 18 - k * 36
            s.append(r"\draw[otGreenDark,line width=2.6pt,line cap=butt] (%s:%s) arc[start angle=%s,end angle=%s,radius=%s];" % (f(a - 1.5), f(R + .1), f(a - 1.5), f(a - 34.5), f(R + .1)))
    s += [r"\draw[otNavy,line width=.9pt] (0,0) circle (%s);" % f(R), r"\fill[otNavy] (0,0) circle (1.6pt);",
          r"\fill[otOrange] (0,%s) -- (-.16,%s) -- (.16,%s) -- cycle;" % (f(R + .05), f(R + .36), f(R + .36))]
    return s


DONNEES["roue"] = ROUE
FIGURES["x_roue"] = tz(roue(), notes(1.75, .9, [(r"$1$ secteur rouge ($R$)", "noteN"), (r"$4$ secteurs jaunes ($J$)", "noteN"),
                                                (r"$5$ secteurs bleus ($B$)", "noteN")]))
FIGURES["x1_corrige"] = tz(roue(), notes(1.75, .9, [(r"$R$ : $1$ secteur", "noteN"), (r"$B$ : $5$ secteurs", "noteN"),
                                                    (r"aucun secteur commun :", "noteV"), (r"incompatibles", "noteV"),
                                                    (r"$J$ n'est ni $R$ ni $B$ :", "noteO"), (r"pas contraires", "noteO")]))
FIGURES["x2_corrige"] = tz(roue(cadre="J"), notes(1.75, .9, [(r"$10$ secteurs", "noteN"), (r"équiprobables", "noteN"),
                                                            (r"$4$ jaunes :", "noteV"), (r"$\dfrac{4}{10} = 0{,}4$", "noteV")]),
                           notes(-1.75, -1.75, [(r"$3$ couleurs, mais pas $3$ issues équiprobables", "noteO")]))
FIGURES["x3_corrige"] = tz(echelle([(.4, "otSky", "otNavy", r"$J$\\$0{,}4$", "otNavy"), (.1, "otGreen!30", V, r"$R$\\$0{,}1$", V),
                                    (.5, "otGreen!30", V, r"$B$\\$0{,}5$", V)]),
                           r"\draw[decorate,decoration={brace,amplitude=4pt},otGreenDark,line width=.8pt] (2.4,1.3) -- (6,1.3);",
                           r"\node[anchor=south,text=otGreenDark] at (4.2,1.55) {non $J$ : $0{,}6$};",
                           notes(0, -1.15, [(r"$1 - 0{,}4 = 0{,}6$, ou $0{,}1 + 0{,}5 = 0{,}6$", "noteV")]))
PR = {"$R$": "$0{,}1$", "$J$": "$0{,}4$", "$B$": "$0{,}5$"}
VAL = {"$R$": .1, "$J$": .4, "$B$": .5}


def dec(v):
    return ("$%s$" % ("%.2f" % v).rstrip("0").rstrip(".")).replace(".", "{,}")


_n1 = [(c, PR[c]) for c in PR]
_s, _yb = arbre(_n1, {a: _n1 for a in PR}, verts={(c, c) for c in PR}, L=2.0, dy=.72,
                feuille=lambda a, b: "%s : %s" % ("$%s%s$" % (a.strip("$"), b.strip("$")), dec(VAL[a] * VAL[b])),
                titres=[r"1\textsuperscript{er} tour", r"2\textsuperscript{e} tour"], pos2=.76)
FIGURES["x4_corrige"] = tz(_s, notes(-.3, _yb - .45, [(r"même couleur : $0{,}01 + 0{,}16 + 0{,}25 = 0{,}42$", "noteV")]))
RN = [("$R$", "$0{,}1$"), (r"non $R$", "$0{,}9$")]
VRN = {"$R$": .1, r"non $R$": .9}


_s, _yb = arbre(RN, {a: RN for a, _ in RN}, verts={("$R$", r"non $R$"), (r"non $R$", "$R$")}, L=1.9, dy=.62,
                feuille=lambda a, b: dec(VRN[a] * VRN[b]), titres=[r"1\textsuperscript{er} tour", r"2\textsuperscript{e} tour"])
FIGURES["x5_corrige"] = tz(_s, notes(-.3, _yb - .45, [(r"exactement un rouge : $0{,}09 + 0{,}09 = 0{,}18$", "noteV")]))
_s, _yb = arbre(RN, {a: RN for a, _ in RN}, verts={("$R$", "$R$"), ("$R$", r"non $R$"), (r"non $R$", "$R$")},
                oranges={(r"non $R$", r"non $R$")}, L=1.9, dy=.62,
                feuille=lambda a, b: dec(VRN[a] * VRN[b]), titres=[r"1\textsuperscript{er} tour", r"2\textsuperscript{e} tour"])
FIGURES["x6_corrige"] = tz(_s, notes(-.3, _yb - .45, [(r"aucun rouge : $0{,}9 \times 0{,}9 = 0{,}81$", "noteO"),
                                                      (r"au moins un rouge : $1 - 0{,}81 = 0{,}19$", "noteV"),
                                                      (r"$0{,}1 + 0{,}1$ compterait $RR$ deux fois", "noteG")]))
FIGURES["x7_corrige"] = tz(pile([r"$600$ tours", r"$600 \times 0{,}1$", r"environ $60$ rouges"], [r"$P(R) = 0{,}1$", ""]),
                           notes(-1.6, -2.85, [(r"un ordre de grandeur, pas un nombre exact", "noteG")]))
RELEVE = [("rouge", 24, .1), ("jaune", 78, .4), ("bleu", 98, .5)]
_s, _y = tableau((.75, 2.15, 3.75, 5.55), 6.45, ["couleur", "effectif", "fréquence", "probabilité"],
                 [[n, "$%d$" % k, dec(k / 200), dec(p)] for n, k, p in RELEVE] + [["total", "$200$", "$1$", "$1$"]],
                 [.62] * 4, [["otNavy", "otInk", V, "otInk"]] * 3 + [["otMuted", "otInk", "otInk", "otInk"]])
FIGURES["x8_corrige"] = tz(_s, notes(0, _y - .2, [(r"écarts de $0{,}01$ à $0{,}02$ : fluctuation normale", "noteV"),
                                                  (r"la probabilité reste $0{,}1$ à chaque tour", "noteV")]))
DONNEES["releve"] = RELEVE
