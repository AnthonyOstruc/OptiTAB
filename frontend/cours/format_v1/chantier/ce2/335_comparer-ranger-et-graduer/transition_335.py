# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 335 (CE2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_335_origine : au moins 10 calculs extraits et recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4626] = r"""
## Question 1 : Le pas

::: methode
Écart entre deux nombres voisins.
:::

::: etape
$3\,100-3\,000=100$ : on avance de 100 à chaque trait.
:::

[IMAGE_2]

::: resultat
Pas **100** ; étiquettes 3 200, 3 500, 3 700.
:::

::: attention Erreur fréquente
Prendre un pas de 1.
:::

## Question 2 : Compter les intervalles

::: methode
Compter les intervalles, pas les traits.
:::

::: etape
$3\,500-3\,000=500$, soit 5 pas de 100 ; $3\,700+100=3\,800$.
:::

[IMAGE:tr4626_q2_corrige]

::: resultat
**5 intervalles** ; après 3 700 : **3 800**.
:::

::: attention Erreur fréquente
Compter 6 en comptant les traits.
:::

## Question 3 : Encadrer 3 450

::: methode
Chercher les deux traits voisins.
:::

::: etape
$3\,400<3\,450<3\,500$.
:::

[IMAGE:tr4626_q3_corrige]

::: resultat
Entre les traits 3 400 et 3 500.
:::

::: attention Erreur fréquente
Placer 3 450 sur un trait.
:::

## Question 4 : Continuer

::: methode
Ajouter 100 à chaque pas.
:::

::: etape
$3\,900+100=4\,000$ : le millier change.
:::

[IMAGE_3]

::: resultat
3 800 ; 3 900 ; 4 000 ; 4 100 ; 4 200.
:::

::: attention Erreur fréquente
Écrire 3 1000 après 3 900.
:::

::: retenir À retenir
Le pas est l'écart entre deux traits voisins.
:::
"""

ETAPES[4627] = r"""
## Question 1 : Les signes

::: methode
Comparer depuis la gauche ; calculer d'abord une somme.
:::

::: etape
$4\,000+98=4\,098$.
:::

[IMAGE_2]

::: resultat
< ; > ; > ; =.
:::

::: attention Erreur fréquente
Retourner le signe.
:::

## Question 2 : Le premier rang différent

::: methode
Avancer rang par rang depuis la gauche.
:::

::: etape
4 098 et 4 108 : centaines 0 et 1. 7 060 et 7 006 : dizaines 6 et 0.
:::

[IMAGE:tr4627_q2_corrige]

::: resultat
Centaines pour la première paire ; dizaines pour la deuxième.
:::

::: attention Erreur fréquente
Regarder d'abord les unités.
:::

## Question 3 : Placer 4 100

::: methode
Écrire deux signes dans le même sens.
:::

::: etape
$4\,098<4\,100<4\,108$.
:::

[IMAGE:tr4627_q3_corrige]

::: resultat
**4 098 < 4 100 < 4 108**.
:::

::: attention Erreur fréquente
Mélanger < et > dans l'encadrement.
:::

## Question 4 : Deux autres paires

::: methode
Chercher le rang qui décide.
:::

::: etape
$6\,909<6\,990$ ; $8\,001>7\,999$.
:::

[IMAGE_3]

::: resultat
Dizaines pour la première ; milliers pour la seconde.
:::

::: attention Erreur fréquente
Croire que 7 999 est plus grand à cause des 9.
:::

::: retenir À retenir
Le premier rang différent, depuis la gauche, décide.
:::
"""

ETAPES[4628] = r"""
## Question 1 : Ordre croissant

::: methode
Nombre de chiffres, puis rang par rang.
:::

::: etape
5 999 a le moins de milliers ; 6 234, 6 239, 6 243 se départagent aux dizaines puis aux unités.
:::

[IMAGE_2]

::: resultat
5 999 ; 6 234 ; 6 239 ; 6 243 ; 6 300.
:::

::: attention Erreur fréquente
Placer 5 999 à la fin à cause des 9.
:::

## Question 2 : Ordre décroissant

::: methode
Lire la liste croissante à l'envers.
:::

::: etape
Du plus grand au plus petit.
:::

::: resultat
6 300 ; 6 243 ; 6 239 ; 6 234 ; 5 999.
:::

