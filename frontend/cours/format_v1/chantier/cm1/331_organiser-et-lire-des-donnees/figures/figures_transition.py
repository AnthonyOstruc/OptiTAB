# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
dot(), axes(), graph(), table_fig(), SPECS, B, G, O du chapitre). Effectifs, totaux et écarts recalculés ici (TRX),
recontrôlés dans verif_transition_331.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}


def _batons(x0, y, k, c=B):
    """Bâtons de comptage : paquets de cinq (quatre bâtons et un en travers), puis le reste."""
    L, x = [], x0
    for _ in range(k // 5):
        L += [line((x + i * .18, y), (x + i * .18, y + .6), c) for i in range(4)]
        L.append(line((x - .1, y + .1), (x + .64, y + .5), c))
        x += 1.0
    L += [line((x + i * .18, y), (x + i * .18, y + .6), c) for i in range(k % 5)]
    return L


def _feuille(titre, lignes, note):
    L = [n(2.0, len(lignes) * 1.0 + .6, titre)]
    for j, (lab, k) in enumerate(lignes):
        y = (len(lignes) - 1 - j) * 1.0
        L += [n(.0, y + .3, lab)] + _batons(1.5, y, k) + [n(4.2, y + .3, str(k), G)]
    L.append(n(2.0, -.6, note, G))
    return pic(L)


def _strip(y, parts, scale):
    L, x = [], 0
    for v, t, c in parts:
        w = v * scale
        L += [rect(x, y, w, .6, c), n(x + w / 2, y + .3, t, c)]
        x += w
    return L


# ====================================================================== COURS
def cours_tr_tableau():
    TRX["cours_tr_tableau"] = 3 + 1 + 4
    return table_fig(["Atelier", "Personnes"], [["Dessin", 3], ["Théâtre", 1], ["Musique", 4], ["Total", 8]],
                     {(3, 0), (3, 1)}, ["3 + 1 + 4 = 8 personnes"], "Tableau des effectifs")


def cours_tr_batons():
    TRX["cours_tr_batons"] = (5 + 2, 3)
    return _feuille("Des bâtons par paquets de cinq", [("Pied", 7), ("Vélo", 3)], "Un paquet : 4 bâtons et 1 en travers")


def cours_tr_totaux():
    TRX["cours_tr_totaux"] = (12 + 6, 9 + 8, 12 + 9, 6 + 8, 18 + 17, 21 + 14)
    return table_fig(["Groupe", "Dessin", "Théâtre", "Total"], [["A", 12, 6, 18], ["B", 9, 8, 17], ["Total", 21, 14, 35]],
                     {(0, 3), (1, 3), (2, 1), (2, 2), (2, 3)}, ["Lignes : 18 + 17 = 35", "Colonnes : 21 + 14 = 35"],
                     "Totaux des lignes et des colonnes")


def cours_tr_moitie():
    TRX["cours_tr_moitie"] = (8 + 7 + 5, 8 + 8)
    L = [n(2.5, 2.9, "20 réponses en tout")]
    L += _strip(1.2, [(8, "Jus 8", G), (7, "Eau 7", B), (5, "Lait 5", B)], .25)
    L += _strip(0, [(8, "8", G), (8, "8", G)], .25)
    L += [line((5, -.15), (5, 1.95), O, "dashed"), n(5.45, 2.2, "20", O)]
    L.append(n(2.5, -.7, "8 + 8 = 16, moins que 20 : pas la moitié", G))
    return pic(L)


def cours_tr_placer():
    TRX["cours_tr_placer"] = (3, 9)
    L = axes("Placer un point", ["1", "2", "3", "4"], "Hauteur en cm", 12, 1, "Semaine")
    x, y = xpos(2, 4), ypos(9, 12)
    L += [line((x, 0), (x, y), O, "dashed"), line((0, y), (x, y), O, "dashed"), dot(x, y, G)]
    L.append(n(2.5, -2.0, "Semaine 3 et 9 cm : au croisement", G))
    return pic(L)


# ===================================================================== ÉNONCÉ
def tr4573_enonce():
    TRX["4573_enonce"] = (17, 8, 14, 12)
    return table_fig(["Classe", "Menu A", "Menu B"], [["CM1", 17, 8], ["CM2", 14, 12]], set(), [], "Choix des menus")


# ================================================================== CORRIGÉS
def tr4576_q1_corrige():
    TRX["4576_q1"] = 5 + 3 + 2
    return table_fig(["Moyen", "Élèves"], [["Pied", 5], ["Vélo", 3], ["Bus", 2], ["Total", 10]],
                     {(3, 0), (3, 1)}, ["5 + 3 + 2 = 10 réponses"], "Tableau des effectifs")


def tr4576_q3_corrige():
    TRX["4576_q3"] = 3 + 1 + 2
    return _feuille("Exemple : 6 personnes interrogées", [("Pied", 3), ("Vélo", 1), ("Trottinette", 2)],
                    "3 + 1 + 2 = 6 : une réponse par personne")


def tr4573_q1_corrige():
    TRX["4573_q1"] = (14, 8 + 12)
    return table_fig(["Classe", "Menu A", "Menu B"], [["CM1", 17, 8], ["CM2", 14, 12]], {(1, 1), (0, 2), (1, 2)},
                     ["CM2 et menu A : 14", "Menu B : 8 + 12 = 20"], "Une case, puis une colonne")


def tr4573_q2_corrige():
    TRX["4573_q2"] = (17 + 8, 14 + 12, 17 + 14, 8 + 12, 25 + 26, 31 + 20)
    return table_fig(["Classe", "Menu A", "Menu B", "Total"], [["CM1", 17, 8, 25], ["CM2", 14, 12, 26], ["Total", 31, 20, 51]],
                     {(0, 3), (1, 3), (2, 1), (2, 2), (2, 3)}, ["Lignes : 25 + 26 = 51", "Colonnes : 31 + 20 = 51"],
                     "Vérifier dans les deux sens")


def tr4573_q3_corrige():
    TRX["4573_q3"] = 31 - 20
    s = .15
    L = [n(2.3, 2.6, "Menu A en tête"), n(2.3, 1.95, "Menu A : 31")]
    L += [rect(0, 1, 20 * s, .6), rect(20 * s, 1, 11 * s, .6, G), n(20 * s + 5.5 * s, 1.3, "11", G)]
    L += [rect(0, 0, 20 * s, .6), n(10 * s, .3, "Menu B : 20")]
    L.append(n(2.3, -.6, "31 − 20 = 11 choix d’avance", G))
    return pic(L)


def tr4574_q1_corrige():
    TRX["4574_q1"] = (2, 10, 12)
    SPECS["tr_prets2"] = dict(title="Lire mardi et jeudi", cats=["Mar.", "Jeu."], unit="Nombre de prêts", vals=[10, 12],
                              top=14, step=2, xunit="Jour")
    g = graph("tr_prets2", True, notes=["Un intervalle vertical : 2 prêts"])
    del SPECS["tr_prets2"]  # SPECS reste la liste des diagrammes d'origine (verif_331_origine la parcourt)
    return g


def tr4572_q3_corrige():
    TRX["4572_q3"] = (7 + 9 + 5 + 4, 9 + 9)
    L = [n(2.75, 2.9, "25 réponses en tout")]
    L += _strip(1.2, [(9, "Fraise 9", G), (16, "Les autres : 16", B)], .22)
    L += _strip(0, [(9, "9", G), (9, "9", G)], .22)
    L += [line((5.5, -.15), (5.5, 1.95), O, "dashed"), n(5.95, 2.2, "25", O)]
    L.append(n(2.75, -.7, "9 + 9 = 18, moins que 25 : pas la moitié", G))
    return pic(L)


def tr4575_q3_corrige():
    TRX["4575_q3"] = 5
    L = axes("Masse du chiot", ["2", "4", "6", "8"], "Masse en kg", 7, 1, "Âge en semaines")
    for i, v in enumerate([2, 3, 5, 6]):
        L.append(dot(xpos(i, 4), ypos(v, 7), B))
    x5 = (xpos(1, 4) + xpos(2, 4)) / 2
    L += [line((x5, 0), (x5, ypos(6.2, 7)), O, "dashed"), n(x5, ypos(6.75, 7), "?", O)]
    L.append(n(2.5, -2.0, "Semaine 5 : aucune mesure", G))
    return pic(L)


def tr4579_q1_corrige():
    TRX["4579_q1"] = (10, 12)
    L = axes("Tickets vendus", ["Lun.", "Mar.", "Mer."], "Nombre de tickets", 14, 2, "Jour")
    for i, (v, c) in enumerate([(8, B), (12, G), (6, B)]):
        x = xpos(i, 3)
        L.append(rect(x - .27, 0, .54, ypos(v, 14), c))
    xm, y10 = xpos(1, 3), ypos(10, 14)
    L += [n(xm, ypos(12, 14) + .3, "12", G), line((xm - .35, y10), (xm + .35, y10), O, "dashed"), n(4.45, y10, "copie : 10", O)]
    L.append(n(2.5, -2.0, "Mardi : 12 dans le tableau", G))
    return pic(L)


def tr4580_q2_corrige():
    vals = [4, 6, 8, 10, 14]
    TRX["4580_q2"] = [b - a for a, b in zip(vals, vals[1:])]
    L = [n(4.2, 1.9, "Écarts d’une semaine à l’autre")]
    for k, v in enumerate(vals):
        x = k * 1.85
        L += [rect(x, 0, 1.25, .6), n(x + .625, .3, f"{v} cm"), n(x + .625, 1.05, f"Sem. {k + 1}")]
        if k:
            g = v - vals[k - 1]
            c = G if g == 4 else B
            L += [line((x - .6, .3), (x, .3), c, "->"), n(x - .3, -.45, f"+{g}", c)]
    L.append(n(4.2, -1.2, "Le plus grand : semaines 4 et 5", G))
    return pic(L)


def tr4584_q1_corrige():
    TRX["4584_q1"] = (18, 24, 8, 4)
    return table_fig(["Saison", "Rive", "Mont"], [["Été", 18, 24], ["Hiver", 8, 4]], {(0, 2), (1, 1)},
                     ["Été : Mont ; hiver : Rive"], "Températures en degrés")


def tr4584_q2_corrige():
    TRX["4584_q2"] = ((12, 14), (18, 24), (12, 12))
    return table_fig(["Saison", "Rive", "Mont"], [["Hiver", 8, 4], ["Print.", 12, 14], ["Été", 18, 24], ["Autom.", 12, 12]],
                     {(1, 2), (2, 2), (3, 1), (3, 2)}, ["Mont plus chaude : printemps, été", "Automne : même hauteur"],
                     "Comparer saison par saison")


def tr4583_q3_corrige():
    TRX["4583_q3"] = (18 + 20 + 22, 60 - 60)
    s = .09
    L = [n(2.7, 2.6, "Élèves et places du car"), n(2.7, 2.05, "Élèves des trois classes")]
    L += _strip(1.2, [(18, "18", B), (20, "20", B), (22, "22", B)], s)
    L += [n(2.7, .9, "Places du car")] + _strip(0, [(60, "60 places", G)], s)
    L.append(n(2.7, -.6, "18 + 20 + 22 = 60 : juste assez", G))
    return pic(L)


def tr4586_q3_corrige():
    TRX["4586_q3"] = divmod(63, 10)
    L = [n(3.0, 1.4, "63 livres en bon état")]
    for k in range(6):
        L += [rect(k * .95, 0, .8, .6, G), n(k * .95 + .4, .3, "10", G)]
    L += [rect(6 * .95, 0, .5, .6, O), n(6 * .95 + .25, .3, "3", O)]
    L.append(n(3.0, -.6, "6 × 10 + 3 = 63 : 6 cartons, 3 livres", G))
    return pic(L)


NOUVELLES = ("cours_tr_tableau", "cours_tr_batons", "cours_tr_totaux", "cours_tr_moitie", "cours_tr_placer",
             "tr4573_enonce", "tr4576_q1_corrige", "tr4576_q3_corrige", "tr4573_q1_corrige", "tr4573_q2_corrige",
             "tr4573_q3_corrige", "tr4574_q1_corrige", "tr4572_q3_corrige", "tr4575_q3_corrige", "tr4579_q1_corrige",
             "tr4580_q2_corrige", "tr4584_q1_corrige", "tr4584_q2_corrige", "tr4583_q3_corrige", "tr4586_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
