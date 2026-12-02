# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 316 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_316_origine : au moins 90 formules extraites et recalculées, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4347] = r"""
## Question 1 : Deux sommes

::: methode
Calculer chaque côté séparément, puis comparer.
:::

::: etape
À gauche : $13+9=22$. À droite : $17+5=22$.
:::

[IMAGE_2]

::: resultat
Oui : les deux côtés valent $22$.
:::

::: attention Erreur fréquente
Calculer seulement $13+9$ et oublier le côté droit.
:::

## Question 2 : Un produit et une différence

::: methode
Comparer les deux valeurs.
:::

::: etape
$8\times4=32$ et $40-7=33$ : $32<33$.
:::

[IMAGE:tr4347_q2_corrige]

::: resultat
Non : $32$ et $33$ sont différents, pas de signe égal.
:::

::: attention Erreur fréquente
Trouver les valeurs « presque égales » et mettre quand même $=$.
:::

## Question 3 : La chaîne de Lou

::: methode
Chaque signe égal doit relier deux valeurs égales.
:::

::: etape
Lou relie $7+5$, qui vaut $12$, à $12+4$, qui vaut $16$. Écrire : $7+5=12$, puis $12+4=16$.
:::

[IMAGE:tr4347_q3_corrige]

::: resultat
Deux égalités séparées, ou directement $7+5+4=16$.
:::

::: attention Erreur fréquente
Enchaîner les étapes avec un seul signe égal.
:::

## Question 4 : Compléter

::: methode
Calculer le côté connu, puis trouver ce qui manque.
:::

::: etape
$25+17=42$ ; il faut $42$ à droite : $42-20=22$. Contrôle : $22+20=42$.
:::

[IMAGE_3]

::: resultat
Le nombre caché est **$22$**.
:::

::: attention Erreur fréquente
Écrire $42$ dans la case : le côté droit vaudrait $62$.
:::

::: retenir À retenir
Le signe égal relie deux côtés de même valeur : on calcule chaque côté.
:::
"""

ETAPES[4348] = r"""
## Question 1 : Addition et soustraction

::: methode
Faire l'opération contraire, puis vérifier.
:::

::: etape
$350-128=222$ ; $87+36=123$. Contrôles : $128+222=350$ ; $123-36=87$.
:::

[IMAGE_2]

::: resultat
$222$ puis $123$.
:::

::: attention Erreur fréquente
Calculer $87-36$ au lieu de $87+36$.
:::

## Question 2 : Multiplication et soustraction

::: methode
Diviser pour défaire une multiplication ; calculer d'abord $7\times8$.
:::

::: etape
$102\div6=17$. $7\times8=56$, puis $204-56=148$.
:::

[IMAGE:tr4348_q2_corrige]

::: resultat
$17$ puis $148$.
:::

::: attention Erreur fréquente
Retirer $7$ puis $8$ au lieu de calculer $7\times8$.
:::

## Question 3 : Une division cachée

::: methode
Calculer le côté gauche, puis le nombre qui, divisé par $4$, le donne.
:::

::: etape
$30-18=12$ ; $4\times12=48$. Contrôle : $48\div4=12$.
:::

[IMAGE:tr4348_q3_corrige]

::: resultat
La case vaut $48$.
:::

::: attention Erreur fréquente
Diviser $12$ par $4$ et répondre $3$.
:::

## Question 4 : Compléter 600

::: methode
Retirer la partie connue du total.
:::

::: etape
$600-245=355$. Contrôle : $245+355=600$.
:::

[IMAGE_3]

::: resultat
Le nombre caché est **$355$**.
:::

::: attention Erreur fréquente
Additionner $245+600$.
:::

::: retenir À retenir
Pour un nombre caché, on fait l'opération contraire, puis on remplace pour vérifier.
:::
"""

ETAPES[4350] = r"""
## Question 1 : Exécuter le programme

::: methode
Suivre l'ordre : multiplier par $3$, puis retirer $5$.
:::

::: etape
$7\times3=21$, puis $21-5=16$. $12\times3=36$, puis $36-5=31$.
:::

