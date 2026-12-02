# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 278 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_278_origine recalcule toute égalité numérique écrite entre $ (au moins
# 100 dans les trois fichiers) ; interdits : médiane, moyenne pondérée, étendue, histogramme, brevet.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3062: "tr3062_enonce", 3071: "tr3071_enonce", 3073: "tr3073_enonce", 3072: "tr3072_enonce",
          3064: "tr3064_enonce"}

ETAPES = {}

ETAPES[3062] = r"""
## Question 1 : Population et caractère

::: methode
Population : les personnes interrogées ; caractère : ce qu'on leur demande.
:::

::: etape
Les réponses sont des noms de fruits, pas des nombres.
:::

::: resultat
Population : les $24$ élèves de la classe ; caractère : le fruit préféré (qualitatif).
:::

::: attention Erreur fréquente
Confondre la population (les élèves) et le caractère (le fruit).
:::

## Question 2 : Dépouiller l'enquête

::: methode
Un bâtonnet par réponse, par paquets de cinq, puis contrôle du total.
:::

::: etape
$9 + 6 + 5 + 4 = 24$ : aucune réponse oubliée.
:::

[IMAGE_1]

::: resultat
Fraise : $9$ ; pomme : $6$ ; banane : $5$ ; orange : $4$ ; total : $24$.
:::

::: attention Erreur fréquente
Sauter une réponse : le total ne fait plus $24$.
:::

## Question 3 : Le fruit le plus choisi

::: methode
Le plus grand effectif ; les autres élèves : total moins cet effectif.
:::

::: etape
$24 - 9 = 15$, ou $6 + 5 + 4 = 15$.
:::

[IMAGE:tr3062_q3]

::: resultat
La fraise ; $15$ élèves ne l'ont pas choisie.
:::

::: attention Erreur fréquente
Répondre $6$, l'effectif de la pomme seule.
:::

## Question 4 : Plus d'un tiers ?

::: methode
Un tiers de $24$ : $24 \div 3$.
:::

::: etape
$24 \div 3 = 8$, et $9$ dépasse $8$.
:::

[IMAGE:tr3062_q4]

::: resultat
Oui : $9$ élèves, plus que $8$, le tiers de $24$.
:::

::: attention Erreur fréquente
Comparer $9$ à $3$ au lieu du tiers de $24$.
:::

::: retenir
On vérifie toujours que la somme des effectifs est égale à l'effectif total.
:::
"""

ETAPES[3071] = r"""
## Question 1 : L'effectif total

::: methode
On additionne les effectifs.
:::

::: etape
$14 + 6 + 8 + 12 = 40$.
:::

::: resultat
$14 + 6 + 8 + 12 = 40$ : les $40$ élèves ont répondu.
:::

::: attention Erreur fréquente
Oublier une ligne du tableau.
:::

## Question 2 : La fréquence du sport sous trois formes

::: methode
Fréquence $=$ effectif $\div$ effectif total.
:::

::: etape
$\dfrac{14}{40} = \dfrac{7}{20} = 0{,}35 = 35\,\%$.
:::

::: resultat
$\dfrac{7}{20}$ ; $0{,}35$ ; $35\,\%$.
:::

::: attention Erreur fréquente
Écrire $14\,\%$ : un effectif n'est pas un pourcentage.
:::

## Question 3 : Les autres fréquences

::: methode
Même calcul pour chaque activité ; chaque élève n'a qu'une réponse.
:::

::: etape
$\dfrac{6}{40} = 15\,\%$ ; $\dfrac{8}{40} = 20\,\%$ ; $\dfrac{12}{40} = 30\,\%$ ; $35 + 15 + 20 + 30 = 100$.
:::

[IMAGE_1]

::: resultat
Musique : $15\,\%$ ; lecture : $20\,\%$ ; écrans : $30\,\%$ ; somme : $100\,\%$, car chaque élève a donné une seule réponse.
:::

::: attention Erreur fréquente
Trouver une somme différente de $100\,\%$ sans chercher l'erreur.
:::

## Question 4 : Les activités culturelles

::: methode
On additionne les effectifs des deux activités.
:::

::: etape
$6 + 8 = 14$ et $\dfrac{14}{40} = 35\,\%$.
:::

[IMAGE:tr3071_q4]

::: resultat
$\dfrac{14}{40} = 35\,\%$, autant que le sport.
:::

::: attention Erreur fréquente
Oublier l'une des deux activités.
:::

## Question 5 : Comparer avec la 5e C

::: methode
$40\,\%$ de $25$ : $25 \times 40 \div 100$ ; puis on compare des fréquences.
:::

::: etape
$25 \times 40 \div 100 = 10$ ; $40\,\%$ dépasse $35\,\%$.
:::

[IMAGE:tr3071_q5]

::: resultat
a) $10$ élèves. b) Nora a tort : $40\,\% > 35\,\%$, le sport est plus populaire en 5e C.
:::

::: attention Erreur fréquente
Comparer $14$ et $10$ : les groupes n'ont pas la même taille.
:::

::: retenir
Pour comparer des groupes de tailles différentes, on compare les fréquences.
:::
"""

