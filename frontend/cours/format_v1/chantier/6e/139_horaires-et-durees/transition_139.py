# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 139 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_139_origine : relations relues (≥ 120), réponses recalculées dans les étapes et les solutions, totaux des frises
# présents dans le texte, exemples du cours absents des exercices (« 9 h 47 », « 22 h 40 », « 410 », « 2,2 h »…).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3419: "tr3419_enonce", 3428: "tr3428_enonce", 3429: "tr3429_enonce", 3432: "tr3432_enonce",
          3426: "tr3426_enonce", 3433: "tr3433_enonce", 3436: "tr3436_enonce", 3439: "tr3439_enonce"}

ETAPES = {}

ETAPES[3421] = r"""
## Question 1 : Lire les trois horloges

::: methode
Petite aiguille : le dernier nombre dépassé. Grande aiguille et trotteuse : nombre $\times 5$.
:::

::: etape
A : $4 \times 5 = 20$ min et $9 \times 5 = 45$ s. B : $11 \times 5 = 55$ min et $2 \times 5 = 10$ s. C : $1 \times 5 = 5$ min et $6 \times 5 = 30$ s.
:::

[IMAGE_2]

::: resultat
A : 7 h 20 min 45 s ; B : 10 h 55 min 10 s ; C : 4 h 05 min 30 s.
:::

::: attention Erreur fréquente
Lire l'heure avec le nombre le plus proche de la petite aiguille.
:::

## Question 2 : L'horloge C, l'après-midi

::: methode
L'après-midi, on ajoute 12 h.
:::

::: etape
$4 + 12 = 16$ ; on écrit chaque nombre avec deux chiffres.
:::

[IMAGE:tr3421_q2_corrige]

::: resultat
16 h 05 min 30 s, affiché 16:05:30.
:::

::: attention Erreur fréquente
Écrire 16:5:30 : les minutes s'écrivent avec deux chiffres.
:::

## Question 3 : L'erreur de Tom

::: methode
Regarder si la petite aiguille a dépassé le 11.
:::

::: etape
Elle n'a pas encore atteint le 11 ; la grande aiguille indique 55 min : 11 h arrive dans $60 - 55 = 5$ min.
:::

::: resultat
Il est 10 h 55 min 10 s, et non 11 h 55.
:::

::: attention Erreur fréquente
Lire le nombre le plus proche au lieu du dernier nombre dépassé.
:::

## Question 4 : Placer les aiguilles pour 16 h 45

::: methode
16 h se place comme 4 h : $16 - 12 = 4$.
:::

::: etape
$45 = 9 \times 5$ : grande aiguille sur le 9. 45 min, c'est trois quarts d'heure.
:::

[IMAGE_3]

::: resultat
Grande aiguille sur le 9 ; petite aiguille aux trois quarts du chemin entre le 4 et le 5.
:::

::: attention Erreur fréquente
Mettre la petite aiguille pile sur le 4 : elle avance pendant l'heure.
:::

::: retenir
Petite aiguille : les heures ; grande aiguille : les minutes ; trotteuse : les secondes.
:::
"""

