# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 147 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_147_origine : effectifs, totaux, filtres et masses recalculés ; liste des réponses du 3568 recopiée ;
# ni « brevet » ni « moyenne » dans les exercices.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3566: "tr3566_enonce", 3568: "tr3568_enonce", 3570: "tr3570_enonce", 3573: "tr3573_enonce",
          3575: "tr3575_enonce", 3577: "tr3577_enonce", 3583: "tr3583_enonce", 3581: "tr3581_enonce",
          3579: "tr3579_enonce"}

ETAPES = {}

ETAPES[3566] = r"""
## Question 1 : Population et individu

::: methode
La population : ceux sur qui porte l'enquête. Un individu : l'un d'eux.
:::

::: etape
Inès interroge les $26$ élèves de sa classe.
:::

[IMAGE:tr3566_q1_corrige]

::: resultat
Population : les $26$ élèves de la classe. Individu : un élève.
:::

::: attention Erreur fréquente
Confondre la population (les élèves) et un caractère (ce qu'on leur demande).
:::

## Question 2 : Les caractères

::: methode
Ici, chaque question posée correspond à un caractère.
:::

::: etape
Trois questions, donc trois caractères.
:::

[IMAGE_1]

::: resultat
Le moyen de transport, la durée du trajet, le numéro de casier.
:::

::: attention Erreur fréquente
Citer des réponses (« bus ») au lieu des caractères.
:::

## Question 3 : Qualitatif ou quantitatif ?

::: methode
Quantitatif : un nombre que l'on peut comparer ou additionner. Sinon : qualitatif.
:::

::: etape
Transport : un mot. Durée : des minutes. Casier : un numéro, qui ne mesure rien.
:::

[IMAGE:tr3566_q3_corrige]

::: resultat
Qualitatif, quantitatif, qualitatif.
:::

::: attention Erreur fréquente
Croire qu'un numéro est une quantité parce qu'il s'écrit avec des chiffres.
:::

## Question 4 : Les données de Lou

::: methode
Une donnée est la valeur d'un caractère pour un individu ; une mesure a une unité.
:::

::: etape
Transport « bus », durée « $18$ », casier « $112$ ». La durée est une mesure.
:::

::: resultat
« bus », « $18$ min », « $112$ » : il manque l'unité, la minute.
:::

::: attention Erreur fréquente
Écrire « $18$ » sans unité : minutes ? kilomètres ?
:::

## Question 5 : Conclure sur tout le collège ?

::: methode
On conclut seulement sur la population interrogée.
:::

::: etape
Inès n'a interrogé qu'une classe ; les autres peuvent avoir d'autres habitudes.
:::

[IMAGE:tr3566_q5_corrige]

::: resultat
Non : seulement sur sa classe. Il faudrait interroger d'autres classes.
:::

::: attention Erreur fréquente
Généraliser à tout le collège à partir d'une seule classe.
:::

::: retenir
Avant de conclure, se demander **qui** a été interrogé.
:::
"""

ETAPES[3568] = r"""
## Question 1 : Population et caractère

::: methode
La population : ceux qui ont répondu. Le caractère : ce que l'on étudie.
:::

::: etape
$25$ élèves donnent leur sport préféré.
:::

::: resultat
Population : les $25$ élèves. Caractère : le sport préféré (qualitatif).
:::

::: attention Erreur fréquente
Prendre « football » pour le caractère : c'est une valeur du caractère.
:::

## Question 2 : Le tableau d'effectifs

::: methode
Un seul parcours : un bâton par réponse, en paquets de $5$.
:::

::: etape
F : $8$ ; B : $5$ ; N : $6$ ; D : $4$ ; T : $2$.
:::

[IMAGE:tr3568_q2_corrige]

::: resultat
Football $8$, basket $5$, natation $6$, danse $4$, tennis $2$ ; total $25$.
:::

::: attention Erreur fréquente
Relire la liste plusieurs fois, lettre par lettre : on oublie ou on double une réponse.
:::

## Question 3 : Vérifier

::: methode
La somme des effectifs doit être égale au nombre de réponses.
:::

::: etape
$8 + 5 + 6 + 4 + 2 = 25$.
:::

::: resultat
$25$ réponses pour $25$ élèves : le tableau est juste.
:::

::: attention Erreur fréquente
Sauter ce contrôle : une réponse oubliée passerait inaperçue.
:::

## Question 4 : Le diagramme en barres

::: methode
Axe vertical gradué régulièrement à partir de $0$ ; une barre par sport.
:::

::: etape
Graduation de $2$ en $2$ jusqu'à $10$ ; barres de hauteurs $8$, $5$, $6$, $4$ et $2$.
:::

[IMAGE_1]

::: resultat
Cinq barres ; la plus haute est celle du football.
:::

::: attention Erreur fréquente
Graduer irrégulièrement : les hauteurs ne se comparent plus.
:::

## Question 5 : Le sport le plus cité

::: methode
Chercher le plus grand effectif, puis calculer une différence.
:::

::: etape
Football $8$, natation $6$ : $8 - 6 = 2$.
:::

[IMAGE:tr3568_q5_corrige]

::: resultat
Le football : $2$ élèves de plus que la natation.
:::

::: attention Erreur fréquente
Répondre « $8$ » sans nommer le sport.
:::

::: retenir
La somme des effectifs est égale à l'effectif total : c'est un **contrôle**.
:::
"""

