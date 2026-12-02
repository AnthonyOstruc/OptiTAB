# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 134 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_134_origine recalcule toute relation écrite (aucune égalité fausse permise, au moins 120), exige des
# morceaux de réponse mot pour mot (« = 7{,}20$ € », « $10$ croissants », « $5{,}40$ € », « $5$ personnes au
# maximum », « $7$ cm sur la carte », « $60$ m de grillage », « L'achat d) est le moins cher : $7{,}30$ € »,
# « $16$ kilomètres par heure », « $6{,}52$ € », « $26$ m du portail »…), interdit « % », « produit en croix » et
# les exemples du cours dans les exercices (pommes, fromage, yaourt, baguette, piscine, cinéma, marcheur, parc, fourmi).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3357: "tr3357_enonce", 3359: "tr3359_enonce", 3362: "tr3362_enonce", 3363: "tr3363_enonce",
          3369: "tr3369_enonce"}

ETAPES = {}

ETAPES[3357] = r"""
## Question 1 : Les tomates

::: methode
Chercher une règle : multiplie-t-on toujours par le même nombre ?
:::

::: etape
« $3{,}20$ € le kilogramme » : on multiplie toujours la masse par $3{,}20$. Par exemple $2 \times 3{,}20 = 6{,}40$ et $4 \times 3{,}20 = 12{,}80$.
:::

[IMAGE:tr3357_q1_corrige]

::: resultat
Oui : le prix est proportionnel à la masse.
:::

::: attention Erreur fréquente
Croire qu'il faut un tableau pour conclure : « le kilogramme » donne la règle.
:::

## Question 2 : Le taxi

::: methode
Tester : quand la distance double, le prix double-t-il ?
:::

::: etape
$1$ km : $4 + 2 = 6$ € ; $2$ km : $4 + 2 \times 2 = 8$ €. Or $2 \times 6 = 12$ et $8 \neq 12$.
:::

[IMAGE:tr3357_q2_corrige]

::: resultat
Non : à cause des $4$ € de départ, le prix n'est pas proportionnel à la distance.
:::

::: attention Erreur fréquente
Oublier la somme fixe payée au départ.
:::

## Question 3 : L'âge et la taille

::: methode
Tester avec le double.
:::

::: etape
$8 = 2 \times 4$, mais $2 \times 1 = 2$ et $1{,}28 \neq 2$.
:::

[IMAGE:tr3357_q3_corrige]

::: resultat
Non : l'âge double, la taille ne double pas.
:::

::: attention Erreur fréquente
Dire « oui » parce que les deux grandeurs augmentent ensemble.
:::

## Question 4 : Les stylos

::: methode
Calculer le prix d'un stylo dans chaque colonne.
:::

::: etape
$3 \div 2 = 1{,}50$ ; $7{,}50 \div 5 = 1{,}50$ ; $12 \div 8 = 1{,}50$.
:::

[IMAGE_1]

::: resultat
Oui : un stylo coûte toujours $1{,}50$ €.
:::

::: attention Erreur fréquente
Ne tester qu'une seule colonne.
:::

## Question 5 : Les bouteilles d'eau

::: methode
Même test : le prix d'une bouteille dans chaque colonne.
:::

::: etape
$1{,}20$ ; $6 \div 6 = 1$ ; $10{,}80 \div 12 = 0{,}90$. Au prix d'une bouteille, $6$ bouteilles coûteraient $6 \times 1{,}20 = 7{,}20$ €.
:::

[IMAGE_2]

::: resultat
Non : le prix d'une bouteille change (prix par lot).
:::

::: attention Erreur fréquente
Conclure « oui » parce que le prix augmente avec le nombre de bouteilles.
:::

::: retenir
Proportionnel : le même nombre pour **toutes** les colonnes.
:::
"""

