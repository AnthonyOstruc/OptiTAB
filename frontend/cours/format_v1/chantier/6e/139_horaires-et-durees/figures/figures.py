# -*- coding: utf-8 -*-
r"""Figures de la notion 139 (6e : Horaires et durées), style des livres.

Compilées par outils/figures_livre.py.
- Horloges : aiguilles placées EXACTEMENT (petite aiguille : 30° par heure + 0,5° par
  minute + 1/120° par seconde ; grande : 6° par minute + 0,1° par seconde ;
  trotteuse : 6° par seconde). Petite et grande aiguilles en bleu marine, trotteuse
  en orange ; dans les corrigés, les lectures et les aiguilles à placer sont en vert.
- Frises : les instants de l'énoncé en bleu marine, les heures « rondes » en gris,
  les étapes du calcul (corrigés, exemples du cours) en vert sous l'axe ; les
  horaires trouvés sont en vert. Les frises sont des schémas : chaque étape a une
  largeur au moins lisible (les longueurs ne sont pas exactement proportionnelles).
- Toutes les étiquettes (horaires, durées, totaux) sont CALCULÉES à partir des données
  ci-dessous ; verif_139.py relit ces données et refait chaque calcul.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  labN/.style={text=otNavy,inner sep=0pt,align=center},
  labG/.style={text=otMuted,inner sep=0pt,align=center},
  labV/.style={text=otGreenDark,inner sep=0pt,align=center},
  labO/.style={text=otOrange!85!black,inner sep=0pt,align=center},
  petit/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont},
  axeT/.style={otMuted,line width=.7pt,-{Stealth[length=2.3mm]}},
  etapeV/.style={otGreenDark,line width=1pt},
  etapeQ/.style={otNavy,line width=.8pt,dash pattern=on 3pt off 2pt},
  etapeO/.style={otOrange,line width=1pt},
  accol/.style={otGreenDark,line width=.75pt,decorate,decoration={brace,amplitude=5pt,mirror}},
  cadran/.style={otNavy,line width=.9pt,fill=white},
  hHeure/.style={line width=2.6pt,line cap=round},
  hMinute/.style={line width=1.5pt,line cap=round},
  hSeconde/.style={otOrange,line width=.7pt,line cap=round},
}
"""

FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait


def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


# ====================================================================== temps
def hm(h, m=0):
    """Instant en minutes depuis le début du jour (peut dépasser 24 h = lendemain)."""
    return 60 * h + m


def horaire(t):
    """Étiquette d'un instant (en minutes) : « 9 h 47 », « 10 h », « minuit »."""
    h, m = divmod(t, 60)
    h = h % 24
    if h == 0 and m == 0:
        return "minuit"
    return "%d h" % h if m == 0 else "%d h %02d" % (h, m)


def duree(d):
    """Étiquette d'une durée (en minutes) : « 13 min », « 1 h », « 1 h 28 min »."""
    h, m = divmod(abs(d), 60)
    if h == 0:
        return "%d min" % m
    if m == 0:
        return "%d h" % h
    return "%d h %d min" % (h, m)


# ====================================================================== frises
STYLE_PT = {
    "main": ("otNavy", "labN", True),
    "aux": ("otMuted", "labG", False),
    "res": ("otGreenDark", "labV", True),
    "alerte": ("otOrange", "labO", True),
}