[IMAGE_2]

::: resultat
$16$ et $31$.
:::

::: attention Erreur fréquente
Retirer $5$ au nombre de départ.
:::

## Question 2 : Remonter depuis 40

::: methode
Défaire la dernière étape d'abord : ajouter $5$, puis diviser par $3$.
:::

::: etape
$40+5=45$ ; $45\div3=15$. Contrôle : $15\times3=45$ et $45-5=40$.
:::

[IMAGE:tr4350_q2_corrige]

::: resultat
Le nombre de départ est $15$.
:::

::: attention Erreur fréquente
Diviser par $3$ avant d'ajouter $5$.
:::

## Question 3 : Changer l'ordre

::: methode
Faire les deux programmes avec $7$ et comparer.
:::

::: etape
$7-5=2$, puis $2\times3=6$. L'autre ordre donnait $16$.
:::

[IMAGE:tr4350_q3_corrige]

::: resultat
Oui : $6$ et $16$ diffèrent, l'ordre compte.
:::

::: attention Erreur fréquente
Croire que les mêmes opérations donnent toujours le même résultat.
:::

## Question 4 : Obtenir 70

::: methode
Remonter : ajouter $5$, puis diviser par $3$.
:::

::: etape
$70+5=75$ ; $75\div3=25$. Contrôle : $25\times3-5=70$.
:::

[IMAGE_3]

::: resultat
Le nombre de départ est **$25$**.
:::

::: attention Erreur fréquente
Calculer $70-5$ au lieu de $70+5$.
:::

::: retenir À retenir
On exécute un programme dans l'ordre ; on le remonte en partant de la fin.
:::
"""

ETAPES[4351] = r"""
## Question 1 : Suite A

::: methode
Calculer chaque écart, puis le garder.
:::

::: etape
$13-8=5$ ; $18-13=5$ ; $23-18=5$. Puis $23+5=28$, $28+5=33$, $33+5=38$.
:::

[IMAGE:tr4351_q1_corrige]

::: resultat
Ajouter $5$ ; suivants : $28$, $33$, $38$.
:::

::: attention Erreur fréquente
Vérifier seulement le premier passage.
:::

## Question 2 : Suite B

::: methode
Les écarts changent : chercher une multiplication.
:::

::: etape
$2\times3=6$ ; $6\times3=18$ ; $18\times3=54$. Puis $54\times3=162$, $162\times3=486$, $486\times3=1\,458$.
:::

[IMAGE_2]

::: resultat
Multiplier par $3$ ; suivants : $162$, $486$, $1\,458$.
:::

::: attention Erreur fréquente
Ajouter $4$ partout : $6+4=10$, pas $18$.
:::

## Question 3 : Seulement 4 et 8

::: methode
Chercher deux règles qui donnent $8$ après $4$.
:::

::: etape
$4+4=8$ : $12$, $16$, $20$. $4\times2=8$ : $16$, $32$, $64$.
:::

[IMAGE:tr4351_q3_corrige]

::: resultat
Non : « ajouter $4$ » et « doubler » conviennent toutes les deux.
:::

::: attention Erreur fréquente
Affirmer une seule règle avec deux nombres.
:::

## Question 4 : Le dixième terme

::: methode
Du rang $1$ au rang $10$ : $9$ ajouts de $5$.
:::

::: etape
$9\times5=45$ ; $8+45=53$.
:::

[IMAGE_3]

::: resultat
Le dixième terme est **$53$**.
:::

::: attention Erreur fréquente
Compter $10$ ajouts et trouver $58$.
:::

::: retenir À retenir
Une règle de suite se vérifie sur tous les passages donnés.
:::
"""

ETAPES[4354] = r"""
## Question 1 : Les deux actions

::: methode
Écrire chaque passage avec son écart.
:::

::: etape
$60+7=67$ ; $67-3=64$ ; $64+7=71$ ; $71-3=68$ ; $68+7=75$ ; $75-3=72$.
:::

::: resultat
Ajouter $7$, puis retirer $3$, et recommencer.
:::

