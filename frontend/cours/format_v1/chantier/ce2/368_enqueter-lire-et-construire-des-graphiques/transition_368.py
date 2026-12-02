# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 368 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_368_origine : « = » seulement dans un calcul entier vérifié (×, +, −) ; une erreur fréquente par question.
# 4928, 4927 et 4931 n'avaient pas de figure dans l'énoncé : ENONCE en ajoute une (sans réponse, sans vert).
# Types déjà dans l'ordre (Découverte, Entraînement, Problème).

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4928: "en4928", 4927: "en4927", 4931: "en4931"}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4923] = _ex([
    (1, "Les réponses 0 et 1", "Trier les cartes en les barrant une à une.", "Cartes 0 : trois ; cartes 1 : cinq.", "[IMAGE:tr4923_q1_corrige]",
     "**3 élèves** ont répondu 0 ; **5** ont répondu 1.", "Compter deux fois la même carte."),
    (2, "Les réponses 2 et 3", "Continuer avec les cartes restantes.", "Cartes 2 : trois ; carte 3 : une seule.", "[IMAGE:tr4923_q2_corrige]",
     "**3 élèves** ont répondu 2 ; **1** a répondu 3.", "Oublier la carte isolée."),
    (3, "Vérifier le total", "Additionner les effectifs.", "3 + 5 + 3 + 1 = 12.", "[IMAGE_2]",
     "On retrouve **12 élèves** : aucune carte n'est oubliée.", "Ne pas vérifier le total."),
    (4, "Un treizième élève", "Ajouter la nouvelle réponse.", "3 + 1 = 4 pour la réponse 2 ; 12 + 1 = 13 au total.", "[IMAGE_3]",
     "Effectif de 2 : **4** ; total : **13**.", "Changer une autre ligne."),
], "On trie les réponses, on compte chaque effectif, puis on vérifie le total.")

ETAPES[4924] = _ex([
    (1, "Préparer le tableau", "Une colonne pour la réponse, une pour l'effectif.", "Colonnes « Couleur » et « Élèves » ; une ligne par couleur, puis une ligne « Total ».", "",
     "Colonnes **Couleur** et **Élèves** ; une ligne par couleur et **Total**.", "Oublier la ligne du total."),
    (2, "Rouge et bleu", "Compter chaque couleur sur les cartes.", "On barre chaque carte comptée : rouge 4, bleu 6.", "[IMAGE:tr4924_q2_corrige]",
     "Rouge : **4** ; bleu : **6**.", "Compter deux fois une carte."),
    (3, "Vert, jaune et total", "Finir le comptage, puis additionner.", "Vert 3, jaune 2 ; 4 + 6 + 3 + 2 = 15.", "[IMAGE_2]",
     "Vert : **3** ; jaune : **2** ; total : **15**.", "Oublier de vérifier le total."),
    (4, "La couleur la plus choisie", "Chercher le plus grand effectif, puis soustraire.", "6 est le plus grand effectif ; 6 − 3 = 3.", "[IMAGE_3]",
     "Le **bleu**, avec **3 élèves de plus** que le vert.", "Additionner au lieu de soustraire."),
], "Un tableau range les effectifs ; la ligne Total permet de vérifier.")

ETAPES[4925] = _ex([
    (1, "Le titre et les noms", "Dire ce que montre le diagramme.", "Titre : « Frères et sœurs de douze élèves » ; 0, 1, 2, 3 sous les barres ; « Élèves » sur l'axe.", "",
     "Un **titre**, les **réponses** sous les barres, **Élèves** sur l'axe.", "Oublier le titre."),
    (2, "L'échelle", "Faire tenir le plus grand effectif.", "Le plus grand effectif est 5 ; l'axe a 6 graduations.", "[IMAGE:tr4925_q2_corrige]",
     "**Un carreau pour un élève**.", "Choisir une échelle irrégulière."),
    (3, "Les hauteurs", "Une barre par réponse, haute de son effectif.", "3, 5, 3 et 1 carreaux.", "[IMAGE_2]",
     "Barres de **3, 5, 3 et 1** carreaux.", "Tracer des barres de largeurs différentes."),
    (4, "Une barre de plus", "Garder la même échelle.", "2 élèves : 2 carreaux, au-dessus de la réponse 4.", "[IMAGE_3]",
     "Une barre de **2 carreaux** pour la réponse 4.", "Changer l'échelle pour cette barre."),
], "Un diagramme en barres a un titre, des noms sous les barres et une échelle régulière.")

ETAPES[4928] = _ex([
    (1, "Le total du lundi", "Additionner la colonne Lundi.", "12 + 8 = 20.", "[IMAGE:tr4928_q1_corrige]",
     "**20 inscriptions** le lundi.", "Additionner une ligne au lieu d'une colonne."),
    (2, "Le total du mardi", "Additionner la colonne Mardi.", "18 + 7 = 25.", "[IMAGE_1]",
     "**25 inscriptions** le mardi.", "Mélanger les deux colonnes."),
    (3, "Comparer les deux jours", "Comparer, puis soustraire.", "25 est plus grand que 20 ; 25 − 20 = 5.", "[IMAGE_2]",
     "Le **mardi** ; écart de **5**.", "Additionner les deux totaux."),
    (4, "Le mercredi", "Même méthode.", "10 + 14 = 24 ; 24 est entre 20 et 25.", "[IMAGE_3]",
     "**24** : plus que le lundi, moins que le mardi.", "Comparer avec un seul jour."),
], "Dans un tableau, le total d'un jour s'obtient en additionnant sa colonne.")