ETAPES[3570] = r"""
## Question 1 : Les élèves de 5e qui font de la musique

::: methode
Suivre la ligne « 5e » jusqu'à la colonne « Musique ».
:::

::: etape
On lit le nombre à l'intersection.
:::

[IMAGE_1]

::: resultat
$15$ élèves de 5e font de la musique.
:::

::: attention Erreur fréquente
Lire la case de la ligne « 6e » ($12$) en se trompant de ligne.
:::

## Question 2 : Le total des élèves interrogés

::: methode
Le total général se contrôle par les lignes et par les colonnes.
:::

::: etape
Lignes : $60 + 60 = 120$. Colonnes : $62 + 27 + 31 = 120$.
:::

::: resultat
$120$ élèves ; les deux calculs concordent.
:::

::: attention Erreur fréquente
Additionner toutes les cases, totaux compris : on compterait les élèves deux fois.
:::

## Question 3 : Les élèves qui ont une activité

::: methode
Ajouter les totaux des colonnes « Sport » et « Musique ».
:::

::: etape
$62 + 27 = 89$ ; contrôle : $120 - 31 = 89$.
:::

[IMAGE:tr3570_q3_corrige]

::: resultat
$89$ élèves ont une activité.
:::

::: attention Erreur fréquente
Ajouter aussi la colonne « Aucune activité ».
:::

## Question 4 : Le niveau le plus sportif

::: methode
Comparer les deux cases de la colonne « Sport ».
:::

::: etape
6e : $34$ ; 5e : $28$ ; $34 - 28 = 6$.
:::

::: resultat
La 6e : $6$ sportifs de plus qu'en 5e.
:::

::: attention Erreur fréquente
Comparer les totaux des lignes ($60$ et $60$) au lieu de la colonne « Sport ».
:::

## Question 5 : Plus de la moitié des 6e ?

::: methode
Calculer la moitié des élèves de 6e, puis comparer.
:::

::: etape
La moitié de $60$ est $30$, et $34 > 30$.
:::

[IMAGE:tr3570_q5_corrige]

::: resultat
Oui : $34$ sur $60$, c'est plus de la moitié.
:::

::: attention Erreur fréquente
Prendre la moitié de tous les élèves interrogés au lieu de celle des 6e.
:::

::: retenir
Totaux des lignes et totaux des colonnes donnent le **même** total général.
:::
"""