ETAPES[3359] = r"""
## Question 1 : $8$ et $12$ croissants

::: methode
Fois plus : $8$ et $12$ sont $2$ fois et $3$ fois $4$.
:::

::: etape
$8 = 2 \times 4$ : $2 \times 3{,}60 = 7{,}20$ ; $12 = 3 \times 4$ : $3 \times 3{,}60 = 10{,}80$.
:::

[IMAGE_1]

::: resultat
$8$ croissants : $7{,}20$ € ; $12$ croissants : $10{,}80$ €.
:::

::: attention Erreur fréquente
Ajouter $4$ € au prix quand on ajoute $4$ croissants.
:::

## Question 2 : $2$ croissants

::: methode
Fois moins : $2$, c'est la moitié de $4$.
:::

::: etape
$3{,}60 \div 2 = 1{,}80$.
:::

::: resultat
$2$ croissants coûtent $1{,}80$ €.
:::

::: attention Erreur fréquente
Retirer $2$ € au lieu de diviser le prix par $2$.
:::

## Question 3 : $14$ croissants

::: methode
Additionner deux colonnes : $14 = 12 + 2$.
:::

::: etape
$10{,}80 + 1{,}80 = 12{,}60$.
:::

::: resultat
$14$ croissants coûtent $12{,}60$ €.
:::

::: attention Erreur fréquente
Additionner les nombres de croissants sans additionner les prix.
:::

## Question 4 : Avec $9$ €

::: methode
Écrire $9$ € comme une somme de prix déjà connus.
:::

::: etape
$9 = 7{,}20 + 1{,}80$ : le prix de $8$ croissants plus celui de $2$ croissants.
:::

[IMAGE:tr3359_q4_corrige]

::: resultat
Tom a acheté $10$ croissants.
:::

::: attention Erreur fréquente
Répondre $2{,}5$ : c'est le nombre de lots de $4$, pas de croissants.
:::

## Question 5 : L'erreur de Lucie

::: methode
On additionne les **prix** de deux colonnes : $6 = 4 + 2$.
:::

::: etape
$3{,}60 + 1{,}80 = 5{,}40$. Lucie a ajouté $2$ € au lieu du prix de $2$ croissants.
:::

[IMAGE:tr3359_q5_corrige]

::: resultat
$6$ croissants coûtent $5{,}40$ €.
:::

::: attention Erreur fréquente
Ajouter le même nombre aux deux lignes du tableau.
:::

::: retenir
On additionne deux colonnes : les nombres **et** les prix.
:::
"""

ETAPES[3362] = r"""
## Question 1 : Le prix d'un classeur

::: methode
Revenir à l'unité : diviser le prix par $5$.
:::

::: etape
$13{,}50 \div 5 = 2{,}70$.
:::

[IMAGE:tr3362_q1_corrige]

::: resultat
Un classeur coûte $2{,}70$ €.
:::

::: attention Erreur fréquente
Diviser $5$ par $13{,}50$.
:::

## Question 2 : $3$ classeurs et $7$ classeurs

::: methode
Multiplier le prix d'un classeur.
:::

::: etape
$3 \times 2{,}70 = 8{,}10$ ; $7 \times 2{,}70 = 18{,}90$.
:::

[IMAGE_1]

::: resultat
$3$ classeurs : $8{,}10$ € ; $7$ classeurs : $18{,}90$ €.
:::

::: attention Erreur fréquente
Ajouter $2$ € pour $2$ classeurs de plus.
:::

## Question 3 : Le nombre par lequel on multiplie

::: methode
C'est le prix d'**un** classeur : le coefficient.
:::

::: etape
$1 \times 2{,}70 = 2{,}70$ ; $5 \times 2{,}70 = 13{,}50$.
:::

::: resultat
On multiplie le nombre de classeurs par $2{,}70$.
:::

::: attention Erreur fréquente
Répondre $5$, le nombre de classeurs de l'énoncé.
:::

## Question 4 : Avec $30$ €

::: methode
Chercher le plus grand nombre de classeurs dont le prix ne dépasse pas $30$ €.
:::

::: etape
$11 \times 2{,}70 = 29{,}70$ et $12 \times 2{,}70 = 32{,}40$ ; $29{,}70 \lt 30 \lt 32{,}40$ ; $30 - 29{,}70 = 0{,}30$.
:::

[IMAGE:tr3362_q4_corrige]

::: resultat
On peut acheter $11$ classeurs ; il reste $0{,}30$ €.
:::

::: attention Erreur fréquente
Répondre $12$ : il manquerait $2{,}40$ €.
:::

::: retenir
Revenir à l'unité : diviser, puis multiplier.
:::
"""