ETAPES[3066] = r"""
## Question 1 : Lire le diagramme

::: methode
On lit le haut de chaque barre ; la graduation va de $3$ en $3$.
:::

::: etape
On suit le haut de chaque barre jusqu'à l'axe vertical.
:::

[IMAGE_2]

::: resultat
Lundi : $12$ ; mardi : $18$ ; mercredi : $15$ ; jeudi : $9$ ; vendredi : $6$.
:::

::: attention Erreur fréquente
Compter les lignes de $1$ en $1$ au lieu de $3$ en $3$.
:::

## Question 2 : Le plus et le moins

::: methode
Barre la plus haute, barre la plus basse, puis soustraction.
:::

::: etape
$18 - 6 = 12$.
:::

[IMAGE:tr3066_q2]

::: resultat
Le mardi ($18$) et le vendredi ($6$) ; différence : $12$ livres.
:::

::: attention Erreur fréquente
Donner le jour sans le nombre de livres.
:::

## Question 3 : Le total de la semaine

::: methode
On additionne les cinq effectifs.
:::

::: etape
$12 + 18 + 15 + 9 + 6 = 60$.
:::

::: resultat
$60$ livres.
:::

::: attention Erreur fréquente
Oublier un jour.
:::

## Question 4 : La fréquence du mercredi

::: methode
Fréquence $=$ effectif $\div$ total.
:::

::: etape
$\dfrac{15}{60} = \dfrac{1}{4} = 0{,}25 = 25\,\%$.
:::

::: resultat
$\dfrac{1}{4}$ ; $0{,}25$ ; $25\,\%$.
:::

::: attention Erreur fréquente
Diviser $60$ par $15$ : on trouve $4$, qui n'est pas une fréquence.
:::

## Question 5 : Plus de la moitié ?

::: methode
On compare lundi et mardi ensemble à la moitié du total.
:::

::: etape
$12 + 18 = 30$ et $60 \div 2 = 30$.
:::

[IMAGE:tr3066_q5]

::: resultat
Non : $30$ livres sur $60$, c'est exactement la moitié, pas plus.
:::

::: attention Erreur fréquente
Confondre « plus de la moitié » et « la moitié ».
:::

::: retenir
Pour lire un diagramme, on suit le haut de la barre jusqu'à la graduation.
:::
"""

