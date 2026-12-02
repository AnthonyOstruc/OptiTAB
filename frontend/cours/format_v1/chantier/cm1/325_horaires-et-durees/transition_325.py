# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 325 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_325_origine : au moins 30 calculs extraits et recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4482] = r"""
## Question 1 : Lire l'horloge

::: methode
Petite aiguille : les heures ; grande aiguille : les minutes.
:::

::: etape
Petite juste après 9 ; grande sur le 5 : $5\times5=25$ min.
:::

[IMAGE:tr4482_q1_corrige]

::: resultat
9 h 25 le matin.
:::

::: attention Erreur fréquente
Lire 5 h 45 en inversant les aiguilles.
:::

## Question 2 : Le soir

::: methode
L'après-midi et le soir, on ajoute $12$ heures.
:::

::: etape
$9+12=21$.
:::

[IMAGE_2]

::: resultat
21 h 25 le soir.
:::

::: attention Erreur fréquente
Écrire 9 h 25 du soir.
:::

## Question 3 : En affichage digital

::: methode
Deux chiffres pour les heures, deux pour les minutes.
:::

::: etape
Le matin 09:25, le soir 21:25. « 25 min » ne dit pas quand.
:::

[IMAGE:tr4482_q3_corrige]

::: resultat
09:25 et 21:25 ; « 25 min » est une durée.
:::

::: attention Erreur fréquente
Prendre une durée pour un horaire.
:::

## Question 4 : Une autre horloge

::: methode
Grande aiguille : minutes ; petite : l'heure commencée.
:::

::: etape
Grande sur 10 : $10\times5=50$ min ; petite presque sur 4 : 3 h passées. Puis $3+12=15$.
:::

[IMAGE_3]

::: resultat
**03 h 50** le matin ou **15 h 50** l'après-midi.
:::

::: attention Erreur fréquente
Lire 4 h 50 : la petite n'a pas encore atteint 4.
:::

::: retenir À retenir
La grande aiguille compte les minutes de $5$ en $5$ ; la petite indique l'heure commencée.
:::
"""

ETAPES[4487] = r"""
## Question 1 : 17 h sur le cadran

::: methode
Le cadran n'a que $12$ heures : retirer $12$.
:::

::: etape
$17-12=5$.
:::

::: resultat
Le 5 du cadran, l'après-midi.
:::

::: attention Erreur fréquente
Chercher un 17 sur le cadran.
:::

## Question 2 : Placer les aiguilles

::: methode
Grande : les minutes ; petite : avancée selon les minutes.
:::

::: etape
$50\div5=10$ : grande sur 10. Presque une heure de plus : petite près de 6.
:::

[IMAGE_2]

::: resultat
Grande sur 10 ; petite entre 5 et 6, proche de 6.
:::

::: attention Erreur fréquente
Laisser la petite aiguille sur 5.
:::

## Question 3 : L'erreur de Noé

::: methode
La petite aiguille avance avec les minutes.
:::

::: etape
À 50 min, l'heure est presque finie : la petite a presque atteint 6.
:::

[IMAGE:tr4487_q3_corrige]

::: resultat
Avancer la petite aiguille près de 6.
:::

::: attention Erreur fréquente
Croire que la petite reste sur l'heure pleine.
:::

## Question 4 : 8 h 15

::: methode
$15$ min : grande sur 3 ; un quart d'heure passé.
:::

::: etape
$15\div5=3$ ; petite un quart de chemin après 8.
:::

[IMAGE_3]

::: resultat
Grande aiguille sur **3** ; petite **un peu après 8**.
:::

::: attention Erreur fréquente
Mettre la grande aiguille sur 15.
:::

::: retenir À retenir
La petite aiguille avance entre deux nombres au fil des minutes.
:::
"""

ETAPES[4483] = r"""
## Question 1 : Les quarts d'heure

::: methode
Partager $60$ min.
:::

::: etape
$60\div4=15$ ; $60\div2=30$ ; $3\times15=45$.
:::

::: resultat
$15$ min ; $30$ min ; $45$ min.
:::

::: attention Erreur fréquente
Prendre $25$ min pour un quart d'heure.
:::

## Question 2 : Convertir

::: methode
$1$ h $=60$ min.
:::

::: etape
$2\times60+35=155$ ; $185=3\times60+5$.
:::

[IMAGE_2]

::: resultat
$155$ min ; 3 h 05 min.
:::

::: attention Erreur fréquente
Écrire 1 h 85 min.
:::

## Question 3 : Jours et heures

::: methode
$1$ jour $=24$ h.
:::

::: etape
$24+4=28$ ; $52=2\times24+4$.
:::