ETAPES[3363] = r"""
## Question 1 : $4$ kg, $1$ kg et $0{,}5$ kg

::: methode
Fois plus, fois moins, à partir de $2$ kg.
:::

::: etape
$4 = 2 \times 2$ : $2 \times 5{,}60 = 11{,}20$ ; $1 = 2 \div 2$ : $5{,}60 \div 2 = 2{,}80$ ; $0{,}5 = 1 \div 2$ : $2{,}80 \div 2 = 1{,}40$.
:::

[IMAGE_1]

::: resultat
$4$ kg : $11{,}20$ € ; $1$ kg : $2{,}80$ € ; $0{,}5$ kg : $1{,}40$ €.
:::

::: attention Erreur fréquente
Pour $0{,}5$ kg, prendre la moitié du prix de $2$ kg au lieu de celui de $1$ kg.
:::

## Question 2 : Le prix au kilo

::: methode
Le prix au kilo est le prix de $1$ kg : c'est le coefficient.
:::

::: etape
$5{,}60 \div 2 = 2{,}80$ ; contrôle : $2 \times 2{,}80 = 5{,}60$.
:::

::: resultat
$2{,}80$ € le kilo : on multiplie la masse (en kg) par $2{,}80$.
:::

::: attention Erreur fréquente
Répondre $5{,}60$ € : c'est le prix de $2$ kg.
:::

## Question 3 : $7$ kg de deux façons

::: methode
Le coefficient, ou l'addition de colonnes ($7 = 4 + 2 + 1$).
:::

::: etape
$7 \times 2{,}80 = 19{,}60$ ; $11{,}20 + 5{,}60 + 2{,}80 = 19{,}60$.
:::

[IMAGE:tr3363_q3_corrige]

::: resultat
$7$ kg coûtent $19{,}60$ €.
:::

::: attention Erreur fréquente
Additionner les masses sans additionner les prix correspondants.
:::

## Question 4 : $2{,}5$ kg

::: methode
$2{,}5 = 2 + 0{,}5$ : addition de colonnes.
:::

::: etape
$5{,}60 + 1{,}40 = 7$ ; contrôle : $2{,}5 \times 2{,}80 = 7$.
:::

::: resultat
$2{,}5$ kg coûtent $7$ €.
:::

::: attention Erreur fréquente
Multiplier $2{,}5$ par le prix de $2$ kg au lieu du prix de $1$ kg.
:::

## Question 5 : Avec $28$ €

::: methode
Combien de fois $5{,}60$ € dans $28$ € ? Autant de fois $2$ kg.
:::

::: etape
$28 = 5 \times 5{,}60$, donc $5 \times 2 = 10$ ; ou $28 \div 2{,}80 = 10$.
:::

[IMAGE:tr3363_q5_corrige]

::: resultat
On peut acheter $10$ kg de clémentines.
:::

::: attention Erreur fréquente
Répondre $5$ : c'est le nombre de fois $2$ kg, pas la masse.
:::

::: retenir
Le prix au kilo est le coefficient de proportionnalité.
:::
"""

