# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), tableau(), ligne_libre()
du chapitre). Les nombres dessinés sont recalculés ici et recontrôlés dans verif_transition_291.py (TRX)."""
TRX = {}


def _esp(n):
    """Écriture française d'un entier avec espaces fines entre les classes."""
    s = f"{n:,}".replace(",", r"\,")
    return "$%s$" % s


def _note(x, y, txt, coul="otGreenDark", anc="north west"):
    return rf"\node[lab,anchor={anc},text={coul},align=left] at ({x},{y}) {{{txt}}};"


def _avec_notes(code, notes, y0=-1.35):
    lignes = [_note(0, y0 - 0.5 * i, t, c) for i, (t, c) in enumerate(notes)]
    return code.replace(r"\end{tikzpicture}", "\n".join(lignes) + "\n" + r"\end{tikzpicture}")


# ====================================================================== COURS
def cours_lettres():
    n = 403_020_007
    classes = [(n // 1_000_000, "millions", "quatre cent trois millions"), (n // 1000 % 1000, "mille", "vingt mille"),
               (n % 1000, "", "sept")]
    L = []
    for i, (v, nom, mots) in enumerate(classes):
        x = i * 3.0
        L.append(rf"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=3pt] ({x},0) rectangle ({x + 2.6},.7);")
        L.append(rf"\node[text=otNavy,font=\large] at ({x + 1.3},.35) {{${v:03d}$}};")
        L.append(rf"\node[lab,text=otGreenDark,align=center,text width=2.6cm] at ({x + 1.3},-.45) {{{mots}}};")
    TRX["cours_lettres"] = (n // 1_000_000, n // 1000 % 1000, n % 1000)
    return tikz(L)


def cours_cacher():
    n = 24_306_081
    code = tableau([(None, n, "otInk")], surligne={0: [6, 7, 8]}, legende=False)
    TRX["cours_cacher"] = divmod(n, 1000)
    return _avec_notes(code, [(r"on cache les trois derniers chiffres : $24\,306$ milliers entiers", "otGreenDark"),
                              (r"il reste $81$ unités (en orange)", "otOrange!85!black")], y0=-0.8)


def cours_valeur_555():
    n = 555_555_555
    code = tableau([(None, n, "otInk")], surligne={0: [0, 5, 8]}, legende=False)
    TRX["cours_valeur_555"] = (5, 5_000, 500_000_000)
    return _avec_notes(code, [(r"même chiffre $5$, valeurs différentes : $5$ ; $5\,000$ ; $500\,000\,000$", "otGreenDark"),
                              (r"un rang vers la gauche : dix fois plus", "otNavy")], y0=-0.8)


def cours_zeros():
    code = tableau([("juste", 9_000_052, "otGreenDark"), ("faux", 9_052, "otOrange!85!black")], legende=False)
    TRX["cours_zeros"] = (9_000_052, 9_052)
    return _avec_notes(code, [(r"« neuf millions cinquante-deux » :", "otGreenDark"),
                                    (r"la classe des milliers vaut $000$", "otGreenDark")], y0=-1.45)


for _nom in ("cours_lettres", "cours_cacher", "cours_valeur_555", "cours_zeros"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
NOMBRES46 = [("A", 3_405_200), ("B", 3_450_200), ("C", 3_405_020), ("D", 3_400_520), ("E", 3_450_020)]


def tr3846_enonce():
    TRX["3846_enonce"] = len(NOMBRES46)
    return tableau([(e, n, "otInk") for e, n in NOMBRES46], legende=False)


def tr3854_enonce():
    TRX["3854_enonce"] = 7_802_540
    return _avec_notes(tableau([("N", 7_802_540, "otInk")], legende=False), [(r"le nombre à encadrer", "otMuted")], y0=-0.8)


for _nom in ("tr3846_enonce", "tr3854_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3843_q2_corrige():
    L = []
    lignes = [(206_045_018, [r"deux cent six\\millions", r"quarante-cinq\\mille", "dix-huit"]),
              (80_000_200, [r"quatre-vingts\\millions", "(rien)", "deux cents"])]
    for r, (n, mots) in enumerate(lignes):
        y = -r * 1.8
        cl = (n // 1_000_000, n // 1000 % 1000, n % 1000)
        for i, (v, m) in enumerate(zip(cl, mots)):
            x = i * 3.0
            L.append(rf"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=3pt] ({x},{y}) rectangle ({x + 2.6},{y + .6});")
            ecrit = str(v) if i == 0 else f"{v:03d}"  # pas de zéro en tête dans la classe de gauche
            L.append(rf"\node[text=otNavy] at ({x + 1.3},{y + .3}) {{${ecrit}$}};")
            L.append(rf"\node[lab,text=otGreenDark,align=center,text width=2.6cm,anchor=north] at ({x + 1.3},{y - .08}) {{{m}}};")
    TRX["3843_q2"] = [(n // 1_000_000, n // 1000 % 1000, n % 1000) for n, _ in lignes]
    return tikz(L)


def tr3844_q3_corrige():
    n = 406_072_018
    code = tableau([(None, n, "otInk")], surligne={0: [6, 7, 8]}, legende=False)
    TRX["3844_q3"] = divmod(n, 1000)
    return _avec_notes(code, [(r"$406\,072$ milliers entiers ; il reste $18$ unités", "otGreenDark")], y0=-0.8)


def tr3845_q1_corrige():
    n = 12_345_006
    code = tableau([(None, n, "otGreenDark")], legende=False)
    TRX["3845_q1"] = (n // 1_000_000, n // 1000 % 1000, n % 1000)
    return _avec_notes(code, [(r"classes : $12$ millions, $345$ mille, $6$ unités", "otGreenDark")], y0=-0.8)


def tr3846_q1_corrige():
    a, b = 9_987_654, 10_000_000
    code = tableau([("a", a, "otNavy"), ("b", b, "otGreenDark")], surligne={1: [1]}, legende=False)
    TRX["3846_q1"] = (len(str(a)), len(str(b)), a < b)
    return _avec_notes(code, [(r"$7$ chiffres contre $8$ chiffres : $9\,987\,654<10\,000\,000$", "otGreenDark")], y0=-1.45)


def tr3854_q1_corrige():
    n = 7_802_540
    bas, haut = n // 1_000_000 * 1_000_000, (n // 1_000_000 + 1) * 1_000_000
    TRX["3854_q1"] = (bas, haut)
    return ligne_libre(bas, haut, [(bas, _esp(bas), "otNavy", False), (n, _esp(n), "otGreenDark", True), (haut, _esp(haut), "otNavy", False)],
                       "Entre deux millions consécutifs", [r"$7\,000\,000<7\,802\,540<8\,000\,000$"])


def tr3856_q2_corrige():
    a, b = 2_507_350, 2_508_000
    TRX["3856_q2"] = b - a
    return ligne_libre(2_507_000, 2_508_000, [(2_507_000, _esp(2_507_000), "otNavy", False), (a, _esp(a), "otNavy", True),
                                              (b, _esp(b), "otGreenDark", False)],
                       "Il manque de quoi finir le carton", [r"$2\,508\,000-2\,507\,350=650$ brochures"])


def tr3861_q1_corrige():
    a, b = 9_999_500, 10_000_000
    TRX["3861_q1"] = b - a
    return ligne_libre(9_999_000, 10_000_000, [(9_999_000, _esp(9_999_000), "otNavy", False), (a, _esp(a), "otNavy", True),
                                               (b, _esp(b), "otGreenDark", False)],
                       "Jusqu'à dix millions", [r"$10\,000\,000-9\,999\,500=500$ visites"])


def tr3860_q1_corrige():
    data = [("A", 42_907_105), ("B", 42_970_015), ("C", 42_907_051), ("D", 42_970_150), ("E", 42_971_005)]
    tri = sorted(data, key=lambda t: t[1])
    code = tableau([(e, n, "otGreenDark") for e, n in tri], surligne={0: [6], 1: [6]}, legende=False)
    TRX["3860_q1"] = "".join(e for e, _ in tri)
    return _avec_notes(code, [(r"C avant A : mêmes millions et mêmes milliers ($907$),", "otGreenDark"),
                              (r"puis $051<105$ dans la classe des unités simples", "otGreenDark")], y0=-3.4)


for _nom in ("tr3843_q2_corrige", "tr3844_q3_corrige", "tr3845_q1_corrige", "tr3846_q1_corrige", "tr3854_q1_corrige",
             "tr3856_q2_corrige", "tr3861_q1_corrige", "tr3860_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
