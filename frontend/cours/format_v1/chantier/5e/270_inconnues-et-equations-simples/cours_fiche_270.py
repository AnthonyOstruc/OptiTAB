# -*- coding: utf-8 -*-
# 30/11 : le cours et la fiche du 270 gardent leurs calculs (verif_270_origine les recalcule) ; on ajoute les figures
# de la transition et on raccourcit quelques phrases. Repart de la sauvegarde : relançable.
# Ensuite : outils/chaine/finir_textes.py puis outils/chaine/transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Désigner par une lettre un nombre que l'on cherche : la lettre devient une **inconnue**.\n"
     "- Tester si un nombre est **solution** d'une égalité.\n"
     "- Résoudre des équations du type $x + b = c$ et $ax = c$ (ainsi que $\\frac{x}{a} = c$) grâce aux **opérations inverses**.\n"
     "- Mettre en équation un problème simple, le résoudre, vérifier la réponse et conclure.\n:::\n",
     "::: objectifs\n- Désigner le nombre cherché par une lettre : l'**inconnue**.\n"
     "- Tester si un nombre est **solution**.\n"
     "- Résoudre $x + b = c$, $ax = c$ et $\\frac{x}{a} = c$ avec les **opérations inverses**.\n"
     "- Mettre un problème en équation, le résoudre, vérifier et conclure.\n:::\n"),
    ("$$x + 8 = 20$$\n", "$$x + 8 = 20$$\n\n[IMAGE:cours_inconnue]\n"),
    ("donc $x = 11 + 6 = 17$.\n:::\n", "donc $x = 11 + 6 = 17$.\n:::\n\n[IMAGE:cours_moins]\n"),
    ("$3 \\times \\frac{2}{3} = 2$.\n:::\n", "$3 \\times \\frac{2}{3} = 2$.\n:::\n\n[IMAGE:cours_quotient]\n"),
    ("Vérification : $10 \\div 4 = 2{,}5$.\n:::\n", "Vérification : $10 \\div 4 = 2{,}5$.\n:::\n\n[IMAGE:cours_division]\n"),
    ("Une fois l'égalité vérifiée, on contrôle la réponse dans la situation : un prix ou une longueur ne peut pas être négatif, "
     "un nombre de personnes ou d'objets doit être un nombre entier.",
     "On contrôle aussi la réponse dans la situation : un prix ou une longueur n'est pas négatif, "
     "un nombre de personnes ou d'objets est entier."),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : vocabulaire, test d'une égalité, opérations inverses, méthode de mise en équation "
     "et erreurs classiques.\n:::\n\n", ""),
    ("donc $4$ est solution de $5x - 3 = 2x + 9$.\n:::\n",
     "donc $4$ est solution de $5x - 3 = 2x + 9$.\n:::\n\n[IMAGE:cours_tester]\n"),
]
for nom, reps in (("cours_265.txt", COURS), ("fiche_185.txt", FICHE)):
    brut = (SAUVE / nom).read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, n in reps:
        tn = t.replace(NB, " ")
        assert tn.count(a) == 1, (nom, a[:60])
        k = tn.index(a)
        t = t[:k] + n + t[k + len(a):]
    (ICI / nom).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, len(t))