ETAPES[3573] = r"""
## Question 1 : Le critère du prix

::: methode
« Au plus $400$ € » : $400$ € ou moins. On barre les autres.
:::

::: etape
B ($429$ €) et H ($450$ €) dépassent $400$ €.
:::

[IMAGE:tr3573_q1_corrige]

::: resultat
A, C, D, E, F et G.
:::

::: attention Erreur fréquente
Croire que « au plus » exclut un prix égal à $400$ €.
:::

## Question 2 : Le critère de la masse

::: methode
Deuxième critère, sur les lignes restantes. « Moins de $14$ kg » exclut $14$ kg.
:::

::: etape
C ($15{,}2$ kg) et E ($14{,}0$ kg) sont barrés.
:::

::: resultat
A, D, F et G.
:::

::: attention Erreur fréquente
Garder E : $14{,}0$ kg, ce n'est pas « moins de $14$ kg ».
:::

## Question 3 : Le critère des roues

::: methode
Troisième critère : des roues de $26$ pouces exactement.
:::

::: etape
D ($27{,}5$ pouces) et F ($24$ pouces) sont barrés.
:::

[IMAGE_1]

::: resultat
A et G.
:::

::: attention Erreur fréquente
Repartir de tout le catalogue au lieu des lignes restantes.
:::

## Question 4 : Le choix final

::: methode
Comparer les vitesses des deux modèles restants.
:::

::: etape
A : $21$ vitesses ; G : $24$.
:::

[IMAGE:tr3573_q4_corrige]

::: resultat
Le modèle G ($24$ vitesses).
:::

::: attention Erreur fréquente
Choisir H ($27$ vitesses), alors qu'il a été éliminé.
:::

## Question 5 : Avec un budget de $450$ €

::: methode
Seuls B et H changent pour le prix : on leur applique les autres critères.
:::

::: etape
B : $429$ €, $12{,}8$ kg, $26$ pouces, il convient. H : roues de $27{,}5$ pouces, éliminé.
:::

::: resultat
B s'ajoute : la liste devient A, B et G.
:::

::: attention Erreur fréquente
Ajouter H parce que son prix convient : ses roues ne conviennent pas.
:::

::: retenir
Des critères reliés par « et » s'appliquent **l'un après l'autre**, sur les lignes qui restent.
:::
"""

ETAPES[3575] = r"""
## Question 1 : Des mesures comparables

::: methode
Toutes les mesures se font dans les mêmes conditions.
:::

::: etape
Mesurer depuis la terre, avec la même règle, à la même heure.
:::

::: resultat
Par exemple : le même point de départ (la terre) et la même règle.
:::

::: attention Erreur fréquente
Mesurer un jour depuis le bord du pot, un autre depuis la terre.
:::

## Question 2 : L'unité

::: methode
Repérer l'unité différente, puis convertir : $1$ cm $= 10$ mm.
:::

::: etape
Jour 8 : $106$ mm, et $106 \div 10 = 10{,}6$.
:::

[IMAGE:tr3575_q2_corrige]

::: resultat
$106$ mm $= 10{,}6$ cm.
:::

::: attention Erreur fréquente
Garder « $106$ » parmi les centimètres : la tige semblerait dépasser un mètre.
:::

## Question 3 : Le tableau

::: methode
Une colonne pour le jour, une pour la hauteur, l'unité dans l'en-tête.
:::

::: etape
| Jour | Hauteur (cm) |
|---|---|
| $2$ | $1{,}2$ |
| $4$ | $3{,}5$ |
| $6$ | $6{,}8$ |
| $8$ | $10{,}6$ |
| $10$ | $12{,}6$ |
| $12$ | $14$ |
:::

::: resultat
Six mesures, toutes en centimètres.
:::

::: attention Erreur fréquente
Oublier l'unité dans l'en-tête.
:::

## Question 4 : Les points dans un repère

::: methode
Les jours sur l'axe horizontal, les hauteurs sur l'axe vertical, graduations régulières depuis $0$.
:::

::: etape
Un point par mesure, au-dessus de son jour, à la hauteur mesurée.
:::

[IMAGE_1]

::: resultat
Six points, reliés pour voir l'évolution.
:::

::: attention Erreur fréquente
Espacer les jours irrégulièrement sur l'axe.
:::

## Question 5 : La plus forte pousse

::: methode
Calculer chaque pousse par soustraction.
:::

::: etape
Pousses : $2{,}3$ ; $3{,}3$ ; $3{,}8$ ; $2$ ; $1{,}4$ cm. Le jour 5 n'a pas été mesuré.
:::

[IMAGE:tr3575_q5_corrige]

::: resultat
Entre les jours 6 et 8 ($3{,}8$ cm). Au jour 5 : entre $3{,}5$ et $6{,}8$ cm, seulement estimé.
:::

::: attention Erreur fréquente
Prendre le point le plus haut (jour 12) pour la plus forte pousse.
:::

::: retenir
Entre deux mesures, on peut **estimer**, pas affirmer.
:::
"""