ETAPES[3419] = r"""
## Question 1 : Horaire ou durée ?

::: methode
Horaire : « à quelle heure ? ». Durée : « combien de temps ? ».
:::

::: etape
8 h 15, 12 h 30 et 16 h 45 sont des instants ; 1 h 10 min et 2 h 30 min mesurent un temps écoulé.
:::

[IMAGE_1]

::: resultat
Horaires : 8 h 15 ; 12 h 30 ; 16 h 45. Durées : 1 h 10 min ; 2 h 30 min.
:::

::: attention Erreur fréquente
Prendre « 1 h 10 min » pour un horaire.
:::

## Question 2 : Les relations entre les unités

::: methode
À connaître par cœur ; les fractions d'heure se calculent avec 1 h = 60 min.
:::

::: etape
$60 \div 2 = 30$ ; $60 \div 4 = 15$ ; $3 \times 15 = 45$ ; $10 \times 100 = 1\,000$.
:::

[IMAGE:tr3419_q2_corrige]

::: resultat
- a) 60 min ; 60 s ; 24 h ; 7 jours.
- b) 30 min ; 15 min ; 45 min.
- c) 100 ans ; 1 000 ans.
:::

::: attention Erreur fréquente
Croire qu'une heure compte 100 minutes.
:::

## Question 3 : Choisir l'unité

::: methode
Choisir l'unité qui donne un nombre simple.
:::

::: etape
Récréation : environ 15 min. Sprint : moins de 10 s. Vacances : environ 60 jours. Château : plusieurs siècles. Élève : environ 11 ans.
:::

::: resultat
a) minute ; b) seconde ; c) jour ; d) siècle ; e) année.
:::

::: attention Erreur fréquente
Dire 900 s pour une récréation ($15 \times 60 = 900$) : juste, mais peu lisible.
:::

## Question 4 : Une année bissextile

::: methode
Une année bissextile a un jour de plus : le 29 février.
:::

::: etape
$365 + 1 = 366$ ; février : $28 + 1 = 29$.
:::

[IMAGE:tr3419_q4_corrige]

::: resultat
L'année 2028 compte 366 jours ; février 2028 compte 29 jours.
:::

::: attention Erreur fréquente
Ajouter le jour en plus à un autre mois que février.
:::

::: retenir
1 min = 60 s ; 1 h = 60 min ; 1 jour = 24 h ; 1 semaine = 7 jours ; 1 siècle = 100 ans.
:::
"""

ETAPES[3423] = r"""
## Question 1 : Le cours de musique

::: methode
Avancer jusqu'à l'heure ronde, puis jusqu'à la fin.
:::

::: etape
De 13 h 35 à 14 h : $60 - 35 = 25$ min ; puis 20 min : $25 + 20 = 45$.
:::

[IMAGE:tr3423_q1_corrige]

::: resultat
Le cours dure 45 min.
:::

::: attention Erreur fréquente
Calculer $35 - 20 = 15$ : il faut passer par 14 h.
:::

## Question 2 : Léa à la piscine

::: methode
Passer par 10 h et 11 h.
:::

::: etape
20 min, puis 1 h, puis 25 min : $20 + 25 = 45$ min.
:::

[IMAGE_2]

::: resultat
Léa est restée 1 h 45 min à la piscine.
:::

::: attention Erreur fréquente
Oublier l'heure complète, de 10 h à 11 h.
:::

## Question 3 : L'erreur d'Hugo

::: methode
Une heure compte 60 min, pas 100.
:::

::: etape
9 h 40 n'est pas le décimal 9,40. Et $85 = 60 + 25$ : « 1 h 85 min » voudrait dire 2 h 25 min.
:::

::: resultat
On ne soustrait pas des horaires comme des décimaux : la durée est 1 h 45 min, pas 1 h 85 min.
:::

::: attention Erreur fréquente
Lire le 40 de 9 h 40 comme des centièmes d'heure.
:::

## Question 4 : La course d'Inès

::: methode
Passer par 11 h 00 min 00 s.
:::

::: etape
$60 - 40 = 20$ s, puis 1 min 5 s : $20 + 5 = 25$ s ; $60 + 25 = 85$.
:::

[IMAGE:tr3423_q4_corrige]

::: resultat
La course d'Inès dure 1 min 25 s, soit 85 s.
:::

::: attention Erreur fréquente
Écrire 1 min 25 s = 125 s : une minute vaut 60 s.
:::

::: retenir
Pour une durée entre deux horaires, on avance par étapes jusqu'aux heures rondes, puis on additionne.
:::
"""

