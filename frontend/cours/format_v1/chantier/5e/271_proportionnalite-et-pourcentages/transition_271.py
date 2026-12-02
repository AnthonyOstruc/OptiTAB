# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 271 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_271_origine recalcule toute égalité numérique écrite entre $ (au moins
# 120 en tout) : les calculs restent écrits en égalités vraies ; pas de « ratio » ni de « produit en croix ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {2917: "en2917", 2915: "en2915", 2927: "en2927"}

ETAPES = {}

ETAPES[2920] = r"""
## Question 1 : Quel tableau est un tableau de proportionnalité ?

::: methode
Dans chaque colonne, on calcule bas $\div$ haut : s'ils sont tous égaux, c'est un tableau de proportionnalité.
:::

::: etape
A : $\dfrac{5}{2} = \dfrac{10}{4} = \dfrac{12{,}5}{5} = 2{,}5$. B : $\dfrac{5}{1} = 5$ mais $\dfrac{8}{2} = 4$.
:::

[IMAGE:tr2920_q1]

::: resultat
Seul le tableau A est un tableau de proportionnalité (quotients tous égaux à $2{,}5$).
:::

::: attention Erreur fréquente
Conclure après avoir regardé une seule colonne.
:::

## Question 2 : Utiliser le tableau A

::: methode
On multiplie la masse par le coefficient ; dans l'autre sens, on divise.
:::

::: etape
$3 \times 2{,}5 = 7{,}5$ ; $7 \times 2{,}5 = 17{,}5$ ; $20 \div 2{,}5 = 8$.
:::

::: resultat
a) $2{,}5$ ; b) $7{,}50$ € et $17{,}50$ € ; c) $8$ kg.
:::

::: attention Erreur fréquente
Multiplier $20$ par $2{,}5$ au lieu de diviser.
:::

## Question 3 : Le tarif de la livraison

::: methode
Le prix monte de $3$ € par kg ; le montant fixe est ce qui reste pour $1$ kg.
:::

::: etape
$8 - 5 = 3$ ; $5 - 3 = 2$ ; pour $10$ kg : $2 + 3 \times 10 = 32$.
:::

[IMAGE:tr2920_q3]

::: resultat
a) $2$ € fixes puis $3$ € par kg ; b) $32$ €, ce n'est pas le double de $17$ €.
:::

::: attention Erreur fréquente
Doubler le prix de $5$ kg : $2 \times 17 = 34$.
:::

## Question 4 : Lire le graphique

::: methode
Situation de proportionnalité : points alignés avec l'origine.
:::

::: etape
Les points de A sont sur une droite qui passe par l'origine ; ceux de B sur une droite qui coupe l'axe à $2$.
:::

[IMAGE_2]

::: resultat
Les points du tableau A.
:::

::: attention Erreur fréquente
Croire que des points alignés suffisent, même si la droite ne passe pas par l'origine.
:::

::: retenir
Proportionnalité : quotients égaux dans le tableau ; points alignés avec l'origine.
:::
"""

ETAPES[2921] = r"""
## Question 1 : Farine pour une personne, puis pour 6 personnes

::: methode
On passe par l'unité : on divise par $4$, puis on multiplie par $6$.
:::

::: etape
$250 \div 4 = 62{,}5$ ; $62{,}5 \times 6 = 375$.
:::

::: resultat
$62{,}5$ g ; $375$ g pour $6$ personnes.
:::

::: attention Erreur fréquente
Ajouter $2$ g pour $2$ personnes de plus : on multiplie, on n'ajoute pas.
:::

## Question 2 : Les quantités pour 8 personnes

::: methode
$8$ personnes, c'est $2 \times 4$ : on double chaque quantité.
:::

::: etape
$2 \times 250 = 500$ ; $2 \times 3 = 6$ ; $2 \times 50 = 100$ ; $2 \times 40 = 80$.
:::

::: resultat
$500$ g de farine, $6$ œufs, $100$ cl de lait, $80$ g de beurre.
:::

::: attention Erreur fréquente
Doubler seulement la farine.
:::

## Question 3 : Les quantités pour 12 personnes

::: methode
$12 = 4 + 8$ : on additionne les colonnes.
:::

::: etape
$250 + 500 = 750$ ; $50 + 100 = 150$.
:::

[IMAGE:tr2921_q3]

::: resultat
$750$ g de farine et $150$ cl de lait.
:::

::: attention Erreur fréquente
Ajouter $8$ à chaque quantité.
:::

## Question 4 : Le coefficient de proportionnalité

::: methode
Le coefficient est la masse de farine pour une personne.
:::

::: etape
$62{,}5 \times 10 = 625$.
:::

[IMAGE_2]

::: resultat
Coefficient $62{,}5$ ; $625$ g pour $10$ personnes.
:::

::: attention Erreur fréquente
Prendre $250$ comme coefficient.
:::

## Question 5 : Avec 1 kg de farine

::: methode
$1$ kg $= 1\,000$ g ; on divise par la masse pour une personne.
:::

::: etape
$1\,000 \div 62{,}5 = 16$.
:::

[IMAGE:tr2921_q5]

::: resultat
$16$ personnes.
:::

::: attention Erreur fréquente
Oublier de convertir : calculer $1 \div 62{,}5$.
:::

::: retenir
On peut multiplier une colonne par un nombre ou additionner deux colonnes.
:::
"""

