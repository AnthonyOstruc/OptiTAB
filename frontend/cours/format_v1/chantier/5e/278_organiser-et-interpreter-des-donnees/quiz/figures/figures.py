# -*- coding: utf-8 -*-
r"""Figures du quiz « Organiser et interpréter des données » (5e, notion 278).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : diagrammes en barres, bâtonnets de dépouillement, diagrammes
circulaire et semi-circulaire, graphique cartésien).
DONNEES garde les données réelles que verif_quiz.py recalcule (effectifs, fréquences, angles, moyennes).
Énoncés et contexte : données en bleu marine, sans vert et sans réponse ; corrigés : réponses en vert foncé,
erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : la mangeoire du club nature (80 oiseaux de 5 espèces observés en 5 matinées).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig278_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
figure, f, num = _c.figure, _c.f, _c.num
barres, secteurs, batonnets, depouillement, cartesien = _c.barres, _c.secteurs, _c.batonnets, _c.depouillement, _c.cartesien
COULEURS = _c.COULEURS
VE = "otGreenDark"
OR = "otOrange!85!black"
FIGURES = {}
DONNEES = {}


def suf(corr):
    return "corrige" if corr else "enonce"


def fin(nom, lignes, **donnees):
    FIGURES[nom] = figure(lignes)
    DONNEES[nom] = donnees
    return FIGURES[nom]


def note(x, y, texte, coul=VE, ancre="north west"):
    return r"\node[txt,anchor=%s,text=%s] at (%s,%s) {%s};" % (ancre, coul, f(x), f(y), texte)


def notes(x, y, *lignes, pas=0.42):
    """Lignes de texte ancrées en haut à gauche, de haut en bas ; une ligne = (texte, couleur, décalage en plus)."""
    L, yy = [], y
    for ligne in lignes:
        t_, c_ = ligne[0], ligne[1]
        yy -= ligne[2] if len(ligne) > 2 else 0
        L.append(note(x, yy, t_, c_))
        yy -= pas
    return L


def tableau(entetes, lignes, largeurs, coul=None, h=0.5, x0=0.0, y0=0.0):
    """Tableau : en-tête bleu ciel, lignes de texte ; coul[(r, k)] = couleur d'une case (r = 0 : 1re ligne)."""
    coul = coul or {}
    xs = [x0]
    for w in largeurs:
        xs.append(xs[-1] + w)
    R = len(lignes) + 1
    L = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(xs[-1]), f(y0 - h))]
    for k, e in enumerate(entetes):
        L.append(r"\node[cellule] at (%s,%s) {%s};" % (f((xs[k] + xs[k + 1]) / 2), f(y0 - h / 2), e))
    for r, ligne in enumerate(lignes):
        y = y0 - (r + 1) * h - h / 2
        for k, v in enumerate(ligne):
            if v == "":
                continue
            c = coul.get((r, k), "otInk")
            if k == 0:
                L.append(r"\node[txt,anchor=west,text=%s] at (%s,%s) {%s};" % (c, f(xs[0] + 0.15), f(y), v))
            else:
                L.append(r"\node[txt,text=%s] at (%s,%s) {%s};" % (c, f((xs[k] + xs[k + 1]) / 2), f(y), v))
    for r in range(R + 1):
        lw = ".8pt" if r in (0, 1, R) else ".45pt"
        L.append(r"\draw[otMuted!70,line width=%s] (%s,%s) -- (%s,%s);" % (lw, f(x0), f(y0 - r * h), f(xs[-1]), f(y0 - r * h)))
    for x in xs:
        L.append(r"\draw[otMuted!70,line width=.45pt] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y0 - R * h)))
    return L


def pct(v):
    """Pourcentage au format français : 37{,}5\\,\\%."""
    return num(round(v, 2)) + r"\,\%"


def points_etiquetes(ys, ux, uy, ancres, coul="otNavy", dx=0.0):
    """Valeurs écrites près des points d'un graphique cartésien (ancre choisie pour ne pas toucher la ligne)."""
    L = []
    dec = {"south": (0, .1), "north": (0, -.1), "east": (-.12, 0), "west": (.12, 0), "south east": (-.08, .08),
           "south west": (.08, .08)}
    for i, (y, a) in enumerate(zip(ys, ancres)):
        px, py = (i + .4) * ux + dx, y * uy
        ddx, ddy = dec[a]
        L.append(r"\node[txt,anchor=%s,text=%s,fill=white,inner sep=1.5pt] at (%s,%s) {%s};" % (a, coul, f(px + ddx), f(py + ddy), num(y)))
    return L


# ================================================================ quiz 1
# a1 : pointures des 28 élèves d'une classe
A1_EFF = {36: 3, 37: 5, 38: 7, 39: 6, 40: 4, 41: 3}
A1_ORDRE = [38, 36, 39, 40, 38, 37, 41, 39, 38, 37, 40, 36, 38, 39, 37, 41, 38, 39, 40, 37, 38, 36, 39, 41, 37, 40, 38, 39]


def a1(corr):
    u, nc = 0.62, 7
    L = [note(0, 0.45, r"pointures relevées", "otMuted")]
    for i, v in enumerate(A1_ORDRE):
        r_, k = divmod(i, nc)
        x, y = k * u, -r_ * u
        L.append(r"\draw[otMuted!70,line width=.45pt,fill=white] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + u), f(y - u)))
        L.append(r"\node[txt,text=otNavy] at (%s,%s) {%d};" % (f(x + u / 2), f(y - u / 2), v))
    if corr:
        L += notes(0, -4 * u - 0.25, (r"population : les $28$ élèves", VE),
                   (r"caractère : la pointure", VE),
                   (r"ses valeurs sont des nombres :", VE),
                   (r"caractère quantitatif", VE))
    return fin("a1_" + suf(corr), L, valeurs=list(A1_ORDRE), effectifs=dict(A1_EFF))


# a2 : dépouillement des glaces préférées (bâtonnets par paquets de cinq)
A2 = [("Vanille", 11), ("Chocolat", 9), ("Fraise", 6), ("Pistache", 4)]


def a2(corr):
    if corr:
        L = depouillement(A2, ["Parfum", "Comptage", "Effectif"], [2.1, 2.4, 1.5], vert=True, total=sum(e for _, e in A2))
        L += notes(0, -6 * 0.56 - 0.2, (r"un paquet = $5$ ; vanille : $5 + 5 + 1 = 11$", VE),
                   (r"total : $11 + 9 + 6 + 4 = 30$", VE))
    else:
        h = 0.56
        L = [r"\fill[otSky] (0,0) rectangle (4.5,%s);" % f(-h),
             r"\node[cellule] at (1.05,%s) {Parfum};" % f(-h / 2), r"\node[cellule] at (3.3,%s) {Comptage};" % f(-h / 2)]
        for r_, (cat, n) in enumerate(A2):
            y = -(r_ + 1) * h - h / 2
            L.append(r"\node[txt,anchor=west] at (.15,%s) {%s};" % (f(y), cat))
            L += batonnets(2.1 + .25, y, n, "otNavy")
        R = len(A2) + 1
        for r_ in range(R + 1):
            L.append(r"\draw[otMuted!70,line width=%s] (0,%s) -- (4.5,%s);" % (".8pt" if r_ in (0, 1, R) else ".45pt", f(-r_ * h), f(-r_ * h)))
        for x in (0, 2.1, 4.5):
            L.append(r"\draw[otMuted!70,line width=.45pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-R * h)))
    return fin("a2_" + suf(corr), L, effectifs=dict(A2))


# a3 : activités des 32 adhérents d'un centre de loisirs
A3 = [("Escalade", 12), ("Kayak", 10), ("Tir à l'arc", 6), ("Équitation", 4)]


def a3(corr):
    tot = sum(e for _, e in A3)
    if corr:
        lignes = [[n, str(e), pct(100 * e / tot)] for n, e in A3] + [["Total", str(tot), r"100\,\%"]]
        coul = {(0, 2): VE, (4, 1): VE}
        coul.update({(r_, 2): "otMuted" for r_ in range(1, 5)})
        L = tableau(["Activité", "Effectif", "Fréquence"], lignes, [2.3, 1.5, 2.2], coul)
        L += notes(0, -6 * 0.5 - 0.2, (r"effectif total : $12 + 10 + 6 + 4 = 32$", VE))
        L += notes(0, -6 * 0.5 - 0.68, (r"escalade : $\dfrac{12}{32} = \dfrac{3}{8} = 0{,}375 = 37{,}5\,\%$", VE))
    else:
        L = tableau(["Activité", "Effectif"], [[n, str(e)] for n, e in A3], [2.3, 1.5])
    return fin("a3_" + suf(corr), L, effectifs=dict(A3))


# a4 : couleur des yeux des 50 élèves de deux classes
A4 = [("Marron", 24), ("Bleus", 10), ("Verts", 9), ("Noirs", 7)]


def a4(corr):
    tot = sum(e for _, e in A4)
    if not corr:
        L = tableau(["Couleur des yeux", "Effectif"], [[n, str(e)] for n, e in A4], [3.3, 1.5])
        return fin("a4_enonce", L, effectifs=dict(A4))
    Lb, h = 6.4, 0.7
    L, x = [], 0.0
    for i, (n, e) in enumerate(A4):
        w = Lb * e / tot
        L.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (COULEURS[i], f(x), f(x + w), f(h)))
        L.append(r"\node[txt,anchor=south] at (%s,%s) {%s};" % (f(x + w / 2), f(h + .08), n))
        L.append(r"\node[txt,text=%s,anchor=north] at (%s,-.1) {%s};" % (VE, f(x + w / 2), pct(100 * e / tot)))
        x += w
        if i < len(A4) - 1:
            L.append(r"\draw[white,line width=1.2pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(h)))
    L.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(Lb), f(h)))
    L += [note(0, -0.6, r"bleus : $\dfrac{10}{50} = \dfrac{1}{5} = 20\,\%$", VE),
          note(0, -1.45, r"verts : $\dfrac{9}{50} = 18\,\%$, et non $9\,\%$", OR),
          note(0, -2.3, r"total : $48 + 20 + 18 + 14 = 100$, soit $100\,\%$", VE),
          note(0, -2.72, r"marron : $48\,\%$, un peu moins de la moitié", VE)]
    return fin("a4_corrige", L, effectifs=dict(A4))


# a5 : part des filles dans quatre clubs
A5 = [("Tennis", 9, 20), ("Rugby", 6, 25), ("Escrime", 21, 30), ("Aviron", 13, 50)]


def a5(corr):
    if not corr:
        L = tableau(["Club", "Filles", "Adhérents"], [[n, str(a), str(b)] for n, a, b in A5], [2.0, 1.3, 2.1])
        return fin("a5_enonce", L, clubs=[list(t) for t in A5])
    Lb, h, pas = 3.2, 0.38, 0.62
    L = []
    for r_, (n, a, b) in enumerate(A5):
        y = -r_ * pas
        w = Lb * a / b
        L.append(r"\node[txt,anchor=east] at (-.12,%s) {%s};" % (f(y + h / 2), n))
        L.append(r"\fill[otGreen!45] (0,%s) rectangle (%s,%s);" % (f(y), f(w), f(y + h)))
        L.append(r"\draw[otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (f(y), f(Lb), f(y + h)))
        L.append(r"\node[txt,anchor=west,text=%s] at (%s,%s) {$%d$ sur $%d$ : $%s$};" % (VE, f(Lb + .12), f(y + h / 2), a, b, pct(100 * a / b)))
    L += notes(-1.3, -4 * pas - 0.05, (r"chaque barre : $100\,\%$ des adhérents du club", "otMuted"),
               (r"on compare les fréquences, pas les effectifs", VE))
    return fin("a5_corrige", L, clubs=[list(t) for t in A5])


# ================================================================ quiz 2
# b1 : tickets vendus par spectacle d'un festival
B1 = [("Cirque", 120), ("Théâtre", 80), ("Concert", 140), ("Magie", 60), ("Danse", 100)]


def b1(corr):
    et, hs = [n for n, _ in B1], [e for _, e in B1]
    un, dx = 0.017, 1.25
    L = barres(et, hs, 160, 20, unite=un, dx=dx, larg=.3, titre_y="nombre de tickets vendus", titre_x="spectacle")
    L = [l_.replace(r"\node[txt,anchor=north]", r"\node[petit,anchor=north]", 1) if "anchor=north] at" in l_ and ",-.12)" in l_ else l_
         for l_ in L]
    if corr:
        i = et.index("Concert")
        x, hy = (i + .7) * dx, 140 * un
        L += [r"\draw[barreV] (%s,0) rectangle (%s,%s);" % (f(x - .3), f(x + .3), f(hy)),
              r"\draw[lecture] (%s,%s) -- (0,%s);" % (f(x - .3), f(hy), f(hy)),
              r"\node[txt,anchor=south,text=%s] at (%s,%s) {$140$};" % (VE, f(x), f(hy + .06))]
    return fin("b1_" + suf(corr), L, tickets=dict(B1))


# b2 : croissants vendus par deux boulangeries ; axe de l'énoncé à partir de 200
B2 = [("du Port", 260), ("de la Gare", 220)]


def b2(corr):
    et, hs = [n for n, _ in B2], [e for _, e in B2]
    if not corr:
        L = barres(et, hs, 270, 10, unite=.045, dx=2.0, larg=.42, y0=200, titre_y="croissants vendus", style="barre",
                   lab_pas=10)
        return fin("b2_enonce", L, ventes=dict(B2), y0=200)
    L = barres(et, hs, 300, 50, unite=.009, dx=2.0, larg=.42, titre_y="croissants vendus (axe à partir de 0)",
               style="barreV", valeurs=True, lab_pas=50)
    L += notes(-0.4, -0.75, (r"depuis $0$ : $260$ et $220$ sont proches", VE),
               (r"$260 - 220 = 40$ ; et $3 \times 220 = 660$", VE),
               (r"énoncé : l'axe commence à $200$", OR),
               (r"et les hauteurs trompent", OR))
    return fin("b2_corrige", L, ventes=dict(B2))


# b3 : instruments des 36 élèves d'un atelier de musique
B3 = [("Guitare", 15), ("Piano", 9), ("Batterie", 8), ("Violon", 4)]


def b3(corr):
    tot = sum(e for _, e in B3)
    if not corr:
        L = tableau(["Instrument", "Effectif"], [[n, str(e)] for n, e in B3], [2.3, 1.5])
        return fin("b3_enonce", L, effectifs=dict(B3))
    L = secteurs([(n, e * 360 / tot, r"%s°" % num(e * 360 / tot)) for n, e in B3], r=1.3, vert=True)
    L += notes(-2.6, -2.35, (r"$1$ élève : $360^\circ \div 36 = 10^\circ$", VE),
               (r"guitare : $15 \times 10^\circ = 150^\circ$", VE),
               (r"contrôle : $150 + 90 + 80 + 40 = 360$", VE))
    return fin("b3_corrige", L, effectifs=dict(B3))


# b4 : temps de Maëlle sur six tours de piste, en secondes
B4 = [47, 52, 47, 41, 55, 46]


def b4(corr):
    un, dx = 0.045, 0.85
    L = barres([str(i + 1) for i in range(6)], B4, 60, 10, unite=un, dx=dx, larg=.26, titre_y="temps (s)", titre_x="tour",
               valeurs=not corr, couleur_val="otInk")
    if corr:
        m = sum(B4) / len(B4)
        W = 6.2 * dx
        L += [r"\draw[moy] (0,%s) -- (%s,%s);" % (f(m * un), f(W + .1), f(m * un))]
        L += notes(-0.4, -1.0, (r"pointillés : la moyenne, $48$ s", VE),
                   (r"somme : $47 + 52 + 47 + 41 + 55 + 46 = 288$", VE),
                   (r"$6$ tours : $288 \div 6 = 48$", VE),
                   (r"le $47$ compte deux fois", OR))
    return fin("b4_" + suf(corr), L, temps=list(B4))


# b5 : la moyenne de Hugo sur quatre contrôles est 13
B5 = {"n": 4, "moyenne": 13, "nouvelle": 18}


def b5(corr):
    u, dx, lg = 0.11, 0.85, 0.27
    if not corr:
        L = []
        for i in range(4):
            x = i * 1.9
            L.append(r"\draw[otNavy,line width=.7pt,fill=otSky] (%s,0) rectangle (%s,.8);" % (f(x), f(x + .85)))
            L.append(r"\node[txt,text=otNavy] at (%s,.4) {?};" % f(x + .425))
            L.append(r"\node[petit,anchor=north] at (%s,-.08) {contrôle %d};" % (f(x + .425), i + 1))
        L.append(r"\node[txt,anchor=west,text=otNavy] at (0,-.85) {moyenne des quatre notes : $13$ sur $20$};")
        return fin("b5_enonce", L, **B5)
    L = []
    for k in range(0, 21, 5):
        L += [r"\draw[axeS] (-.08,%s) -- (0,%s);" % (f(k * u), f(k * u)), r"\node[petit,anchor=east] at (-.12,%s) {%d};" % (f(k * u), k)]
    vals = [13, 13, 13, 13, 18]
    for i, v in enumerate(vals):
        x = (i + .7) * dx
        st = "barreV" if i < 4 else "barreO"
        L.append(r"\draw[%s] (%s,0) rectangle (%s,%s);" % (st, f(x - lg), f(x + lg), f(v * u)))
        L.append(r"\node[petit,anchor=north] at (%s,-.08) {%s};" % (f(x), "C%d" % (i + 1)))
    W = 5.3 * dx
    L += [r"\draw[axeS] (0,0) -- (%s,0);" % f(W), r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (0,%s);" % f(21 * u + .2),
          r"\draw[moy] (0,%s) -- (%s,%s);" % (f(14 * u), f(W), f(14 * u))]
    L += notes(-0.4, -0.55, (r"pointillés : la nouvelle moyenne, $14$", VE),
               (r"quatre notes de $13$ : $4 \times 13 = 52$ points", VE),
               (r"avec $18$ : $(52 + 18) \div 5 = 70 \div 5 = 14$", VE),
               (r"et non $(13 + 18) \div 2 = 15{,}5$", OR))
    return fin("b5_corrige", L, **B5)


# ================================================================ épreuve : la mangeoire du club nature
ESP = [("Mésanges", 28), ("Moineaux", 22), ("Pinsons", 16), ("Rouges-gorges", 10), ("Merles", 4)]
MAT = [14, 19, 12, 21, 14]
MLAB = ["1re", "2e", "3e", "4e", "5e"]
UX, UY = 0.95, 0.1
ANCRES = ["north", "south", "north", "south", "north"]
TOT = sum(e for _, e in ESP)


def table_especes(coul=None, total=False, freq=False, y0=0.0):
    lignes = [[n, str(e)] + ([pct(100 * e / TOT)] if freq else []) for n, e in ESP]
    if total:
        lignes.append(["Total", str(TOT)] + ([r"100\,\%"] if freq else []))
    ent = ["Espèce", "Effectif"] + (["Fréquence"] if freq else [])
    return tableau(ent, lignes, [3.1, 1.5] + ([2.2] if freq else []), coul, y0=y0)


def graphe(moy=False, coul_pts=None, x0=0.0, y0=0.0):
    L = cartesien(MLAB, MAT, 25, 5, 5, UX, UY, "matinée", "nombre d'oiseaux",
                  moyenne=16 if moy else None, moy_txt=r"moyenne :\\16" if moy else "")
    L += points_etiquetes(MAT, UX, UY, ANCRES)
    for i in (coul_pts or []):
        L.append(r"\fill[%s] (%s,%s) circle (2.6pt);" % (VE, f((i + .4) * UX), f(MAT[i] * UY)))
    return [r"\begin{scope}[shift={(%s,%s)}]" % (f(x0), f(y0))] + L + [r"\end{scope}"]


def x_contexte():
    L = table_especes()
    L += graphe(x0=0.7, y0=-6.4)
    return fin("x_contexte", L, especes=dict(ESP), matinees=list(MAT))


def x1():
    L = table_especes(coul={(5, 1): VE, (5, 0): VE}, total=True)
    L += notes(0, -7 * 0.5 - 0.2, (r"$28 + 22 + 16 + 10 + 4 = 80$", VE),
               (r"$5$ espèces, mais $80$ oiseaux", VE))
    return fin("x1_corrige", L)


def x2():
    L = table_especes(coul={(r_, 0): VE for r_ in range(5)})
    L += notes(0, -6 * 0.5 - 0.2, (r"caractère : l'espèce de l'oiseau", VE),
               (r"ses valeurs sont des mots : qualitatif", VE),
               (r"quantitatif : des nombres (une note)", OR))
    return fin("x2_corrige", L)


def x3():
    coul = {(r_, 2): "otMuted" for r_ in range(6)}
    coul.update({(1, 2): VE, (1, 0): VE, (1, 1): VE})
    L = table_especes(coul=coul, total=True, freq=True)
    L += notes(0, -7 * 0.5 - 0.2, (r"moineaux : $\dfrac{22}{80} = 0{,}275 = 27{,}5\,\%$", VE))
    return fin("x3_corrige", L)


def x4():
    Lb, h = 6.4, 0.6
    L, x = [], 0.0
    for i, (n, e) in enumerate(ESP):
        w = Lb * e / TOT
        fill = "otGreen!55" if i < 2 else "otMuted!25"
        L.append(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (fill, f(x), f(x + w), f(h)))
        x += w
        if i < len(ESP) - 1:
            L.append(r"\draw[white,line width=1.2pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(h)))
    L.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(Lb), f(h)))
    xm = Lb / 2
    L += [r"\draw[otOrange!85!black,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-.12) -- (%s,%s);" % (f(xm), f(xm), f(h + .12)),
          r"\node[txt,anchor=south,text=%s] at (%s,%s) {moitié : $40$};" % (OR, f(xm), f(h + .14)),
          r"\node[txt,anchor=south,text=%s] at (%s,%s) {mésanges et moineaux : $50$};" % (VE, f(Lb * 25 / TOT), f(-.75)),
          r"\draw[%s,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (0,-.2) -- (%s,-.2);" % (VE, f(Lb * 50 / TOT))]
    L += notes(0, -1.0, (r"$28 + 22 = 50$ et $50 > 40$", VE),
               (r"$\dfrac{50}{80} = 0{,}625 = 62{,}5\,\%$, plus de $50\,\%$", VE, 0.1))
    return fin("x4_corrige", L, moitie=TOT / 2, deux=28 + 22)


def x5():
    L = secteurs([(n, e * 360 / TOT, r"%s°" % num(e * 360 / TOT)) for n, e in ESP], r=1.25, vert=True)
    L += notes(-2.7, -2.35, (r"$1$ oiseau : $360^\circ \div 80 = 4{,}5^\circ$", VE),
               (r"mésanges : $28 \times 4{,}5^\circ = 126^\circ$", VE))
    return fin("x5_corrige", L, angles=[e * 360 / TOT for _, e in ESP])


def x6():
    r = 1.45
    L = secteurs([(n, e * 180 / TOT, r"%s°" % num(e * 180 / TOT)) for n, e in ESP], r=r, depart=180, demi=True, vert=True)
    L = [l_ for l_ in L if "{Rouges-gorges" not in l_ and "{Merles" not in l_]
    L += [r"\node[txt,align=center,anchor=west] at (20.25:%s) {Rouges-gorges\\\textcolor{%s}{22{,}5°}};" % (f(r + .15), VE),
          r"\node[txt,align=center,anchor=north west] at (%s,-.08) {Merles\\\textcolor{%s}{9°}};" % (f(r + .05), VE)]
    L += notes(-2.3, -0.85, (r"demi-disque : $180^\circ$ pour les $80$ oiseaux", VE),
               (r"rouges-gorges : $\dfrac{10}{80} \times 180^\circ = 22{,}5^\circ$", VE, 0.1))
    return fin("x6_corrige", L, angles=[e * 180 / TOT for _, e in ESP])


def x7():
    L = graphe(moy=True)
    L += notes(-0.5, -1.0, (r"$14 + 19 + 12 + 21 + 14 = 80$", VE),
               (r"$5$ matinées : $80 \div 5 = 16$", VE),
               (r"les deux $14$ comptent", OR))
    return fin("x7_corrige", L)


def x8():
    L = graphe(moy=True, coul_pts=[i for i, v in enumerate(MAT) if v > 16])
    L += notes(-0.5, -1.0, (r"au-dessus de $16$ : deux matinées ($19$ et $21$)", VE),
               (r"aucune matinée à $16$ exactement", OR),
               (r"sans la matinée de $21$ : $59 \div 4 = 14{,}75$", OR))
    return fin("x8_corrige", L)


for _corr in (False, True):
    a1(_corr)
    a2(_corr)
    a3(_corr)
    a4(_corr)
    a5(_corr)
    b1(_corr)
    b2(_corr)
    b3(_corr)
    b4(_corr)
    b5(_corr)
x_contexte()
x1()
x2()
x3()
x4()
x5()
x6()
x7()
x8()