ETAPES[3428] = r"""
## Question 1 : La fin du film

::: methode
Fin = début + durée ; écrire d'abord 135 min en heures et minutes.
:::

::: etape
$135 = 2 \times 60 + 15$ : 2 h 15 min. Puis $35 + 15 = 50$.
:::

[IMAGE:tr3428_q1_corrige]

::: resultat
Le film se termine à 22 h 50.
:::

::: attention Erreur fréquente
Lire 135 min comme 1 h 35 min.
:::

## Question 2 : Le départ du train

::: methode
Début = fin − durée : reculer de 2 h, puis de 38 min.
:::

::: etape
11 h 12 − 2 h = 9 h 12 ; on recule de 12 min jusqu'à 9 h, puis de $38 - 12 = 26$ min : $60 - 26 = 34$.
:::

[IMAGE_1]

::: resultat
Le train est parti à 8 h 34.
:::

::: attention Erreur fréquente
Calculer $12 - 38$ sans passer par 9 h. Contrôle : $8 \text{ h } 34 + 2 \text{ h } 38 \text{ min} = 11 \text{ h } 12$.
:::

## Question 3 : L'arrivée du bateau

::: methode
Après minuit, l'horaire repart de 0 h : c'est le lendemain.
:::

::: etape
10 min jusqu'à 22 h, 2 h jusqu'à minuit, puis 1 h 15 min : $10 \text{ min} + 2 \text{ h} + 1 \text{ h } 15 \text{ min} = 3 \text{ h } 25 \text{ min}$.
:::

[IMAGE_2]

::: resultat
Le bateau arrive à 1 h 15, le lendemain.
:::

::: attention Erreur fréquente
Écrire « 25 h 15 » : ce n'est pas un horaire.
:::

## Question 4 : Mettre le gâteau au four

::: methode
Additionner les deux durées, puis reculer depuis 16 h 30.
:::

::: etape
$45 + 80 = 125$ min et $125 = 2 \times 60 + 5$. Puis $16 \text{ h } 30 - 2 \text{ h } 05 \text{ min} = 14 \text{ h } 25$.
:::

[IMAGE:tr3428_q4_corrige]

::: resultat
Il faut mettre le gâteau au four à 14 h 25 au plus tard.
:::

::: attention Erreur fréquente
Oublier le temps de refroidissement.
:::

::: retenir
Fin = début + durée ; début = fin − durée. On vérifie dans l'autre sens.
:::
"""

ETAPES[3429] = r"""
## Question 1 : Le calcul de Zoé

::: methode
Heures avec heures, minutes avec minutes, puis 60 min = 1 h.
:::

::: etape
$48 + 37 = 85$ et $85 = 60 + 25$, donc $3 \text{ h } 85 \text{ min} = 4 \text{ h } 25 \text{ min}$.
:::

[IMAGE:tr3429_q1_corrige]

::: resultat
Le calcul est juste mais mal écrit : on écrit 4 h 25 min.
:::

::: attention Erreur fréquente
Garder 60 min ou plus dans un résultat.
:::

## Question 2 : La durée totale

::: methode
Ajouter la troisième étape.
:::

::: etape
$4 \text{ h } 25 \text{ min} + 1 \text{ h } 55 \text{ min} = 5 \text{ h } 80 \text{ min} = 6 \text{ h } 20 \text{ min}$.
:::

[IMAGE_1]

::: resultat
La randonnée dure 6 h 20 min.
:::

::: attention Erreur fréquente
Laisser 5 h 80 min sans convertir.
:::

## Question 3 : L'avance du groupe

::: methode
Avance = durée prévue − durée réelle.
:::

::: etape
7 h = 6 h 60 min, et $60 - 20 = 40$.
:::

::: resultat
Le groupe a 40 min d'avance.
:::

::: attention Erreur fréquente
Calculer $7 - 6{,}20 = 0{,}80$ comme avec des décimaux.
:::

## Question 4 : Le temps de l'équipe

::: methode
Minutes et secondes séparément, puis 60 s = 1 min.
:::

::: etape
$1 + 1 + 0 + 1 = 3$ ; $12 + 25 + 58 + 39 = 134$ ; $134 = 2 \times 60 + 14$.
:::

::: resultat
L'équipe a nagé en 5 min 14 s.
:::

::: attention Erreur fréquente
Écrire 3 min 134 s sans convertir.
:::

## Question 5 : Comparer au record

::: methode
Le meilleur temps est le plus petit ; on compare en secondes.
:::

::: etape
$5 \times 60 + 14 = 314$ et $4 \times 60 + 57 = 297$ ; $314 - 297 = 17$.
:::

[IMAGE:tr3429_q5_corrige]

::: resultat
Non, le record n'est pas battu : il manque 17 s.
:::

::: attention Erreur fréquente
Croire que le plus grand temps est le meilleur.
:::

::: retenir
On calcule unité par unité ; retenue ou emprunt : 1 h = 60 min et 1 min = 60 s.
:::
"""