ETAPES[2917] = r"""
## Question 1 : La fraction des basketteurs

::: methode
Proportion : partie $\div$ total, puis on simplifie.
:::

::: etape
$\dfrac{14}{40} = \dfrac{14 \div 2}{40 \div 2} = \dfrac{7}{20}$.
:::

::: resultat
$\dfrac{14}{40} = \dfrac{7}{20}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{40}{14}$ : le total va au dénominateur.
:::

## Question 2 : Le pourcentage

::: methode
On écrit la fraction avec le dénominateur $100$.
:::

::: etape
$\dfrac{7}{20} = \dfrac{7 \times 5}{20 \times 5} = \dfrac{35}{100}$.
:::

[IMAGE:tr2917_q2]

::: resultat
$35\,\%$.
:::

::: attention Erreur fréquente
Répondre $14\,\%$ : $14$ est un effectif, pas un pourcentage.
:::

## Question 3 : Les autres adhérents

::: methode
On soustrait ; les pourcentages se complètent à $100\,\%$.
:::

::: etape
$40 - 14 = 26$ ; $100 - 35 = 65$.
:::

::: resultat
$26$ adhérents, soit $65\,\%$.
:::

::: attention Erreur fréquente
Répondre $26\,\%$ en confondant effectif et pourcentage.
:::

## Question 4 : Appliquer un pourcentage

::: methode
$p\,\%$ d'une quantité : on la multiplie par $\dfrac{p}{100}$.
:::

::: etape
$40 \times \dfrac{30}{100} = 12$ ; $40 \times \dfrac{25}{100} = 10$.
:::

[IMAGE_1]

::: resultat
a) $12$ adhérents ; b) $10$ adhérents.
:::

::: attention Erreur fréquente
Prendre $30$ adhérents pour $30\,\%$.
:::

::: retenir
Proportion : partie $\div$ total ; $p\,\%$ d'une quantité, c'est la quantité $\times \dfrac{p}{100}$.
:::
"""

ETAPES[2915] = r"""
## Question 1 : Prix de 20 L et de 5 L

::: methode
$20 = 2 \times 10$ et $5 = 10 \div 2$ : on fait la même chose sur les prix.
:::

::: etape
$2 \times 18 = 36$ ; $18 \div 2 = 9$.
:::

::: resultat
$36$ € et $9$ €.
:::

::: attention Erreur fréquente
Ajouter $10$ € pour $10$ L de plus.
:::

## Question 2 : Prix de 25 L

::: methode
$25 = 20 + 5$ : on additionne les prix.
:::

::: etape
$36 + 9 = 45$.
:::

[IMAGE_1]

::: resultat
$45$ €.
:::

::: attention Erreur fréquente
Calculer $18 + 25$.
:::

## Question 3 : Prix d'un litre

::: methode
On divise le prix de $10$ L par $10$.
:::

::: etape
$18 \div 10 = 1{,}8$.
:::

[IMAGE:tr2915_q3]

::: resultat
$1{,}80$ € : c'est le coefficient de proportionnalité.
:::

::: attention Erreur fréquente
Diviser $10$ par $18$.
:::

## Question 4 : Prix de 42 L

::: methode
Volume $\times$ coefficient.
:::

::: etape
$42 \times 1{,}8 = 75{,}6$.
:::

::: resultat
$75{,}60$ €.
:::

::: attention Erreur fréquente
Multiplier $42$ par $18$ : c'est le prix de $10$ L, pas d'un litre.
:::

## Question 5 : Volume pour 54 €

::: methode
$54 = 3 \times 18$ : le volume est multiplié par $3$.
:::

::: etape
$54 \div 18 = 3$ ; $3 \times 10 = 30$.
:::

[IMAGE:tr2915_q5]

::: resultat
$30$ L.
:::

::: attention Erreur fréquente
Multiplier $54$ par $1{,}8$ au lieu de diviser.
:::

## Question 6 : L'affirmation de Tom

::: methode
On additionne deux colonnes ; on n'ajoute pas un même nombre aux deux lignes.
:::

::: etape
$15 = 10 + 5$, donc $18 + 9 = 27$.
:::

[IMAGE_2]

::: resultat
Non : $15$ L coûtent $18 + 9 = 27$ €.
:::

::: attention Erreur fréquente
Ajouter $5$ € pour $5$ L.
:::

::: retenir
Multiplier une colonne ou additionner deux colonnes, jamais ajouter un même nombre.
:::
"""

