# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), cadre(),
livres(), chaine(), avec_notes(), OR du chapitre). Toutes les valeurs dessinées sont recalculées ici en fractions
exactes (TRX) et recontrôlées dans verif_transition_300.py."""
from fractions import Fraction as _Q

TRX = {}
_G = "otGreenDark"


def _fr(q, euros=False):
    """Écriture française d'un nombre décimal exact ; en euros, deux chiffres après la virgule (10,50 €)."""
    q = _Q(q)
    if q.denominator == 1:
        return f"{q.numerator}"
    s = f"{float(q):.2f}"
    if not euros:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def non_prop(rows, op, note):
    """Deux lignes : à gauche on applique op (vert) ; à droite le même op ne donne pas la valeur (orange)."""
    L, wg, wd, h, dy = [], 2.5, 2.1, .62, 1.45
    for k, (g, d) in enumerate(rows):
        y = -k * dy
        cg, cd = ("otNavy", "otNavy") if k == 0 else (_G, OR)
        L.append(rf"\filldraw[fill=otSky,draw={cg},line width=.7pt,rounded corners=3pt] (0,{y}) rectangle ({wg},{y + h});")
        L.append(rf"\node[text={cg}] at ({wg / 2},{y + h / 2}) {{{g}}};")
        L.append(rf"\filldraw[fill=otSky,draw={cd},line width=.7pt,rounded corners=3pt] ({wg + .3},{y}) rectangle ({wg + .3 + wd},{y + h});")
        L.append(rf"\node[text={cd}] at ({wg + .3 + wd / 2},{y + h / 2}) {{{d}}};")
    y = -dy
    L.append(rf"\draw[{_G},line width=.8pt,-{{Stealth[length=1.8mm]}}] ({wg / 2},{y + dy - .06}) -- ({wg / 2},{y + h + .06});")
    L.append(rf"\node[anchor=east,text={_G}] at ({wg / 2 - .12},{y + dy / 2 + .3}) {{{op}}};")
    xr = wg + .3 + wd / 2
    L.append(rf"\draw[{OR},line width=.8pt,dashed,-{{Stealth[length=1.8mm]}}] ({xr},{y + dy - .06}) -- ({xr},{y + h + .06});")
    L.append(rf"\node[anchor=west,text={OR}] at ({xr + .12},{y + dy / 2 + .3}) {{pas {op}}};")
    L.append(rf"\node[anchor=north,text={OR}] at ({(wg + .3 + wd) / 2},{y - .25}) {{{note}}};")
    return tikz(L)


def ajout(a, pa, b, pb, unite, mon="€", u=.55, titre=None):
    """Deux morceaux bout à bout : longueurs a et b (unités), prix pa et pb ; le tout fait a+b pour pa+pb."""
    L = []
    if titre:
        L.append(node(((a + b) * u) / 2, 1.0, titre, "otNavy", "normalsize"))
    L.append(cadre(0, 0, a * u, .55, "otNavy", "otSky"))
    e = mon == "€"
    L.append(node(a * u / 2, .275, rf"${_fr(a)}$ {unite} : ${_fr(pa, e)}$ {mon}", "otNavy", "normalsize"))
    L.append(cadre(a * u, 0, b * u, .55, OR, "otOrange!20"))
    L.append(node(a * u + b * u / 2, .275, rf"${_fr(b)}$ {unite} : ${_fr(pb, e)}$ {mon}", OR, "normalsize"))
    L.append(rf"\draw[{_G},line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] (0,-.12)--({(a + b) * u:.3f},-.12);")
    L.append(node((a + b) * u / 2, -.6, rf"${_fr(a + b)}$ {unite} : ${_fr(pa, e)}+{_fr(pb, e)}={_fr(_Q(pa) + _Q(pb), e)}$ {mon}", _G, "normalsize"))
    return tikz(L)