ETAPES[3356] = r"""
## Question 1 : Pour $2$ personnes

::: methode
$2$, c'est $3$ fois moins que $6$ : diviser chaque quantité par $3$.
:::

::: etape
$180 \div 3 = 60$ ; $3 \div 3 = 1$ ; $120 \div 3 = 40$ ; $90 \div 3 = 30$ ; $60 \div 3 = 20$.
:::

[IMAGE_2]

::: resultat
$60$ g de chocolat, $1$ œuf, $40$ g de sucre, $30$ g de beurre et $20$ g de farine.
:::

::: attention Erreur fréquente
Retirer $4$ à chaque quantité, parce que $6 - 4 = 2$.
:::

## Question 2 : Pour $4$ personnes

::: methode
$4$, c'est $2$ fois plus que $2$.
:::

::: etape
$2 \times 60 = 120$ ; $2 \times 1 = 2$ ; $2 \times 40 = 80$ ; $2 \times 30 = 60$ ; $2 \times 20 = 40$.
:::

::: resultat
$120$ g de chocolat, $2$ œufs, $80$ g de sucre, $60$ g de beurre et $40$ g de farine.
:::

::: attention Erreur fréquente
Oublier un ingrédient, souvent les œufs.
:::

## Question 3 : Pour $10$ personnes

::: methode
$10 = 6 + 4$ : additionner les deux recettes.
:::

::: etape
$180 + 120 = 300$ ; $3 + 2 = 5$ ; $120 + 80 = 200$ ; $90 + 60 = 150$ ; $60 + 40 = 100$.
:::

::: resultat
$300$ g de chocolat, $5$ œufs, $200$ g de sucre, $150$ g de beurre et $100$ g de farine.
:::

::: attention Erreur fréquente
Ajouter $4$ g à chaque quantité.
:::

## Question 4 : Avec $75$ g de beurre

::: methode
Revenir à l'unité : le beurre pour $1$ personne.
:::

::: etape
$90 \div 6 = 15$ g par personne ; $75 = 5 \times 15$.
:::

[IMAGE:tr3356_q4_corrige]

::: resultat
On peut préparer le gâteau pour $5$ personnes au maximum.
:::

::: attention Erreur fréquente
Répondre $6$ personnes : il manquerait $15$ g de beurre.
:::

## Question 5 : La durée de cuisson

::: methode
Se demander si la durée suit la même règle que les ingrédients.
:::

::: etape
$12 = 2 \times 6$, mais un gâteau plus gros ne cuit pas $2$ fois plus longtemps.
:::

::: resultat
Non : la durée de cuisson n'est pas proportionnelle au nombre de personnes.
:::

::: attention Erreur fréquente
Appliquer la proportionnalité à toutes les grandeurs d'une recette.
:::

::: retenir
Fois moins, fois plus ou addition : on choisit selon les nombres.
:::
"""

ETAPES[3364] = r"""
## Question 1 : L'échelle graphique

::: methode
Lire le segment gradué sous la carte.
:::

::: etape
Le segment mesure $1$ cm et porte l'indication « $500$ m ».
:::

::: resultat
$1$ cm sur la carte représente $500$ m dans la réalité.
:::

::: attention Erreur fréquente
Croire que $1$ cm représente $500$ cm.
:::

## Question 2 : Les trois parties du sentier

::: methode
Multiplier chaque longueur de la carte (en cm) par $500$ m.
:::

::: etape
$3 \times 500 = 1\,500$ ; $2{,}4 \times 500 = 1\,200$ ; $4{,}6 \times 500 = 2\,300$.
:::

[IMAGE_2]

::: resultat
$VC = 1\,500$ m ; $CL = 1\,200$ m ; $LR = 2\,300$ m.
:::

::: attention Erreur fréquente
Multiplier par $500$ et écrire le résultat en centimètres.
:::

## Question 3 : La longueur totale

::: methode
Additionner, puis convertir en kilomètres.
:::

::: etape
$1\,500 + 1\,200 + 2\,300 = 5\,000$ ; ou $3 + 2{,}4 + 4{,}6 = 10$ cm et $10 \times 500 = 5\,000$.
:::

::: resultat
Le sentier mesure $5\,000$ m, soit $5$ km.
:::

::: attention Erreur fréquente
Oublier de convertir en kilomètres : $1$ km vaut $1\,000$ m.
:::

## Question 4 : Du refuge au sommet

::: methode
Même unité, puis chercher combien de fois $500$ m.
:::

::: etape
$3{,}5$ km font $3\,500$ m ; $3\,500 \div 500 = 7$.
:::

[IMAGE:tr3364_q4_corrige]

::: resultat
Ce sentier mesure $7$ cm sur la carte.
:::

::: attention Erreur fréquente
Diviser $3{,}5$ par $500$ sans convertir les kilomètres.
:::

## Question 5 : L'échelle sous forme de fraction

::: methode
Les deux longueurs dans la même unité : en centimètres.
:::

::: etape
$500 \times 100 = 50\,000$ : $500$ m font $50\,000$ cm.
:::

[IMAGE:tr3364_q5_corrige]

::: resultat
$1$ cm représente $50\,000$ cm : l'échelle est $\dfrac{1}{50\,000}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{500}$ en mélangeant centimètres et mètres.
:::

::: retenir
De la carte à la réalité, on multiplie ; de la réalité à la carte, on divise.
:::
"""