ETAPES[3063] = r"""
## Question 1 : Nature du caractère et effectif total

::: methode
Des nombres : caractère quantitatif ; total : somme des effectifs.
:::

::: etape
$7 + 10 + 5 + 2 + 1 = 25$.
:::

::: resultat
Quantitatif ; $7 + 10 + 5 + 2 + 1 = 25$.
:::

::: attention Erreur fréquente
Dire « qualitatif » parce qu'il s'agit d'animaux.
:::

## Question 2 : Construire le diagramme en bâtons

::: methode
Un bâton par valeur, de hauteur l'effectif ; axe vertical de $1$ en $1$, à partir de $0$.
:::

::: etape
Bâtons de hauteurs $7$ ; $10$ ; $5$ ; $2$ ; $1$.
:::

[IMAGE_1]

::: resultat
Cinq bâtons de hauteurs $7$ ; $10$ ; $5$ ; $2$ ; $1$ au-dessus de $0$ ; $1$ ; $2$ ; $3$ ; $4$.
:::

::: attention Erreur fréquente
Faire commencer l'axe vertical ailleurs qu'à $0$.
:::

## Question 3 : Au moins 2 animaux

::: methode
« Au moins $2$ » : $2$, $3$ ou $4$ animaux.
:::

::: etape
$5 + 2 + 1 = 8$ ; $\dfrac{8}{25} = \dfrac{32}{100} = 32\,\%$.
:::

[IMAGE:tr3063_q3]

::: resultat
$8$ élèves, soit $32\,\%$.
:::

::: attention Erreur fréquente
Oublier les valeurs $3$ et $4$.
:::

## Question 4 : Aucun animal

::: methode
Fréquence de la valeur $0$.
:::

::: etape
$\dfrac{7}{25} = \dfrac{28}{100} = 28\,\%$.
:::

::: resultat
$\dfrac{7}{25} = 28\,\%$.
:::

::: attention Erreur fréquente
Confondre « aucun animal » et « un animal ».
:::

## Question 5 : Au plus un animal

::: methode
« Au plus un » : $0$ ou $1$ animal.
:::

::: etape
$7 + 10 = 17$ ; $\dfrac{17}{25} = \dfrac{68}{100} = 68\,\%$.
:::

[IMAGE:tr3063_q5]

::: resultat
Oui : $17$ élèves sur $25$, soit $68\,\%$.
:::

::: attention Erreur fréquente
Prendre « au plus un » pour « exactement un ».
:::

::: retenir
« Au moins » et « au plus » comprennent la valeur citée.
:::
"""

ETAPES[3073] = r"""
## Question 1 : Les fréquences

::: methode
Fréquence $=$ effectif $\div 40$.
:::

::: etape
$\dfrac{10}{40} = 25\,\%$ ; $\dfrac{18}{40} = 45\,\%$ ; $\dfrac{12}{40} = 30\,\%$.
:::

::: resultat
À pied : $25\,\%$ ; vélo : $45\,\%$ ; bus : $30\,\%$.
:::

::: attention Erreur fréquente
Oublier de vérifier que la somme fait $100\,\%$.
:::

## Question 2 : Les angles du diagramme circulaire

::: methode
Les $40$ élèves correspondent à $360^\circ$.
:::

::: etape
$360 \div 40 = 9$ ; $10 \times 9 = 90$ ; $18 \times 9 = 162$ ; $12 \times 9 = 108$ ; $90 + 162 + 108 = 360$.
:::

::: resultat
a) $9^\circ$. b) $90^\circ$ ; $162^\circ$ ; $108^\circ$ ; somme $360^\circ$.
:::

::: attention Erreur fréquente
Prendre le pourcentage comme angle : $45^\circ$ au lieu de $162^\circ$.
:::

## Question 3 : Construire le diagramme circulaire

::: methode
Un rayon de départ, puis les angles au rapporteur, à la suite.
:::

::: etape
On reporte $90^\circ$, puis $162^\circ$, puis $108^\circ$.
:::

[IMAGE_1]

::: resultat
Trois secteurs de $90^\circ$, $162^\circ$ et $108^\circ$.
:::

::: attention Erreur fréquente
Repartir du même rayon pour chaque angle.
:::

## Question 4 : Un quart du disque

::: methode
Un quart du disque : $360^\circ \div 4$.
:::

::: etape
$360 \div 4 = 90$ : c'est l'angle d'« à pied ».
:::

[IMAGE:tr3073_q4]

::: resultat
À pied : $90^\circ = 360^\circ \div 4$ ($25\,\%$ des élèves).
:::

::: attention Erreur fréquente
Chercher le plus grand secteur au lieu du quart.
:::

## Question 5 : Le diagramme semi-circulaire

::: methode
Demi-disque : les $40$ élèves correspondent à $180^\circ$.
:::

::: etape
$180 \div 40 = 4{,}5$ ; $10 \times 4{,}5 = 45$ ; $18 \times 4{,}5 = 81$ ; $12 \times 4{,}5 = 54$ ; $45 + 81 + 54 = 180$.
:::

[IMAGE_2]

::: resultat
$45^\circ$ ; $81^\circ$ ; $54^\circ$ (somme $180^\circ$).
:::

::: attention Erreur fréquente
Garder les angles du disque entier.
:::

::: retenir
Angle d'un secteur : effectif $\times$ angle d'un individu ; somme $360^\circ$ ou $180^\circ$.
:::
"""