def frise(points, etapes=(), total=None, largeur=6.0, mini=1.4, lendemain=True):
    """Frise chronologique schématique.

    points : [(t, genre[, texte])] — t en minutes ; genre main / aux / res / alerte.
    etapes : [(t1, t2, genre[, texte])] — genre "V" (vert, étape de calcul),
             "Vg" (vert, flèche vers la gauche : on remonte le temps),
             "Q" (pointillés, durée cherchée « ? »), "O" (orange).
    total  : (t1, t2[, texte]) accolade verte sous les étapes.
    Les étiquettes non fournies sont calculées (horaire(), duree()).
    """
    ts = sorted({p[0] for p in points} | {e[0] for e in etapes} | {e[1] for e in etapes})
    ecarts = [b - a for a, b in zip(ts, ts[1:])]
    k = largeur / max(1, sum(ecarts))
    for _ in range(30):  # largeur mini par intervalle, total ramené à « largeur »
        w = [max(mini, k * e) for e in ecarts]
        exces = sum(w) - largeur
        if abs(exces) < 1e-3:
            break
        libres = sum(k * e for e in ecarts if k * e > mini)
        if libres <= 0:
            break
        k *= max(0.2, 1 - exces / libres)
    w = [max(mini, k * e) for e in ecarts]
    x = 0.0
    X = {ts[0]: 0.0}
    for t, wi in zip(ts[1:], w):
        x += wi
        X[t] = x
    xmax = x
    out = [r"\begin{tikzpicture}[line cap=round,line join=round]"]
    out.append(r"\draw[axeT] (%s,0) -- (%s,0);" % (f(-0.45), f(xmax + 0.75)))
    for p in points:
        t, genre = p[0], p[1]
        txt = p[2] if len(p) > 2 else horaire(t)
        if lendemain and t >= 24 * 60 and len(p) <= 2 and horaire(t) != "minuit":
            txt = txt + r"\\{\otRegular\fontsize{8}{9.5}\selectfont le lendemain}"
        coul, style, point = STYLE_PT[genre]
        xx = X[t]
        out.append(r"\draw[%s,line width=.8pt] (%s,-.11) -- (%s,.11);" % (coul, f(xx), f(xx)))
        if point:
            out.append(r"\fill[%s] (%s,0) circle (2.3pt);" % (coul, f(xx)))
        out.append(r"\node[%s,anchor=south] at (%s,.24) {%s};" % (style, f(xx), txt))
    yE = -0.42
    for e in etapes:
        a, b, genre = e[0], e[1], e[2]
        txt = e[3] if len(e) > 3 else duree(b - a)
        xa, xb = X[a] + 0.07, X[b] - 0.07
        if genre in ("V", "Vg"):
            sty, lab = "etapeV", "labV"
            fl = "-{Stealth[length=2mm]}" if genre == "V" else "{Stealth[length=2mm]}-"
            out.append(r"\draw[%s,%s] (%s,%s) -- (%s,%s);" % (sty, fl, f(xa), f(yE), f(xb), f(yE)))
            out.append(r"\draw[otGreenDark,line width=.6pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
                       % (f(X[a]), f(yE - .09), f(X[a]), f(yE + .09), f(X[b]), f(yE - .09), f(X[b]), f(yE + .09)))
        elif genre == "O":
            sty, lab = "etapeO", "labO"
            out.append(r"\draw[%s,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (sty, f(xa), f(yE), f(xb), f(yE)))
        else:
            sty, lab = "etapeQ", "labN"
            txt = e[3] if len(e) > 3 else "?"
            out.append(r"\draw[%s,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);"
                       % (sty, f(xa), f(yE), f(xb), f(yE)))
        out.append(r"\node[%s,anchor=north] at (%s,%s) {%s};" % (lab, f((X[a] + X[b]) / 2), f(yE - .17), txt))
    if total:
        a, b = total[0], total[1]
        txt = total[2] if len(total) > 2 else "total : " + duree(b - a)
        yT = -1.12
        out.append(r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(X[a]), f(yT), f(X[b]), f(yT)))
        out.append(r"\node[labV,anchor=north] at (%s,%s) {%s};" % (f((X[a] + X[b]) / 2), f(yT - .3), txt))
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