ETAPES[4927] = _ex([
    (1, "Sport le mardi", "Croiser la ligne Sport et la colonne Mardi.", "On suit la ligne Sport jusqu'à la colonne Mardi.", "[IMAGE_1]",
     "**11 élèves**.", "Lire la colonne Lundi."),
    (2, "Lecture le jeudi", "Croiser la ligne Lecture et la colonne Jeudi.", "La case commune contient 10.", "[IMAGE:tr4927_q2_corrige]",
     "**10 élèves**.", "Lire la ligne Sport."),
    (3, "Le total du lundi", "Additionner la colonne Lundi.", "9 + 6 = 15.", "[IMAGE:tr4927_q3_corrige]",
     "**15 élèves** le lundi.", "Additionner la ligne Sport."),
    (4, "Le jour le plus chargé", "Calculer chaque total, puis comparer.", "Mardi : 11 + 4 = 15 ; jeudi : 7 + 10 = 17.", "[IMAGE_2]",
     "Le **jeudi** : 15, 15 et **17**.", "Comparer seulement le sport."),
], "La case où se croisent une ligne et une colonne donne le nombre cherché.")

ETAPES[4929] = _ex([
    (1, "À pied ou à vélo", "Additionner les deux groupes.", "25 + 15 = 40.", "[IMAGE:tr4929_q1_corrige]",
     "**40 élèves**.", "Soustraire au lieu d'additionner."),
    (2, "Avec le bus", "Ajouter le bus.", "40 + 10 = 50.", "[IMAGE:tr4929_q2_corrige]",
     "**50 élèves**.", "Repartir de zéro et oublier un groupe."),
    (3, "La voiture", "Retirer les autres groupes du total.", "100 − 50 = 50 ; on trace la barre jusqu'à 50.", "[IMAGE_2]",
     "**50 élèves** viennent en voiture.", "Tracer la barre sans calcul."),
    (4, "Le groupe le plus nombreux", "Comparer, puis vérifier le total.", "25 + 15 + 10 + 50 = 100.", "[IMAGE_3]",
     "La **voiture** ; le total fait bien **100**.", "Oublier la voiture dans le total."),
], "Le groupe manquant s'obtient en retirant les autres groupes du total.")

ETAPES[4926] = _ex([
    (1, "Vélo et pied", "Compter les graduations : chacune vaut 5.", "Vélo : 3 graduations ; pied : 5 graduations.", "[IMAGE:tr4926_q1_corrige]",
     "Vélo : **15** ; pied : **25**.", "Lire 3 et 5 sans tenir compte de l'échelle."),
    (2, "Le bus", "Même lecture, puis additionner.", "Bus : 2 graduations, donc 10 ; 25 + 10 = 35.", "[IMAGE:tr4926_q2_corrige]",
     "Bus : **10** ; pied ou bus : **35**.", "Ajouter le vélo."),
    (3, "Le total", "Additionner les trois barres.", "25 + 15 + 10 = 50.", "[IMAGE_2]",
     "**50 élèves** en tout.", "Oublier une barre."),
    (4, "Le lendemain", "Ajouter à la barre.", "10 + 5 = 15 : une graduation de plus.", "[IMAGE_3]",
     "La barre Bus monte **jusqu'à 15**.", "Monter de 5 graduations."),
], "Avant de lire une barre, on regarde ce que vaut une graduation.")

ETAPES[4930] = _ex([
    (1, "Une personne par intervalle", "Tester l'échelle sur le plus grand nombre.", "6 intervalles de 1 ne montent qu'à 6.", "[IMAGE:tr4930_q1_corrige]",
     "**Non** : on n'atteindrait que 6, pas 60.", "Dessiner des barres qui sortent du graphique."),
    (2, "Choisir l'échelle", "Partager 60 en 6 intervalles égaux.", "6 × 10 = 60.", "[IMAGE:tr4930_q2_corrige]",
     "**10 personnes** par graduation.", "Choisir des intervalles irréguliers."),
    (3, "Les barres A, B et C", "Compter de 10 en 10.", "20 : 2 graduations ; 40 : 4 ; 60 : 6.", "[IMAGE_2]",
     "A : **2e**, B : **4e**, C : **6e** graduation.", "Chercher une 20e graduation pour 20."),
    (4, "Le groupe D", "Placer entre deux graduations.", "35 est au milieu entre 30 et 40.", "[IMAGE_3]",
     "La barre s'arrête **au milieu entre 30 et 40**.", "Arrêter la barre à 30 ou à 40."),
], "Une bonne échelle est régulière et fait tenir le plus grand nombre.")