ETAPES[2927] = r"""
## Question 1 : Calcul mental

::: methode
$10\,\%$ : le dixième ; $5\,\%$ : la moitié de $10\,\%$ ; $50\,\%$ : la moitié ; $25\,\%$ : le quart.
:::

::: etape
$80 \div 10 = 8$ ; $8 \div 2 = 4$ ; $80 \div 4 = 20$ ; $3 \times 20 = 60$.
:::

[IMAGE:tr2927_q1]

::: resultat
$8$ € ; $4$ € ; $40$ € ; $20$ € ; $60$ €.
:::

::: attention Erreur fréquente
Confondre $5\,\%$ et la moitié.
:::

## Question 2 : Le blouson soldé

::: methode
On calcule la remise, puis on la soustrait.
:::

::: etape
$80 \times \dfrac{30}{100} = 24$ ; $80 - 24 = 56$.
:::

[IMAGE_1]

::: resultat
Remise de $24$ € ; prix payé $56$ €.
:::

::: attention Erreur fréquente
Confondre la remise ($24$ €) et le prix payé.
:::

## Question 3 : L'abonnement augmenté

::: methode
On calcule l'augmentation, puis on l'ajoute.
:::

::: etape
$50 \times \dfrac{12}{100} = 6$ ; $50 + 6 = 56$.
:::

::: resultat
Augmentation de $6$ € ; nouveau prix $56$ €.
:::

::: attention Erreur fréquente
Ajouter $12$ € au lieu de $12\,\%$.
:::

## Question 4 : L'affirmation de Lina

::: methode
La baisse se calcule sur le nouveau prix, $56$ €.
:::

::: etape
$56 \times \dfrac{12}{100} = 6{,}72$ ; $56 - 6{,}72 = 49{,}28$.
:::

[IMAGE_2]

::: resultat
Non : $56 - 6{,}72 = 49{,}28$ €.
:::

::: attention Erreur fréquente
Calculer la baisse sur $50$ € au lieu de $56$ €.
:::

::: retenir
Un pourcentage se calcule toujours sur une quantité de référence précise.
:::
"""

ETAPES[2924] = r"""
## Question 1 : Le sens de l'échelle

::: methode
Échelle $\dfrac{1}{50}$ : $1$ sur le plan pour $50$ en réalité, dans la même unité.
:::

::: etape
Les longueurs réelles sont $50$ fois plus grandes que sur le plan.
:::

::: resultat
$1$ cm sur le plan représente $50$ cm en réalité.
:::

::: attention Erreur fréquente
Lire $1$ cm pour $50$ m.
:::

## Question 2 : Les dimensions de la chambre

::: methode
Longueur réelle : longueur sur le plan $\times 50$.
:::

::: etape
$8 \times 50 = 400$ ; $6 \times 50 = 300$.
:::

[IMAGE_2]

::: resultat
$4$ m sur $3$ m.
:::

::: attention Erreur fréquente
Oublier de convertir les centimètres en mètres.
:::

## Question 3 : Les dimensions du lit

::: methode
Même méthode : on multiplie par $50$.
:::

::: etape
$4 \times 50 = 200$ ; $1{,}8 \times 50 = 90$.
:::

[IMAGE:tr2924_q3]

::: resultat
$2$ m sur $90$ cm.
:::

::: attention Erreur fréquente
Multiplier par $5$ au lieu de $50$.
:::

## Question 4 : Le bureau sur le plan

::: methode
Du réel au plan : on divise par $50$, dans la même unité.
:::

::: etape
$1{,}20$ m, c'est $120$ cm ; $120 \div 50 = 2{,}4$.
:::

::: resultat
$2{,}4$ cm.
:::

::: attention Erreur fréquente
Diviser $1{,}20$ par $50$ sans convertir.
:::

## Question 5 : L'échelle du plan de l'architecte

::: methode
Même unité, puis on cherche ce que représente $1$ cm.
:::

::: etape
$4$ m, c'est $400$ cm ; $400 \div 5 = 80$.
:::

[IMAGE:tr2924_q5]

::: resultat
$\dfrac{1}{80}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{5}{4}$ sans convertir.
:::

::: retenir
Échelle : longueur sur le plan $\div$ longueur réelle, dans la même unité.
:::
"""

