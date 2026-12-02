# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(),
ledger(), strips(), B, G du chapitre). Groupes, restes et totaux recalculés ici (TRX), recontrôlés dans
verif_transition_334.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}


def _total(m, c, d, u):
    return 1000 * m + 100 * c + 10 * d + u


def _e(k):
    s = str(k)
    return s if len(s) < 4 else s[:-3] + " " + s[-3:]


# ====================================================================== COURS
def cours_tr_valeurs():
    TRX["cours_tr_valeurs"] = (1000 // 100, 100 // 10, 10 // 1)
    return strips([("1 millier", "10 centaines"), ("1 centaine", "10 dizaines"), ("1 dizaine", "10 unités")],
                  "Ce que contient chaque groupe", True)


def cours_tr_conserver():
    TRX["cours_tr_conserver"] = (_total(1, 2, 3, 4), _total(1, 1, 13, 4))
    return ledger([("Avant : 1 234", [1, 2, 3, 4]), ("Après ouverture d’une centaine", [1, 1, 13, 4])],
                  "La quantité ne change pas", True)


def cours_tr_grouper():
    TRX["cours_tr_grouper"] = (divmod(2506, 100), divmod(2506, 10))
    return strips([("Centaines entières de 2 506", "25 C + 6 U"), ("Dizaines entières de 2 506", "250 D + 6 U")],
                  "Deux façons de grouper 2 506", True)


def cours_tr_boites():
    TRX["cours_tr_boites"] = (-(-47 // 10), 50 - 47)
    return strips([("Besoin : 47 crayons", "Boîtes de 10 seulement"), ("4 boîtes : 40", "Il en manque 7"),
                   ("5 boîtes : 50", "Il en restera 3")], "Des boîtes de dix", True)


# ================================================================== CORRIGÉS
def tr4617_q2_corrige():
    TRX["4617_q2"] = 4000 + 200 + 50 + 6
    return strips([("Selon les chiffres", "4 000 + 200 + 50 + 6"),
                   ("Avec des multiplications", r"(4 $\times$ 1 000) + (2 $\times$ 100) + (5 $\times$ 10) + 6")],
                  "Décomposer 4 256", True)


def tr4617_q3_corrige():
    TRX["4617_q3"] = divmod(4256, 10)
    return strips([("Dizaines entières", "425 D + 6 U"), ("Vérification", "4 250 + 6 = 4 256")], "Grouper 4 256 par dix", True)


def tr4618_q2_corrige():
    TRX["4618_q2"] = (_total(6, 0, 8, 2), _total(0, 60, 8, 2))
    return ledger([("Selon les chiffres", [6, 0, 8, 2]), ("Milliers ouverts en centaines", [0, 60, 8, 2])],
                  "Ouvrir les 6 milliers", True)


def tr4618_q3_corrige():
    TRX["4618_q3"] = (divmod(6082, 100), divmod(6082, 10))
    return strips([("Centaines entières", "60 C + 82 U"), ("Dizaines entières", "608 D + 2 U")], "Grouper 6 082", True)


def tr4619_q3_corrige():
    TRX["4619_q3"] = (_total(0, 47, 0, 0), _total(4, 7, 0, 0))
    return ledger([("47 centaines", [0, 47, 0, 0]), ("10 centaines réunies en 1 millier, 4 fois", [4, 7, 0, 0])],
                  "Réunir les centaines", True)


def tr4620_q1_corrige():
    TRX["4620_q1"] = (int(str(7462)[1]), int(str(7462)[1]) * 100)
    return ledger([("7 462 selon les chiffres", [7, 4, 6, 2])], "Lire le rang des centaines : 4", True)


def tr4620_q3_corrige():
    TRX["4620_q3"] = divmod(7462, 10)
    return strips([("Dizaines entières", "746 D + 2 U"), ("Vérification", "7 460 + 2 = 7 462")], "Grouper 7 462 par dix", True)


def tr4621_q1_corrige():
    TRX["4621_q1"] = _total(5, 0, 1, 8)
    return ledger([("5 018 selon les chiffres", [5, 0, 1, 8])], "Le zéro garde les centaines", True)


def tr4621_q3_corrige():
    TRX["4621_q3"] = (5000 + 18, divmod(5018, 10))
    return strips([("Milliers et unités", "5 M + 18 U"), ("Dizaines et unités", "501 D + 8 U")],
                  "Deux autres rangements de 5 018", True)


def tr4622_q1_corrige():
    TRX["4622_q1"] = (8000 // 1000, 8000 // 100, 8000 // 10)
    return strips([("En milliers", "8 M"), ("En centaines", "80 C"), ("En dizaines", "800 D")], "Exprimer 8 000", True)


def tr4622_q3_corrige():
    TRX["4622_q3"] = (_total(7, 9, 10, 0) - 10, 7990 + 10)
    return strips([("Après retrait d’une dizaine", "7 990"), ("Vérification", "7 990 + 10 = 8 000")], "Retirer une dizaine", True)


def tr4623_q3_corrige():
    TRX["4623_q3"] = (-(-1300 // 100), 13 * 100 - 1300)
    return strips([("Besoin : 1 300 feuilles", "13 lots : 1 300 feuilles"), ("Reste", "0 feuille : pas de lot en plus")],
                  "Un besoin rond", True)


def tr4624_q2_corrige():
    TRX["4624_q2"] = (_total(2, 6, 4, 8), _total(1, 16, 4, 8))
    return ledger([("Préparation 1", [2, 6, 4, 8]), ("Préparation 2 : un millier de moins", [1, 16, 4, 8])],
                  "Deux préparations de 2 648", True)


def tr4624_q3_corrige():
    TRX["4624_q3"] = (2648 + 200, divmod(2848, 100))
    return strips([("Réserve + 2 centaines", "2 848 perles"), ("Centaines entières", "28 C + 48 U")], "La réserve grandit", True)


def tr4625_q3_corrige():
    TRX["4625_q3"] = (_total(0, 33, 10, 5), divmod(3405, 10))
    return ledger([("33 C, 10 D et 5 U", [0, 33, 10, 5]), ("Selon les chiffres", [3, 4, 0, 5])], "Même quantité : 3 405", True)


NOUVELLES = ("cours_tr_valeurs", "cours_tr_conserver", "cours_tr_grouper", "cours_tr_boites",
             "tr4617_q2_corrige", "tr4617_q3_corrige", "tr4618_q2_corrige", "tr4618_q3_corrige", "tr4619_q3_corrige",
             "tr4620_q1_corrige", "tr4620_q3_corrige", "tr4621_q1_corrige", "tr4621_q3_corrige", "tr4622_q1_corrige",
             "tr4622_q3_corrige", "tr4623_q3_corrige", "tr4624_q2_corrige", "tr4624_q3_corrige", "tr4625_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