# Données des frises (relues par verif_139.py) ----------------------------------------
FRISES = {
    # cours : durée entre deux horaires, en passant par les heures rondes
    "cours_frise_duree": dict(
        points=[(hm(9, 47), "main"), (hm(10), "aux"), (hm(11), "aux"), (hm(11, 15), "main")],
        etapes=[(hm(9, 47), hm(10), "V"), (hm(10), hm(11), "V"), (hm(11), hm(11, 15), "V")],
        total=(hm(9, 47), hm(11, 15))),
    # cours : passage de minuit
    "cours_frise_minuit": dict(
        points=[(hm(22, 40), "main"), (hm(23), "aux"), (hm(24), "aux"), (hm(25, 15), "main")],
        etapes=[(hm(22, 40), hm(23), "V"), (hm(23), hm(24), "V"), (hm(24), hm(25, 15), "V")],
        total=(hm(22, 40), hm(25, 15))),
    # 3423 : la piscine de 9 h 40 à 11 h 25
    "ex3423_enonce": dict(
        points=[(hm(9, 40), "main"), (hm(11, 25), "main")],
        etapes=[(hm(9, 40), hm(11, 25), "Q")]),
    "ex3423_corrige": dict(
        points=[(hm(9, 40), "main"), (hm(10), "aux"), (hm(11), "aux"), (hm(11, 25), "main")],
        etapes=[(hm(9, 40), hm(10), "V"), (hm(10), hm(11), "V"), (hm(11), hm(11, 25), "V")],
        total=(hm(9, 40), hm(11, 25))),
    # 3428 : départ d'un train (on remonte le temps) ; bateau de nuit (minuit)
    "ex3428_train": dict(
        points=[(hm(8, 34), "res"), (hm(9), "aux"), (hm(9, 12), "aux"), (hm(11, 12), "main")],
        etapes=[(hm(8, 34), hm(9), "Vg"), (hm(9), hm(9, 12), "Vg"), (hm(9, 12), hm(11, 12), "Vg")],
        total=(hm(8, 34), hm(11, 12), "on a retiré 2 h 38 min")),
    "ex3428_bateau": dict(
        points=[(hm(21, 50), "main"), (hm(22), "aux"), (hm(24), "aux"), (hm(25, 15), "res")],
        etapes=[(hm(21, 50), hm(22), "V"), (hm(22), hm(24), "V"), (hm(24), hm(25, 15), "V")],
        total=(hm(21, 50), hm(25, 15))),
    # 3433 : trajet du TER 1 ; correspondance manquée
    "ex3433_trajet": dict(
        points=[(hm(6, 52), "main"), (hm(7), "aux"), (hm(8), "aux"), (hm(8, 6), "main")],
        etapes=[(hm(6, 52), hm(7), "V"), (hm(7), hm(8), "V"), (hm(8), hm(8, 6), "V")],
        total=(hm(6, 52), hm(8, 6))),
    "ex3433_correspondance": dict(
        points=[(hm(9, 22), "main", r"9 h 22\\{\otRegular\fontsize{8}{9.5}\selectfont prévue}"),
                (hm(9, 31), "main", r"9 h 31\\{\otRegular\fontsize{8}{9.5}\selectfont réelle}"),
                (hm(9, 35), "alerte", r"9 h 35\\{\otRegular\fontsize{8}{9.5}\selectfont car}"),
                (hm(9, 37), "res", r"9 h 37\\{\otRegular\fontsize{8}{9.5}\selectfont à l’arrêt}")],
        etapes=[(hm(9, 22), hm(9, 31), "O", "retard : 9 min"), (hm(9, 31), hm(9, 37), "V", "6 min")],
        largeur=6.0, mini=1.45),
    # 3436 : présence au collège le lundi
    "ex3436_journee": dict(
        points=[(hm(8, 25), "main"), (hm(9), "aux"), (hm(16), "aux"), (hm(16, 35), "main")],
        etapes=[(hm(8, 25), hm(9), "V"), (hm(9), hm(16), "V"), (hm(16), hm(16, 35), "V")],
        total=(hm(8, 25), hm(16, 35))),
    # 3439 : visite guidée ; absence de Mia
    "ex3439_visite": dict(
        points=[(hm(14, 48), "main"), (hm(15), "aux"), (hm(16), "aux"), (hm(16, 33), "res")],
        etapes=[(hm(14, 48), hm(15), "V"), (hm(15), hm(16), "V"), (hm(16), hm(16, 33), "V")],
        total=(hm(14, 48), hm(16, 33))),
    "ex3439_absence": dict(
        points=[(hm(13, 48), "main"), (hm(14), "aux"), (hm(17), "aux"), (hm(17, 12), "main")],
        etapes=[(hm(13, 48), hm(14), "V"), (hm(14), hm(17), "V"), (hm(17), hm(17, 12), "V")],
        total=(hm(13, 48), hm(17, 12))),
}

for _nom, _d in FRISES.items():
    FIGURES[_nom] = frise(_d["points"], _d.get("etapes", ()), _d.get("total"),
                          largeur=_d.get("largeur", 6.0), mini=_d.get("mini", 1.4))