ETAPES[2934] = r"""
## Question 1 : Le prix d'un cahier

::: methode
Prix d'un lot $\div$ nombre de cahiers du lot.
:::

::: etape
$4{,}5 \div 3 = 1{,}5$ ; $7 \div 5 = 1{,}4$.
:::

::: resultat
$1{,}50$ € au magasin A, $1{,}40$ € au magasin B : B est le moins cher à l'unité.
:::

::: attention Erreur fréquente
Comparer directement les prix des lots ($4{,}50$ € et $7$ €).
:::

## Question 2 : La dépense pour 30 cahiers

::: methode
Nombre de cahiers $\times$ prix d'un cahier.
:::

::: etape
$30 \times 1{,}5 = 45$ ; $30 \times 1{,}4 = 42$.
:::

::: resultat
$45$ € au magasin A, $42$ € au magasin B.
:::

::: attention Erreur fréquente
Multiplier le prix d'un lot par $30$.
:::

## Question 3 : Avec la remise de 10 %

::: methode
$10\,\%$ de $45$ €, puis on soustrait.
:::

::: etape
$45 \times \dfrac{10}{100} = 4{,}5$ ; $45 - 4{,}5 = 40{,}5$ ; $42 - 40{,}5 = 1{,}5$.
:::

[IMAGE_2]

::: resultat
Le magasin A : $40{,}50$ €, économie de $1{,}50$ €.
:::

::: attention Erreur fréquente
Appliquer la remise au magasin B.
:::

## Question 4 : Avec 20 €

::: methode
On achète des lots entiers sans dépasser $20$ €.
:::

::: etape
A : $4 \times 4{,}5 = 18$, soit $4 \times 3 = 12$ cahiers. B : $2 \times 7 = 14$, et $3 \times 7 = 21$ dépasse.
:::

[IMAGE:tr2934_q4]

::: resultat
Au magasin A : $12$ cahiers, contre $10$.
:::

::: attention Erreur fréquente
Diviser $20$ par le prix d'un cahier : on n'achète que des lots entiers.
:::

::: retenir
Pour comparer des prix, on ramène à l'unité.
:::
"""

ETAPES[2918] = r"""
## Question 1 : Ce que représente 1 cm

::: methode
$1$ cm représente $25\,000$ cm ; on convertit en mètres.
:::

::: etape
$25\,000 \div 100 = 250$.
:::

::: resultat
$250$ m.
:::

::: attention Erreur fréquente
Répondre $25\,000$ m sans convertir.
:::

## Question 2 : La longueur de la boucle

::: methode
Longueur sur la carte $\times 250$ m.
:::

::: etape
$4 \times 250 = 1\,000$ ; $6{,}4 \times 250 = 1\,600$ ; $5{,}6 \times 250 = 1\,400$.
:::

[IMAGE_2]

::: resultat
$1$ km ; $1{,}6$ km ; $1{,}4$ km ; boucle de $4$ km.
:::

::: attention Erreur fréquente
Oublier de convertir les mètres en kilomètres.
:::

## Question 3 : La durée de la marche

::: methode
$3$ km en $60$ min, donc $1$ km en $20$ min.
:::

::: etape
$60 \div 3 = 20$ ; $4 \times 20 = 80$.
:::

[IMAGE:tr2918_q3]

::: resultat
$1$ h $20$ min.
:::

::: attention Erreur fréquente
Écrire $1{,}20$ h pour $1$ h $20$ min.
:::

## Question 4 : L'heure de retour

::: methode
On ajoute la marche et la pause à l'heure de départ.
:::

::: etape
$80 + 30 = 110$ min, soit $1$ h $50$ min ; $9$ h $45$ min plus $1$ h $50$ min donne $11$ h $35$ min.
:::

[IMAGE:tr2918_q4]

::: resultat
$11$ h $35$ min.
:::

::: attention Erreur fréquente
Oublier la pause de $30$ min.
:::

## Question 5 : 2 km sur la carte

::: methode
Du réel à la carte : on divise par $250$ m.
:::

::: etape
$2\,000 \div 250 = 8$.
:::

::: resultat
$8$ cm.
:::

::: attention Erreur fréquente
Diviser $2$ par $250$ sans convertir.
:::

::: retenir
Sur une carte, les longueurs sont proportionnelles aux longueurs réelles.
:::
"""