def _chaine(rows, ops, notes=()):
    L = chaine([(g, d, "otNavy" if k == 0 else _G) for k, (g, d) in enumerate(rows)], ops)
    if notes:
        L = avec_notes(L, [(s, _G) for s in notes], -(len(rows) - 1) * 1.45 - .3)
    return tikz(L)


# ====================================================================== COURS
def cours_non_prop():
    TRX["cours_non_prop"] = (4 + 2 * 1, 4 + 2 * 2, 2 * (4 + 2 * 1))
    return non_prop([("$1$ colis", r"$6$ €"), ("$2$ colis", r"$8$ €")], r"$\times2$", r"$8$ € et non $12$ € : les $4$ € fixes")


def cours_age():
    TRX["cours_age"] = (85, 100, 2 * 85)
    return non_prop([("$2$ ans", "$85$ cm"), ("$4$ ans", "$100$ cm")], r"$\times2$", r"$100$ cm et non $170$ cm : pas proportionnel")


def cours_ajouter():
    TRX["cours_ajouter"] = (2 + 3, _Q(7) + _Q(21, 2))
    return ajout(2, 7, 3, _Q(21, 2), "kg", u=1.1, titre=r"pommes : même prix au kilogramme")


def cours_barres():
    L, u = [], .085
    for k in range(1, 5):
        x = (k - 1) * 1.3
        L.append(rf"\filldraw[fill=otGreen!25,draw={_G},line width=.7pt] ({x:.2f},0) rectangle ({x + .8:.2f},{8 * k * u:.3f});")
        L.append(node(x + .4, 8 * k * u + .25, rf"${8 * k}$ €", _G, "normalsize"))
        L.append(node(x + .4, -.3, rf"${k}$ place{'s' if k > 1 else ''}", "otNavy", "normalsize"))
    L.append(node(2.35, -.95, r"$8$ € de plus pour chaque place : le prix suit le nombre", _G, "normalsize"))
    TRX["cours_barres"] = [8 * k for k in range(1, 5)]
    return tikz(L)