ETAPES[3577] = r"""
## Question 1 : Le caractère et le regroupement

::: methode
Quantitatif : des nombres que l'on peut comparer.
:::

::: etape
Des durées en minutes ; presque une valeur différente par élève.
:::

::: resultat
Quantitatif ; regrouper donne un tableau court et lisible.
:::

::: attention Erreur fréquente
Dire « qualitatif » parce qu'on fait ensuite des catégories.
:::

## Question 2 : Le comptage par catégorie

::: methode
Un seul parcours ; $10$ va dans « de $10$ à $19$ », $20$ dans « $20$ ou plus ».
:::

::: etape
Moins de $10$ min : $6$. De $10$ à $19$ min : $12$. $20$ min ou plus : $6$.
:::

[IMAGE:tr3577_q2_corrige]

::: resultat
| Durée | moins de $10$ min | de $10$ à $19$ min | $20$ min ou plus |
|---|---|---|---|
| Effectif | $6$ | $12$ | $6$ |
:::

::: attention Erreur fréquente
Compter $10$ ou $20$ dans deux catégories, ou dans aucune.
:::

## Question 3 : La vérification

::: methode
Regrouper ne change pas le nombre d'élèves.
:::

::: etape
$6 + 12 + 6 = 24$.
:::

::: resultat
$24$ : aucun élève oublié ni compté deux fois.
:::

::: attention Erreur fréquente
Trouver un autre total que $24$ et ne pas recompter.
:::

## Question 4 : Le diagramme en barres

::: methode
Une barre par catégorie, graduation régulière depuis $0$.
:::

::: etape
Trois barres de hauteurs $6$, $12$ et $6$.
:::

[IMAGE_1]

::: resultat
La barre « de $10$ à $19$ min » est la plus haute.
:::

::: attention Erreur fréquente
Tracer des barres de largeurs différentes.
:::

## Question 5 : Ce que l'on perd, ce que l'on gagne

::: methode
Comparer le tableau regroupé et la liste de départ.
:::

::: etape
On ne sait plus que le plus long trajet dure $35$ min. La moitié de $24$ est $12$.
:::

[IMAGE:tr3577_q5_corrige]

::: resultat
On perd les valeurs exactes ; la moitié de la classe met de $10$ à $19$ min.
:::

::: attention Erreur fréquente
Croire que regrouper change le nombre d'élèves.
:::

::: retenir
Regrouper rend le tableau lisible, **sans changer l'effectif total**, mais fait perdre les valeurs exactes.
:::
"""

ETAPES[3582] = r"""
## Question 1 : Les garçons externes

::: methode
Dans une ligne, les cases ajoutées donnent le total de la ligne.
:::

::: etape
Ligne « Garçons » : $22 - 14 = 8$.
:::

::: resultat
$8$ garçons sont externes.
:::

::: attention Erreur fréquente
Additionner $14$ et $22$ au lieu de soustraire.
:::

## Question 2 : Les filles demi-pensionnaires

::: methode
Dans une colonne, même règle.
:::

::: etape
Colonne « Demi-pensionnaire » : $31 - 14 = 17$.
:::

[IMAGE:tr3582_q2_corrige]

::: resultat
$17$ filles sont demi-pensionnaires.
:::

::: attention Erreur fréquente
Partir de la ligne « Filles », où il manque encore le total.
:::

## Question 3 : Le nombre de filles et d'externes

::: methode
La ligne « Filles » et la colonne « Externe » n'ont plus qu'une case inconnue.
:::

::: etape
Filles : $17 + 5 = 22$. Externes : $8 + 5 = 13$.
:::

::: resultat
$22$ filles et $13$ externes.
:::

::: attention Erreur fréquente
Calculer par un seul chemin, sans recouper avec le total.
:::

## Question 4 : Les vérifications

::: methode
Le total général est la somme des totaux des lignes, et aussi celle des colonnes.
:::

::: etape
$22 + 22 = 44$ et $31 + 13 = 44$.
:::

[IMAGE_1]

::: resultat
Les deux calculs donnent $44$ : le tableau est juste.
:::

::: attention Erreur fréquente
Ne vérifier que les lignes : une erreur dans une colonne passerait inaperçue.
:::

## Question 5 : Garçons ou filles externes ?

::: methode
Comparer les deux cases de la colonne « Externe » ($22$ garçons, $22$ filles).
:::

::: etape
$8 - 5 = 3$.
:::

[IMAGE:tr3582_q5_corrige]

::: resultat
Chez les garçons : $3$ externes de plus.
:::

::: attention Erreur fréquente
Comparer ainsi deux groupes de tailles très différentes.
:::

::: retenir
À chaque étape, chercher une ligne ou une colonne qui n'a **qu'une** case inconnue.
:::
"""