[IMAGE:tr4483_q3_corrige]

::: resultat
$28$ h ; 2 jours et 4 h.
:::

::: attention Erreur fréquente
Compter $100$ heures dans un jour.
:::

## Question 4 : 250 min

::: methode
Grouper par $60$.
:::

::: etape
$250=4\times60+10$ ; contrôle $240+10=250$.
:::

[IMAGE_3]

::: resultat
**4 h 10 min**.
:::

::: attention Erreur fréquente
Écrire 2 h 50 min.
:::

::: retenir À retenir
Les minutes s'échangent par $60$, les heures par $24$.
:::
"""

ETAPES[4488] = r"""
## Question 1 : Ranger

::: methode
Tout en minutes.
:::

::: etape
A : $60+25=85$ ; B : $95$ ; C : $60+40=100$.
:::

[IMAGE_2]

::: resultat
A, puis B, puis C.
:::

::: attention Erreur fréquente
Croire que 95 min dépasse 1 h 40 min.
:::

## Question 2 : La différence

::: methode
Plus longue moins plus courte.
:::

::: etape
$100-85=15$ ; contrôle $85+15=100$.
:::

[IMAGE:tr4488_q2_corrige]

::: resultat
$15$ min.
:::

::: attention Erreur fréquente
Calculer $1$ h $40-1$ h $25$ comme $40-25$ sans vérifier.
:::

## Question 3 : Deux activités

::: methode
Additionner, puis convertir.
:::

::: etape
$55+45=100$ ; $100=60+40$.
:::

[IMAGE:tr4488_q3_corrige]

::: resultat
$100$ min $=$ 1 h 40 min, comme C.
:::

::: attention Erreur fréquente
Écrire 1 h 00 min.
:::

## Question 4 : D et E

::: methode
Tout en minutes.
:::

::: etape
D : $120+5=125$ ; $125-120=5$.
:::

[IMAGE_3]

::: resultat
**D**, plus longue de **$5$ min**.
:::

::: attention Erreur fréquente
Croire que 2 h 05 min vaut $205$ min.
:::

::: retenir À retenir
Pour comparer des durées, on les écrit dans la même unité.
:::
"""

ETAPES[4484] = r"""
## Question 1 : Lire les deux horaires

::: methode
Petite aiguille, puis grande aiguille.
:::

::: etape
Départ : presque 9, grande à $52$ ; arrivée : après 11, grande à $37$.
:::

[IMAGE:tr4484_q1_corrige]

::: resultat
8 h 52 ; 11 h 37.
:::

::: attention Erreur fréquente
Lire 9 h 52 pour le départ.
:::

## Question 2 : La durée

::: methode
Avancer par les heures rondes.
:::

::: etape
$8$ min jusqu'à 9 h ; $2$ h jusqu'à 11 h ; $37$ min. $8+37=45$ ; $120+45=165$.
:::

[IMAGE_2]

::: resultat
2 h 45 min $=165$ min.
:::

::: attention Erreur fréquente
Soustraire $37-52$ directement.
:::

## Question 3 : 170 min ?

::: methode
Comparer en minutes.
:::

::: etape
$170-165=5$ ; contrôle : 8 h 52 et 165 min mènent à 11 h 37.
:::

[IMAGE:tr4484_q3_corrige]

::: resultat
$170$ min dépasse la durée correcte de $5$ min.
:::

::: attention Erreur fréquente
Accepter un résultat proche sans vérifier.
:::

## Question 4 : De 10 h 48 à 12 h 15

::: methode
Paliers : 11 h, puis 12 h.
:::

::: etape
$12$ min ; $1$ h ; $15$ min. $12+15=27$ ; $60+27=87$.
:::

[IMAGE_3]

::: resultat
**1 h 27 min**, soit $87$ min.
:::

::: attention Erreur fréquente
Calculer $15-48$.
:::

::: retenir À retenir
Pour une durée, on avance du début jusqu'à la fin en passant par les heures rondes.
:::
"""

ETAPES[4489] = r"""
## Question 1 : La première gare

::: methode
Ajouter 1 h 28 min par paliers.
:::

::: etape
$14$ min jusqu'à 8 h ; $1$ h jusqu'à 9 h ; $28-14=14$ min.
:::

[IMAGE:tr4489_q1_corrige]

::: resultat
9 h 14.
:::

::: attention Erreur fréquente
Écrire 8 h 74.
:::

## Question 2 : La seconde gare

::: methode
Ajouter $48$ min.
:::

::: etape
$46$ min jusqu'à 10 h ; $48-46=2$ min.
:::

[IMAGE_2]

::: resultat
10 h 02.
:::