::: attention Erreur fréquente
Chercher un seul ajout constant.
:::

## Question 2 : Trois termes de plus

::: methode
Après un retrait vient un ajout.
:::

::: etape
$72+7=79$ ; $79-3=76$ ; $76+7=83$.
:::

[IMAGE_2]

::: resultat
$79$ ; $76$ ; $83$.
:::

::: attention Erreur fréquente
Commencer par retirer $3$ après $72$.
:::

## Question 3 : Deux places plus loin

::: methode
Deux passages : un ajout de $7$ et un retrait de $3$.
:::

::: etape
$7-3=4$. Exemples : $60+4=64$ ; $67+4=71$.
:::

[IMAGE:tr4354_q3_corrige]

::: resultat
Avancer de deux places ajoute toujours $4$.
:::

::: attention Erreur fréquente
Additionner $7+3=10$.
:::

## Question 4 : Le onzième terme

::: methode
Les rangs impairs avancent de $4$ en $4$ à partir de $60$.
:::

::: etape
Rangs $1$, $3$, $5$, $7$, $9$, $11$ : $60$, $64$, $68$, $72$, $76$, $80$.
:::

[IMAGE_3]

::: resultat
Le onzième terme est **$80$**.
:::

::: attention Erreur fréquente
Se tromper de tour et écrire $87$.
:::

::: retenir À retenir
Deux actions alternées : on respecte leur tour ; deux places ensemble font un seul écart.
:::
"""

ETAPES[4355] = r"""
## Question 1 : Le triangle

::: methode
Retirer la partie connue, puis partager en deux.
:::

::: etape
$22-4=18$ ; $18\div2=9$.
:::

[IMAGE:tr4355_q1_corrige]

::: resultat
Chaque triangle vaut $9$.
:::

::: attention Erreur fréquente
Diviser $22$ par $2$ sans retirer $4$.
:::

## Question 2 : Le cercle

::: methode
Remplacer le triangle par $9$.
:::

::: etape
$15-9=6$.
:::

[IMAGE_2]

::: resultat
Le cercle vaut $6$.
:::

::: attention Erreur fréquente
Donner au cercle la valeur du triangle.
:::

## Question 3 : Vérifier

::: methode
Remplacer les symboles dans les deux égalités.
:::

::: etape
$9+9+4=22$ et $9+6=15$. Avec $18$ chacun : $18+18+4=40$, et $40>22$.
:::

::: resultat
Triangle $9$, cercle $6$ : les deux égalités sont vraies.
:::

::: attention Erreur fréquente
Donner $18$ à chaque triangle : $18$ est leur total.
:::

## Question 4 : Carré et losange

::: methode
Trois carrés égaux : diviser par $3$.
:::

::: etape
$27\div3=9$ ; $13-9=4$.
:::

[IMAGE_3]

::: resultat
Carré : **$9$** ; losange : **$4$**.
:::

::: attention Erreur fréquente
Diviser $27$ par $2$.
:::

::: retenir À retenir
Un même symbole garde la même valeur dans tout l'exercice.
:::
"""

ETAPES[4357] = r"""
## Question 1 : 4 et 7 boîtes

::: methode
Prix des boîtes, puis livraison une seule fois.
:::

::: etape
$4\times9+5=41$ ; $7\times9+5=68$.
:::

::: resultat
$41$ euros pour $4$ boîtes ; $68$ euros pour $7$.
:::

::: attention Erreur fréquente
Compter la livraison pour chaque boîte.
:::

## Question 2 : La formule

::: methode
Ce qui change devient la lettre $N$.
:::

::: etape
Prix des boîtes : $N\times9$ ; livraison fixe : $5$.
:::

[IMAGE_2]

::: resultat
Prix livré : $(N\times9)+5$ euros.
:::

::: attention Erreur fréquente
Écrire $N\times(9+5)$.
:::

## Question 3 : 86 euros

::: methode
Remonter : retirer la livraison, puis diviser par $9$.
:::

