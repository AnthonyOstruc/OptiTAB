# -*- coding: utf-8 -*-
# 01/12 : le cours et la fiche du 272 gardent tous les passages contrôlés par verif_272_origine ; on ajoute les
# figures de la transition et on raccourcit quelques phrases. Repart de la sauvegarde : relançable.
# Ensuite : finir_textes.py puis transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Comprendre et employer l'expression « une grandeur en fonction d'une autre ».\n"
     "- Passer d'une formule à un tableau de valeurs.\n"
     "- Lire un graphique : lire une valeur, chercher pour quelle valeur on obtient un résultat.\n"
     "- Décrire les variations d'une grandeur : augmente, diminue, reste constante ; maximum, minimum.\n"
     "- Construire un graphique à partir d'un tableau de valeurs, et inversement.\n"
     "- Utiliser un tableur pour calculer un tableau de valeurs et le représenter.\n"
     "- Reconnaître sur un graphique une situation de proportionnalité.\n:::\n",
     "::: objectifs\n- Exprimer une grandeur en fonction d'une autre : formule, tableau, graphique.\n"
     "- Lire un graphique et décrire des variations ; construire un graphique ; utiliser un tableur.\n"
     "- Reconnaître la proportionnalité sur un graphique.\n:::\n"),
    ("- La taille d'un enfant **en fonction de** son âge : on part de l'âge.\n", ""),
    ("Sur un graphique, la grandeur de départ se lit sur l'**axe horizontal** (axe des abscisses) et la grandeur qui en "
     "dépend sur l'**axe vertical** (axe des ordonnées). Chaque point a pour coordonnées (valeur de départ ; valeur obtenue), "
     "dans cet ordre, comme dans un repère du plan.",
     "Sur un graphique, la grandeur de départ se lit sur l'**axe horizontal** (abscisses), celle qui en dépend sur "
     "l'**axe vertical** (ordonnées). Un point a pour coordonnées (valeur de départ ; valeur obtenue)."),
    ("appartient à la courbe.\n:::\n", "appartient à la courbe.\n:::\n\n[IMAGE:cours_lire]\n"),
    ("et à $80$ s (il redescend).\n:::\n", "et à $80$ s (il redescend).\n:::\n\n[IMAGE:cours_chercher]\n"),
    ("au départ et à l'arrivée.\n:::\n", "au départ et à l'arrivée.\n:::\n\n[IMAGE:cours_variations]\n"),
    ("1. Tracer deux axes perpendiculaires : la grandeur de départ sur l'axe horizontal, l'autre sur l'axe vertical. "
     "Écrire le nom et l'unité de chaque grandeur au bout de son axe.\n"
     "2. Choisir une graduation **régulière** sur chaque axe, adaptée aux valeurs du tableau (elle peut être différente "
     "sur les deux axes).\n",
     "1. Deux axes : grandeur de départ à l'horizontale, l'autre à la verticale, avec noms et unités.\n"
     "2. Une graduation **régulière** sur chaque axe, adaptée aux valeurs.\n"),
    ("$2{,}5$ activités n'a pas de sens.\n:::\n", "$2{,}5$ activités n'a pas de sens.\n:::\n\n[IMAGE:cours_relier]\n"),
    ("::: remarque Du graphique au tableau\nInversement, on peut lire sur un graphique les valeurs qui correspondent à "
     "quelques valeurs de départ et les écrire dans un tableau.\n:::\n\n", ""),
    ("Le signe `*` ne doit jamais être oublié.\n:::\n", "Le signe `*` ne doit jamais être oublié.\n:::\n\n[IMAGE:cours_tableur_erreur]\n"),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : grandeur en fonction d'une autre, formule et tableau, lecture d'un graphique, "
     "variations, construction, tableur, proportionnalité.\n:::\n\n", ""),
    ("- **Maximum** : la plus grande valeur ($60$ m) ; **minimum** : la plus petite ($0$ m).\n",
     "- **Maximum** : la plus grande valeur ($60$ m) ; **minimum** : la plus petite ($0$ m).\n\n[IMAGE:cours_variations]\n"),
]
for nom, reps in (("cours_267.txt", COURS), ("fiche_187.txt", FICHE)):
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