::: attention Erreur fréquente
Écrire 9 h 62.
:::

## Question 3 : La durée totale

::: methode
Additionner les deux durées, puis vérifier.
:::

::: etape
$28+48=76=60+16$ : 2 h 16 min ; $120+16=136$.
:::

::: resultat
2 h 16 min $=136$ min.
:::

::: attention Erreur fréquente
Écrire 1 h 76 min.
:::

## Question 4 : Un autre train

::: methode
Ajouter 2 h, puis $40$ min.
:::

::: etape
17 h 35 ; $25$ min jusqu'à 18 h ; $40-25=15$ min.
:::

[IMAGE_3]

::: resultat
Arrivée à **18 h 15**.
:::

::: attention Erreur fréquente
Écrire 17 h 75.
:::

::: retenir À retenir
On ajoute une durée en complétant d'abord jusqu'à l'heure ronde.
:::
"""

ETAPES[4494] = r"""
## Question 1 : Arriver en avance

::: methode
Reculer de la marge.
:::

::: etape
9 h 10 moins $10$ min.
:::

::: resultat
9 h 00.
:::

::: attention Erreur fréquente
Ajouter la marge au lieu de la retirer.
:::

## Question 2 : L'heure de départ

::: methode
Reculer de la durée du trajet.
:::

::: etape
9 h 00 moins $37$ min : $60-37=23$, donc 8 h 23. Contrôle : 8 h 23 et $37$ min font 9 h 00.
:::

[IMAGE_2]

::: resultat
8 h 23.
:::

::: attention Erreur fréquente
Écrire 8 h 37.
:::

## Question 3 : Partir à 8 h 35

::: methode
Ajouter le trajet, puis comparer.
:::

::: etape
$25$ min jusqu'à 9 h ; $37-25=12$ min : 9 h 12.
:::

[IMAGE:tr4494_q3_corrige]

::: resultat
9 h 12 ; ni ponctualité ni marge respectées.
:::

::: attention Erreur fréquente
Oublier la marge de $10$ min.
:::

## Question 4 : Un autre rendez-vous

::: methode
Reculer de la marge, puis du trajet.
:::

::: etape
14 h 05 moins $5$ : 14 h 00 ; moins $25$ : 13 h 35.
:::

[IMAGE_3]

::: resultat
Partir à **13 h 35**.
:::

::: attention Erreur fréquente
Ajouter les durées à 14 h 05.
:::

::: retenir À retenir
Pour un départ, on recule depuis le rendez-vous : marge, puis trajet.
:::
"""

ETAPES[4495] = r"""
## Question 1 : La fin du film

::: methode
Ajouter 1 h, puis $45$ min.
:::

::: etape
15 h 50 ; $10$ min jusqu'à 16 h ; $45-10=35$ min.
:::

::: resultat
16 h 35.
:::

::: attention Erreur fréquente
Écrire 15 h 95.
:::

## Question 2 : L'arrêt

::: methode
Ajouter la marche.
:::

::: etape
16 h 35 et $15$ min.
:::

[IMAGE_2]

::: resultat
16 h 50.
:::

::: attention Erreur fréquente
Oublier la marche.
:::

## Question 3 : Le bus de 16 h 45

::: methode
Comparer l'arrivée et le départ du bus.
:::

::: etape
16 h 50 vient après 16 h 45 : le bus est parti $5$ min avant.
:::

[IMAGE:tr4495_q3_corrige]

::: resultat
Non ; arrivée à 16 h 50, après le départ de 16 h 45.
:::

::: attention Erreur fréquente
Comparer la fin du film au lieu de l'arrivée.
:::

## Question 4 : Un autre film

::: methode
Fin du film, marche, puis comparer.
:::

::: etape
20 h 30 et 1 h 50 min : 22 h 20 ; et $8$ min : 22 h 28.
:::

[IMAGE_3]

::: resultat
**Oui**, avec $2$ min d'avance.
:::

::: attention Erreur fréquente
Écrire 21 h 80.
:::

::: retenir À retenir
On enchaîne les durées dans l'ordre, puis on compare à l'horaire voulu.
:::
"""

ETAPES[4491] = r"""
## Question 1 : Les départs

::: methode
Ajouter $20$ min à chaque fois.
:::

::: etape
7 h 10, puis $+20$, jusqu'à 8 h 30.
:::

[IMAGE_2]

::: resultat
7 h 10 ; 7 h 30 ; 7 h 50 ; 8 h 10 ; 8 h 30.
:::

::: attention Erreur fréquente
Écrire 7 h 70.
:::

## Question 2 : Départs et intervalles

::: methode
Un intervalle de moins que de départs.
:::