ETAPES[3366] = r"""
## Question 1 : Ce que représente $1$ cm

::: methode
$\dfrac{1}{200}$ : $1$ cm sur le plan pour $200$ cm dans la réalité.
:::

::: etape
$1$ m vaut $100$ cm, donc $200 \div 100 = 2$.
:::

[IMAGE:tr3366_q1_corrige]

::: resultat
$1$ cm sur le plan représente $2$ m.
:::

::: attention Erreur fréquente
Lire $200$ m au lieu de $200$ cm.
:::

## Question 2 : Le jardin

::: methode
Multiplier les longueurs du plan (en cm) par $2$ m.
:::

::: etape
$9 \times 2 = 18$ ; $6 \times 2 = 12$.
:::

[IMAGE_2]

::: resultat
Le jardin mesure $18$ m sur $12$ m.
:::

::: attention Erreur fréquente
Multiplier par $200$ et écrire le résultat en mètres.
:::

## Question 3 : Le potager et le bassin

::: methode
Même calcul pour chaque longueur.
:::

::: etape
$3 \times 2 = 6$ ; $2 \times 2 = 4$ ; $1{,}5 \times 2 = 3$.
:::

::: resultat
Potager : $6$ m sur $4$ m ; bassin : $3$ m de diamètre.
:::

::: attention Erreur fréquente
Mesurer le rayon du bassin au lieu de son diamètre.
:::

## Question 4 : L'abri sur le plan

::: methode
De la réalité au plan : diviser par $2$.
:::

::: etape
$3 \div 2 = 1{,}5$ ; $2{,}4 \div 2 = 1{,}2$.
:::

::: resultat
L'abri mesure $1{,}5$ cm sur $1{,}2$ cm sur le plan.
:::

::: attention Erreur fréquente
Multiplier par $2$ au lieu de diviser.
:::

## Question 5 : Le grillage

::: methode
Le grillage fait le tour du jardin : c'est le périmètre du rectangle réel.
:::

::: etape
$18 + 12 + 18 + 12 = 60$ ; ou $2 \times (18 + 12) = 60$.
:::

[IMAGE:tr3366_q5_corrige]

::: resultat
Malik doit acheter $60$ m de grillage.
:::

::: attention Erreur fréquente
Calculer le périmètre sur le plan ($30$ cm) et oublier de le convertir.
:::

::: retenir
Échelle $\dfrac{1}{200}$ : on multiplie par $200$, les deux longueurs dans la même unité.
:::
"""

ETAPES[3376] = r"""
## Question 1 : Le prix d'un kilogramme

::: methode
Ramener chaque prix à $1$ kg.
:::

::: etape
$500$ g : $2 \times 1{,}30 = 2{,}60$ ; $2$ kg : $4{,}80 \div 2 = 2{,}40$ ; vrac : $2{,}50$.
:::

[IMAGE:tr3376_q1_corrige]

::: resultat
$2{,}60$ € ; $2{,}40$ € ; $2{,}50$ € le kilogramme.
:::

::: attention Erreur fréquente
Comparer les prix affichés sans tenir compte des masses.
:::

## Question 2 : La plus avantageuse

::: methode
Comparer les prix au kilo.
:::

::: etape
$2{,}40 \lt 2{,}50 \lt 2{,}60$.
:::

::: resultat
Le paquet de $2$ kg est le plus avantageux.
:::

::: attention Erreur fréquente
Choisir le paquet de $500$ g parce que son prix affiché est le plus petit.
:::

## Question 3 : Proportionnel ou non ?

::: methode
Tester : $2$ kg, c'est $4$ fois $500$ g.
:::

::: etape
$4 \times 1{,}30 = 5{,}20$ et $5{,}20 \neq 4{,}80$. En vrac, on paie toujours $2{,}50$ € le kilo.
:::

[IMAGE:tr3376_q3_corrige]

::: resultat
Paquets : non ; vrac : oui.
:::

::: attention Erreur fréquente
Croire qu'un même produit a toujours un prix proportionnel à sa masse.
:::

## Question 4 : Les achats d'Emma

::: methode
Calculer chaque achat de $3$ kg, puis comparer.
:::

::: etape
a) $3 \times 2{,}50 = 7{,}50$ ; b) $6 \times 1{,}30 = 7{,}80$ ; c) $4{,}80 + 2 \times 1{,}30 = 7{,}40$ ; d) $4{,}80 + 2{,}50 = 7{,}30$.
:::

[IMAGE_2]

::: resultat
L'achat d) est le moins cher : $7{,}30$ €.
:::

::: attention Erreur fréquente
Oublier de vérifier que chaque achat fait bien $3$ kg.
:::

::: retenir
Pour comparer des prix, on les ramène à la même quantité (le kilo).
:::
"""