::: etape
$86-5=81$ ; $81\div9=9$. Contrôle : $9\times9+5=86$.
:::

[IMAGE:tr4357_q3_corrige]

::: resultat
La commande contient $9$ boîtes.
:::

::: attention Erreur fréquente
Diviser $86$ par $9$ sans retirer $5$.
:::

## Question 4 : Le tableau

::: methode
Remplacer $N$ par chaque valeur.
:::

::: etape
$5\times9+5=50$ ; $6\times9+5=59$ ; $8\times9+5=77$ ; $10\times9+5=95$.
:::

[IMAGE_3]

::: resultat
$10$ boîtes livrées coûtent **$95$ euros**.
:::

::: attention Erreur fréquente
Doubler le prix de $5$ boîtes : $2\times50=100$.
:::

::: retenir À retenir
Une partie qui varie, une partie fixe : la lettre remplace ce qui varie.
:::
"""

ETAPES[4358] = r"""
## Question 1 : Comparer les pesées

::: methode
Mêmes objets des deux côtés, sauf une boîte.
:::

::: etape
$38-24=14$.
:::

[IMAGE:tr4358_q1_corrige]

::: resultat
Une boîte pèse $14$ g.
:::

::: attention Erreur fréquente
Diviser $38$ par $2$.
:::

## Question 2 : Le sac

::: methode
Retirer une boîte à la seconde pesée.
:::

::: etape
$24-14=10$.
:::

[IMAGE_2]

::: resultat
Le sac pèse $10$ g.
:::

::: attention Erreur fréquente
Retirer deux boîtes à $24$ g.
:::

## Question 3 : Trois boîtes et le sac

::: methode
Calculer, puis refaire les deux pesées.
:::

::: etape
$3\times14+10=52$. Contrôles : $2\times14+10=38$ ; $14+10=24$.
:::

::: resultat
$52$ g ; les deux pesées de départ sont retrouvées.
:::

::: attention Erreur fréquente
Compter trois sacs.
:::

## Question 4 : Cinq boîtes, deux sacs

::: methode
Multiplier chaque masse, puis additionner.
:::

::: etape
$5\times14=70$ ; $2\times10=20$ ; $70+20=90$.
:::

[IMAGE_3]

::: resultat
Cinq boîtes et deux sacs pèsent **$90$ g**.
:::

::: attention Erreur fréquente
Oublier le second sac.
:::

::: retenir À retenir
Comparer deux pesées qui ne diffèrent que d'un objet donne la masse de cet objet.
:::
"""

ETAPES[4359] = r"""
## Question 1 : Compter les allumettes

::: methode
Compter, puis repérer le côté partagé.
:::

::: etape
$4$, $7$, $10$ : $7-4=3$ et $10-7=3$. Un carré a $4$ côtés, un est déjà posé : $4-1=3$.
:::

::: resultat
$4$, $7$, $10$ ; on ajoute $3$ allumettes par carré.
:::

::: attention Erreur fréquente
Ajouter $4$ allumettes par carré.
:::

## Question 2 : Étapes 4, 5, 6

::: methode
Ajouter $3$ à chaque étape.
:::

::: etape
$10+3=13$ ; $13+3=16$ ; $16+3=19$.
:::

[IMAGE_2]

::: resultat
$13$, $16$, $19$ allumettes.
:::

::: attention Erreur fréquente
Recompter le côté commun.
:::

## Question 3 : Dix carrés

::: methode
Le premier carré, puis $9$ carrés ajoutés.
:::

::: etape
$4+9\times3=4+27=31$.
:::

[IMAGE:tr4359_q3_corrige]

::: resultat
Il faut $31$ allumettes.
:::

::: attention Erreur fréquente
Calculer $10\times4=40$.
:::

## Question 4 : 46 allumettes

::: methode
Remonter : retirer le premier carré, puis diviser par $3$.
:::

::: etape
$46-4=42$ ; $42\div3=14$ ; $14+1=15$.
:::

[IMAGE_3]

::: resultat
On construit **$15$ carrés**.
:::