::: etape
$5$ départs, $4$ intervalles : $4\times20=80$.
:::

::: resultat
$5$ départs ; $4$ intervalles ; $80$ min.
:::

::: attention Erreur fréquente
Compter $5$ intervalles.
:::

## Question 3 : Arriver à 7 h 42

::: methode
Chercher le départ suivant.
:::

::: etape
7 h 50 ; $50-42=8$.
:::

[IMAGE:tr4491_q3_corrige]

::: resultat
Prochain départ à 7 h 50 ; attente de $8$ min.
:::

::: attention Erreur fréquente
Choisir 7 h 30, déjà passé.
:::

## Question 4 : Toutes les 15 min

::: methode
Compter les intervalles dans une heure.
:::

::: etape
$60\div15=4$ intervalles, donc $5$ départs.
:::

[IMAGE_3]

::: resultat
**$5$ départs**, **$4$ intervalles**.
:::

::: attention Erreur fréquente
Répondre $4$ départs.
:::

::: retenir À retenir
Entre le premier et le dernier départ, il y a un intervalle de moins que de départs.
:::
"""

ETAPES[4496] = r"""
## Question 1 : Jusqu'à minuit

::: methode
Compléter jusqu'à l'heure ronde.
:::

::: etape
$60-40=20$ ; à minuit, on change de jour.
:::

::: resultat
$20$ min ; on passe au lendemain.
:::

::: attention Erreur fréquente
Oublier le changement de jour.
:::

## Question 2 : La fin

::: methode
Reste de la durée après minuit.
:::

::: etape
$35-20=15$ ; contrôle $20+15=35$.
:::

[IMAGE_2]

::: resultat
00 h 15 le lendemain.
:::

::: attention Erreur fréquente
Écrire 24 h 15.
:::

## Question 3 : L'erreur d'Ana

::: methode
$75$ min dépasse une heure.
:::

::: etape
$40+35=75=60+15$ : une heure de plus et $15$ min.
:::

[IMAGE:tr4496_q3_corrige]

::: resultat
00 h 15 le lendemain, et non un horaire avec $75$ minutes.
:::

::: attention Erreur fréquente
Garder plus de $59$ minutes.
:::

## Question 4 : Un autre film

::: methode
Ajouter 1 h, puis franchir minuit.
:::

::: etape
23 h 50 ; $10$ min jusqu'à minuit ; $35-10=25$.
:::

[IMAGE_3]

::: resultat
Fin à **00 h 25 le lendemain**.
:::

::: attention Erreur fréquente
Écrire 23 h 85.
:::

::: retenir À retenir
Après 23 h 59 vient 00 h 00 : on passe au jour suivant.
:::
"""

ALT = {
    "cours_tr_jour": "Bande d'une journée de 0 h à 24 h : le matin, puis l'après-midi et le soir.",
    "cours_tr_avancer": "Paliers de 9 h 40 à 10 h 00 puis 10 h 35 : 20 min et 35 min.",
    "cours_tr_comparer": "Barres de 70 min et 75 min : écart de 5 min.",
    "tr4482_q1_corrige": "Horloge à 9 h 25 : petite aiguille juste après 9, grande sur le 5.",
    "tr4482_q3_corrige": "Affichages 09:25 le matin et 21:25 le soir ; 25 min est une durée.",
    "tr4487_q3_corrige": "Cadran à 17 h 50 : petite aiguille de Noé sur 5 en orange, la bonne presque sur 6.",
    "tr4483_q3_corrige": "Bande de 52 heures : deux jours de 24 h et 4 h.",
    "tr4488_q2_corrige": "Barres de 85 min et 100 min : écart de 15 min.",
    "tr4488_q3_corrige": "Bande de 55 min et 45 min : 100 min, soit 1 h 40 min.",
    "tr4484_q1_corrige": "Deux horloges : départ 8 h 52 et arrivée 11 h 37.",
    "tr4484_q3_corrige": "Barres de 170 min et 165 min : 5 min de trop.",
    "tr4489_q1_corrige": "Paliers de 7 h 46 à 8 h 00, 9 h 00 puis 9 h 14.",
    "tr4494_q3_corrige": "Paliers de 8 h 35 à 9 h 00 puis 9 h 12, après le rendez-vous.",
    "tr4495_q3_corrige": "Paliers de 16 h 35 à 16 h 45 puis 16 h 50 : le bus est déjà parti.",
    "tr4491_q3_corrige": "De 7 h 42 à 7 h 50 : 8 min d'attente.",
    "tr4496_q3_corrige": "Bande de 75 minutes : 60 min, soit une heure, et 15 min.",
}