ETAPES[3369] = r"""
## Question 1 : $30$ min, $45$ min, $1$ h

::: methode
Fois plus : $30$, $45$ et $60$ sont $2$, $3$ et $4$ fois $15$.
:::

::: etape
$2 \times 4 = 8$ ; $3 \times 4 = 12$ ; $4 \times 4 = 16$.
:::

[IMAGE_1]

::: resultat
$8$ km en $30$ min ; $12$ km en $45$ min ; $16$ km en $1$ h.
:::

::: attention Erreur fréquente
Ajouter $15$ aux kilomètres en même temps qu'aux minutes.
:::

## Question 2 : Kilomètres par heure

::: methode
Chercher la distance parcourue en $1$ h.
:::

::: etape
En $60$ min, elle parcourt $16$ km (question 1).
:::

::: resultat
Inès roule à $16$ kilomètres par heure ($16$ km/h).
:::

::: attention Erreur fréquente
Répondre $4$ : c'est la distance en $15$ min.
:::

## Question 3 : $1$ h $30$ min

::: methode
Addition : $1$ h $30$ min, c'est $1$ h plus $30$ min.
:::

::: etape
$16 + 8 = 24$.
:::

::: resultat
En $1$ h $30$ min, elle parcourt $24$ km.
:::

::: attention Erreur fréquente
Lire $1$ h $30$ comme $1{,}30$ h.
:::

## Question 4 : Durée pour $20$ km

::: methode
$20 = 16 + 4$ : additionner les durées correspondantes.
:::

::: etape
$60 + 15 = 75$ min.
:::

[IMAGE:tr3369_q4_corrige]

::: resultat
Il lui faut $75$ min, soit $1$ h $15$ min.
:::

::: attention Erreur fréquente
Répondre $5$ min : $20$ km, c'est $5$ fois $4$ km, donc $5$ fois $15$ min.
:::

## Question 5 : La boucle de $28$ km

::: methode
$28 = 16 + 12$ : $1$ h de route plus $45$ min.
:::

::: etape
$9$ h $40$ plus $1$ h : $10$ h $40$ ; plus $45$ min : $11$ h $25$.
:::

[IMAGE:tr3369_q5_corrige]

::: resultat
Elle rentre à $11$ h $25$.
:::

::: attention Erreur fréquente
Ajouter $1{,}45$ h comme un nombre décimal.
:::

## Question 6 : Avec une pause

::: methode
Pendant la pause, la durée augmente mais pas la distance.
:::

::: etape
La distance reste $28$ km ; $11$ h $25$ plus $20$ min : $11$ h $45$.
:::

[IMAGE:tr3369_q6_corrige]

::: resultat
Non, ce n'est plus proportionnel ; elle rentre à $11$ h $45$.
:::

::: attention Erreur fréquente
Recalculer la distance à partir de la durée totale, pause comprise.
:::

::: retenir
Une pause casse la proportionnalité entre la durée et la distance.
:::
"""