def cours_debit():
    TRX["cours_debit"] = (12 // 3, 12 // 3 * 5)
    return _chaine([("$3$ min", "$12$ L"), ("$1$ min", "$4$ L"), ("$5$ min", "$20$ L")], [r"$\div3$", r"$\times5$"])


def cours_moitie():
    TRX["cours_moitie"] = _Q(7, 2)
    return _chaine([("$10$ croissants", "$7$ €"), ("$5$ croissants", r"$3{,}50$ €")], [r"$\div2$"])


def cours_dix():
    TRX["cours_dix"] = _Q(5, 2) * 10
    return _chaine([("$1$ kg", r"$2{,}50$ €"), ("$10$ kg", "$25$ €")], [r"$\times10$"])


for _nom in ("cours_non_prop", "cours_age", "cours_ajouter", "cours_barres", "cours_debit", "cours_moitie", "cours_dix"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS (aucune réponse, pas de vert)
def tr4032_enonce():
    L = []
    cartes = [("carnets", r"$2$ € chacun"), ("taille", r"$1$ m à $5$ ans ; $1{,}40$ m à $10$ ans"),
              ("livraison", r"$4$ € fixes $+$ $2$ € par colis"), ("cinéma", r"$8$ € la place")]
    for i, (t, s) in enumerate(cartes):
        x, y = (i % 2) * 4.6, -(i // 2) * 1.5
        L.append(cadre(x, y, 4.3, 1.15))
        L.append(node(x + 2.15, y + .8, f"{i + 1}. {t}", "otNavy", "normalsize"))
        L.append(node(x + 2.15, y + .35, s, "otInk", "normalsize"))
    TRX["4032_enonce"] = 4
    return tikz(L)


def tr4039_enonce():
    L = []
    for i, (n, p) in enumerate([(3, 6), (6, 12), (9, 17)]):
        x = i * 3.0
        L.append(cadre(x, -.5, 2.7, 1.9, "otNavy", "white"))
        L += livres(min(n, 5), x + .35, .6, "otNavy", pas=.42, colonnes=5)
        if n > 5:
            L += livres(n - 5, x + .35, -.2, "otNavy", pas=.42, colonnes=5)
        L.append(node(x + 1.35, -.95, rf"${n}$ cahiers : ${p}$ €", "otInk", "normalsize"))
    TRX["4039_enonce"] = [(3, 6), (6, 12), (9, 17)]
    return tikz(L)


for _nom in ("tr4032_enonce", "tr4039_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr4032_q2_corrige():
    TRX["4032_q2"] = (_Q(7, 5), 2 * 1)
    return non_prop([("$5$ ans", "$1$ m"), ("$10$ ans", r"$1{,}40$ m")], r"$\times2$", r"$1{,}40$ m et non $2$ m : pas proportionnel")


def tr4032_q3_corrige():
    TRX["4032_q3"] = (6, 8, 12)
    return non_prop([("$1$ colis", r"$6$ €"), ("$2$ colis", r"$8$ €")], r"$\times2$", r"$8$ € et non $12$ € : pas proportionnel")


def tr4033_q2_corrige():
    TRX["4033_q2"] = 180 * 3
    return _chaine([("$4$ personnes", "$180$ g"), ("$12$ personnes", "$540$ g")], [r"$\times3$"])


def tr4035_q1_corrige():
    TRX["4035_q1"] = (3 + 5, 6 + 10)
    return ajout(3, 6, 5, 10, "m")


def tr4035_q3_corrige():
    TRX["4035_q3"] = _Q(6, 3)
    return _chaine([("$3$ m", "$6$ €"), ("$1$ m", "$2$ €")], [r"$\div3$"])


def tr4036_q3_corrige():
    TRX["4036_q3"] = 7 * 10
    return _chaine([("$1$ plaque", "$7$ mm"), ("$10$ plaques", "$70$ mm")], [r"$\times10$"])


def tr4039_q3_corrige():
    TRX["4039_q3"] = 6 * 4
    return _chaine([("$3$ cahiers", "$6$ €"), ("$12$ cahiers", "$24$ €")], [r"$\times4$"])


def tr4042_q1_corrige():
    TRX["4042_q1"] = _Q(24, 4)
    return _chaine([("$160$ feuilles", "$24$ mm"), ("$40$ feuilles", "$6$ mm")], [r"$\div4$"])


def tr4042_q2_corrige():
    TRX["4042_q2"] = 6 * 5
    return _chaine([("$40$ feuilles", "$6$ mm"), ("$200$ feuilles", "$30$ mm")], [r"$\times5$"])


def tr4048_q1_corrige():
    TRX["4048_q1"] = (_Q(15, 3), _Q(15, 3) * 5)
    return _chaine([("$6$ carnets", "$15$ €"), ("$2$ carnets", "$5$ €"), ("$10$ carnets", "$25$ €")], [r"$\div3$", r"$\times5$"])


def tr4045_q1_corrige():
    TRX["4045_q1"] = (240 // 2, 240 // 2 * 5)
    return _chaine([("$6$ personnes", "$240$ g"), ("$3$ personnes", "$120$ g"), ("$15$ personnes", "$600$ g")], [r"$\div2$", r"$\times5$"])


def tr4051_q1_corrige():
    TRX["4051_q1"] = 12 * 2
    return _chaine([("$3$ min", "$12$ L"), ("$6$ min", "$24$ L")], [r"$\times2$"])


def tr4052_q1_corrige():
    TRX["4052_q1"] = 2 * 7
    return _chaine([("$5$ enfants", "$2$ bouteilles"), ("$35$ enfants", "$14$ bouteilles")], [r"$\times7$"])


for _nom in ("tr4032_q2_corrige", "tr4032_q3_corrige", "tr4033_q2_corrige", "tr4035_q1_corrige", "tr4035_q3_corrige",
             "tr4036_q3_corrige", "tr4039_q3_corrige", "tr4042_q1_corrige", "tr4042_q2_corrige", "tr4048_q1_corrige",
             "tr4045_q1_corrige", "tr4051_q1_corrige", "tr4052_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