ETAPES[3432] = r"""
## Question 1 : En minutes

::: methode
Vers une unité plus petite, on multiplie par 60.
:::

::: etape
$3 \times 60 + 15 = 195$ ; $5 \times 60 = 300$ ; $24 \times 60 = 1\,440$.
:::

::: resultat
a) 195 min ; b) 300 min ; c) 1 440 min.
:::

::: attention Erreur fréquente
Écrire 3 h 15 min = 315 min.
:::

## Question 2 : En secondes

::: methode
1 min = 60 s, et 1 h 05 min = 65 min.
:::

::: etape
$7 \times 60 + 20 = 440$ ; $65 \times 60 = 3\,900$.
:::

::: resultat
a) 440 s ; b) 3 900 s.
:::

::: attention Erreur fréquente
Oublier les 5 minutes de 1 h 05 min.
:::

## Question 3 : En heures et minutes

::: methode
Division euclidienne par 60 : quotient = heures, reste = minutes.
:::

::: etape
$250 = 4 \times 60 + 10$ ; $1\,000 = 16 \times 60 + 40$.
:::

[IMAGE_1]

::: resultat
a) 4 h 10 min ; b) 16 h 40 min.
:::

::: attention Erreur fréquente
Diviser par 100 : 250 min ne font pas 2 h 50 min.
:::

## Question 4 : 10 000 secondes

::: methode
1 h = 3 600 s : on enlève les heures, puis les minutes.
:::

::: etape
$10\,000 = 3\,600 \times 2 + 2\,800$ ; $2\,800 = 60 \times 46 + 40$. Contrôle : $7\,200 + 2\,760 + 40 = 10\,000$.
:::

[IMAGE:tr3432_q4_corrige]

::: resultat
10 000 s = 2 h 46 min 40 s.
:::

::: attention Erreur fréquente
Diviser par 100 : 10 000 s ne font pas 100 min.
:::

## Question 5 : 500 heures

::: methode
1 jour = 24 h, puis 1 semaine = 7 jours.
:::

::: etape
$500 = 24 \times 20 + 20$ ; $20 = 7 \times 2 + 6$.
:::

[IMAGE:tr3432_q5_corrige]

::: resultat
500 h = 2 semaines 6 jours 20 heures.
:::

::: attention Erreur fréquente
Diviser 500 par 60 : une journée compte 24 h.
:::

## Question 6 : Les deux abonnements

::: methode
Comparer dans la même unité : 1 an = 12 mois.
:::

::: etape
$3 \times 12 = 36$ ; $40 - 36 = 4$.
:::

::: resultat
L'abonnement de 40 mois dure le plus longtemps, de 4 mois.
:::

::: attention Erreur fréquente
Comparer 40 et 3 sans convertir.
:::

::: retenir
Vers une unité plus petite, on multiplie ; vers une unité plus grande, division euclidienne.
:::
"""

ETAPES[3426] = r"""
## Question 1 : Les fractions d'heure à connaître

::: methode
Partie d'heure $\times 60$ = minutes.
:::

::: etape
$0{,}5 \times 60 = 30$ ; $0{,}25 \times 60 = 15$ ; $0{,}75 \times 60 = 45$ ; $0{,}1 \times 60 = 6$.
:::

::: resultat
0,5 h = 30 min ; 0,25 h = 15 min ; 0,75 h = 45 min ; 0,1 h = 6 min.
:::

::: attention Erreur fréquente
Écrire 0,1 h = 10 min.
:::

## Question 2 : En heures et minutes

::: methode
Garder les heures entières ; partie décimale $\times 60$.
:::

::: etape
$0{,}5 \times 60 = 30$ ; $0{,}25 \times 60 = 15$ ; $0{,}4 \times 60 = 24$ ; $0{,}8 \times 60 = 48$.
:::

[IMAGE_1]

::: resultat
a) 1 h 30 min ; b) 2 h 15 min ; c) 3 h 24 min ; d) 48 min.
:::

::: attention Erreur fréquente
Lire 3,4 h comme 3 h 40 min.
:::

## Question 3 : En heures décimales

::: methode
Minutes $\div 60$ = partie d'heure.
:::

::: etape
$45 \div 60 = 0{,}75$ ; $12 \div 60 = 0{,}2$ ; $36 \div 60 = 0{,}6$.
:::

::: resultat
a) 2,75 h ; b) 1,2 h ; c) 0,6 h.
:::

::: attention Erreur fréquente
Écrire 1 h 12 min = 1,12 h.
:::

## Question 4 : 1,3 h

::: methode
Convertir la partie décimale en minutes.
:::

::: etape
$0{,}3 \times 60 = 18$ : 1,3 h = 1 h 18 min.
:::

[IMAGE_2]

::: resultat
Nina a tort : 1,3 h = 1 h 18 min. C'est 1,5 h qui vaut 1 h 30 min.
:::

::: attention Erreur fréquente
Croire que le 3 de 1,3 h compte des dizaines de minutes.
:::

## Question 5 : Ranger trois durées

::: methode
Tout convertir en minutes.
:::

::: etape
$1{,}4 \times 60 = 84$ ; $60 + 30 = 90$ ; $84 < 85 < 90$.
:::

[IMAGE:tr3426_q5_corrige]

::: resultat
1,4 h < 85 min < 1 h 30 min.
:::

::: attention Erreur fréquente
Comparer 1,4 et 85 sans la même unité.
:::

::: retenir
0,1 h = 6 min ; 0,25 h = 15 min ; 0,5 h = 30 min ; 0,75 h = 45 min.
:::
"""