ETAPES[2935] = r"""
## Question 1 : La masse de fruits

::: methode
On passe par l'unité : on divise par $8$, puis on multiplie par $20$.
:::

::: etape
$600 \div 8 = 75$ ; $75 \times 20 = 1\,500$.
:::

[IMAGE_1]

::: resultat
$75$ g ; $1\,500$ g ($1{,}5$ kg).
:::

::: attention Erreur fréquente
Multiplier $600$ par $20$.
:::

## Question 2 : Les sachets et leur prix

::: methode
Sachets de $500$ g ; prix au kilogramme.
:::

::: etape
$1\,500 \div 500 = 3$ ; $1{,}5 \times 4{,}8 = 7{,}2$.
:::

[IMAGE:tr2935_q2]

::: resultat
$3$ sachets, $7{,}20$ €.
:::

::: attention Erreur fréquente
Multiplier $1\,500$ par $4{,}80$ sans convertir en kilogrammes.
:::

## Question 3 : La part de chaque élève

::: methode
$25\,\%$, c'est le quart ; le reste est partagé entre $20$ élèves.
:::

::: etape
$7{,}2 \div 4 = 1{,}8$ ; $7{,}2 - 1{,}8 = 5{,}4$ ; $5{,}4 \div 20 = 0{,}27$.
:::

[IMAGE:tr2935_q3]

::: resultat
$0{,}27$ € par élève (le foyer paie $1{,}80$ €).
:::

::: attention Erreur fréquente
Partager $7{,}20$ € entre $20$ élèves sans retirer la part du foyer.
:::

## Question 4 : Avec 80 % des élèves

::: methode
$80\,\%$ de $20$, puis la masse de fruits.
:::

::: etape
$20 \times \dfrac{80}{100} = 16$ ; $16 \times 75 = 1\,200$ ; $2 \times 500 = 1\,000$.
:::

::: resultat
Non : $16$ élèves, $1\,200$ g, il faut $3$ sachets.
:::

::: attention Erreur fréquente
Croire que $2$ sachets suffisent parce qu'il y a moins d'élèves.
:::

::: retenir
Un nombre de sachets s'arrondit à l'entier supérieur.
:::
"""