::: attention Erreur fréquente
Oublier le premier carré et répondre $14$.
:::

::: retenir À retenir
Un côté partagé n'est compté qu'une fois : $3$ allumettes par carré ajouté.
:::
"""

ETAPES[4360] = r"""
## Question 1 : Les trois motifs

::: methode
Compter les points, puis les ajouts.
:::

::: etape
$1$ ; $1+2=3$ ; $3+3=6$.
:::

::: resultat
$1$, $3$, $6$ points ; ajouts : $2$ puis $3$.
:::

::: attention Erreur fréquente
Compter seulement la dernière ligne.
:::

## Question 2 : Étapes 4, 5, 6

::: methode
Chaque nouvelle ligne a un point de plus.
:::

::: etape
$6+4=10$ ; $10+5=15$ ; $15+6=21$.
:::

[IMAGE_2]

::: resultat
$10$, $15$, $21$ points.
:::

::: attention Erreur fréquente
Ajouter toujours $3$.
:::

## Question 3 : L'erreur de Camille

::: methode
Tester sa règle sur l'étape $4$.
:::

::: etape
Avec $+3$ : $6+3=9$, mais l'étape $4$ a $10$ points. Les ajouts sont $4$, $5$, $6$.
:::

::: resultat
Camille a tort : l'ajout grandit de $1$ à chaque étape.
:::

::: attention Erreur fréquente
Prolonger un ajout sans relire la règle du motif.
:::

## Question 4 : L'étape 8

::: methode
Continuer : $+7$, puis $+8$.
:::

::: etape
$21+7=28$ ; $28+8=36$.
:::

[IMAGE_3]

::: resultat
Il y a **$36$ points** à l'étape $8$.
:::

::: attention Erreur fréquente
S'arrêter à l'étape $7$.
:::

::: retenir À retenir
Un motif peut grandir d'un ajout qui change : on lit la règle avant de prolonger.
:::
"""

ALT = {
    "cours_alternance": "Suite 40, 46, 44, 50, 48 : flèches plus 6 et moins 2 en alternance ; ensuite 54, 52, 58.",
    "cours_deux_regles": "Après 3 et 6 : ajouter 3 donne 9, 12, 15 ; doubler donne 12, 24, 48.",
    "316_cours_inconnue": "Tout 22 partagé en 5 connus et 17 inconnus trouvés.",
    "tr4347_q2_corrige": "Barres de 32 et de 33 : 8 fois 4 et 40 moins 7 n'ont pas la même longueur.",
    "tr4347_q3_corrige": "7 plus 5 donne 12, puis 12 plus 4 donne 16 : deux égalités séparées.",
    "tr4348_q2_corrige": "Barre de 102 en six parts de 17 ; barre de 204 partagée en 56 et 148.",
    "tr4348_q3_corrige": "Le nombre caché 48 partagé en quatre parts de 12.",
    "tr4350_q2_corrige": "Remonter : 40 plus 5 donne 45, divisé par 3 donne 15.",
    "tr4350_q3_corrige": "Avec 7 : fois 3 puis moins 5 donne 16 ; moins 5 puis fois 3 donne 6.",
    "tr4351_q1_corrige": "Sauts de 5 sur une ligne de 18 à 38 : suivants 28, 33, 38.",
    "tr4351_q3_corrige": "Après 4 et 8 : ajouter 4 donne 12, 16, 20 ; doubler donne 16, 32, 64.",
    "tr4354_q3_corrige": "Sauts de 4 de 60 à 72 : plus 7 puis moins 3 font plus 4.",
    "tr4355_q1_corrige": "Barre de 22 : deux triangles de 9 et la partie connue 4.",
    "tr4357_q3_corrige": "Remonter : 86 moins 5 donne 81, divisé par 9 donne 9 boîtes.",
    "tr4358_q1_corrige": "Pesées alignées : la boîte en plus explique 38 moins 24, soit 14 g.",
    "tr4359_q3_corrige": "Dix carrés d'allumettes accolés : 4 pour le premier, 9 fois 3 ensuite, 31 en tout.",
}