ETAPES[3375] = r"""
## Question 1 : Les quantités pour $48$ verres

::: methode
$48 = 6 \times 8$ : tout multiplier par $6$.
:::

::: etape
$6 \times 6 = 36$ ; $6 \times 120 = 720$ ; $6 \times 1{,}5 = 9$.
:::

[IMAGE:tr3375_q1_corrige]

::: resultat
$36$ citrons, $720$ g de sucre et $9$ L d'eau.
:::

::: attention Erreur fréquente
Ajouter $40$ à chaque quantité, parce que $48 - 8 = 40$.
:::

## Question 2 : Le prix des ingrédients

::: methode
Citrons par filets de $4$ ; sucre au kilo ($720$ g font $0{,}72$ kg).
:::

::: etape
$36 \div 4 = 9$ filets ; $9 \times 1{,}80 = 16{,}20$ ; $0{,}72 \times 1{,}50 = 1{,}08$ ; $16{,}20 + 1{,}08 = 17{,}28$.
:::

[IMAGE:tr3375_q2_corrige]

::: resultat
Citrons : $16{,}20$ € ; sucre : $1{,}08$ € ; total : $17{,}28$ €.
:::

::: attention Erreur fréquente
Multiplier $720$ par $1{,}50$ sans convertir les grammes en kilogrammes.
:::

## Question 3 : Le bénéfice pour $48$ verres

::: methode
Bénéfice : ventes moins dépenses (ingrédients et location).
:::

::: etape
$48 \times 0{,}60 = 28{,}80$ ; $28{,}80 - 17{,}28 - 5 = 6{,}52$.
:::

::: resultat
Le bénéfice est de $6{,}52$ €.
:::

::: attention Erreur fréquente
Oublier les $5$ € de location.
:::

## Question 4 : Deux fois plus de verres

::: methode
Tout recalculer : la location ne double pas.
:::

::: etape
$96 \times 0{,}60 = 57{,}60$ ; $2 \times 17{,}28 = 34{,}56$ ; $57{,}60 - 34{,}56 - 5 = 18{,}04$. Or $2 \times 6{,}52 = 13{,}04$.
:::

[IMAGE:tr3375_q4_corrige]

::: resultat
$18{,}04$ € pour $96$ verres, et non $13{,}04$ € : Lucas a tort.
:::

::: attention Erreur fréquente
Doubler aussi la location, qui est une somme fixe.
:::

## Question 5 : Le plan de la cour

::: methode
$1$ cm représente $4$ m : multiplier pour la réalité, diviser pour le plan.
:::

::: etape
$6{,}5 \times 4 = 26$ ; $3 \div 4 = 0{,}75$ ; $2 \div 4 = 0{,}5$.
:::

[IMAGE_3]

::: resultat
a) Le stand est à $26$ m du portail. b) Sur le plan, il mesure $0{,}75$ cm sur $0{,}5$ cm.
:::

::: attention Erreur fréquente
Multiplier $3$ m par $4$ pour aller sur le plan.
:::

::: retenir
Une somme fixe (la location) empêche le bénéfice d'être proportionnel.
:::
"""