ETAPES[3583] = r"""
## Question 1 : Les valeurs impossibles

::: methode
Contrôler la vraisemblance : en 6e, une pointure va d'environ $32$ à $44$.
:::

::: etape
Élève 4 : $3{,}9$, bien trop petit. Élève 6 : $380$, bien trop grand.
:::

[IMAGE:tr3583_q1_corrige]

::: resultat
$3{,}9$ et $380$ sont impossibles.
:::

::: attention Erreur fréquente
Exploiter les données sans les relire.
:::

## Question 2 : Les corrections

::: methode
Chercher la faute de frappe la plus probable.
:::

::: etape
$3{,}9$ : une virgule en trop. $380$ : un zéro en trop.
:::

[IMAGE:tr3583_q2_corrige]

::: resultat
$39$ et $38$ ; en cas de doute, on redemande à l'élève.
:::

::: attention Erreur fréquente
Supprimer les valeurs fausses : le total ne serait plus $10$.
:::

## Question 3 : Le tableau d'effectifs

::: methode
Compter chaque pointure avec les valeurs corrigées.
:::

::: etape
$36$, $38$, $38$, $39$, $40$, $38$, $37$, $36$, $39$, $41$.
:::

[IMAGE_1]

::: resultat
$36$ : $2$ ; $37$ : $1$ ; $38$ : $3$ ; $39$ : $2$ ; $40$ : $1$ ; $41$ : $1$.
:::

::: attention Erreur fréquente
Compter avec les valeurs saisies, avant correction.
:::

## Question 4 : La vérification

::: methode
La somme des effectifs est égale au nombre d'élèves.
:::

::: etape
$2 + 1 + 3 + 2 + 1 + 1 = 10$.
:::

::: resultat
$10$ : le tableau est cohérent.
:::

::: attention Erreur fréquente
Oublier une pointure qui n'apparaît qu'une fois.
:::

## Question 5 : La pointure la plus fréquente

::: methode
Chercher le plus grand effectif, puis ajouter ceux de $39$, $40$ et $41$.
:::

::: etape
Le plus grand effectif est $3$, pour $38$. Puis $2 + 1 + 1 = 4$.
:::

::: resultat
La pointure $38$ ; $4$ élèves chaussent du $39$ ou plus.
:::

::: attention Erreur fréquente
Oublier la pointure $39$ elle-même dans « $39$ ou plus ».
:::

::: retenir
Avant d'exploiter des données, vérifier qu'elles sont **vraisemblables**.
:::
"""

ETAPES[3581] = r"""
## Question 1 : Les deux populations

::: methode
Distinguer la population interrogée et la population visée par la conclusion.
:::

::: etape
Interrogés : les $30$ membres du club. Visés : les $480$ élèves.
:::

::: resultat
Interrogée : les $30$ membres du club de football. Visée : les $480$ élèves du collège.
:::

::: attention Erreur fréquente
Confondre ceux qui ont répondu et ceux dont on parle.
:::

## Question 2 : La proportion

::: methode
Diviser les deux nombres par un même nombre.
:::

::: etape
$24 \div 6 = 4$ et $30 \div 6 = 5$.
:::

[IMAGE:tr3581_q2_corrige]

::: resultat
$4$ élèves interrogés sur $5$.
:::

::: attention Erreur fréquente
Diviser un seul des deux nombres.
:::

## Question 3 : Pourquoi la conclusion est abusive

::: methode
Une conclusion vaut si le groupe interrogé ressemble à la population visée.
:::

::: etape
Des joueurs de football préfèrent le football ; $450$ élèves n'ont pas été interrogés.
:::

[IMAGE_1]

::: resultat
Abusive : le groupe interrogé n'est pas représentatif du collège.
:::

::: attention Erreur fréquente
Croire qu'un calcul juste donne forcément une conclusion juste.
:::

## Question 4 : Une meilleure enquête

::: methode
Une question précise, une population bien choisie.
:::

::: etape
Des élèves de toutes les classes, choisis sans regarder leur sport ; une liste de sports, une seule réponse.
:::

::: resultat
Interroger des élèves de toutes les classes, sans les choisir selon leur sport, avec une question fermée.
:::

::: attention Erreur fréquente
Laisser répondre seulement les volontaires : les plus passionnés répondent davantage.
:::

## Question 5 : La nouvelle enquête

::: methode
Calculer le tiers de $120$, puis comparer.
:::

::: etape
$120 \div 3 = 40$ et $42 > 40$.
:::

[IMAGE:tr3581_q5_corrige]

::: resultat
Un peu plus d'un tiers : environ un élève sur trois préfère le football.
:::

::: attention Erreur fréquente
En conclure que la plupart des élèves veulent du football.
:::

::: retenir
Vérifier que le groupe interrogé **ressemble** à la population visée.
:::
"""

