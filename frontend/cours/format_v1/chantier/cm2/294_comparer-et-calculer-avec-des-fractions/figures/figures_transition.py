# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (bande(), REPERES, Fr du
chapitre). Chaque bande est décrite par (numérateur, dénominateur, titre) ; les quantités dessinées sont
recalculées en fractions exactes (TRX) et recontrôlées dans verif_transition_294.py."""
TRX = {}
_OR = "otOrange!85!black"

# (unités, lignes) — même format que SPECS / NOUVELLES ; toutes en couleurs de corrigé (vert)
TRANS = {
    # ------------------------------------------------------------------ cours
    "cours_regrouper": (1, [(10, 15, r"Dix quinzièmes"), (2, 3, r"Deux tiers : même longueur")]),
    "cours_demi": (1, [(3, 8, r"$\frac38$ : moins de la moitié"), (4, 7, r"$\frac47$ : plus de la moitié")]),
    "cours_meme_den": (1, [(5, 12, r"$\frac5{12}$"), (7, 12, r"$\frac7{12}$ : deux parts de plus")]),
    "cours_dixiemes": (1, [(2, 10, r"$\frac2{10}$"), (3, 10, r"$\frac3{10}$"), (5, 10, r"Ensemble : $\frac5{10}$")]),
    "cours_retirer": (1, [(9, 10, r"$\frac9{10}$"), (4, 10, r"On retire $\frac25=\frac4{10}$"), (5, 10, r"Reste : $\frac5{10}=\frac12$")]),
    # ------------------------------------------------------------------ corrigés
    "tr3909_q3_corrige": (2, [(3, 4, r"$\frac34$"), (6, 4, r"$\frac64$ : deux fois plus long")]),
    "tr3906_q2_corrige": (1, [(5, 8, r"$\frac58$"), (3, 8, r"$\frac38$"), (2, 8, r"Écart : $\frac28=\frac14$")]),
    "tr3907_q2_corrige": (2, [(7, 6, r"$\frac76$ : sept sixièmes"), (7, 12, r"$\frac7{12}$ : sept douzièmes")]),
    "tr3910_q3_corrige": (1, [(15, 18, r"$\frac56=\frac{15}{18}$"), (14, 18, r"$\frac79=\frac{14}{18}$")]),
    "tr3912_q1_corrige": (1, [(3, 8, r"$\frac38$"), (2, 8, r"$\frac28$"), (5, 8, r"Ensemble : $\frac58$")]),
    "tr3912_q2_corrige": (2, [(11, 8, r"$\frac{11}8$"), (7, 8, r"On retire $\frac78$"), (4, 8, r"Reste : $\frac48=\frac12$")]),
    "tr3919_q2_corrige": (1, [(10, 12, r"$\frac56=\frac{10}{12}$"), (1, 12, r"On retire $\frac1{12}$"), (9, 12, r"Reste : $\frac9{12}=\frac34$")]),
    "tr3921_q2_corrige": (1, [(5, 8, r"Ruban restant : $\frac58$ m"), (4, 8, r"Coupe : $\frac12=\frac48$ m"), (1, 8, r"Reste : $\frac18$ m")]),
    "tr3922_q2_corrige": (1, [(11, 12, r"A : $\frac{11}{12}$ de litre"), (1, 12, r"Il manque $\frac1{12}$ de litre")]),
    "tr3924_q3_corrige": (1, [(3, 5, r"Ana a lu $\frac35$"), (2, 5, r"Il lui reste $\frac25$")]),
    "tr3926_q1_corrige": (1, [(3, 8, r"D'abord $\frac38$ km"), (4, 8, r"Puis $\frac12=\frac48$ km"), (7, 8, r"En tout : $\frac78$ km")]),
    "tr3926_q3_corrige": (1, [(21, 24, r"1\textsuperscript{re} classe : $\frac78=\frac{21}{24}$"), (22, 24, r"2\textsuperscript{e} classe : $\frac{11}{12}=\frac{22}{24}$")]),
}
REPERES["cours_demi"] = [(Fr(1, 2), r"$\frac12$", _OR)]
REPERES["tr3907_q2_corrige"] = [(Fr(1), "", _OR)]

for _k, (_u, _l) in TRANS.items():
    FIGURES[_k] = bande(_u, _l, True, cle=_k, gap=2.15 if _u == 1 else 2.5)
    TRX[_k] = [Fr(n, d) for n, d, _ in _l]


def cours_temps():
    """Une heure en quatre quarts d'heure : lundi 1/4 h, mardi 1/2 h = 2/4 h."""
    L, r = [], 1.15
    for i in range(4):
        a0, a1 = 90 - 90 * i, -90 * i
        fond = "otNavy!25" if i == 0 else ("otOrange!30" if i in (1, 2) else "white")
        L.append(rf"\fill[{fond}] (0,0) -- ({a0}:{r}) arc ({a0}:{a1}:{r}) -- cycle;")
        L.append(rf"\draw[otNavy,line width=.7pt] (0,0)--({a0}:{r});")
    L.append(rf"\draw[otNavy,line width=.9pt] (0,0) circle ({r});")
    for m, ang in ((0, 90), (15, 0), (30, -90), (45, 180)):
        L.append(rf"\node[text=otMuted,font=\small] at ({ang}:{r + .32}) {{${m}$}};")
    L += [r"\fill[otNavy!25,draw=otNavy] (2.3,.75) rectangle (2.6,1.0);",
          r"\node[anchor=west,text=otInk] at (2.7,.875) {lundi : $\frac14$ h};",
          r"\fill[otOrange!30,draw=otNavy] (2.3,.2) rectangle (2.6,.45);",
          r"\node[anchor=west,text=otInk] at (2.7,.325) {mardi : $\frac12=\frac24$ h};",
          r"\node[anchor=west,text=otGreenDark] at (2.3,-.45) {en tout : $\frac34$ h};",
          r"\node[anchor=west,text=otGreenDark] at (2.3,-1.0) {soit $45$ minutes};"]
    TRX["cours_temps"] = (Fr(1, 4) + Fr(2, 4), Fr(3, 4) * 60)
    return "\\begin{tikzpicture}\n" + "\n".join(L) + "\n\\end{tikzpicture}"