ETAPES[3072] = r"""
## Question 1 : La moyenne de Yanis

::: methode
Somme des notes $\div$ nombre de notes.
:::

::: etape
$12 + 9 + 15 + 10 + 14 = 60$ ; $60 \div 5 = 12$.
:::

[IMAGE_1]

::: resultat
$\dfrac{60}{5} = 12$.
:::

::: attention Erreur fréquente
Diviser par $20$, la note maximale.
:::

## Question 2 : Interpréter la moyenne

::: methode
On compare chaque note à $12$.
:::

::: etape
C1 vaut $12$ ; seules $15$ et $14$ dépassent $12$.
:::

::: resultat
Oui, au contrôle C1 ; deux notes ($15$ et $14$) sont supérieures à $12$.
:::

::: attention Erreur fréquente
Croire que la moyenne est toujours l'une des notes.
:::

## Question 3 : Comparer avec Inès

::: methode
Même calcul, puis écart entre la meilleure et la moins bonne note.
:::

::: etape
$12 + 11 + 13 + 12 + 12 = 60$ ; $60 \div 5 = 12$ ; $15 - 9 = 6$ ; $13 - 11 = 2$.
:::

[IMAGE:tr3072_q3]

::: resultat
a) $12$. b) Même moyenne, mais écarts de $6$ points pour Yanis et $2$ points pour Inès : Inès est plus régulière.
:::

::: attention Erreur fréquente
Conclure que les résultats sont identiques parce que les moyennes le sont.
:::

## Question 4 : La note à obtenir

::: methode
Total voulu $=$ moyenne $\times$ nombre de notes.
:::

::: etape
$13 \times 6 = 78$ ; $78 - 60 = 18$.
:::

[IMAGE:tr3072_q4]

::: resultat
$13 \times 6 - 60 = 18$ : il doit obtenir $18$.
:::

::: attention Erreur fréquente
Répondre $13$ : la moyenne ne monterait pas jusqu'à $13$.
:::

## Question 5 : La formule du tableur

::: methode
La fonction MOYENNE sur la plage des notes.
:::

::: etape
Les notes sont de B2 à F2 ; on peut aussi écrire `=SOMME(B2:F2)/5`.
:::

::: resultat
`=MOYENNE(B2:F2)`.
:::

::: attention Erreur fréquente
Oublier le signe `=` au début.
:::

::: retenir
La moyenne ne dit pas si les notes sont régulières : on regarde aussi l'écart.
:::
"""

ETAPES[3075] = r"""
## Question 1 : Lire deux valeurs

::: methode
On lit l'ordonnée du point ; une ligne vaut $200$ entrées.
:::

::: etape
Mars : $5 \times 200 = 1\,000$ ; juin : $14 \times 200 = 2\,800$.
:::

::: resultat
Mars : $1\,000$ entrées ; juin : $2\,800$ entrées.
:::

::: attention Erreur fréquente
Compter une ligne pour $100$ entrées.
:::

## Question 2 : L'évolution

::: methode
On calcule la hausse d'un mois au suivant.
:::

::: etape
$1\,000 - 800 = 200$ ; $1\,400 - 1\,000 = 400$ ; $2\,000 - 1\,400 = 600$ ; $2\,800 - 2\,000 = 800$.
:::

[IMAGE:tr3075_q2]

::: resultat
Hausse, palier de février à mars, puis hausse de plus en plus forte ; la plus forte : de mai à juin, $+ 800$ entrées.
:::

::: attention Erreur fréquente
Chercher le point le plus haut au lieu du segment le plus raide.
:::

## Question 3 : La moyenne mensuelle

::: methode
Somme des six mois $\div 6$.
:::

::: etape
$800 + 1\,000 + 1\,000 + 1\,400 + 2\,000 + 2\,800 = 9\,000$.
:::

::: resultat
$9\,000 \div 6 = 1\,500$ entrées par mois.
:::

::: attention Erreur fréquente
Diviser par $12$, les mois de l'année.
:::

## Question 4 : Les mois au-dessus de la moyenne

::: methode
On compare chaque mois à $1\,500$.
:::

::: etape
Seuls mai ($2\,000$) et juin ($2\,800$) dépassent $1\,500$.
:::

[IMAGE_2]

::: resultat
Mai et juin.
:::

::: attention Erreur fréquente
Compter avril : $1\,400$ reste sous $1\,500$.
:::

## Question 5 : Plus de trois fois plus ?

::: methode
On compare juin à $3$ fois janvier.
:::

::: etape
$3 \times 800 = 2\,400$ ; $2\,800 \div 800 = 3{,}5$.
:::

[IMAGE:tr3075_q5]

::: resultat
Oui : $2\,800 > 3 \times 800 = 2\,400$ (c'est $3{,}5$ fois plus).
:::

::: attention Erreur fréquente
Comparer la hauteur des points sans lire les valeurs.
:::

## Question 6 : Le choix du graphique

::: methode
Une évolution dans le temps se montre avec un graphique cartésien.
:::

::: etape
Les mois se suivent ; un disque montrerait des parts d'un total.
:::

::: resultat
On étudie une évolution au cours du temps.
:::

::: attention Erreur fréquente
Choisir un diagramme circulaire : il ne montre pas l'ordre des mois.
:::

::: retenir
Graphique cartésien : on lit des valeurs et on suit une évolution.
:::
"""