::: attention Erreur fréquente
Recommencer et oublier une carte.
:::

## Question 3 : Intercaler 6 240

::: methode
Chercher la première carte plus grande.
:::

::: etape
$6\,239<6\,240<6\,243$.
:::

[IMAGE:tr4628_q3_corrige]

::: resultat
Entre **6 239** et **6 243**.
:::

::: attention Erreur fréquente
Placer 6 240 après 6 243.
:::

## Question 4 : Strictement entre

::: methode
Ne prendre aucune borne.
:::

::: etape
6 235, 6 236, 6 237, 6 238.
:::

[IMAGE_3]

::: resultat
**4 entiers**.
:::

::: attention Erreur fréquente
Compter les bornes.
:::

::: retenir À retenir
Ranger : chercher le plus petit, puis recommencer.
:::
"""

ETAPES[4629] = r"""
## Question 1 : Entre deux dizaines

::: methode
Dizaine juste avant, dizaine juste après.
:::

::: etape
$3\,780<3\,786<3\,790$ ; écarts : $3\,786-3\,780=6$ et $3\,790-3\,786=4$.
:::

[IMAGE_2]

::: resultat
3 780 et 3 790 ; 6 et 4 unités.
:::

::: attention Erreur fréquente
Prendre 3 786 comme borne.
:::

## Question 2 : Centaines et milliers

::: methode
Garder les premiers chiffres, mettre des zéros.
:::

::: etape
$3\,700<3\,786<3\,800$ ; $3\,000<3\,786<4\,000$.
:::

[IMAGE:tr4629_q2_corrige]

::: resultat
3 700 et 3 800 ; 3 000 et 4 000.
:::

::: attention Erreur fréquente
Écrire 3 800 et 3 900.
:::

## Question 3 : Et 3 790 ?

::: methode
Regarder le chiffre des centaines.
:::

::: etape
$3\,700<3\,790<3\,800$.
:::

[IMAGE:tr4629_q3_corrige]

::: resultat
Oui, mêmes centaines.
:::

::: attention Erreur fréquente
Croire que 3 790 dépasse 3 800.
:::

## Question 4 : 9 950

::: methode
Centaines, puis milliers.
:::

::: etape
$9\,900<9\,950<10\,000$ ; $9\,000<9\,950<10\,000$.
:::

[IMAGE_3]

::: resultat
9 900 et 10 000 ; 9 000 et 10 000.
:::

::: attention Erreur fréquente
Écrire 9 1000.
:::

::: retenir À retenir
Encadrer : une borne avant, une borne après.
:::
"""

ETAPES[4630] = r"""
## Question 1 : Les pas

::: methode
Écart entre les deux premières cases.
:::

::: etape
A : $4\,980-4\,970=10$. B : $4\,999-4\,998=1$.
:::

[IMAGE_2]

::: resultat
A : pas 10 ; 4 990, 5 000, 5 010. B : pas 1 ; 5 000, 5 001, 5 002.
:::

::: attention Erreur fréquente
Garder le même pas pour les deux bandes.
:::

## Question 2 : Les nombres d'avant

::: methode
Retirer un pas.
:::

::: etape
$4\,970-10=4\,960$ ; $4\,998-1=4\,997$.
:::

::: resultat
A : **4 960** ; B : **4 997**.
:::

::: attention Erreur fréquente
Ajouter au lieu de retirer.
:::

## Question 3 : Le passage du millier

::: methode
Ajouter le pas de la bande.
:::

::: etape
$4\,990+10=5\,000$ ; $5\,002+1=5\,003$.
:::

[IMAGE:tr4630_q3_corrige]

::: resultat
A : 10 dizaines font une centaine de plus, puis un millier. B : **5 003**.
:::

::: attention Erreur fréquente
Écrire 4 1000.
:::

## Question 4 : La bande C

::: methode
Écart entre les deux premières cases.
:::

::: etape
$7\,500-7\,400=100$.
:::

[IMAGE_3]

::: resultat
Pas **100** : 7 600 ; 7 700 ; 7 800.
:::

::: attention Erreur fréquente
Prendre un pas de 10.
:::

::: retenir À retenir
Chaque bande a son pas : on le calcule toujours.
:::
"""

ETAPES[4631] = r"""
## Question 1 : Le pas

::: methode
Écart des repères divisé par le nombre d'intervalles.
:::

