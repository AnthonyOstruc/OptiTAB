# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), box(),
dial(), polar(), clock2(), paliers2(), bars2(), B, G du chapitre). Horaires et durées recalculés en minutes (TRX),
recontrôlés dans verif_transition_325.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _hm(minutes):
    h, m = divmod(minutes % (24 * 60), 60)
    return f"{h} h {m:02d}"


def _bande(titre, parts, legende, w=6.0):
    tot = sum(p[0] for p in parts)
    L = [node(w / 2, 1.35, titre)]
    x = 0
    for v, t, c in parts:
        ww = w * v / tot
        L += [box(x, 0, ww, .75, c), node(x + ww / 2, .375 if ww > .8 else -.32, _s(t), c)]
        x += ww
    L.append(node(w / 2, -.95, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_jour():
    TRX["cours_tr_jour"] = 12 + 3
    w = 6.0
    L = [node(w / 2, 1.4, "Une journée : 24 heures"), box(0, 0, w / 2, .7, B), box(w / 2, 0, w / 2, .7, G)]
    L += [node(w / 4, .35, _s("matin"), B), node(3 * w / 4, .35, _s("après-midi et soir"), G)]
    for h in (0, 6, 12, 18, 24):
        L += [line(h * w / 24, -.05, h * w / 24, -.2), node(h * w / 24, -.48, _s(f"{h} h"))]
    L.append(node(w / 2, -1.1, "3 h de l'après-midi : 12 + 3 = 15 h", G))
    return pic(L)


def cours_tr_avancer():
    TRX["cours_tr_avancer"] = _hm(9 * 60 + 40 + 55)
    return paliers2(["9 h 40", "10 h 00", "10 h 35"], ["20 min", "35 min"], "9 h 40 + 55 min = 10 h 35",
                    "Avancer d'une durée par paliers")


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = (60 + 10, 75 - 70)
    return bars2([("1 h 10 min = 70 min", 70), ("75 min", 75)], "75 − 70 = 5 min")


# ================================================================== CORRIGÉS
def tr4482_q1_corrige():
    TRX["4482_q1"] = (9, 5 * 5)
    return clock2(9, 25, "Lire les deux aiguilles", ["petite : juste après 9", "grande sur le 5 : 25 min"])


def tr4482_q3_corrige():
    TRX["4482_q3"] = ("09:25", "21:25", 9 + 12)
    L = [node(3.3, 1.6, "Deux horaires, une durée")]
    for x, v, lab in [(0, "09:25", "le matin"), (2.4, "21:25", "le soir")]:
        L += [box(x, 0, 1.8, .8, G), node(x + .9, .4, v, G), node(x + .9, -.45, _s(lab), G)]
    L += [box(4.9, 0, 1.6, .8, _O), node(5.7, .4, "25 min", _O), node(5.7, -.45, _s("une durée"), _O)]
    L.append(node(3.3, -1.15, "9 + 12 = 21 : le soir s'écrit 21:25", G))
    return pic(L)


def tr4487_q3_corrige():
    TRX["4487_q3"] = (90 - 30 * 5, 90 - 30 * 5 - 50 * .5)
    L = [node(0, 2.55, "La petite aiguille de Noé")] + dial(5, 50, c=G)
    xx, yy = polar(0, 0, 90 - 30 * 5, .82)
    L.append(rf"\draw[{_O},line width=1.2pt,dashed,->] (0,0)--({xx:.4f},{yy:.4f});")
    L += [node(0, -2.5, "Noé : exactement sur 5 (orange)", _O), node(0, -3.2, "Juste : presque sur 6 (vert)", G)]
    return pic(L)


def tr4483_q3_corrige():
    TRX["4483_q3"] = (24 + 4, divmod(52, 24))
    return _bande("52 heures", [(24, "1 jour = 24 h", G), (24, "1 jour = 24 h", G), (4, "4 h", B)],
                  "52 h = 2 jours et 4 h ; 1 jour et 4 h = 28 h")


def tr4488_q2_corrige():
    TRX["4488_q2"] = (100 - 85, 85 + 15)
    return bars2([("A : 85 min", 85), ("C : 100 min", 100)], "100 − 85 = 15 min ; 85 + 15 = 100")


def tr4488_q3_corrige():
    TRX["4488_q3"] = (55 + 45, divmod(100, 60))
    return _bande("Deux activités à la suite", [(55, "55 min", B), (45, "45 min", G)], "55 + 45 = 100 min = 1 h 40 min, comme C")


def tr4484_q1_corrige():
    TRX["4484_q1"] = (8 * 60 + 52, 11 * 60 + 37)
    L = [node(2.2, 2.55, "Départ et arrivée")] + dial(8, 52, 0, 0, G) + dial(11, 37, 4.4, 0, G)
    L += [node(0, -2.5, "départ : 8 h 52", G), node(4.4, -2.5, "arrivée : 11 h 37", G)]
    return pic(L)


def tr4484_q3_corrige():
    TRX["4484_q3"] = (11 * 60 + 37 - (8 * 60 + 52), 170 - 165)
    return bars2([("annoncé : 170 min", 170), ("correct : 165 min", 165)], "170 − 165 = 5 min de trop")


def tr4489_q1_corrige():
    TRX["4489_q1"] = _hm(7 * 60 + 46 + 88)
    return paliers2(["7 h 46", "8 h 00", "9 h 00", "9 h 14"], ["14 min", "1 h", "14 min"], "Première gare : 9 h 14")


def tr4494_q3_corrige():
    TRX["4494_q3"] = (_hm(8 * 60 + 35 + 37), 8 * 60 + 35 + 37 > 9 * 60 + 10)
    return paliers2(["8 h 35", "9 h 00", "9 h 12"], ["25 min", "12 min"], "Arrivée à 9 h 12 : après le rendez-vous de 9 h 10",
                    "Partir à 8 h 35")


def tr4495_q3_corrige():
    TRX["4495_q3"] = (_hm(16 * 60 + 35 + 15), 16 * 60 + 50 > 16 * 60 + 45)
    return paliers2(["16 h 35", "16 h 45", "16 h 50"], ["10 min", "5 min"], "Le bus part 5 min avant notre arrivée",
                    "La marche de 15 min")


def tr4491_q3_corrige():
    TRX["4491_q3"] = (_hm(7 * 60 + 50), 50 - 42)
    return paliers2(["7 h 42", "7 h 50"], ["8 min"], "Prochain départ : 7 h 50, 8 min d'attente", "Attendre le bus")


def tr4496_q3_corrige():
    TRX["4496_q3"] = (40 + 35, divmod(75, 60))
    return _bande("40 + 35 = 75 minutes", [(60, "60 min = 1 h", G), (15, "15 min", B)],
                  "23 h 40 + 35 min = 00 h 15, jamais « 23 h 75 »")


NOUVELLES = ("cours_tr_jour", "cours_tr_avancer", "cours_tr_comparer", "tr4482_q1_corrige", "tr4482_q3_corrige",
             "tr4487_q3_corrige", "tr4483_q3_corrige", "tr4488_q2_corrige", "tr4488_q3_corrige", "tr4484_q1_corrige",
             "tr4484_q3_corrige", "tr4489_q1_corrige", "tr4494_q3_corrige", "tr4495_q3_corrige", "tr4491_q3_corrige",
             "tr4496_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