ETAPES[3433] = r"""
## Question 1 : Lire le tableau

::: methode
Ligne = gare, colonne = train : on lit la case du croisement.
:::

::: etape
Ligne « Blois », colonne « TER 3 » : 12 h 15. Le tiret de la ligne « Blois » est dans la colonne TER 2.
:::

::: resultat
a) Le TER 3 passe à Blois à 12 h 15. b) Le TER 2 ne s'arrête pas à Blois.
:::

::: attention Erreur fréquente
Lire la bonne colonne mais la mauvaise ligne.
:::

## Question 2 : Les durées des trajets

::: methode
Avancer de Tours à Orléans par les heures rondes.
:::

::: etape
TER 1 : 8 min, 1 h, 6 min ; $8 + 6 = 14$. TER 2 : $45 + 22 = 67$ min. Puis $74 - 67 = 7$.
:::

[IMAGE_1]

::: resultat
TER 1 : 1 h 14 min ; TER 2 : 1 h 07 min. Le TER 2 est plus rapide de 7 min.
:::

::: attention Erreur fréquente
Calculer $8{,}06 - 6{,}52$ comme des décimaux.
:::

## Question 3 : Le train d'Emma

::: methode
Garder les trains arrivés avant 10 h, puis le départ le plus tard.
:::

::: etape
TER 1 et TER 2 arrivent avant 10 h ; le TER 2 part d'Amboise à 8 h 31. $60 - 31 = 29$ ; $29 + 22 = 51$.
:::

[IMAGE:tr3433_q3_corrige]

::: resultat
Emma prend le TER 2 ; son trajet dure 51 min.
:::

::: attention Erreur fréquente
Compter le trajet depuis Tours au lieu d'Amboise.
:::

## Question 4 : La correspondance

::: methode
Ajouter le retard, puis le temps pour aller au car.
:::

::: etape
$9 \text{ h } 22 + 9 \text{ min} + 6 \text{ min} = 9 \text{ h } 37$, après 9 h 35. Retard maximal : $35 - 6 = 29$ et $29 - 22 = 7$.
:::

[IMAGE_2]

::: resultat
a) Non : elle est à l'arrêt à 9 h 37, 2 min après le départ du car. b) Le retard ne devait pas dépasser 7 minutes.
:::

::: attention Erreur fréquente
Oublier les 6 minutes pour aller jusqu'au car.
:::

::: retenir
Chaque case d'une fiche horaire est un horaire ; une durée se calcule entre deux horaires.
:::
"""