ETAPES[4931] = _ex([
    (1, "Formuler la question", "Proposer des choix et une seule réponse.", "« Quel est ton fruit préféré : pomme, poire ou banane ? Une seule réponse. »", "",
     "Une question à **trois choix** et **une seule réponse**.", "Laisser chacun citer plusieurs fruits."),
    (2, "Recueillir les réponses", "Garder une trace de chaque personne.", "Une liste des personnes interrogées et un rond par réponse.", "[IMAGE_1]",
     "**Un rond par réponse** et une **liste** des personnes.", "Interroger deux fois la même personne."),
    (3, "Le tableau", "Compter chaque fruit, puis vérifier.", "7 + 3 + 5 = 15.", "[IMAGE:tr4931_q3_corrige]",
     "Pomme **7**, poire **3**, banane **5** : total **15**.", "Oublier la ligne du total."),
    (4, "Le diagramme", "Une barre par fruit, un carreau par voix.", "Barres de 7, 3 et 5 ; 7 − 3 = 4.", "[IMAGE_2]",
     "Par exemple : la pomme a **4 voix de plus** que la poire.", "Écrire une question à laquelle le diagramme ne répond pas."),
], "Une enquête se mène en quatre temps : question, recueil, tableau, diagramme.")

ALT = {
    "cours_tr_etapes": "Mener une enquête : poser une question, recueillir, trier et compter, présenter en tableau ou en diagramme.",
    "cours_tr_question": "Question claire : quel est ton animal préféré, chat, chien ou lapin ; une seule réponse par personne.",
    "cours_tr_tri": "Un rond par réponse : chat 6, chien 5, lapin 3 ; total 14.",
    "cours_tr_effectifs": "Tableau des effectifs : chat 6, chien 5, lapin 3, total 14.",
    "cours_tr_double": "Tableau Repas, Lundi, Mardi : la case ligne Riz, colonne Mardi contient 12.",
    "cours_tr_totaux": "Tableau des repas avec la ligne des totaux : 19 le lundi, 21 le mardi.",
    "cours_tr_diagramme": "Diagramme en barres de l'animal préféré de 14 élèves : chat 6, chien 5, lapin 3, un carreau par élève.",
    "cours_tr_echelle5": "Diagramme des sorties à la bibliothèque gradué de 5 en 5 : CE1 30, CE2 45, CM1 20.",
    "cours_tr_choix": "Choisir l'échelle : plus grand nombre 45, 10 graduations, donc 5 par graduation ; 45 tient sous 50.",
    "cours_tr_entre": "Échelle de 10 en 10 : la barre de Lou s'arrête au milieu entre 40 et 50, elle vaut 45.",
    "cours_tr_comparer": "Comparer deux barres : chat 6, lapin 3 ; 6 moins 3, le chat a 3 voix de plus.",
    "cours_piege": "Échelle de 2 en 2 : la barre A, arrêtée à la troisième graduation, représente 6.",
    "en4928": "Tableau des inscriptions : Dessin 12 le lundi, 18 le mardi ; Musique 8 et 7 ; ligne Total à compléter.",
    "en4927": "Tableau des inscriptions : Sport 9, 11, 7 ; Lecture 6, 4, 10 le lundi, le mardi et le jeudi ; ligne Total à compléter.",
    "en4931": "Les 15 cartes-réponses de l'exemple : pomme, poire ou banane, une seule par personne.",
    "tr4923_q1_corrige": "Réponse 0 : 3 élèves ; réponse 1 : 5 élèves ; on barre chaque carte comptée.",
    "tr4923_q2_corrige": "Réponse 2 : 3 élèves ; réponse 3 : 1 élève.",
    "tr4924_q2_corrige": "Rouge : 4 élèves ; bleu : 6 élèves ; une carte comptée une seule fois.",
    "tr4925_q2_corrige": "Plus grand effectif 5, 6 graduations : un carreau pour un élève.",
    "tr4928_q1_corrige": "Dessin 12 et Musique 8 : 20 inscriptions le lundi.",
    "tr4927_q2_corrige": "Ligne Lecture et colonne Jeudi : 10 élèves.",
    "tr4927_q3_corrige": "Sport 9 et Lecture 6 : 15 élèves le lundi.",
    "tr4929_q1_corrige": "À pied 25 et à vélo 15 : 40 élèves.",
    "tr4929_q2_corrige": "40 et bus 10 : 50 élèves.",
    "tr4926_q1_corrige": "Vélo : 3 graduations de 5, soit 15 ; pied : 5 graduations de 5, soit 25.",
    "tr4926_q2_corrige": "Bus : 2 graduations de 5, soit 10 ; pied ou bus : 25 et 10, soit 35.",
    "tr4930_q1_corrige": "6 intervalles de 1 : on n'atteint que 6, pas 60.",
    "tr4930_q2_corrige": "60 en haut avec 6 intervalles : 10 par graduation, car 6 fois 10 font 60.",
    "tr4931_q3_corrige": "Tableau des réponses : pomme 7, poire 3, banane 5, total 15.",
}