ETAPES[3579] = r"""
## Question 1 : Question, individus, caractère

::: methode
Ce que l'on cherche, sur quoi portent les mesures, ce que l'on mesure.
:::

::: etape
Question : quel jour la cantine jette-t-elle le plus ? Individus : les $8$ jours de repas.
:::

::: resultat
Caractère : la masse des restes, en kg (quantitatif).
:::

::: attention Erreur fréquente
Prendre les élèves pour individus : on pèse des jours, pas des élèves.
:::

## Question 2 : Le tableau

::: methode
Une ligne par semaine, une colonne par jour, l'unité dans le titre.
:::

::: etape
| Masse (kg) | lun. | mar. | jeu. | ven. |
|---|---|---|---|---|
| Semaine 1 | $6{,}2$ | $4{,}8$ | $5{,}5$ | $3{,}9$ |
| Semaine 2 | $5{,}8$ | $5{,}1$ | $6{,}4$ | $4{,}2$ |
:::

::: resultat
Huit mesures rangées, toutes en kilogrammes.
:::

::: attention Erreur fréquente
Oublier l'unité kg dans le tableau.
:::

## Question 3 : Plus de $5$ kg

::: methode
Garder les cases strictement au-dessus de $5$ kg.
:::

::: etape
Semaine 1 : lundi, jeudi. Semaine 2 : lundi, mardi ($5{,}1$), jeudi.
:::

[IMAGE:tr3579_q3_corrige]

::: resultat
$5$ jours sur $8$ : les deux lundis, les deux jeudis, le mardi de la semaine 2.
:::

::: attention Erreur fréquente
Oublier le mardi de la semaine 2 : $5{,}1$ kg dépasse $5$ kg.
:::

## Question 4 : Les masses par semaine

::: methode
Additionner les quatre mesures de chaque semaine.
:::

::: etape
$6{,}2 + 4{,}8 + 5{,}5 + 3{,}9 = 20{,}4$ et $5{,}8 + 5{,}1 + 6{,}4 + 4{,}2 = 21{,}5$.
:::

[IMAGE:tr3579_q4_corrige]

::: resultat
$20{,}4$ kg, puis $21{,}5$ kg : $41{,}9$ kg en tout.
:::

::: attention Erreur fréquente
Poser l'addition sans aligner les virgules.
:::

## Question 5 : Par jour de la semaine

::: methode
Ajouter les deux cases de chaque colonne, contrôler, puis tracer.
:::

::: etape
Lundi $12$ ; mardi $9{,}9$ ; jeudi $11{,}9$ ; vendredi $8{,}1$ (kg). Contrôle : $41{,}9$ kg.
:::

[IMAGE_1]

::: resultat
Le lundi le plus, le vendredi le moins ; à confirmer sur d'autres semaines.
:::

::: attention Erreur fréquente
Conclure avec certitude : deux semaines, et lundi devance jeudi de très peu.
:::

::: retenir
Une enquête complète se termine par une conclusion **prudente**.
:::
"""

