# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), barre_r(),
accolade(), OR du chapitre). Chaque part, chaque reste et chaque tout dessinés sont recalculés ici (TRX) et
recontrôlés dans verif_transition_295.py."""
TRX = {}


# ====================================================================== COURS
def cours_classe():
    L = []
    t = 27 // 3
    barre_r(L, 0, 3, t, r"Classe : $27$ élèves, $3$ tiers de $9$", verts=(0, 1), oranges=(2,))
    accolade(L, -.12, 0, 3.8, r"chorale : $9\times2=18$")
    accolade(L, -.12, 3.8, 5.7, r"reste : $9$", OR)
    TRX["cours_classe"] = (t, t * 2, 27 - t * 2)
    return tikz(L)


def cours_kg():
    L = []
    h = 1000 // 8
    barre_r(L, 0, 8, h, r"$1$ kg $=1\,000$ g : $8$ parts de $125$ g", verts=(0, 1, 2))
    accolade(L, -.12, 0, 3 * 5.7 / 8, r"$\dfrac38$ kg : $125\times3=375$ g")
    TRX["cours_kg"] = (h, h * 3)
    return tikz(L)


def cours_touts():
    L = []
    barre_r(L, 0, 2, 6, r"La moitié de $12$ m : $6$ m", verts=(0,), w=2.28)
    barre_r(L, -2.0, 2, 15, r"La moitié de $30$ m : $15$ m", verts=(0,), w=5.7)
    L.append(node(0, -2.35, r"même fraction, touts différents : parts différentes", "otGreenDark", "north west"))
    TRX["cours_touts"] = (12 // 2, 30 // 2, abs(2.28 / 5.7 - 12 / 30) < 1e-9)  # longueurs dessinées proportionnelles
    return tikz(L)


def cours_cinq_quarts():
    L = []
    q = 20 // 4
    barre_r(L, 0, 5, q, r"Cinq quarts de $20$ m", verts=(0, 1, 2, 3), oranges=(4,), w=7.125)
    accolade(L, -.12, 0, 5.7, r"le tout : $4\times5=20$ m")
    accolade(L, -.12, 5.7, 7.125, r"$+5$ m", OR)
    L.append(node(3.56, -1.35, r"$\dfrac54$ de $20$ m $=5\times5=25$ m : plus que le tout", "otGreenDark", "north"))
    TRX["cours_cinq_quarts"] = (q, q * 5)
    return tikz(L)


def cours_moitie_quart():
    L = []
    barre_r(L, 0, 4, 20, r"Le tout : $80$", verts=(0, 1, 2))
    accolade(L, -.12, 0, 2.85, r"moitié : $40$")
    accolade(L, -.12, 2.85, 4.275, r"$20$")
    L.append(node(0, -1.3, r"le quart : la moitié de $40$, soit $20$", "otGreenDark", "north west"))
    L.append(node(0, -1.85, r"trois quarts : $40+20=60$", "otGreenDark", "north west"))
    TRX["cours_moitie_quart"] = (80 // 2, 80 // 4, 80 // 2 + 80 // 4)
    return tikz(L)


def cours_pommes():
    L = []
    c = 35 // 5
    barre_r(L, 0, 5, c, r"Caisse : $35$ pommes, $5$ parts de $7$", verts=(0, 1, 2, 3), oranges=(4,))
    accolade(L, -.12, 0, 4.56, r"utilisées : $7\times4=28$")
    accolade(L, -.12, 4.56, 5.7, r"reste : $7$", OR)
    TRX["cours_pommes"] = (c * 4, 35 - c * 4)
    return tikz(L)


for _nom in ("cours_classe", "cours_kg", "cours_touts", "cours_cinq_quarts", "cours_moitie_quart", "cours_pommes"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3927_q1_corrige():
    L = []
    barre_r(L, 0, 3, 8, r"Tout : $24$ jetons, $3$ groupes égaux", verts=(0,))
    accolade(L, -.12, 0, 1.9, r"un tiers : $24\div3=8$")
    TRX["3927_q1"] = 24 // 3
    return tikz(L)


def tr3931_q3_corrige():
    L, u = [], 1.9
    for k in range(9):
        x0, x1 = k * u / 3, (k + 1) * u / 3
        if k < 8:
            c = "otGreenDark!25" if (k // 2) % 2 == 0 else "otOrange!30"
            L.append(rf"\fill[{c}] ({x0:.3f},0) rectangle ({x1:.3f},.58);")
    L.append(rf"\draw[otNavy,line width=.7pt] (0,0) rectangle ({3 * u:.3f},.58);")
    for k in range(1, 9):
        L.append(rf"\draw[otNavy,line width={'1.1' if k % 3 == 0 else '.5'}pt] ({k * u / 3:.3f},0)--({k * u / 3:.3f},.58);")
    for j in range(4):
        L.append(node(f"{j * u:.3f}", -.18, f"${j}$ m", "otMuted", "north"))
    for p in range(4):
        L.append(node(f"{(2 * p + 1) * u / 3:.3f}", .95, r"$\dfrac23$", "otGreenDark" if p % 2 == 0 else OR))
    L.append(node(0, -.75, r"$4\times\dfrac23=\dfrac83=2+\dfrac23$ m : le tiers de mètre ne change pas", "otGreenDark", "north west"))
    TRX["3931_q3"] = (4 * 2, 3, divmod(8, 3))
    return tikz(L)


def tr3937_q3_corrige():
    L = []
    barre_r(L, 0, 4, 6, r"Sam : $24$ cartes", verts=(0, 1, 2), w=4.275)
    L.append(node(4.5, .29, r"$6\times3=18$", "otGreenDark", "west"))
    barre_r(L, -2.0, 4, 8, r"Inès : $32$ cartes", verts=(0, 1, 2), w=5.7)
    L.append(node(5.9, -1.71, r"$8\times3=24$", "otGreenDark", "west"))
    L.append(node(0, -2.25, r"même fraction $\dfrac34$, touts différents : $18\neq24$", "otGreenDark", "north west"))
    TRX["3937_q3"] = (24 // 4 * 3, 32 // 4 * 3)
    return tikz(L)


def tr3935_q3_corrige():
    L = []
    barre_r(L, 0, 4, 150, r"Farine : $600$ g, $4$ quarts de $150$ g", verts=(0, 1, 2))
    accolade(L, -.12, 0, 2.85, r"moitié : $300$ g")
    accolade(L, -.12, 2.85, 4.275, r"$150$ g")
    L.append(node(0, -1.3, r"trois quarts : $300+150=450$ g", "otGreenDark", "north west"))
    TRX["3935_q3"] = (600 // 2, 600 // 4, 600 // 2 + 600 // 4)
    return tikz(L)


def tr3942_q3_corrige():
    L = []
    d = 72 // 12
    barre_r(L, 0, 12, d, r"Cuve : $72$ L, $12$ douzièmes de $6$ L", verts=tuple(range(7)), oranges=tuple(range(7, 12)))
    accolade(L, -.12, 0, 7 * 5.7 / 12, r"présents : $42$ L")
    accolade(L, -.12, 7 * 5.7 / 12, 5.7, r"$5$ arrosoirs de $6$ L", OR)
    L.append(node(0, -1.35, r"$42+5\times6=72$ L : la cuve est pleine", "otGreenDark", "north west"))
    TRX["3942_q3"] = (d * 7, (72 - d * 7) // 6)
    return tikz(L)


def tr3947_q1_corrige():
    L = []
    c = 120 // 5
    barre_r(L, 0, 5, c, r"École : $120$ feuilles, $5$ parts de $24$", verts=(0, 1, 2), oranges=(3, 4))
    accolade(L, -.12, 0, 3.42, r"réservées : $72$")
    accolade(L, -.12, 3.42, 5.7, r"reste : $48$", OR)
    L.append(node(0, -1.35, r"$24\times3=72$ ; $120-72=48$", "otGreenDark", "north west"))
    TRX["3947_q1"] = (c * 3, 120 - c * 3)
    return tikz(L)


for _nom in ("tr3927_q1_corrige", "tr3931_q3_corrige", "tr3937_q3_corrige", "tr3935_q3_corrige", "tr3942_q3_corrige",
             "tr3947_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