ETAPES[3065] = r"""
## Question 1 : Le total en B7

::: methode
La somme d'une plage : `=SOMME(…)`.
:::

::: etape
$18 + 24 + 12 + 30 + 36 = 120$.
:::

::: resultat
`=SOMME(B2:B6)` ; B7 affiche $120$.
:::

::: attention Erreur fréquente
Mettre B7 dans la plage : la formule se compterait elle-même.
:::

## Question 2 : Les formules des fréquences

::: methode
Fréquence : ventes du jour $\div$ total.
:::

::: etape
$18 \div 120 = 0{,}15$.
:::

::: resultat
a) `=B2/B7`, qui affiche $0{,}15$. b) `=B3/B7`.
:::

::: attention Erreur fréquente
Recopier C2 vers le bas sans réfléchir : en C3, on obtiendrait `=B3/B8`, et B8 est vide.
:::

## Question 3 : Les fréquences en pourcentage

::: methode
Le format pourcentage multiplie l'affichage par $100$.
:::

::: etape
$\dfrac{24}{120} = 20\,\%$ ; $\dfrac{12}{120} = 10\,\%$ ; $\dfrac{30}{120} = 25\,\%$ ; $\dfrac{36}{120} = 30\,\%$.
:::

[IMAGE_3]

::: resultat
$15\,\%$ ; $20\,\%$ ; $10\,\%$ ; $25\,\%$ ; $30\,\%$ ; en C7 : $100\,\%$.
:::

::: attention Erreur fréquente
Oublier que la somme des fréquences fait $100\,\%$.
:::

## Question 4 : La moyenne par jour

::: methode
`=MOYENNE(B2:B6)`, ou le total divisé par $5$.
:::

::: etape
$120 \div 5 = 24$ ; jeudi ($30$) et vendredi ($36$) dépassent $24$.
:::

[IMAGE:tr3065_q4]

::: resultat
`=MOYENNE(B2:B6)` (ou `=B7/5`) : $24$ gâteaux par jour ; jeudi et vendredi.
:::

::: attention Erreur fréquente
Compter mardi : $24$ égale la moyenne sans la dépasser.
:::

## Question 5 : Choisir le graphique

::: methode
Barres pour comparer, secteurs pour des parts du total.
:::

::: etape
Graphique 1 : des barres ; graphique 2 : un disque.
:::

::: resultat
a) Le graphique 1 (barres). b) Le graphique 2 (circulaire).
:::

::: attention Erreur fréquente
Inverser les deux usages.
:::

::: retenir
Une formule de tableur commence par `=` ; SOMME et MOYENNE portent sur une plage.
:::
"""