ALT = {
    "cours_qualitatif": "Deux sortes de caractères : qualitatif (un mot, un code : couleur, sport, numéro de casier) et quantitatif (un nombre mesuré : taille, durée, nombre de frères).",
    "cours_au_plus": "Prix de 8, 10 et 12 € : « au plus 10 € » accepte 8 et 10 € ; « moins de 10 € » accepte seulement 8 €.",
    "cours_double_entree": "Tableau à double entrée filles et garçons, demi-pensionnaires et externes ; à l'intersection de la ligne externe et de la colonne garçon : 4.",
    "cours_axe_zero": "Les mêmes barres 5 et 8 avec un axe qui part de 0, puis de 4 : à partir de 4, la barre 8 paraît quatre fois plus haute.",
    "tr3566_enonce": "Les trois questions d'Inès : comment viens-tu au collège, combien de minutes dure ton trajet, quel est le numéro de ton casier.",
    "tr3568_enonce": "Les 25 réponses dans l'ordre, une case de couleur par sport : F, N, B, D, T.",
    "tr3570_enonce": "Deux niveaux de 60 élèves, la 6e et la 5e : sport, musique ou aucune activité.",
    "tr3573_enonce": "Un vélo et les trois critères de Sam : prix au plus 400 €, masse de moins de 14 kg, roues de 26 pouces.",
    "tr3575_enonce": "Un haricot en pot à côté d'une règle : on mesure la tige tous les deux jours.",
    "tr3577_enonce": "Les 24 durées de trajet placées par des points sur un axe gradué de 0 à 35 minutes.",
    "tr3583_enonce": "Une chaussure : pointures de 10 élèves de 6e.",
    "tr3581_enonce": "Le collège de 480 élèves et, à l'intérieur, le club de football de 30 élèves.",
    "tr3579_enonce": "Une balance avec un plateau de restes : restes pesés chaque jour de repas pendant deux semaines.",
    "tr3566_q1_corrige": "Les 26 élèves de la classe dessinés : c'est la population ; un élève coloré est un individu.",
    "tr3566_q3_corrige": "Transport : qualitatif ; durée : quantitatif ; numéro de casier : qualitatif, car un numéro n'est pas une quantité.",
    "tr3566_q5_corrige": "La classe de 26 élèves n'est qu'une petite partie du collège : on ne conclut que sur la classe interrogée.",
    "tr3568_q2_corrige": "Comptage par bâtons en paquets de 5 : football 8, basket 5, natation 6, danse 4, tennis 2 ; total 25.",
    "tr3568_q5_corrige": "Barres du football (8) et de la natation (6) : 8 − 6 = 2.",
    "tr3570_q3_corrige": "Bande de 120 élèves partagée : sport 62, musique 27, aucune 31 ; 62 + 27 = 89 élèves ont une activité.",
    "tr3570_q5_corrige": "Les 60 élèves de 6e et les 34 sportifs, comparés à la moitié, 30 : 34 dépasse 30.",
    "tr3573_q1_corrige": "Les huit vélos placés selon leur prix : B et H sont au-delà de 400 €, G est juste à 399 €.",
    "tr3573_q4_corrige": "Vitesses des modèles A et G : 21 et 24 ; G l'emporte.",
    "tr3575_q2_corrige": "Une tige de 106 mm posée sur une règle graduée en centimètres : 10,6 cm.",
    "tr3575_q5_corrige": "Pousse entre deux mesures : 2,3 ; 3,3 ; 3,8 ; 2 ; 1,4 cm ; la plus grande, 3,8 cm, entre les jours 6 et 8.",
    "tr3577_q2_corrige": "Les 24 durées sur un axe, en trois zones : moins de 10 min, 6 élèves ; de 10 à 19 min, 12 ; 20 min ou plus, 6.",
    "tr3577_q5_corrige": "Bande des trois catégories : la catégorie de 10 à 19 min regroupe 12 élèves sur 24, la moitié.",
    "tr3582_q2_corrige": "Deux bandes : 22 garçons = 14 + 8 externes ; 31 demi-pensionnaires = 14 + 17 filles.",
    "tr3582_q5_corrige": "Barres des externes : 8 garçons, 5 filles ; 8 est plus grand que 5.",
    "tr3583_q1_corrige": "Axe des pointures possibles en 6e, environ de 32 à 44 : 3,9 est bien trop petit, 380 bien trop grand.",
    "tr3583_q2_corrige": "Corrections : élève 4, 3,9 devient 39 (virgule en trop) ; élève 6, 380 devient 38 (zéro en trop).",
    "tr3581_q2_corrige": "Les 30 réponses en 6 groupes de 5 : 4 « football » dans chaque groupe, donc 24 sur 30, c'est 4 sur 5.",
    "tr3581_q5_corrige": "Bande de 120 élèves avec la ligne du tiers à 40 ; la bande du football, 42, la dépasse un peu.",
    "tr3579_q3_corrige": "Diagramme des huit jours avec une ligne rouge à 5 kg : cinq barres la dépassent.",
    "tr3579_q4_corrige": "Bande : semaine 1, 20,4 kg ; semaine 2, 21,5 kg ; en tout 41,9 kg.",
}
