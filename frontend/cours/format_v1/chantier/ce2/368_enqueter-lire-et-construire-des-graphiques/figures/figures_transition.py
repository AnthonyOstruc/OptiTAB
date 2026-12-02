# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), line(), box(), pic(), chart(),
table(), tally(), cards(), U, B, G et les données des énoncés). Les diagrammes, tableaux et comptages ajoutés passent par
les fonctions du chapitre, CURRENT réglé sur leur propre nom : ils sont donc enregistrés dans SPECS et recontrôlés par
verif_368_origine (hauteurs des barres, effectifs, tableaux). Les nombres des corrigés sont recalculés ici (TRX) à partir
des données des énoncés et recontrôlés dans verif_transition_368.py."""
TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">").replace("$", "")


def _rangees(titre, rows, notes=(), h=.8):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [box(x, y, w, h, c, "white", .8), n(x + w / 2, y + h / 2, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + h / 2, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, h + .75, titre, B, 16))
    cur = -(len(rows) - 1) * pas - .3
    for t in notes:
        L.append(n(maxw / 2, cur - .3, t, G, 15))
        cur -= .8
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _avec(figure, noeuds):
    return figure.replace("\n\\end{tikzpicture}", "\n" + "\n".join(noeuds) + "\n\\end{tikzpicture}")


# Données du cours, différentes de celles des exercices.
ANIM = ["Chat", "Chien", "Lapin"]
VA = [6, 5, 3]
REPAS = [["Pâtes", "13", "9"], ["Riz", "6", "12"]]
SORTIES = (["CE1", "CE2", "CM1"], [30, 45, 20])
FR15 = ["Pomme", "Banane", "Pomme", "Poire", "Pomme", "Banane", "Pomme", "Pomme", "Poire", "Banane", "Pomme", "Banane", "Poire",
        "Pomme", "Banane"]


# ====================================================================== COURS
def cours_tr_etapes():
    TRX["cours_tr_etapes"] = 4
    return _rangees("Mener une enquête", [[_b("1. poser une question")], [_b("2. recueillir les réponses")], [_b("3. trier et compter")],
                                          [_b("4. présenter : tableau ou diagramme", G)]])


def cours_tr_question():
    TRX["cours_tr_question"] = ANIM
    return _rangees("Une question claire", [[_b("Quel est ton animal préféré ?")], [_b("chat"), _b("chien"), _b("lapin")]],
                    ["Une seule réponse par personne"])


def cours_tr_tri():
    TRX["cours_tr_tri"] = (VA, sum(VA))
    return tally("Un rond par réponse", ANIM, VA, wlab=2.2)


def cours_tr_effectifs():
    return table("Le tableau des effectifs", ["Animal", "Élèves"], [[a, str(v)] for a, v in zip(ANIM, VA)], total_row=True)


def cours_tr_double():
    TRX["cours_tr_double"] = REPAS[1][2]
    return table("Ligne Riz, colonne Mardi", ["Repas", "Lundi", "Mardi"], REPAS, hi=(1, 2))


def cours_tr_totaux():
    TRX["cours_tr_totaux"] = [sum(int(r[k]) for r in REPAS) for k in (1, 2)]
    return table("La ligne des totaux", ["Repas", "Lundi", "Mardi"], REPAS, total_row=True)


def cours_tr_diagramme():
    return chart("Animal préféré de 14 élèves", ANIM, VA, 1, 7, "Élèves", green=(0, 1, 2))


def cours_tr_echelle5():
    return chart("Sorties à la bibliothèque", SORTIES[0], SORTIES[1], 5, 10, "Sorties")


def cours_tr_choix():
    TRX["cours_tr_choix"] = (max(SORTIES[1]), 10, 5)
    return _rangees("Choisir l'échelle", [[_b("plus grand nombre : 45")], [_b("10 graduations")], [_o(FL), _b("5 par graduation", G)]],
                    ["45 tient sous 50"])


def cours_tr_entre():
    f = chart("Entre deux graduations", ["Lou", "Max"], [45, 30], 10, 5, "Billes", green=(0,), read=0)
    TRX["cours_tr_entre"] = (45, 40, 50)
    return _avec(f, [n(2.15, -1.35, "45 : au milieu entre 40 et 50", G, 15)])


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = VA[0] - VA[2]
    return _rangees("Comparer deux barres", [[_b("Chat : 6"), _b("Lapin : 3")], [_o(FL), _b("6 − 3 : 3 élèves de plus", G)]])


# ==================================================================== ÉNONCÉS
def en4928():
    return table("Les inscriptions", ["Activité", "Lundi", "Mardi"], ACT + [["Total", "?", "?"]])


def en4927():
    return table("Les inscriptions", ["Activité", "Lundi", "Mardi", "Jeudi"], ACT2 + [["Total", "?", "?", "?"]], cw=1.75)


def en4931():
    TRX["en4931"] = [FR15.count(f) for f in FRUITS]
    return cards("Les 15 réponses de l'exemple", FR15, per_row=5, w=1.9)


# ================================================================== CORRIGÉS
def tr4923_q1_corrige():
    TRX["4923_q1"] = (R1.count(0), R1.count(1))
    return _rangees("Les réponses 0 et 1", [[_b("réponse 0"), _o(FL), _b("3 élèves", G)], [_b("réponse 1"), _o(FL), _b("5 élèves", G)]],
                    ["On barre chaque carte comptée"])


def tr4923_q2_corrige():
    TRX["4923_q2"] = (R1.count(2), R1.count(3))
    return _rangees("Les réponses 2 et 3", [[_b("réponse 2"), _o(FL), _b("3 élèves", G)], [_b("réponse 3"), _o(FL), _b("1 élève", G)]])


def tr4924_q2_corrige():
    TRX["4924_q2"] = (R2.count("rouge"), R2.count("bleu"))
    return _rangees("Rouge et bleu", [[_b("rouge"), _o(FL), _b("4 élèves", G)], [_b("bleu"), _o(FL), _b("6 élèves", G)]], ["Une carte comptée une seule fois"])


def tr4925_q2_corrige():
    TRX["4925_q2"] = (max(C1), 6)
    return _rangees("L'échelle", [[_b("plus grand effectif : 5")], [_b("6 graduations")], [_o(FL), _b("1 carreau pour 1 élève", G)]])


def tr4928_q1_corrige():
    TRX["4928_q1"] = int(ACT[0][1]) + int(ACT[1][1])
    return _rangees("Le total du lundi", [[_b("Dessin : 12"), _o("+"), _b("Musique : 8")], [_o(FL), _b("lundi : 20 inscriptions", G)]])


def tr4927_q2_corrige():
    TRX["4927_q2"] = int(ACT2[1][3])
    return _rangees("Lecture le jeudi", [[_b("ligne Lecture"), _o("et"), _b("colonne Jeudi")], [_o(FL), _b("10 élèves", G)]])


def tr4927_q3_corrige():
    TRX["4927_q3"] = int(ACT2[0][1]) + int(ACT2[1][1])
    return _rangees("Le total du lundi", [[_b("Sport : 9"), _o("+"), _b("Lecture : 6")], [_o(FL), _b("lundi : 15 élèves", G)]])


def tr4929_q1_corrige():
    TRX["4929_q1"] = V6[0] + V6[1]
    return _rangees("À pied ou à vélo", [[_b("pied : 25"), _o("+"), _b("vélo : 15")], [_o(FL), _b("40 élèves", G)]])


def tr4929_q2_corrige():
    TRX["4929_q2"] = V6[0] + V6[1] + V6[2]
    return _rangees("Avec le bus", [[_b("40"), _o("+"), _b("bus : 10")], [_o(FL), _b("50 élèves", G)]])


def tr4926_q1_corrige():
    TRX["4926_q1"] = (V7[1] // 5, V7[1], V7[0] // 5, V7[0])
    return _rangees("Vélo et pied", [[_b("vélo : 3 graduations de 5"), _o(FL), _b("15", G)], [_b("pied : 5 graduations de 5"), _o(FL), _b("25", G)]])


def tr4926_q2_corrige():
    TRX["4926_q2"] = (V7[2] // 5, V7[2], V7[0] + V7[2])
    return _rangees("Le bus", [[_b("bus : 2 graduations de 5"), _o(FL), _b("10", G)], [_b("pied ou bus : 25 + 10"), _o(FL), _b("35", G)]])


def tr4930_q1_corrige():
    TRX["4930_q1"] = 6 * 1
    return _rangees("Une personne par intervalle", [[_b("6 intervalles de 1")], [_o(FL), _b("on n'atteint que 6, pas 60", G)]])


def tr4930_q2_corrige():
    TRX["4930_q2"] = 60 // 6
    return _rangees("Choisir l'échelle", [[_b("60 en haut"), _b("6 intervalles")], [_o(FL), _b("10 par graduation", G)]], ["6 × 10 = 60"])


def tr4931_q3_corrige():
    return table("Le tableau des réponses", ["Fruit", "Personnes"], [[f, str(v)] for f, v in zip(FRUITS, V9)], total_row=True, cw=2.8)


NOUVELLES = ("cours_tr_etapes", "cours_tr_question", "cours_tr_tri", "cours_tr_effectifs", "cours_tr_double", "cours_tr_totaux",
             "cours_tr_diagramme", "cours_tr_echelle5", "cours_tr_choix", "cours_tr_entre", "cours_tr_comparer",
             "en4928", "en4927", "en4931",
             "tr4923_q1_corrige", "tr4923_q2_corrige", "tr4924_q2_corrige", "tr4925_q2_corrige", "tr4928_q1_corrige",
             "tr4927_q2_corrige", "tr4927_q3_corrige", "tr4929_q1_corrige", "tr4929_q2_corrige", "tr4926_q1_corrige",
             "tr4926_q2_corrige", "tr4930_q1_corrige", "tr4930_q2_corrige", "tr4931_q3_corrige")
for _nom in NOUVELLES:
    CURRENT = _nom
    FIGURES[_nom] = globals()[_nom]()