# ====================================================================== horloges
def angles(h, m, s=0):
    """Angles (degrés, sens trigonométrique, 0° = 3 h) des trois aiguilles."""
    a_h = 90 - 30 * (h % 12) - 0.5 * m - s / 120
    a_m = 90 - 6 * m - 0.1 * s
    a_s = 90 - 6 * s
    return a_h, a_m, a_s


R_H = 1.38


def horloge(cx, cy, h=None, m=None, s=None, couleur="otNavy", trotteuse=True, r=R_H):
    """Cadran (12 nombres, 60 graduations) ; aiguilles si h est donné."""
    o = [r"\begin{scope}[shift={(%s,%s)}]" % (f(cx), f(cy))]
    o.append(r"\draw[cadran] (0,0) circle (%s);" % f(r))
    for k in range(60):
        a = 90 - 6 * k
        r0 = r - (0.2 if k % 5 == 0 else 0.1)
        lw = ".8pt" if k % 5 == 0 else ".35pt"
        col = "otNavy" if k % 5 == 0 else "otMuted"
        o.append(r"\draw[%s,line width=%s] (%s:%s) -- (%s:%s);" % (col, lw, a, f(r0), a, f(r - 0.02)))
    for k in range(1, 13):
        a = 90 - 30 * k
        o.append(r"\node[text=otInk,inner sep=0pt,font=\footnotesize] at (%s:%s) {%d};" % (a, f(r - 0.37), k))
    if h is not None:
        a_h, a_m, a_s = angles(h, m, s or 0)
        o.append(r"\draw[hHeure,%s] (0,0) -- (%s:%s);" % (couleur, f(a_h), f(0.38 * r)))
        o.append(r"\draw[hMinute,%s] (0,0) -- (%s:%s);" % (couleur, f(a_m), f(0.58 * r)))
        if trotteuse and s is not None:
            o.append(r"\draw[hSeconde] (%s:%s) -- (%s:%s);" % (f(a_s + 180), f(0.16 * r), f(a_s), f(0.62 * r)))
    o.append(r"\fill[%s] (0,0) circle (2.2pt);" % couleur)
    o.append(r"\end{scope}")
    return "\n".join(o)


def etiquette(cx, cy, txt, style="lab"):
    return r"\node[%s,anchor=north] at (%s,%s) {%s};" % (style, f(cx), f(cy), txt)


ESP = 3.12  # écart entre deux horloges voisines

# Données des horloges (relues par verif_139.py) : (h, m, s)
HORLOGES = {
    "cours": (4, 38, 15),
    "ex3421": {"A": (7, 20, 45), "B": (10, 55, 10), "C": (4, 5, 30)},
    "ex3421_placer": (16, 45, None),
}


def lecture(h, m, s):
    return "%d h %02d min %02d s" % (h, m, s)


# --- cours : une horloge et, dessous, le rôle des aiguilles (figure étroite : lisible sur téléphone)
_h, _m, _s = HORLOGES["cours"]
_t = [r"\begin{tikzpicture}[line cap=round]", horloge(0, 0, _h, _m, _s)]
_y = -R_H - 0.45
for (lab, sty, coul) in [("petite aiguille : les heures", "hHeure", "otNavy"),
                         ("grande aiguille : les minutes", "hMinute", "otNavy"),
                         ("trotteuse : les secondes", "hSeconde", "otOrange")]:
    _t.append(r"\draw[%s,%s] (-2.05,%s) -- (-1.4,%s);" % (sty, coul, f(_y), f(_y)))
    _t.append(r"\node[lab,anchor=west] at (-1.2,%s) {%s};" % (f(_y), lab))
    _y -= 0.58
_t.append(r"\node[labN,anchor=west] at (-2.05,%s) {Lecture : %s};" % (f(_y - 0.08), lecture(_h, _m, _s)))
_t.append(r"\end{tikzpicture}")
FIGURES["cours_horloge"] = "\n".join(_t)

# --- 3421 : énoncé et corrigé ; A et B en haut, C centrée dessous (largeur réduite)
_A = HORLOGES["ex3421"]
POS = {"A": (0, 0), "B": (ESP, 0), "C": (ESP / 2, -2 * R_H - 1.25)}
_t = [r"\begin{tikzpicture}[line cap=round]"]
for nom in "ABC":
    x, y = POS[nom]
    _t.append(horloge(x, y, *_A[nom]))
    _t.append(etiquette(x, y - R_H - 0.2, "Horloge " + nom, "labN"))