FIGURES["cours_temps"] = cours_temps()


def tr3910_enonce():
    """Les tables qui donnent le partage commun annoncé dans l'énoncé (orange), sans aucune comparaison."""
    L, c, y = [], .62, 0
    groupes = [((4, 10), 20, "vingtièmes"), ((15, 20), 60, "soixantièmes"), ((6, 9), 18, "dix-huitièmes")]
    trouve = []
    for (a, b), commun, nom in groupes:
        L.append(rf"\node[anchor=west,text=otNavy] at (0,{y + .1:.2f}) {{partage en {nom} :}};")
        y -= .62
        for d in (a, b):
            mult = [d * k for k in range(1, commun // d + 1)]
            L.append(rf"\node[anchor=east,text=otInk] at (2.3,{y:.2f}) {{table de ${d}$}};")
            for i, m in enumerate(mult):
                x = 2.5 + i * c
                st = f"fill=otOrange!25,draw={_OR}" if m == commun else "fill=white,draw=otRule"
                L.append(rf"\filldraw[{st},line width=.6pt,rounded corners=2pt] ({x:.2f},{y - .24:.2f}) rectangle ({x + .54:.2f},{y + .24:.2f});")
                L.append(rf"\node[text=otInk,font=\small] at ({x + .27:.2f},{y:.2f}) {{${m}$}};")
            y -= .6
        trouve.append(commun if all(commun % d == 0 for d in (a, b)) else None)
        y -= .25
    TRX["3910_enonce"] = trouve
    return "\\begin{tikzpicture}\n" + "\n".join(L) + "\n\\end{tikzpicture}"


FIGURES["tr3910_enonce"] = tr3910_enonce()