ETAPES[3064] = r"""
## Question 1 : Le tableau de la 5e A

::: methode
On dépouille, puis fréquence $=$ effectif $\div 30$.
:::

::: etape
$12 + 9 + 6 + 3 = 30$ ; $\dfrac{12}{30} = 40\,\%$ ; $\dfrac{9}{30} = 30\,\%$ ; $\dfrac{6}{30} = 20\,\%$ ; $\dfrac{3}{30} = 10\,\%$.
:::

::: resultat
Parc : $12$ ($40\,\%$) ; zoo : $9$ ($30\,\%$) ; musée : $6$ ($20\,\%$) ; cinéma : $3$ ($10\,\%$) ; total : $30$.
:::

::: attention Erreur fréquente
Ne pas vérifier que le total fait $30$.
:::

## Question 2 : La sortie retenue

::: methode
Majorité : plus de la moitié des voix.
:::

::: etape
$30 \div 2 = 15$, et $12$ n'atteint pas $15$.
:::

[IMAGE:tr3064_q2]

::: resultat
Le parc ; pas de majorité : $12 < 15$.
:::

::: attention Erreur fréquente
Confondre « le plus de voix » et « la majorité ».
:::

## Question 3 : Le diagramme circulaire

::: methode
$1$ élève correspond à $360^\circ \div 30 = 12^\circ$.
:::

::: etape
$12 \times 12 = 144$ ; $9 \times 12 = 108$ ; $6 \times 12 = 72$ ; $3 \times 12 = 36$.
:::

[IMAGE_1]

::: resultat
Angles : $144^\circ$ ; $108^\circ$ ; $72^\circ$ ; $36^\circ$.
:::

::: attention Erreur fréquente
Prendre les pourcentages comme angles.
:::

## Question 4 : Les fréquences de la 5e B

::: methode
Fréquence $=$ effectif $\div 25$.
:::

::: etape
$\dfrac{11}{25} = 44\,\%$ ; $\dfrac{6}{25} = 24\,\%$ ; $\dfrac{5}{25} = 20\,\%$ ; $\dfrac{3}{25} = 12\,\%$.
:::

::: resultat
5e B : $44\,\%$ ; $24\,\%$ ; $20\,\%$ ; $12\,\%$.
:::

::: attention Erreur fréquente
Diviser par $30$, l'effectif de l'autre classe.
:::

## Question 5 : Où le parc a-t-il eu le plus de succès ?

::: methode
On compare les fréquences, pas les effectifs.
:::

::: etape
Parc : $40\,\%$ en 5e A, $44\,\%$ en 5e B.
:::

::: resultat
En 5e B : $44\,\% > 40\,\%$.
:::

::: attention Erreur fréquente
Comparer $12$ et $11$ voix.
:::

## Question 6 : Le diagramme pour comparer

::: methode
Barres côte à côte ; fréquences, car les classes n'ont pas le même effectif.
:::

::: etape
$30$ élèves en 5e A, $25$ en 5e B.
:::

[IMAGE_2]

::: resultat
Un diagramme en barres des fréquences (deux barres par sortie), car les classes n'ont pas le même effectif.
:::

::: attention Erreur fréquente
Représenter les effectifs : la 5e A paraîtrait toujours en tête.
:::

::: retenir
Deux groupes d'effectifs différents se comparent avec les fréquences.
:::
"""

ETAPES[3082] = r"""
## Question 1 : Lire le diagramme

::: methode
L'axe commence à $270$ ; une ligne vaut $10$ repas.
:::

::: etape
On lit le haut de chaque barre sur cet axe.
:::

::: resultat
Lundi : $280$ ; mardi : $300$ ; jeudi : $290$ ; vendredi : $330$.
:::

::: attention Erreur fréquente
Lire l'axe comme s'il commençait à $0$.
:::

## Question 2 : Le titre est-il exact ?

::: methode
Différence, puis comparaison avec $6$ fois le lundi.
:::

::: etape
$330 - 280 = 50$ ; $6 \times 280 = 1\,680$. Vues depuis $270$ : $280 - 270 = 10$ et $330 - 270 = 60$, d'où l'impression de « six fois ».
:::

::: resultat
a) $50$ repas. b) Faux ($6 \times 280 = 1\,680$) : l'axe vertical commence à $270$, ce qui exagère les différences.
:::

::: attention Erreur fréquente
Comparer la hauteur des barres au lieu des valeurs.
:::

## Question 3 : La moyenne par jour

::: methode
Somme $\div$ nombre de jours d'ouverture.
:::

::: etape
$280 + 300 + 290 + 330 = 1\,200$.
:::

::: resultat
$1\,200 \div 4 = 300$ repas par jour.
:::

::: attention Erreur fréquente
Diviser par $5$ : la cantine est fermée le mercredi.
:::

## Question 4 : La part du vendredi

::: methode
Fréquence $=$ repas du vendredi $\div$ total.
:::

::: etape
$\dfrac{330}{1\,200} = 0{,}275 = 27{,}5\,\%$.
:::

[IMAGE:tr3082_q4]

::: resultat
$\dfrac{330}{1\,200} = 27{,}5\,\%$.
:::

::: attention Erreur fréquente
Diviser par $300$, la moyenne.
:::

## Question 5 : Un diagramme honnête

::: methode
Axe vertical à partir de $0$, graduation régulière.
:::

::: etape
Graduation de $50$ en $50$, jusqu'à $350$.
:::

[IMAGE_2]

::: resultat
Axe vertical de $0$ à $350$, gradué de $50$ en $50$ : quatre barres de hauteurs voisines.
:::

::: attention Erreur fréquente
Garder un axe qui commence à $270$.
:::

## Question 6 : Une évolution sur l'année

::: methode
Une évolution dans le temps : graphique cartésien.
:::

::: etape
Les $12$ mois se suivent sur l'axe horizontal.
:::

::: resultat
Un graphique cartésien.
:::

::: attention Erreur fréquente
Choisir un diagramme circulaire, qui montre des parts.
:::

::: retenir
Avant de conclure, on regarde où commence l'axe vertical.
:::
"""