::: etape
10 intervalles pour 1 000 : $10\times100=1\,000$.
:::

[IMAGE:tr4631_q1_corrige]

::: resultat
10 intervalles ; pas **100**.
:::

::: attention Erreur fréquente
Compter 11 avec les traits.
:::

## Question 2 : Le point A

::: methode
Compter les pas depuis 6 000.
:::

::: etape
5 pas : $6\,000+500=6\,500$.
:::

[IMAGE:tr4631_q2_corrige]

::: resultat
A : **6 500** ; à sa gauche : 6 400.
:::

::: attention Erreur fréquente
Lire 6 005.
:::

## Question 3 : Placer B

::: methode
Avancer de 7 pas depuis 6 000.
:::

::: etape
$6\,700-6\,500=200$ : 2 intervalles après A.
:::

[IMAGE_2]

::: resultat
B à 6 700 ; A est au milieu.
:::

::: attention Erreur fréquente
Placer B à 7 pas de A.
:::

## Question 4 : Le point C

::: methode
Chercher les traits voisins.
:::

::: etape
$6\,900<6\,950<7\,000$.
:::

[IMAGE_3]

::: resultat
Au milieu des traits 6 900 et 7 000.
:::

::: attention Erreur fréquente
Placer C sur un trait.
:::

::: retenir À retenir
On trouve le pas avant de lire ou de placer.
:::
"""

ETAPES[4632] = r"""
## Question 1 : Numéros autorisés

::: methode
Les entiers entre les bornes, sans les bornes.
:::

::: etape
Après 2 405 et avant 2 410.
:::

[IMAGE_2]

::: resultat
2 406, 2 407, 2 408, 2 409.
:::

::: attention Erreur fréquente
Ajouter 2 405 ou 2 410.
:::

## Question 2 : Combien ?

::: methode
Compter la liste.
:::

::: etape
Quatre nombres ; les bornes sont exclues.
:::

::: resultat
**4 numéros** ; 2 405 et 2 410 sont des bornes.
:::

::: attention Erreur fréquente
Calculer $2\,410-2\,405=5$ et répondre 5.
:::

## Question 3 : Des bornes proches

::: methode
Chercher les entiers strictement entre.
:::

::: etape
$2\,407<2\,408<2\,409$ ; 2 408 et 2 409 se suivent.
:::

[IMAGE:tr4632_q3_corrige]

::: resultat
**2 408** ; aucun entier entre 2 408 et 2 409.
:::

::: attention Erreur fréquente
Proposer 2 408 pour le dernier jeu.
:::

## Question 4 : Autour de 2 400

::: methode
Passer la centaine sans rien oublier.
:::

::: etape
Après 2 399 vient 2 400.
:::

[IMAGE_3]

::: resultat
2 399 ; 2 400 ; 2 401 ; 2 402.
:::

::: attention Erreur fréquente
Oublier 2 400.
:::

::: retenir À retenir
Strictement entre : les bornes sont exclues.
:::
"""

ETAPES[4633] = r"""
## Question 1 : Le point A

::: methode
Compter les intervalles depuis 0.
:::

::: etape
7 intervalles de 1 000 : $7\times1\,000=7\,000$.
:::

[IMAGE:tr4633_q1_corrige]

::: resultat
A : **7 000** ; à 7 000 unités de l'origine.
:::

::: attention Erreur fréquente
Répondre 7 unités.
:::

## Question 2 : Placer B

::: methode
3 intervalles depuis 0.
:::

::: etape
$3\,000<7\,000$ : B est plus près de 0.
:::

[IMAGE_2]

::: resultat
B : **3 000** ; A est plus loin de 0 que B.
:::

::: attention Erreur fréquente
Placer B au 3e trait en comptant 0.
:::

## Question 3 : De B à A

::: methode
Compter les intervalles entre les points.
:::

::: etape
$7-3=4$ intervalles ; $4\times1\,000=4\,000$.
:::

[IMAGE:tr4633_q3_corrige]

::: resultat
4 intervalles ; **4 000 unités**.
:::

::: attention Erreur fréquente
Répondre 4 unités.
:::

## Question 4 : Le point C

::: methode
Chercher les graduations voisines.
:::

::: etape
$5\,000<5\,500<6\,000$.
:::

[IMAGE_3]