ETAPES[2931] = r"""
## Question 1 : Les proportions dans chaque classe

::: methode
Partie $\div$ effectif, on simplifie, puis on écrit sur $100$.
:::

::: etape
$\dfrac{18}{24} = \dfrac{3}{4} = \dfrac{75}{100}$ ; $\dfrac{21}{30} = \dfrac{7}{10} = \dfrac{70}{100}$.
:::

[IMAGE_1]

::: resultat
5e A : $\dfrac{3}{4}$, soit $75\,\%$ ; 5e B : $\dfrac{7}{10}$, soit $70\,\%$.
:::

::: attention Erreur fréquente
Diviser l'effectif par le nombre d'élèves qui déjeunent.
:::

## Question 2 : L'affirmation de Rayan

::: methode
On compare des proportions, pas des effectifs.
:::

::: etape
$75\,\%$ en 5e A contre $70\,\%$ en 5e B.
:::

::: resultat
Non : la proportion est plus grande en 5e A ($75\,\% > 70\,\%$).
:::

::: attention Erreur fréquente
Comparer $21$ et $18$ alors que les classes n'ont pas le même effectif.
:::

## Question 3 : Une situation de proportionnalité ?

::: methode
On compare les quotients des deux lignes du tableau.
:::

::: etape
$\dfrac{18}{24} = 0{,}75$ et $\dfrac{21}{30} = 0{,}7$.
:::

::: resultat
Non : $\dfrac{18}{24} \neq \dfrac{21}{30}$.
:::

::: attention Erreur fréquente
Conclure « oui » parce que les deux nombres augmentent ensemble.
:::

## Question 4 : Sur tout le niveau

::: methode
$72\,\%$ de $150$ : $150 \times \dfrac{72}{100}$.
:::

::: etape
$150 \times \dfrac{72}{100} = 108$ ; $150 - 108 = 42$.
:::

[IMAGE:tr2931_q4]

::: resultat
$108$ élèves déjeunent ; $42$ ne déjeunent pas.
:::

::: attention Erreur fréquente
Répondre $72$ élèves.
:::

## Question 5 : Le prix des petits déjeuners offerts

::: methode
Nombre d'élèves $\times 1{,}50$ €, puis remise de $20\,\%$.
:::

::: etape
$42 \times 1{,}5 = 63$ ; $63 \times \dfrac{20}{100} = 12{,}6$ ; $63 - 12{,}6 = 50{,}4$.
:::

[IMAGE:tr2931_q5]

::: resultat
$63$ € avant remise ; $50{,}40$ € après la remise de $20\,\%$.
:::

::: attention Erreur fréquente
Retirer $20$ € au lieu de $20\,\%$.
:::

::: retenir
Pour comparer deux groupes de tailles différentes, on compare des pourcentages.
:::
"""

ALT = {
    "en2917": "40 points : 14 orange (basket) et 26 bleus.",
    "en2915": "Affichage de la pompe : gazole, 10 L pour 18 €.",
    "en2927": "Étiquettes : blouson à 80 € soldé à −30 % ; abonnement à 50 € en hausse de 12 %.",
    "tr2920_q1": "Tableau des quotients : A toujours 2,5 (proportionnel) ; B et C, quotients différents.",
    "tr2920_q3": "Barres : 2 € fixes puis 3 € par kg ; 5 kg = 17 €, 10 kg = 32 €, et non 34 €.",
    "tr2921_q3": "Tableau : 4, 8, 12 personnes pour 250, 500, 750 g de farine.",
    "tr2921_q5": "Tableau : 1 personne pour 62,5 g, 16 personnes pour 1 000 g.",
    "tr2917_q2": "Barre de 20 cases de 2 adhérents : 7 cases vertes, 14 basketteurs = 35 %.",
    "tr2915_q3": "Tableau : 10 L pour 18 €, 1 L pour 1,80 €.",
    "tr2915_q5": "Tableau : 10 L pour 18 €, 30 L pour 54 € (× 3).",
    "tr2927_q1": "Tableau des pourcentages de 80 € : 8, 4, 40, 20 et 60 €.",
    "tr2924_q3": "Tableau d'échelle 1/50 : le lit mesure 4 cm et 1,8 cm sur le plan, 200 cm et 90 cm en réalité.",
    "tr2924_q5": "Tableau : 5 cm pour 400 cm, 1 cm pour 80 cm : échelle 1/80.",
    "tr2934_q4": "Barres de lots sous 20 € : A, 4 lots de 4,50 € (12 cahiers) ; B, 2 lots de 7 € (10 cahiers).",
    "tr2918_q3": "Tableau : 3 km en 60 min, 1 km en 20 min, 4 km en 80 min.",
    "tr2918_q4": "Frise : départ 9 h 45, marche 52 min, pause 30 min, marche 28 min, retour 11 h 35.",
    "tr2935_q2": "Trois sachets de 500 g pour 1 500 g : 1,5 × 4,80 = 7,20 €.",
    "tr2935_q3": "Barre de 7,20 € en 4 parts de 1,80 € : 1 pour le foyer, 3 pour les élèves.",
    "tr2931_q4": "Barre de 150 élèves : 72 % (108) et 28 % (42).",
    "tr2931_q5": "Barre de 63 € en 5 parts de 12,60 € : une de remise, 50,40 € payés.",
    "cours_cent": "Grille de 100 cases dont 36 vertes : 9/25 = 36/100 = 36 %.",
    "cours_comparer": "Barres : club A 60 %, club B 56 %.",
    "cours_remise": "Barre de 80 € : remise de 12 € (15 %), prix payé 68 €.",
    "cours_echelle_tab": "Tableau d'échelle 1/1 000 : 1, 4, 2 cm pour 1 000, 4 000, 2 000 cm.",
}