ALT = {
    "tr3062_enonce": "Les 24 réponses en cartes colorées : F fraise, P pomme, B banane, O orange.",
    "tr3071_enonce": "40 points, un par élève, colorés par activité : sport, musique, lecture, écrans.",
    "tr3073_enonce": "40 points, un par élève, colorés par moyen de transport : à pied, vélo, bus.",
    "tr3072_enonce": "Diagramme en barres des notes de Yanis : 12, 9, 15, 10 et 14 aux contrôles C1 à C5.",
    "tr3064_enonce": "Les 30 bulletins en cartes colorées : P parc, Z zoo, M musée, C cinéma.",
    "tr3062_q3": "Diagramme en barres : fraise 9 en vert, pomme 6, banane 5, orange 4 ; 24 − 9 = 15.",
    "tr3062_q4": "Bande de 24 cases coupée en trois tiers de 8 : 9 cases vertes pour la fraise dépassent un tiers.",
    "tr3071_q4": "Deux bandes de 40 cases : 14 pour le sport, 6 + 8 = 14 pour musique et lecture.",
    "tr3071_q5": "Deux bandes de même longueur : 35 % de sportifs dans le groupe de 40, 40 % en 5e C.",
    "tr3066_q2": "Diagramme des livres empruntés : mardi 18 en vert, vendredi 6 en orange ; 18 − 6 = 12.",
    "tr3066_q5": "Bande de 60 cases : lundi 12 et mardi 18 remplissent exactement la moitié, 30.",
    "tr3063_q3": "Diagramme en bâtons : bâtons de 2, 3 et 4 animaux en vert, 5 + 2 + 1 = 8 élèves, 32 %.",
    "tr3063_q5": "Diagramme en bâtons : bâtons de 0 et 1 animal en vert, 7 + 10 = 17 élèves, 68 %.",
    "tr3073_q4": "Diagramme circulaire : le secteur « à pied » de 90° est un quart du disque, avec un angle droit.",
    "tr3072_q3": "Notes de Yanis et d'Inès sur une droite graduée : même moyenne 12, écarts de 6 et de 2 points.",
    "tr3072_q4": "Bande de 78 points : 60 points des cinq notes et 18 points pour la sixième.",
    "tr3075_q2": "Hausses mensuelles des entrées : 200, 0, 400, 600 et 800, la plus forte de mai à juin.",
    "tr3075_q5": "Barres : janvier 800, trois fois janvier 2 400, juin 2 800.",
    "tr3065_q4": "Ventes de gâteaux avec la moyenne 24 en pointillés : jeudi et vendredi au-dessus, en vert.",
    "tr3064_q2": "Bande de 30 cases : 12 votes pour le parc, moins que la moitié, 15.",
    "tr3082_q4": "Bande des 1 200 repas de la semaine : le vendredi, 330 repas, en vert, soit 27,5 %.",
    "cours_trompeur": "Mêmes valeurs 48 et 52 : axe à partir de 46, B paraît trois fois plus haut ; axe à partir de 0, hauteurs voisines.",
    "cours_frequences": "Bande de 100 % partagée entre jus de fruits 40 %, eau 25 %, chocolat 20 % et lait 15 %.",
    "cours_moyenne": "Les quatre colis de 2,5, 3, 1,5 et 4 kg et le même total partagé également : moyenne 2,75 kg.",
}