_t.append(r"\end{tikzpicture}")
FIGURES["ex3421_enonce"] = "\n".join(_t)

POSC = {"A": (0, 0), "B": (ESP, 0), "C": (ESP / 2, -2 * R_H - 1.75)}
_t = [r"\begin{tikzpicture}[line cap=round]"]
for nom in "ABC":
    x, y = POSC[nom]
    h, m, s = _A[nom]
    _t.append(horloge(x, y, h, m, s))
    _t.append(etiquette(x, y - R_H - 0.2, "Horloge " + nom, "labN"))
    _t.append(etiquette(x, y - R_H - 0.68, lecture(h, m, s), "labV"))
_t.append(r"\end{tikzpicture}")
FIGURES["ex3421_corrige"] = "\n".join(_t)

_h, _m, _s = HORLOGES["ex3421_placer"]
FIGURES["ex3421_placer"] = "\n".join([
    r"\begin{tikzpicture}[line cap=round]",
    horloge(0, 0, _h, _m, None, couleur="otGreenDark", trotteuse=False),
    etiquette(0, -R_H - 0.2, "Horloge D : 16 h 45", "labV"),
    r"\end{tikzpicture}"])


# ====================================================================== unités
def chaine_unites():
    """Unités en colonne : à droite, flèches vertes vers le bas (× : unité plus petite) ;
    à gauche, flèches orange vers le haut (÷ : unité plus grande)."""
    noms = ["semaine", "jour", "heure", "minute", "seconde"]
    facteurs = ["7", "24", "60", "60"]
    pas, w, hh = 1.15, 1.9, 0.27
    ys = [-k * pas for k in range(len(noms))]
    o = [r"\begin{tikzpicture}[line cap=round]"]
    for y, n in zip(ys, noms):
        o.append(r"\draw[otNavy,line width=.8pt,fill=otSky,rounded corners=2pt] (%s,%s) rectangle (%s,%s);"
                 % (f(-w / 2), f(y - hh), f(w / 2), f(y + hh)))
        o.append(r"\node[text=otNavy,inner sep=0pt] at (0,%s) {%s};" % (f(y), n))
    for i, fac in enumerate(facteurs):
        ya, yb = ys[i] - 0.05, ys[i + 1] + 0.05
        ym = (ys[i] + ys[i + 1]) / 2
        o.append(r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (%s,%s) to[bend left=50] (%s,%s);"
                 % (f(w / 2 + 0.08), f(ya), f(w / 2 + 0.08), f(yb)))
        o.append(r"\node[labV,anchor=west] at (%s,%s) {$\times %s$};" % (f(w / 2 + 0.62), f(ym), fac))
        o.append(r"\draw[otOrange,line width=.9pt,-{Stealth[length=2mm]}] (%s,%s) to[bend left=50] (%s,%s);"
                 % (f(-w / 2 - 0.08), f(yb), f(-w / 2 - 0.08), f(ya)))
        o.append(r"\node[labO,anchor=east] at (%s,%s) {$\div %s$};" % (f(-w / 2 - 0.62), f(ym), fac))
    o.append(r"\node[labO,petit,anchor=south] at (%s,%s) {on divise};" % (f(-w / 2 - 0.7), f(ys[0] + 0.45)))
    o.append(r"\node[labV,petit,anchor=south] at (%s,%s) {on multiplie};" % (f(w / 2 + 0.7), f(ys[0] + 0.45)))
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["cours_unites"] = chaine_unites()