::: resultat
Au milieu de 5 000 et 6 000.
:::

::: attention Erreur fréquente
Placer C sur la graduation 5 000.
:::

::: retenir À retenir
Depuis l'origine, le nombre du point est sa distance à 0.
:::
"""

ETAPES[4634] = r"""
## Question 1 : La comparaison de Lina

::: methode
Premier rang différent depuis la gauche.
:::

::: etape
Centaines : 0 dans 4 087, 7 dans 4 700.
:::

[IMAGE:tr4634_q1_corrige]

::: resultat
**4 087 < 4 700** ; le 7 vaut 700, le 8 vaut 80.
:::

::: attention Erreur fréquente
Comparer 87 et 7 comme Lina.
:::

## Question 2 : L'étiquette

::: methode
Trouver le pas, puis compter les pas.
:::

::: etape
5 intervalles pour 500 : pas 100. Le troisième trait est à 2 pas.
:::

[IMAGE_2]

::: resultat
Pas **100** ; troisième trait : **4 200**.
:::

::: attention Erreur fréquente
Compter le trait de départ comme un pas.
:::

## Question 3 : Intercaler

::: methode
Choisir un nombre entre les bornes.
:::

::: etape
$4\,087<4\,100<4\,700$ ; $4\,700-4\,087=613$.
:::

[IMAGE:tr4634_q3_corrige]

::: resultat
Par exemple **4 100** ; écart **613**.
:::

::: attention Erreur fréquente
Prendre une borne.
:::

## Question 4 : Ranger

::: methode
Rang par rang depuis la gauche.
:::

::: etape
Centaines 0, 0, 7, 8 ; puis dizaines 7 et 8.
:::

[IMAGE_3]

::: resultat
4 078 ; 4 087 ; 4 700 ; 4 807.
:::

::: attention Erreur fréquente
Confondre 4 078 et 4 087.
:::

::: retenir À retenir
On compare rang par rang et on compte les pas, pas les traits.
:::
"""

ALT = {
    "cours_tr_rang": "5 182 et 5 128 rang par rang : dizaines 8 et 2 en vert.",
    "cours_tr_chiffres": "10 000 a 5 chiffres, 9 999 en a 4 : 10 000 est plus grand.",
    "cours_tr_ordre": "4 999, 5 182, 5 218 rangés en croissant, puis en décroissant.",
    "cours_tr_intervalles": "Graduation de 2 430 à 2 480 : six traits, cinq intervalles numérotés.",
    "cours_tr_placer": "Graduation de 5 000 à 6 000 : 5 300 placé à trois pas de 100.",
    "tr4626_q2_corrige": "Graduation : 5 intervalles de 3 000 à 3 500, puis 3 800.",
    "tr4626_q3_corrige": "3 450 placé entre les traits 3 400 et 3 500.",
    "tr4627_q2_corrige": "Rang par rang : centaines pour 4 098 et 4 108, dizaines pour 7 060 et 7 006.",
    "tr4627_q3_corrige": "Graduation de 4 098 à 4 108 : 4 100 placé.",
    "tr4628_q3_corrige": "Cartes rangées avec 6 240 intercalé entre 6 239 et 6 243.",
    "tr4629_q2_corrige": "Encadrements de 3 786 à la dizaine, à la centaine et au millier.",
    "tr4629_q3_corrige": "Graduation de 3 700 à 3 800 : 3 790 reste entre ces centaines.",
    "tr4630_q3_corrige": "4 990 plus 10 donne 5 000 ; 5 002 plus 1 donne 5 003.",
    "tr4631_q1_corrige": "Graduation de 6 000 à 7 000 : 10 intervalles, pas de 100.",
    "tr4631_q2_corrige": "Point A à 6 500, trait de gauche 6 400.",
    "tr4632_q3_corrige": "2 408 seul entre 2 407 et 2 409 ; aucun entre 2 408 et 2 409.",
    "tr4633_q1_corrige": "Point A à 7 000 sur une graduation de 1 000 en 1 000.",
    "tr4633_q3_corrige": "B à 3 000 et A à 7 000 : 4 intervalles, 4 000 unités.",
    "tr4634_q1_corrige": "4 087 et 4 700 rang par rang : centaines 0 et 7.",
    "tr4634_q3_corrige": "4 087 < 4 100 < 4 700 ; écart des bornes 613.",
}