ALT = {
    "cours_cinema": "Barres : 10 places pour 72 €, 5 places pour 36 €, 15 places pour 72 € + 36 € = 108 €.",
    "cours_marcheur": "Double droite graduée : 30 min, 1 h, 1 h 30, 2 h, 2 h 30 correspondent à 2,5 ; 5 ; 7,5 ; 10 ; 12,5 km.",
    "cours_echelle_sens": "Tableau plan (cm) et réalité (m) : 1 cm pour 20 m, 6 cm pour 120 m, 2,5 cm pour 50 m ; on multiplie par 20.",
    "cours_pommes": "Tableau masse (kg) et prix (€) : 1, 2, 3, 5 kg coûtent 2,40 ; 4,80 ; 7,20 ; 12 € ; on multiplie par 2,40.",
    "tr3357_enonce": "Trois cartes : tomates à 3,20 € le kilogramme ; taxi à 4 € au départ puis 2 € par km ; Lina mesure 1 m à 4 ans et 1,28 m à 8 ans.",
    "tr3359_enonce": "Quatre croissants et une étiquette : 4 croissants pour 3,60 €.",
    "tr3362_enonce": "Cinq classeurs et une étiquette : 5 classeurs pour 13,50 €.",
    "tr3363_enonce": "Une balance affiche 2 kg de clémentines ; étiquette : 2 kg pour 5,60 €.",
    "tr3369_enonce": "Double droite graduée : 15 min pour 4 km ; distances à trouver pour 30, 45 et 60 min.",
    "tr3357_q1_corrige": "Tableau masse et prix : 1, 2, 4 kg coûtent 3,20 ; 6,40 ; 12,80 € ; on multiplie par 3,20.",
    "tr3357_q2_corrige": "Barres du taxi : 1 km coûte 4 € + 2 € = 6 €, 2 km coûtent 4 € + 2 € + 2 € = 8 €, pas 12 €.",
    "tr3357_q3_corrige": "Tableau âge et taille : l'âge passe de 4 à 8 ans (× 2), la taille de 1 m à 1,28 m seulement.",
    "tr3359_q4_corrige": "Barre de 9 € : 7,20 € pour 8 croissants et 1,80 € pour 2 croissants, soit 10 croissants.",
    "tr3359_q5_corrige": "Deux barres : 3,60 € + 2 € = 5,60 € est faux ; 3,60 € + 1,80 € = 5,40 € est juste pour 6 croissants.",
    "tr3362_q1_corrige": "Barre de 13,50 € partagée en 5 parts de 2,70 € : un classeur coûte 2,70 €.",
    "tr3362_q4_corrige": "Barre de 30 € : 11 classeurs à 2,70 € font 29,70 € et il reste 0,30 €.",
    "tr3363_q3_corrige": "Barre de 7 kg = 4 kg + 2 kg + 1 kg, qui coûtent 11,20 € + 5,60 € + 2,80 € = 19,60 €.",
    "tr3363_q5_corrige": "Barre de 28 € : 5 fois 5,60 €, donc 5 fois 2 kg, soit 10 kg.",
    "tr3356_q4_corrige": "90 g de beurre en 6 parts de 15 g ; 75 g font 5 parts de 15 g : 5 personnes.",
    "tr3364_q4_corrige": "Échelle graphique de 7 cm, chaque centimètre valant 500 m : 3 500 m = 7 × 500 m.",
    "tr3364_q5_corrige": "500 m multipliés par 100 donnent 50 000 cm ; échelle 1/50 000.",
    "tr3366_q1_corrige": "1 cm sur le plan, multiplié par 200, donne 200 cm, soit 2 m en réalité.",
    "tr3366_q5_corrige": "Rectangle de 18 m sur 12 m, contour en vert : 2 × (18 + 12) = 60 m de grillage.",
    "tr3376_q1_corrige": "Barres des prix au kilo : 2,60 € en paquets de 500 g, 2,40 € en paquet de 2 kg (le moins cher), 2,50 € en vrac.",
    "tr3376_q3_corrige": "Tableau masse et prix des paquets : 4 fois 500 g, mais 4 × 1,30 = 5,20 € et non 4,80 €.",
    "tr3369_q4_corrige": "Double droite graduée : 15, 30, 45, 60, 75 min pour 4, 8, 12, 16, 20 km ; 20 km en 75 min.",
    "tr3369_q5_corrige": "Frise : 9 h 40, 16 km en 1 h jusqu'à 10 h 40, puis 12 km en 45 min jusqu'à 11 h 25.",
    "tr3369_q6_corrige": "Frise : 28 km en 1 h 45 min de 9 h 40 à 11 h 25, puis 20 min de pause jusqu'à 11 h 45.",
    "tr3375_q1_corrige": "Tableau : 8 verres puis 48 verres (× 6) ; citrons 6 puis 36, sucre 120 g puis 720 g, eau 1,5 L puis 9 L.",
    "tr3375_q2_corrige": "Neuf filets à 1,80 € font 16,20 € ; sucre 1,08 € ; total 17,28 €.",
    "tr3375_q4_corrige": "Barres des bénéfices : 6,52 € pour 48 verres, 18,04 € pour 96 verres, et 2 × 6,52 = 13,04 €.",
}