# ====================================================================== une heure, en dixièmes
def bande(vert=None, L=6.5):
    """Une heure partagée en 10 parts de 6 min. vert = nombre de dixièmes surlignés."""
    o = [r"\begin{tikzpicture}[line cap=round]"]
    u = L / 10
    if vert:
        o.append(r"\fill[otGreen!35] (0,0) rectangle (%s,.5);" % f(vert * u))
    o.append(r"\draw[otNavy,line width=.8pt] (0,0) rectangle (%s,.5);" % f(L))
    for k in range(1, 10):
        o.append(r"\draw[otNavy,line width=.5pt] (%s,0) -- (%s,.5);" % (f(k * u), f(k * u)))
    for k in range(11):
        x = k * u
        o.append(r"\draw[otMuted,line width=.5pt] (%s,.5) -- (%s,.62);" % (f(x), f(x)))
        o.append(r"\draw[otMuted,line width=.5pt] (%s,0) -- (%s,-.12);" % (f(x), f(x)))
        haut = "0" if k == 0 else ("1" if k == 10 else "0{,}%d" % k)
        coul = "labV" if vert and k == vert else "labN"
        o.append(r"\node[%s,anchor=south] at (%s,.72) {$%s$};" % (coul, f(x), haut))
        o.append(r"\node[%s,anchor=north] at (%s,-.22) {$%d$};" % (coul, f(x), 6 * k))
    o.append(r"\node[labN,anchor=west] at (%s,1.0) {h};" % f(L + 0.25))
    o.append(r"\node[labN,anchor=west] at (%s,-.5) {min};" % f(L + 0.25))
    if vert:
        o.append(r"\draw[accol] (0,-.82) -- (%s,-.82);" % f(vert * u))
        o.append(r"\node[labV,anchor=north] at (%s,-1.12) {$0{,}%d$ h $= %d$ min};" % (f(vert * u / 2), vert, 6 * vert))
    else:
        o.append(r"\node[labG,petit,anchor=north] at (%s,-.85) {10 parts de 6 min : $0{,}1$ h $= 6$ min};" % f(L / 2))
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


BANDES = {"cours_bande": None, "ex3426_bande": 4}
for _nom, _v in BANDES.items():
    FIGURES[_nom] = bande(_v)


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["ex3419_q1_corrige"] = frise(
    [(hm(8, 15), "main"), (hm(9, 25), "aux"), (hm(11, 55), "aux"), (hm(12, 30), "main"), (hm(16, 45), "main")],
    [(hm(8, 15), hm(9, 25), "V", r"trajet\\1 h 10 min"), (hm(9, 25), hm(11, 55), "V", r"visite\\2 h 30 min")],
    largeur=8.6, mini=2.0)
FIGURES["ex3429_q2_corrige"] = frise(
    [(0, "main", "départ"), (108, "aux", "1 h 48"), (265, "aux", "4 h 25"), (380, "res", "6 h 20")],
    [(0, 108, "V", "1 h 48 min"), (108, 265, "V", "2 h 37 min"), (265, 380, "V", "1 h 55 min")],
    total=(0, 380, "total : 6 h 20 min"), largeur=6.4, mini=1.6)


def paquets_60(total, titre):
    u = .023
    q, r = divmod(total, 60)
    o = [r"\begin{tikzpicture}[line cap=round]", r"\node[labN,anchor=south] at (%s,.75) {%s};" % (f(total * u / 2), titre)]
    for k in range(q):
        o.append(r"\draw[otGreenDark,line width=.8pt,fill=otGreen!14] (%s,0) rectangle (%s,.55);" % (f(k * 60 * u), f((k + 1) * 60 * u)))
        o.append(r"\node[labV] at (%s,.275) {$60$ min};" % f((k + .5) * 60 * u))
    if r:
        o.append(r"\draw[otOrange,line width=.8pt,fill=otOrange!15] (%s,0) rectangle (%s,.55);" % (f(q * 60 * u), f(total * u)))
        o.append(r"\node[labO,anchor=west] at (%s,.275) {$%d$ min};" % (f(total * u + .1), r))
    o.append(r"\node[labV,anchor=north] at (%s,-.2) {$%d = 60 \times %d + %d$ : %d h %d min};" % (f(total * u / 2), total, q, r, q, r))
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["ex3432_q3_corrige"] = paquets_60(250, "250 min : des paquets de 60 min")


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["ex3426_q4_corrige"] = bande(3).replace(
    r"\end{tikzpicture}",
    r"\node[labV,anchor=north west,align=left] at (0,-1.75) {$1{,}3$ h $= 1$ h $+$ $0{,}3$ h $= 1$ h $18$ min\\(et non $1$ h $30$ min, qui vaut $1{,}5$ h)};" + "\n" + r"\end{tikzpicture}")


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