ETAPES[3436] = r"""
## Question 1 : Durées de la matinée et des pauses

::: methode
Pour chaque ligne, avancer jusqu'à l'heure ronde.
:::

::: etape
Maths : $35 + 20 = 55$. Récréation : $30 - 15 = 15$. Déjeuner : $40 + 50 = 90$ min, soit 1 h 30 min.
:::

::: resultat
Le cours de mathématiques dure bien 55 min ; récréation : 15 min ; déjeuner : 1 h 30 min.
:::

::: attention Erreur fréquente
Calculer $50 - 20 = 30$ min pour le déjeuner, en oubliant l'heure.
:::

## Question 2 : Le temps de cours du lundi

::: methode
Compter les cours, puis multiplier par 55 min.
:::

::: etape
7 cours : $7 \times 55 = 385$ et $385 = 6 \times 60 + 25$.
:::

[IMAGE:tr3436_q2_corrige]

::: resultat
Sami passe 6 h 25 min en cours le lundi.
:::

::: attention Erreur fréquente
Oublier le deuxième cours d'EPS.
:::

## Question 3 : Le temps passé au collège

::: methode
Passer par 9 h et 16 h.
:::

::: etape
35 min, 7 h, puis 35 min ; $35 + 35 = 70$. Contrôle : $385 + 15 + 90 = 490$ et $490 = 8 \times 60 + 10$.
:::

[IMAGE_1]

::: resultat
Sami passe 8 h 10 min au collège le lundi.
:::

::: attention Erreur fréquente
Oublier les pauses : le temps au collège n'est pas le temps de cours.
:::

## Question 4 : 26 heures de cours ?

::: methode
Calculer la durée réelle des 26 cours, puis la comparer à 26 h.
:::

::: etape
$26 \times 55 = 1\,430$ ; $1\,430 = 23 \times 60 + 50$ ; $1\,560 - 1\,430 = 130$ ; $130 = 2 \times 60 + 10$.
:::

[IMAGE:tr3436_q4_corrige]

::: resultat
Non : ses 26 cours durent 23 h 50 min, soit 2 h 10 min de moins que 26 h.
:::

::: attention Erreur fréquente
Confondre un nombre de cours et un nombre d'heures.
:::

::: retenir
Durée répétée : on multiplie, puis on convertit par une division euclidienne par 60.
:::
"""

ETAPES[3439] = r"""
## Question 1 : Le prochain bus

::: methode
Chercher le premier départ après 13 h 48.
:::

::: etape
Le n° 701 est déjà parti (13 h 41). Le n° 703 part à 13 h 56 : $56 - 48 = 8$.
:::

::: resultat
Le prochain bus est le n° 703 ; il passe dans 8 min.
:::

::: attention Erreur fréquente
Choisir le n° 701, déjà parti.
:::

## Question 2 : Attendre Noé

::: methode
Calculer l'heure d'arrivée de Noé, puis la comparer aux départs.
:::

::: etape
$48 + 12 = 60$ : Noé arrive à 14 h 00, après 13 h 56.
:::

[IMAGE:tr3439_q2_corrige]

::: resultat
Non ; ils prendront ensemble le bus n° 705, à 14 h 11.
:::

::: attention Erreur fréquente
Écrire 13 h 60 au lieu de 14 h 00.
:::

## Question 3 : La durée du trajet

::: methode
Durée = arrivée − départ, pour le bus n° 705.
:::

::: etape
$38 - 11 = 27$ ; pour le n° 703 : 4 min puis 23 min, $4 + 23 = 27$.
:::

::: resultat
Le trajet dure 27 min.
:::

::: attention Erreur fréquente
Prendre l'arrivée d'un autre bus.
:::

## Question 4 : La fin de la visite

::: methode
Convertir 1,75 h, puis ajouter les durées.
:::

::: etape
14 h 38 + 10 min = 14 h 48 ; $0{,}75 \times 60 = 45$, donc 1,75 h = 1 h 45 min ; $14 \text{ h } 48 + 1 \text{ h } 45 \text{ min} = 16 \text{ h } 33$.
:::

[IMAGE_1]

::: resultat
La visite se termine à 16 h 33.
:::

::: attention Erreur fréquente
Lire 1,75 h comme 1 h 75 min.
:::

## Question 5 : La durée de l'absence

::: methode
Avancer de 13 h 48 à 17 h 12 par les heures rondes.
:::

::: etape
12 min, 3 h, puis 12 min : $12 + 12 = 24$ ; $24 \div 60 = 0{,}4$.
:::

[IMAGE_2]

::: resultat
Mia a été absente 3 h 24 min, soit 3,4 h.
:::

::: attention Erreur fréquente
Écrire 3 h 24 min = 3,24 h.
:::

::: retenir
On écrit chaque étape avec son horaire et on convertit les durées décimales avant de les ajouter.
:::
"""

