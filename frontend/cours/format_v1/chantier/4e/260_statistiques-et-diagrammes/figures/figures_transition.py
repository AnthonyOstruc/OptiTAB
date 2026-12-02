# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées dans figures.py : mêmes fonctions (figure, barres,
histo, camembert, serie, rangs_tableau, comparaison, num) et mêmes données (DONNEES). Noms : en<id> (énoncé),
tr<id>_q<k> (corrigé, question k), cours_<sujet> (cours)."""

PALE = ["otSky", "otOrange!22", "otGreen!24", "otNavy!16", "otMuted!20"]
VERT_PALE = "otGreen!28"


def _t(x, y, txt, ancre="center", coul="otInk", style="txt", align=None):
    al = (",align=%s" % align) if align else ""
    return r"\node[%s,anchor=%s,text=%s%s] at (%.3f,%.3f) {%s};" % (style, ancre, coul, al, x, y, txt)


def _pc(v):
    """Pourcentage en notation française, pour une formule : 26{,}7\\,\\%."""
    s = ("%.1f" % v).replace(".0", "") if abs(v - round(v)) > 1e-9 else "%d" % round(v)
    return s.replace(".", "{,}") + r"\,\%"


def bande(parts, L=8.4, h=.62, y=0, x0=0, cols=None, dessous=True, fs="txt"):
    """Bande partagée proportionnellement : parts = [(nom_dessous, valeur, texte_dedans)] ; cols = couleurs claires."""
    tot = float(sum(v for _, v, _ in parts))
    s, x = [], x0
    for i, (nom, v, t) in enumerate(parts):
        w = L * v / tot
        col = (cols or PALE)[i % len(cols or PALE)]
        s.append(r"\fill[%s] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (col, x, y, x + w, y + h))
        if t:
            c = "otGreenDark" if col == VERT_PALE else "otInk"
            s.append(_t(x + w / 2, y + h / 2, t, coul=c, style=fs))
        if nom and dessous:
            s.append(_t(x + w / 2, y - .1, nom, "north", style="petit", align="center"))
        x += w
    x = x0
    for nom, v, t in parts[:-1]:
        x += L * v / tot
        s.append(r"\draw[white,line width=1.6pt] (%.3f,%.3f) -- (%.3f,%.3f);" % (x, y, x, y + h))
    s.append(r"\draw[otNavy,line width=.7pt] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (x0, y, x0 + L, y + h))
    return s


def crochet(xa, xb, y, txt, coul="otGreenDark", haut=True):
    """Crochet horizontal au-dessus (haut) ou au-dessous d'une bande, texte à l'extérieur."""
    d = .12 if haut else -.12
    s = [r"\draw[%s,line width=.7pt] (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f);"
         % (coul, xa, y, xa, y + d, xb, y + d, xb, y)]
    s.append(_t((xa + xb) / 2, y + d + (.08 if haut else -.08), txt, "south" if haut else "north", coul, align="center"))
    return s


def cartes(vals, w=.74, y=0, x0=0, vert=(), orange=(), haut=None):
    s = []
    for i, v in enumerate(vals):
        x = x0 + i * w
        if i in vert:
            st = "draw=otGreenDark,fill=otGreen!18,text=otGreenDark"
        elif i in orange:
            st = "draw=otOrange!85!black,fill=otOrange!20,text=otInk"
        else:
            st = "draw=otNavy,fill=otSky,text=otInk"
        lab = v if isinstance(v, str) else "$%s$" % num(v)
        s.append(r"\node[%s,line width=.7pt,minimum width=%.2fcm,minimum height=.62cm,inner sep=0pt,"
                 r"rounded corners=1.5pt] at (%.3f,%.3f) {%s};" % (st, w - .08, x, y, lab))
        if haut and haut[i]:
            s.append(_t(x, y + .55, haut[i], style="petit"))
    return s


def camembert_vert(parts, vert, r=1.5):
    """parts : [(étiquette, angle, texte sous l'étiquette)] ; secteurs d'indices vert en vert, les autres en bleu pâle."""
    s, a = [], 90
    for i, (lab, ang, txt) in enumerate(parts):
        col = "otGreen!60" if i in vert else ("otNavy!22" if i % 2 == 0 else "otNavy!10")
        s.append(r"\fill[%s] (0,0) -- (%.3f:%.2f) arc[start angle=%.3f,end angle=%.3f,radius=%.2f] -- cycle;"
                 % (col, a, r, a, a - ang, r))
        a -= ang
    a = 90
    for lab, ang, txt in parts:
        s.append(r"\draw[white,line width=1.2pt] (0,0) -- (%.3f:%.2f);" % (a, r))
        a -= ang
    s.append(r"\draw[otNavy,line width=.8pt] (0,0) circle (%.2f);" % r)
    a = 90
    for i, (lab, ang, txt) in enumerate(parts):
        m = a - ang / 2
        c = "otGreenDark" if i in vert else "otInk"
        s.append(r"\node[txt,align=center,anchor=%s,text=%s] at (%.3f:%.2f) {%s\\%s};" % (_ancre(m), c, m, r + .15, lab, txt))
        a -= ang
    return s


def axe_gradue(vmin, vmax, pas, u, y=0, fmt=None, x0=0):
    """Droite graduée horizontale, graduations étiquetées sous l'axe."""
    s = [r"\draw[axeS,-{Stealth[length=2mm]}] (%.3f,%.3f) -- (%.3f,%.3f);" % (x0, y, x0 + (vmax - vmin) * u + .45, y)]
    k = vmin
    while k <= vmax + 1e-9:
        x = x0 + (k - vmin) * u
        s.append(r"\draw[axeS] (%.3f,%.3f) -- (%.3f,%.3f);" % (x, y - .06, x, y + .06))
        s.append(_t(x, y - .12, (fmt or num)(k), "north", style="petit"))
        k += pas
    return s


# ================================================================== ÉNONCÉS
SPN, SPE = [n for n, _ in DONNEES["2684"]], [e for _, e in DONNEES["2684"]]
FIGURES["en2684"] = figure(barres(SPN, SPE, 9, 1, unite=.4, dx=1.45, larg=.42, titre_x="sport préféré",
                                  titre_y="effectif", fs_etiq="petit", vide=True))

NOTES_LEO = [12, 15, 8, 17, 13]          # ordre de l'énoncé
assert sorted(NOTES_LEO) == DONNEES["2686"]
FIGURES["en2686"] = figure(cartes(NOTES_LEO, w=.9, haut=["n° %d" % k for k in range(1, 6)])
                           + [_t(1.8, 1.05, r"les notes de Léo (sur $20$)", "south", "otNavy")])

SARAH = [("Mathématiques", 14, 4), ("Français", 12, 3), ("Histoire", 15, 2), ("Sport", 18, 1)]


def bulletin():
    s = [_t(0, .55, "matière", "west", style="petit"), _t(3.5, .55, "note", style="petit"),
         _t(4.35, .55, "coefficient (poids de la note)", "west", style="petit")]
    for j, (mat, note, co) in enumerate(SARAH):
        y = -j * .72
        s.append(_t(0, y, mat, "west"))
        s += cartes([note], w=.8, y=y, x0=3.5)
        for k in range(co):
            x = 4.4 + k * .4
            s.append(r"\fill[otNavy!60] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (x, y - .15, x + .3, y + .15))
        s.append(_t(4.4 + co * .4 + .08, y, r"$\times %d$" % co, "west", "otNavy"))
    return figure(s)


FIGURES["en2688"] = bulletin()

VENTES = [("lundi", 45), ("mardi", 52), ("mercredi", 38), ("jeudi", 61), ("vendredi", 70), ("samedi", 84),
          ("dimanche", 57)]
assert sorted(v for _, v in VENTES) == DONNEES["2693"]


def tableur():
    lignes = [("Jour", "Glaces vendues")] + [(j, "%d" % v) for j, v in VENTES] + [
        ("Total", r"\texttt{=SOMME(B2:B8)}"), ("Moyenne", "?")]
    cw = (.55, 2.0, 2.85)
    h = .46
    X = [0, cw[0], cw[0] + cw[1], sum(cw)]
    n = len(lignes) + 1
    s = [r"\fill[otSky] (0,0) rectangle (%.3f,%.3f);" % (X[3], -h),
         r"\fill[otSky] (0,%.3f) rectangle (%.3f,%.3f);" % (-h, X[1], -n * h)]
    for k in range(n + 1):
        s.append(r"\draw[otMuted!55,line width=.5pt] (0,%.3f) -- (%.3f,%.3f);" % (-k * h, X[3], -k * h))
    for x in X:
        s.append(r"\draw[otMuted!55,line width=.5pt] (%.3f,0) -- (%.3f,%.3f);" % (x, x, -n * h))
    s.append(_t((X[1] + X[2]) / 2, -h / 2, "A", style="petit"))
    s.append(_t((X[2] + X[3]) / 2, -h / 2, "B", style="petit"))
    for i, (a, b) in enumerate(lignes, 1):
        y = -(i + .5) * h
        s.append(_t(X[1] / 2, y, "%d" % i, style="petit"))
        s.append(_t(X[1] + .1, y, a, "west"))
        s.append(_t(X[2] + .1, y, b, "west", "otNavy" if i > 1 else "otInk"))
    return figure(s)


FIGURES["en2693"] = tableur()


def deux_groupes():
    s = []
    for x0, nb, moy, nom, col in ((0, 24, r"$12{,}5$", "4e A", "otNavy"), (3.4, 26, r"$11{,}5$", "4e B", "otOrange!85!black")):
        for k in range(nb):
            c, l = k % 6, k // 6
            s.append(r"\fill[%s] (%.3f,%.3f) circle (3.2pt);" % (col, x0 + c * .4, -l * .4))
        s.append(_t(x0 + 1.0, .45, r"%s : $%d$ élèves" % (nom, nb), "south", col))
        s.append(_t(x0 + 1.0, -2.25, r"moyenne %s" % moy, "north", col))
    return figure(s)


FIGURES["en2694"] = deux_groupes()

SAL = DONNEES["2695"]


def salaires(corrige=False):
    moy = sum(SAL) / len(SAL)
    etiq = [""] * 8 + ["directrice"]
    vert = tuple(i for i, v in enumerate(SAL) if v < moy) if corrige else ()
    s = barres(etiq, SAL, 8000, 1000, unite=.00045, dx=.66, larg=.22, titre_y="salaire mensuel (€)", lab_pas=2000,
               vert=vert, orange=(8,), fs_etiq="petit")
    if corrige:
        W = 9.2 * .66
        y = moy * .00045
        s.append(r"\draw[seuil] (0,%.3f) -- (%.3f,%.3f);" % (y, W, y))
        s.append(_t(W + .08, y, r"moyenne\\$\approx 2\,478$ €", "west", "otOrange!80!black", align="left"))
        s.append(_t(W / 2, -.62, r"$7$ salaires sur $9$ sont sous la moyenne", "north", "otGreenDark"))
    return figure(s)


FIGURES["en2695"] = salaires()
FIGURES["tr2695_q3"] = salaires(True)

FIGURES["en2696"] = figure(cartes([8, 11, "$x$", 14, 9], w=.85, orange=(2,))
                           + [_t(1.7, .55, r"moyenne des cinq valeurs : $11$", "south", "otNavy")])

AGES, EFF_AGES = DONNEES["2704"]
FIGURES["en2704"] = figure(barres([str(a) for a in AGES], EFF_AGES, 11, 1, unite=.3, dx=1.0, larg=.09,
                                  titre_x="âge (ans)", titre_y="effectif", valeurs="tous", couleur_val="otInk",
                                  lab_pas=2))


# ================================================================== CORRIGÉS
# --- 2684
FIGURES["tr2684_q3"] = figure(bande([(n, e, "$%s$" % _pc(100 * e / 25)) for n, e in DONNEES["2684"]], L=8.6)
                              + crochet(0, 8.6, .74, r"$25$ élèves $= 100\,\%$"))


def avant_apres_2684():
    av = SPE
    ap = SPE[:4] + [SPE[4] + 5]
    cols = ["otNavy!16", "otMuted!14", "otMuted!14", "otMuted!14", "otOrange!25"]
    L = 7.0
    s = []
    for y, eff, nom in ((1.35, av, r"avant\\$25$ élèves"), (0, ap, r"après\\$30$ élèves")):
        tot = sum(eff)
        txt = ["$%s$" % _pc(100 * eff[0] / tot).replace(r"\,\%", r"\,\%")] + [""] * 3 + ["$%s$" % _pc(100 * eff[4] / tot)]
        if tot == 30:
            txt = [r"$\approx %s$" % _pc(round(100 * eff[0] / tot, 1)), "", "", "",
                   r"$\approx %s$" % _pc(round(100 * eff[4] / tot, 1))]
        s += bande([("", e, t) for e, t in zip(eff, txt)], L=L, h=.6, y=y, cols=cols, dessous=False)
        s.append(_t(-.15, y + .3, nom, "east", style="petit", align="right"))
    x = 0
    for n, e in zip(SPN, av):
        w = L * e / 25
        s.append(_t(x + w / 2, 2.05, n.lower(), "south", style="petit"))
        x += w
    s.append(_t(L / 2, -.15, r"football : toujours $8$ élèves, mais sur $30$ au lieu de $25$",
                "north", "otGreenDark", style="petit"))
    return figure(s)


FIGURES["tr2684_q6"] = avant_apres_2684()


# --- 2685 : la moyenne, point d'équilibre
def equilibre_2685():
    s = barres([str(v) for v in FR[0]], FR[1], 10, 1, unite=.3, dx=1.2, larg=.09, titre_y="effectif",
               valeurs="tous", couleur_val="otInk", lab_pas=2)
    moy = sum(v * e for v, e in zip(*FR)) / sum(FR[1])
    x = (moy + .7) * 1.2
    s.append(r"\fill[otGreenDark] (%.3f,-.05) -- (%.3f,-.38) -- (%.3f,-.38) -- cycle;" % (x, x - .16, x + .16))
    s.append(_t(x, -.5, r"moyenne $%s$ : le point d'équilibre des bâtons" % num(round(moy, 1)), "north", "otGreenDark"))
    s.append(_t(3.1, -.95, "nombre de frères et sœurs", "north", style="petit"))
    return figure(s)


FIGURES["tr2685_q6"] = equilibre_2685()

# --- 2686
FIGURES["tr2686_q3"] = figure(bande([("les $5$ premières notes", 65, "$65$"), (r"6\textsuperscript{e} note", 19, "$19$")],
                                    L=8.4, cols=["otNavy!16", VERT_PALE])
                              + crochet(0, 8.4, .74, r"somme nécessaire : $14 \times 6 = 84$"))
_L4 = 8.6
FIGURES["tr2686_q4"] = figure(bande([("", 65, r"$5$ notes : $65$"), ("", 31, r"il manque $31$")], L=_L4,
                                    cols=["otNavy!16", "otOrange!25"], dessous=False)
                              + crochet(0, _L4, .74, r"somme nécessaire : $16 \times 6 = 96$")
                              + crochet(_L4 * 65 / 96, _L4 * 85 / 96, -.08, r"une note : $20$ au plus",
                                        "otOrange!80!black", haut=False))


# --- 2687 : une valeur extrême
def extreme_2687():
    vals = [5, 7, 9, 9, 11, 12, 15, 100]
    u = .08
    s = axe_gradue(0, 100, 10, u)
    vu = {}
    for v in vals:
        j = vu.get(v, 0)
        vu[v] = j + 1
        s.append(r"\fill[otNavy] (%.3f,%.3f) circle (2.2pt);" % (v * u, .22 + j * .17))
    s.append(_t(100 * u, .4, "$100$", "south", "otNavy"))
    med, moy = 10, sum(vals) / len(vals)
    s.append(r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (%.3f,1.6) -- (%.3f,.62);" % (med * u, med * u))
    s.append(_t(med * u, 1.65, r"médiane $%d$" % med, "south", "otGreenDark"))
    s.append(r"\draw[otOrange!85!black,line width=.9pt,-{Stealth[length=2mm]}] (%.3f,1.05) -- (%.3f,.38);" % (moy * u, moy * u))
    s.append(_t(moy * u + .1, 1.05, r"moyenne $%d$, tirée par la valeur $100$" % moy, "west", "otOrange!80!black"))
    return figure(s)


FIGURES["tr2687_q6"] = extreme_2687()


# --- 2688
COURT = {"Mathématiques": "maths", "Français": "français", "Histoire": "histoire", "Sport": "sport"}


def coefficients_2688():
    s, x, w = [], 0, .6
    for mat, note, co in SARAH:
        xs = [x + k * w for k in range(co)]
        s += cartes([note] * co, w=w, x0=x)
        s += crochet(xs[0] - .3, xs[-1] + .3, -.42, r"%s\\$\times %d$" % (COURT[mat], co),
                     "otNavy", haut=False)
        x = xs[-1] + w + .42
    tot = sum(n * c for _, n, c in SARAH)
    s.append(_t(x / 2 - .3, .5, r"chaque note écrite autant de fois que son coefficient", "south",
                style="petit"))
    s.append(_t(x / 2 - .3, -1.55, r"somme $%d$ ; moyenne $%d \div 10 = %d$" % (tot, tot, tot // 10),
                "north", "otGreenDark"))
    return figure(s)


FIGURES["tr2688_q2"] = coefficients_2688()


def un_point_2688():
    s = []
    for y, nom, co in ((.75, r"$+1$ en maths", 4), (0, r"$+1$ en sport", 1)):
        s.append(_t(2.0, y, nom, "east"))
        for k in range(co):
            x = 2.2 + k * .38
            s.append(r"\fill[otGreen!70] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (x, y - .14, x + .28, y + .14))
        s.append(_t(3.85, y, r"somme $+%d$, moyenne $+%s$" % (co, num(co / 10)), "west", "otGreenDark"))
    return figure(s)


FIGURES["tr2688_q5"] = un_point_2688()

# --- 2689
TRP = DONNEES["2689"]
FIGURES["tr2689_q2"] = figure(bande([(r"%s\\($%s$)" % (n.lower(), _pc(p)), p, "$%d$" % (p * 240 // 100)) for n, p in TRP],
                                    L=8.4)
                              + crochet(0, 8.4, .74, r"$240$ élèves $= 100\,\%$"))
FIGURES["tr2689_q6"] = figure(camembert_vert([(n, p * 3.6, "$%s°$" % num(round(p * 3.6, 1)).replace("{,}0", ""))
                                              for n, p in TRP], vert=(1, 2))
                              + [_t(0, -2.35, r"bus $+$ vélo : $144° + 54° = 198°$, soit $55\,\%$", "north", "otGreenDark")])

# --- 2692
FIGURES["tr2692_q5"] = figure(barres([str(v) for v in NO[0]], NO[1], 7, 1, unite=.42, dx=1.0, larg=.08,
                                     titre_x="note sur 20", titre_y="effectif", valeurs="tous", couleur_val="otInk",
                                     vert=(2, 3, 4, 5, 6))
                              + [_t(3.6, -1.0, r"au moins $10$ : $5 + 6 + 4 + 3 + 2 = 20$ élèves sur $25$", "north",
                                    "otGreenDark")])


def decalage_2692():
    u, dx = .4, .5
    X = lambda v: (v - 5) * dx
    W = X(19) + .5
    s = []
    axe_vertical(s, 7, 1, u, W)
    for v, e in zip(*NO):
        s.append(r"\draw[barre] (%.3f,0) rectangle (%.3f,%.3f);" % (X(v) - .08, X(v) + .08, e * u))
        s.append(r"\draw[barreO] (%.3f,0) rectangle (%.3f,%.3f);" % (X(v + 1) - .08, X(v + 1) + .08, e * u))
    for v in range(6, 20):
        s.append(_t(X(v), -.12, "%d" % v, "north", style="petit"))
    s.append(r"\draw[axeS] (0,0) -- (%.3f,0);" % W)
    s.append(r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (0,%.3f);" % (7 * u + .35))
    s.append(_t(.1, 7 * u + .3, "effectif", "south west", style="petit"))
    s.append(r"\draw[barre] (%.3f,%.3f) rectangle ++(.3,.22);" % (3.0, 7 * u + .45))
    s.append(_t(3.4, 7 * u + .56, "avant", "west"))
    s.append(r"\draw[barreO] (%.3f,%.3f) rectangle ++(.3,.22);" % (4.6, 7 * u + .45))
    s.append(_t(5.0, 7 * u + .56, r"après ($+1$ point)", "west"))
    s.append(_t(W / 2, -.55, r"tout glisse de $1$ : moyenne et médiane $+1$, étendue $12$", "north",
                "otGreenDark"))
    return figure(s)


FIGURES["tr2692_q6"] = decalage_2692()


# --- 2693
def etendue_2693():
    vals = [v for _, v in VENTES]
    jours = [j[:3] for j, _ in VENTES]
    imax, imin = vals.index(max(vals)), vals.index(min(vals))
    u, dx = .04, .86
    s = barres(jours, vals, 90, 10, unite=u, dx=dx, larg=.27, titre_y="glaces vendues", lab_pas=20,
               vert=(imax,), orange=(imin,), fs_etiq="petit")
    W = 7.2 * dx
    for i, c in ((imax, "otGreenDark"), (imin, "otOrange!80!black")):
        x = (i + .7) * dx
        s.append(_t(x, vals[i] * u + .06, "$%d$" % vals[i], "south", c))
        s.append(r"\draw[%s,line width=.6pt,dash pattern=on 2.5pt off 1.8pt] (%.3f,%.3f) -- (%.3f,%.3f);"
                 % (c, x + .27, vals[i] * u, W + .3, vals[i] * u))
    s.append(r"\draw[otGreenDark,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%.3f,%.3f) -- (%.3f,%.3f);"
             % (W + .3, min(vals) * u, W + .3, max(vals) * u))
    s.append(_t(W + .42, (max(vals) + min(vals)) / 2 * u, r"étendue\\$84 - 38 = 46$", "west", "otGreenDark",
                align="left"))
    return figure(s)


FIGURES["tr2693_q4"] = etendue_2693()
_we = sum(v for j, v in VENTES if j in ("samedi", "dimanche"))
_tot = sum(v for _, v in VENTES)
FIGURES["tr2693_q5"] = figure(bande([("du lundi au vendredi", _tot - _we, "$%d$" % (_tot - _we)),
                                     ("week-end", _we, "$%d$" % _we)], L=_tot * .02, cols=["otNavy!16", VERT_PALE])
                              + crochet(0, _tot * .02, .74, r"total de la semaine : $%d$" % _tot)
                              + [_t(_tot * .01, -.62, r"$141 \div 407 \approx 0{,}346$, soit environ $34{,}6\,\%$",
                                    "north", "otGreenDark")])

# --- 2694
FIGURES["tr2694_q3"] = figure(bande([(r"4e A : $24$ élèves", 300, r"somme $300$"),
                                     (r"4e B : $26$ élèves", 299, r"somme $299$")], L=8.0,
                                    cols=["otNavy!16", "otOrange!22"])
                              + crochet(0, 8.0, .74, r"$50$ élèves : $300 + 299 = 599$ points")
                              + [_t(4.0, -.62, r"moyenne : $599 \div 50 = 11{,}98$", "north", "otGreenDark")])


# --- 2695 : étendues
def etendues_2695():
    u = .001
    s = axe_gradue(0, 8000, 1000, u, fmt=lambda k: num(int(k)))
    vu = {}
    for v in SAL:
        j = vu.get(v, 0)
        vu[v] = j + 1
        s.append(r"\fill[%s] (%.3f,%.3f) circle (2.2pt);" % ("otOrange!85!black" if v == 8000 else "otNavy",
                                                              v * u, .22 + j * .17))
    for y, hi, txt, c in ((-.85, 8000, r"avec la directrice : $8\,000 - 1\,500 = 6\,500$ €", "otOrange!80!black"),
                          (-1.75, 2600, r"sans elle : $2\,600 - 1\,500 = 1\,100$ €", "otGreenDark")):
        s.append(r"\draw[%s,line width=.9pt,{Bar[width=5pt]}-{Bar[width=5pt]}] (%.3f,%.3f) -- (%.3f,%.3f);"
                 % (c, 1500 * u, y, hi * u, y))
        s.append(_t(1500 * u, y - .14, txt, "north west", c))
    return figure(s)


FIGURES["tr2695_q6"] = etendues_2695()

# --- 2696
FIGURES["tr2696_q2"] = figure(cartes([8, 11, 13, 14, 9], w=.85, vert=(2,), haut=["", "", "$x$", "", ""])
                              + crochet(-.42, 3.82, -.42, r"somme $= 11 \times 5 = 55$, donc $x = 55 - 42 = 13$",
                                        haut=False))
FIGURES["tr2696_q6"] = figure(serie([8, 9, 11, 13, 14, 17], (2, 3), r"médiane $= \dfrac{11 + 13}{2} = 12$"))

# --- 2697
FIGURES["tr2697_q2"] = figure(histo([str(b) for b in EC[0]], EC[1], 35, 5, unite=.1, dx=1.45,
                                    titre_x="temps d'écran par jour (h)", titre_y="effectif", vert=(3, 4))
                              + [_t(3.8, -1.0, r"au moins $3$ h : $18 + 15 = 33$ élèves sur $100$", "north", "otGreenDark")])


def centres_2697():
    dx = 1.45
    s = histo([str(b) for b in EC[0]], EC[1], 35, 5, unite=.1, dx=dx, titre_x="", titre_y="effectif")
    s.append(_t(-.12, -.62, "centre", "east", "otGreenDark", style="petit"))
    s.append(_t(-.12, -1.02, "produit", "east", "otGreenDark", style="petit"))
    for i, e in enumerate(EC[1]):
        c = i + .5
        x = (i + .65) * dx
        s.append(_t(x, -.62, "$%s$" % num(c), coul="otGreenDark"))
        s.append(_t(x, -1.02, "$%s$" % num(c * e).replace("{,}0", ""), coul="otGreenDark"))
    s.append(_t(3.8, -1.32, r"moyenne estimée : $249 \div 100 = 2{,}49$ h", "north",
                "otGreenDark"))
    return figure(s)


FIGURES["tr2697_q5"] = centres_2697()

# --- 2698
FIGURES["tr2698_q5"] = figure(camembert_vert([(n, f * 3.6, "$%s°$" % num(round(f * 3.6, 1)).replace("{,}0", ""))
                                              for n, f in zip(C2[0], C2[1])], vert=(2,))
                              + [_t(0, -2.35, r"bus : $0{,}42 \times 360° = 151{,}2°$", "north", "otGreenDark")])


def velo_2698():
    s = []
    L = 5.2
    for y, nom, v, tot in ((2.2, "Jean-Moulin", 54, 450), (1.1, "Pasteur", 45, 300), (0, r"les deux réunis", 99, 750)):
        f = v / tot
        c = VERT_PALE if tot == 750 else "otNavy!22"
        s.append(r"\fill[%s] (0,%.3f) rectangle (%.3f,%.3f);" % (c, y, L * f, y + .5))
        s.append(r"\fill[otSky] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (L * f, y, L, y + .5))
        s.append(r"\draw[otNavy,line width=.7pt] (0,%.3f) rectangle (%.3f,%.3f);" % (y, L, y + .5))
        s.append(_t(0, y + .55, r"%s ($%s$ élèves)" % (nom, num(tot)), "south west", style="petit"))
        s.append(_t(L + .15, y + .25, r"$%d$ à vélo : $%s$" % (v, _pc(round(100 * f, 1))), "west",
                    "otGreenDark" if tot == 750 else "otInk"))
    s.append(_t(L / 2, -.15, r"$13{,}2\,\%$ et non $13{,}5\,\%$ : Jean-Moulin pèse plus", "north",
                "otGreenDark", style="petit"))
    return figure(s)


FIGURES["tr2698_q6"] = velo_2698()

# --- 2699
FIGURES["tr2699_q5"] = figure(camembert_vert([(n, a, "$%s$" % _pc(p)) for n, t, a, p, e in VA], vert=(1, 2))
                              + [_t(0, -2.35, r"montagne $+$ campagne : $24 + 18 = 42\,\%$, soit $84$ personnes",
                                    "north", "otGreenDark")])


# --- 2702
def extremes_2702():
    u, dx = .042, .54
    imax, imin = PLUIE.index(max(PLUIE)), PLUIE.index(min(PLUIE))
    s = barres(MOIS, PLUIE, 90, 10, unite=u, dx=dx, larg=.18, titre_x="mois", titre_y="précipitations (mm)",
               lab_pas=20, vert=(imax,), orange=(imin,))
    W = 12.2 * dx
    for i, c in ((imax, "otGreenDark"), (imin, "otOrange!80!black")):
        x = (i + .7) * dx
        s.append(_t(x, PLUIE[i] * u + .06, "$%d$" % PLUIE[i], "south", c))
        s.append(r"\draw[%s,line width=.6pt,dash pattern=on 2.5pt off 1.8pt] (%.3f,%.3f) -- (%.3f,%.3f);"
                 % (c, x + .2, PLUIE[i] * u, W + .25, PLUIE[i] * u))
    s.append(r"\draw[otGreenDark,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%.3f,%.3f) -- (%.3f,%.3f);"
             % (W + .25, min(PLUIE) * u, W + .25, max(PLUIE) * u))
    s.append(_t(W + .37, (max(PLUIE) + min(PLUIE)) / 2 * u, r"étendue\\$50$ mm", "west", "otGreenDark", align="left"))
    return figure(s)


FIGURES["tr2702_q1"] = extremes_2702()
FIGURES["tr2702_q6"] = figure(barres(MOIS, PLUIE, 90, 10, unite=.042, dx=.64, larg=.2, titre_x="mois",
                                     titre_y="précipitations (mm)", lab_pas=20, vert=(8, 9, 10), valeurs="vert")
                              + [_t(3.9, -1.0, r"automne : $205$ mm sur $653$ mm, soit $\approx 31{,}4\,\%$",
                                    "north", "otGreenDark")])

# --- 2703
FIGURES["tr2703_q3"] = figure(comparaison(IA, IB, ("Itinéraire A", "Itinéraire B"), 45, 5, .17, unite="min", vert=True))

# --- 2704
FIGURES["tr2704_q4"] = figure(barres([str(a) for a in AGES], EFF_AGES, 11, 1, unite=.3, dx=1.0, larg=.09,
                                     titre_x="âge (ans)", titre_y="effectif", valeurs="tous", couleur_val="otInk",
                                     lab_pas=2, vert=(0, 1))
                              + [_t(3.1, -1.0, r"moins de $14$ ans : $5 + 8 = 13$ membres sur $40$", "north",
                                    "otGreenDark")])


def etendues_2704():
    u = .7
    s = []
    for y, L, txt, c in ((1.0, 5, r"Olympia : $17 - 12 = 5$ ans", "otNavy"), (0, 8, r"Étoile : $8$ ans", "otOrange!85!black")):
        s.append(r"\draw[%s,line width=1.2pt,{Bar[width=6pt]}-{Bar[width=6pt]}] (0,%.3f) -- (%.3f,%.3f);" % (c, y, L * u, y))
        s.append(_t(0, y + .14, r"étendue %s" % txt, "south west", c))
    s.append(_t(0, -.25, r"la plus grande étendue : les âges les plus dispersés (Étoile)", "north west", "otGreenDark",
                style="petit"))
    return figure(s)


FIGURES["tr2704_q6"] = etendues_2704()
FIGURES["tr2704_q9"] = figure(rangs_tableau(AGES + [18], EFF_AGES + [5], (23,),
                                            r"$45$ membres : 23\textsuperscript{e} valeur, médiane $= 14$ ans",
                                            w=1.0, unite_val="âge"))

# ================================================================== COURS
FIGURES["cours_frequences"] = figure(
    bande([("%d livre%s" % (v, "s" if v > 1 else ""), e, "$%s$" % _pc(100 * e / 25)) for v, e in zip(*LIV)], L=8.5)
    + crochet(0, 8.5, .74, r"$25$ élèves $= 100\,\%$"))


def trompeur_cours():
    a, b = 48, 52
    s = []
    for ox, y0, pas, u, titre, c in ((0, 46, 1, .45, r"axe qui commence à $46$", "otOrange!80!black"),
                                     (4.1, 0, 10, .065, r"axe qui commence à $0$", "otNavy")):
        top = (8 if y0 else 60)
        k = y0
        while k <= y0 + top * (1 if y0 else 1) and (k - y0) * u <= 3.7:
            y = (k - y0) * u
            if k > y0:
                s.append(r"\draw[grille] (%.3f,%.3f) -- (%.3f,%.3f);" % (ox, y, ox + 2.4, y))
            s.append(_t(ox - .1, y, "%d" % k, "east", style="petit"))
            k += pas * (2 if y0 else 1)
        for i, (nom, v) in enumerate((("A", a), ("B", b))):
            x = ox + .7 + i * 1.0
            s.append(r"\draw[%s] (%.3f,0) rectangle (%.3f,%.3f);" % ("barreO" if y0 else "barre", x - .27, x + .27,
                                                                      (v - y0) * u))
            s.append(_t(x, -.12, nom, "north"))
        s.append(r"\draw[axeS] (%.3f,0) -- (%.3f,0);" % (ox, ox + 2.4))
        s.append(r"\draw[axeS] (%.3f,0) -- (%.3f,3.75);" % (ox, ox))
        s.append(_t(ox + 1.2, 4.0, titre, "south", c))
    s.append(_t(3.2, -.6, r"mêmes valeurs ($48$ et $52$) : à gauche, B paraît $3$ fois plus grand", "north",
                "otGreenDark", style="petit"))
    return figure(s)


FIGURES["cours_trompeur"] = trompeur_cours()