ALT = {
    "cours_horaire_duree": "Frise : deux horaires, 8 h 15 et 9 h 25, sont des points ; la durée entre eux, 1 h 10 min, est un intervalle.",
    "cours_reculer": "Frise : partir de 14 h 05, reculer de 2 h jusqu'à 12 h 05, puis de 20 min jusqu'à 11 h 45.",
    "cours_addition": "Addition posée en colonnes h, min, s : 1 h 47 min 35 s + 2 h 28 min 50 s = 3 h 75 min 85 s, soit 4 h 16 min 25 s.",
    "cours_410": "Barre de 410 min découpée en 6 paquets de 60 min et un reste de 50 min : 6 h 50 min.",
    "cours_jours": "Barre de 100 h découpée en 4 paquets de 24 h et un reste de 4 h : 4 jours 4 h.",
    "cours_secondes": "Barre de 5 000 s : 3 600 s (1 h), puis 23 min, puis 20 s.",
    "tr3419_enonce": "Une horloge et un calendrier de l'année 2028.",
    "tr3428_enonce": "Frise : le film commence à 20 h 35 et dure 135 min ; l'heure de fin est à trouver.",
    "tr3429_enonce": "Barres des temps des quatre nageurs : 1 min 12 s, 1 min 25 s, 58 s et 1 min 39 s.",
    "tr3432_enonce": "Les unités de durée, de la plus grande à la plus petite : semaines, jours, heures, minutes, secondes.",
    "tr3426_enonce": "Écran d'un site d'itinéraires qui affiche « durée : 1,3 h ».",
    "tr3433_enonce": "Ligne de TER avec ses quatre gares : Tours, Amboise, Blois, Orléans.",
    "tr3436_enonce": "Deux horloges : arrivée au collège à 8 h 25, sortie à 16 h 35.",
    "tr3439_enonce": "Ligne 7 de bus entre l'arrêt Mairie et l'arrêt Musée ; Mia attend à 13 h 48.",
    "tr3421_q2_corrige": "Affichage digital 16:05:30 : l'après-midi, 4 + 12 = 16 h.",
    "tr3419_q2_corrige": "Chaîne des unités : 1 semaine = 7 jours, 1 jour = 24 h, 1 h = 60 min, 1 min = 60 s.",
    "tr3419_q4_corrige": "Calendrier de février 2028 avec le 29 février en vert : 29 jours ; l'année compte 366 jours.",
    "tr3423_q1_corrige": "Frise de 13 h 35 à 14 h 20 : 25 min jusqu'à 14 h, puis 20 min ; total 45 min.",
    "tr3423_q4_corrige": "Frise de la course : 20 s jusqu'à 11 h, puis 1 min 05 s ; total 1 min 25 s, soit 85 s.",
    "tr3428_q1_corrige": "Frise de 20 h 35 à 22 h 50 : 25 min, 1 h, puis 50 min ; 135 min = 2 h 15 min.",
    "tr3428_q4_corrige": "Frise qui recule depuis 16 h 30 : refroidir 1 h 20 min, cuire 45 min ; four à 14 h 25.",
    "tr3429_q1_corrige": "Barre de 85 min : 60 min (1 h) et 25 min ; 3 h 85 min = 4 h 25 min.",
    "tr3429_q5_corrige": "Barres comparées : l'équipe 5 min 14 s, le record 4 min 57 s ; écart de 17 s.",
    "tr3432_q4_corrige": "Barre de 10 000 s : 2 paquets de 1 h, puis 46 min, puis 40 s.",
    "tr3432_q5_corrige": "Barre de 500 h : 2 semaines, 6 jours, puis 20 h.",
    "tr3426_q5_corrige": "Droite graduée en minutes : 1,4 h = 84 min, puis 85 min, puis 1 h 30 = 90 min.",
    "tr3433_q3_corrige": "Frise du TER 2 de 8 h 31 à 9 h 22 : 29 min puis 22 min ; total 51 min.",
    "tr3436_q2_corrige": "Barre de 7 × 55 = 385 min : 6 paquets de 60 min et 25 min.",
    "tr3436_q4_corrige": "Barres comparées : 26 h = 1 560 min et 26 cours = 1 430 min ; écart de 130 min = 2 h 10 min.",
    "tr3439_q2_corrige": "Frise : Mia à 13 h 48, bus 703 à 13 h 56, Noé à 14 h, bus 705 à 14 h 11.",
}
