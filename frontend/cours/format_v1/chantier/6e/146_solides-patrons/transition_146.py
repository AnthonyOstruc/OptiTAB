# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 146 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_146_origine : patrons pliés (sympy), faces opposées, coins, aires et volumes ; textes des exercices : 52 ; 88 ;
# 188 ; 240 ; 288 ; 1\,300 ; 2\,200 ; 3\,000 ; 27.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3788: "tr3788_enonce"}

ETAPES = {}

ETAPES[3780] = r"""
## Question 1 : Nommer les solides

::: methode
Regarder les faces : planes ou courbes, une base ou deux, une pointe.
:::

::: etape
1 : six carrés ; 2 : deux disques ; 3 : une pointe et une base carrée ; 4 : un disque et une pointe ; 5 : deux triangles ; 6 : aucune face plane.
:::

[IMAGE_2]

::: resultat
Cube, cylindre, pyramide, cône, prisme droit, boule.
:::

::: attention Erreur fréquente
Confondre le cône et la pyramide.
:::

## Question 2 : Les polyèdres

::: methode
Un polyèdre n'a que des faces planes.
:::

::: etape
Le cube, la pyramide et le prisme n'ont que des faces planes.
:::

[IMAGE:tr3780_q2_corrige]

::: resultat
Les solides 1, 3 et 5.
:::

::: attention Erreur fréquente
Compter le cylindre : il a une surface courbe.
:::

## Question 3 : Les solides qui roulent

::: methode
Un solide roule s'il a une surface courbe.
:::

::: etape
Cylindre, cône et boule ont une surface courbe.
:::

::: resultat
Les solides 2, 4 et 6, qui ont une surface courbe.
:::

::: attention Erreur fréquente
Oublier le cône, qui roule en tournant sur lui-même.
:::

## Question 4 : Le cube est-il un pavé droit ?

::: methode
Un pavé droit a six faces rectangulaires.
:::

::: etape
Un carré est un rectangle particulier.
:::

::: resultat
Oui : ses faces carrées sont des rectangles.
:::

::: attention Erreur fréquente
Croire qu'un carré n'est pas un rectangle.
:::

## Question 5 : Les faces du solide 5

::: methode
Compter les bases, puis les faces latérales.
:::

::: etape
$2$ bases triangulaires $+ 3$ faces latérales : $2 + 3 = 5$.
:::

[IMAGE:tr3780_q5_corrige]

::: resultat
$5$ faces : $2$ triangles et $3$ rectangles.
:::

::: attention Erreur fréquente
Oublier la face cachée du dessous.
:::

::: retenir
Polyèdres : faces planes. Cylindre, cône, boule : surface courbe.
:::
"""

ETAPES[3781] = r"""
## Question 1 : Le pavé droit

::: methode
Compter par étages : en haut, en bas, puis les verticales.
:::

::: etape
Faces : $6$. Arêtes : $4 + 4 + 4 = 12$. Sommets : $4 + 4 = 8$.
:::

[IMAGE_2]

::: resultat
$6$ faces, $12$ arêtes, $8$ sommets.
:::

::: attention Erreur fréquente
Oublier les arêtes cachées en pointillés.
:::

## Question 2 : Le prisme droit

::: methode
Deux bases triangulaires et trois faces latérales.
:::

::: etape
Faces : $2 + 3 = 5$. Arêtes : $3 + 3 + 3 = 9$. Sommets : $3 + 3 = 6$.
:::

::: resultat
$5$ faces, $9$ arêtes, $6$ sommets.
:::

::: attention Erreur fréquente
Compter deux fois une arête commune.
:::

## Question 3 : La pyramide

::: methode
Une base carrée et quatre triangles.
:::

::: etape
Faces : $1 + 4 = 5$. Arêtes : $4 + 4 = 8$. Sommets : $4 + 1 = 5$.
:::

[IMAGE:tr3781_q3_corrige]

::: resultat
$5$ faces, $8$ arêtes, $5$ sommets.
:::

::: attention Erreur fréquente
Oublier le sommet du haut.
:::

## Question 4 : Une relation

::: methode
Calculer faces $+$ sommets $-$ arêtes pour chaque solide.
:::

::: etape
$6 + 8 - 12 = 2$ ; $5 + 6 - 9 = 2$ ; $5 + 5 - 8 = 2$.
:::

::: resultat
On trouve toujours $2$.
:::

::: attention Erreur fréquente
Soustraire les sommets au lieu des arêtes.
:::

## Question 5 : Le prisme à base pentagonale

::: methode
Deux bases à $5$ côtés et $5$ faces latérales.
:::

::: etape
Faces : $2 + 5 = 7$. Sommets : $5 + 5 = 10$. Arêtes : $5 + 5 + 5 = 15$. Contrôle : $7 + 10 - 15 = 2$.
:::

[IMAGE:tr3781_q5_corrige]

::: resultat
$7$ faces, $10$ sommets, $15$ arêtes.
:::

::: attention Erreur fréquente
Oublier les $5$ arêtes latérales.
:::

::: retenir
Faces $+$ sommets $-$ arêtes $= 2$ : un bon moyen de contrôler un comptage.
:::
"""

ETAPES[3786] = r"""
## Question 1 : Les figures 3 et 5

::: methode
Chercher un bloc $2 \times 2$ ou cinq carrés alignés.
:::

::: etape
Figure 3 : un bloc $2 \times 2$. Figure 5 : cinq carrés sur une ligne.
:::

[IMAGE:tr3786_q1_corrige]

::: resultat
Non : bloc $2 \times 2$ pour la figure 3, $5$ carrés alignés pour la figure 5.
:::

::: attention Erreur fréquente
Penser qu'il suffit d'avoir six carrés.
:::

## Question 2 : La figure 1

::: methode
Choisir un sol et plier en pensée.
:::

::: etape
Un carré sert de sol, quatre se relèvent en murs, le dernier ferme le dessus.
:::

::: resultat
Oui : un sol, quatre murs, un couvercle.
:::

::: attention Erreur fréquente
Plier deux carrés sur la même face.
:::

## Question 3 : Les figures 2 et 4

::: methode
Même pliage en pensée.
:::

::: etape
Pour chacune, les six carrés couvrent les six faces, sans doublon.
:::

[IMAGE_2]

::: resultat
Oui pour les deux.
:::

::: attention Erreur fréquente
Rejeter une figure parce qu'elle « ne ressemble pas » à une croix.
:::

## Question 4 : La figure 6

::: methode
Plier et vérifier chaque face.
:::

::: etape
La bande de quatre carrés fait le tour ; les deux carrés du haut ferment tous deux le dessus.
:::

[IMAGE:tr3786_q4_corrige]

::: resultat
Non : deux carrés ferment le dessus, le dessous reste ouvert.
:::

::: attention Erreur fréquente
Se contenter des deux règles sans plier.
:::

## Question 5 : Le bilan

::: methode
Compter les réponses « oui ».
:::

::: etape
Figures 1, 2 et 4 : oui ; 3, 5 et 6 : non.
:::

::: resultat
Trois : les figures 1, 2 et 4.
:::

::: attention Erreur fréquente
Compter la figure 6.
:::

::: retenir
Patron de cube : ni bloc $2 \times 2$, ni cinq carrés alignés, puis on plie en pensée.
:::
"""

ETAPES[3797] = r"""
## Question 1 : La face opposée à $1$

::: methode
Deux carrés séparés par un seul carré deviennent opposés.
:::

::: etape
Sous le $1$, on saute un carré : le carré du bas. $7 - 1 = 6$.
:::

[IMAGE:tr3797_q1_corrige]

::: resultat
Le carré du bas de la colonne : $6$.
:::

::: attention Erreur fréquente
Prendre le carré voisin du $1$.
:::

## Question 2 : La face opposée à $2$

::: methode
Même règle sur la ligne horizontale.
:::

::: etape
De $2$, on saute le $1$ : le carré de droite. $7 - 2 = 5$.
:::

::: resultat
Le carré de droite : $5$.
:::

::: attention Erreur fréquente
Écrire $2$ sur la face opposée.
:::

## Question 3 : La face opposée à $3$

::: methode
Même règle sur la colonne.
:::

::: etape
De $3$, on saute le $1$ : le carré sous le $1$. $7 - 3 = 4$.
:::

[IMAGE_2]

::: resultat
Le carré juste sous le $1$ : $4$.
:::

::: attention Erreur fréquente
Confondre avec la face opposée à $1$.
:::

## Question 4 : La vérification

::: methode
Chaque paire opposée doit faire $7$.
:::

::: etape
$1 + 6 = 7$ ; $2 + 5 = 7$ ; $3 + 4 = 7$.
:::

::: resultat
Paires $1$-$6$, $2$-$5$, $3$-$4$ : sommes égales à $7$.
:::

::: attention Erreur fréquente
Écrire deux fois le même nombre.
:::

## Question 5 : La face du dessus

::: methode
Le dessus est opposé à la face posée sur la table.
:::

::: etape
$7 - 6 = 1$.
:::

[IMAGE:tr3797_q5_corrige]

::: resultat
$1$.
:::

::: attention Erreur fréquente
Répondre $6$.
:::

::: retenir
Sur un dé, deux faces opposées totalisent $7$.
:::
"""

ETAPES[3788] = r"""
## Question 1 : Les faces

::: methode
Un pavé a $6$ faces, égales deux à deux.
:::

::: etape
Devant et derrière : $4 \times 3$ ; côtés : $2 \times 3$ ; dessus et dessous : $4 \times 2$.
:::

[IMAGE:tr3788_q1_corrige]

::: resultat
$6$ faces : deux de $4 \times 3$, deux de $2 \times 3$, deux de $4 \times 2$ (cm).
:::

::: attention Erreur fréquente
Oublier une paire de faces.
:::

## Question 2 : La bande latérale

::: methode
Quatre rectangles de hauteur $3$ cm, en alternant les largeurs.
:::

::: etape
Largeurs $2$, $4$, $2$, $4$ : en tout $2 + 4 + 2 + 4 = 12$ cm.
:::

::: resultat
Bande de rectangles de $3$ cm de haut, de largeurs $2$, $4$, $2$, $4$ cm.
:::

::: attention Erreur fréquente
Mettre les deux faces de $4$ cm côte à côte.
:::

## Question 3 : Le dessus et le dessous

::: methode
Ils se collent sur un côté de $4$ cm.
:::

::: etape
Deux rectangles de $4 \times 2$ au-dessus et au-dessous de la face avant.
:::

[IMAGE_1]

::: resultat
Deux rectangles de $4 \times 2$ au-dessus et au-dessous de la face de devant.
:::

::: attention Erreur fréquente
Les placer sur une face de $2$ cm de large.
:::

## Question 4 : Contrôler le patron

::: methode
Deux côtés qui se collent ont la même longueur.
:::

::: etape
Le côté droit du dessus et le haut de la face de droite mesurent $2$ cm.
:::

::: resultat
Par exemple, côté droit du dessus ($2$ cm) et haut de la face de droite ($2$ cm).
:::

::: attention Erreur fréquente
Comparer deux côtés qui ne se collent pas.
:::

## Question 5 : L'aire du patron

::: methode
Additionner les aires des six faces.
:::

::: etape
$2 \times 12 + 2 \times 6 + 2 \times 8 = 24 + 12 + 16 = 52$.
:::

[IMAGE:tr3788_q5_corrige]

::: resultat
$52$ cm².
:::

::: attention Erreur fréquente
Calculer le volume $4 \times 2 \times 3 = 24$.
:::

::: retenir
Patron de pavé : une bande de quatre faces, puis le dessus et le dessous.
:::
"""

ETAPES[3790] = r"""
## Question 1 : Les faces de la boîte

::: methode
Trois paires de rectangles.
:::

::: etape
$6 \times 2$, $4 \times 2$ et $6 \times 4$, deux fois chacun.
:::

::: resultat
Deux de $6 \times 2$, deux de $4 \times 2$, deux de $6 \times 4$ (cm).
:::

::: attention Erreur fréquente
Prendre $2$ cm pour la largeur.
:::

## Question 2 : Le côté droit du dessus

::: methode
Chercher la face qui touche ce côté après pliage.
:::

::: etape
Il se colle sur le haut de la face de droite, qui mesure $4$ cm.
:::

::: resultat
Sur le haut de la face de droite : $4$ cm.
:::

::: attention Erreur fréquente
Le coller sur la face de devant.
:::

## Question 3 : L'erreur de Noah

::: methode
Comparer les deux côtés qui se collent.
:::

::: etape
$4 - 3{,}5 = 0{,}5$ : il manque $0{,}5$ cm.
:::

[IMAGE:tr3790_q3_corrige]

::: resultat
Le dessus mesure $3{,}5$ cm au lieu de $4$ cm : la boîte ne se ferme pas.
:::

::: attention Erreur fréquente
Chercher l'erreur dans la bande latérale.
:::

## Question 4 : Le patron corrigé

::: methode
Redessiner le dessus avec les bonnes dimensions.
:::

::: etape
Dessus : $6$ cm sur $4$ cm.
:::

[IMAGE_2]

::: resultat
Dessus de $6$ cm × $4$ cm.
:::

::: attention Erreur fréquente
Corriger aussi le dessous, qui était juste.
:::

## Question 5 : L'aire du patron corrigé

::: methode
Additionner les six faces.
:::

::: etape
$2 \times 12 + 2 \times 8 + 2 \times 24 = 24 + 16 + 48 = 88$.
:::

[IMAGE:tr3790_q5_corrige]

::: resultat
$88$ cm².
:::

::: attention Erreur fréquente
Garder $3{,}5$ cm pour le dessus.
:::

::: retenir
Dans un patron, deux côtés qui se collent ont toujours la même longueur.
:::
"""

ETAPES[3787] = r"""
## Question 1 : La face opposée au carré central

::: methode
On saute un carré sur la colonne.
:::

::: etape
Sous le carré central, on saute un carré : le carré du bas.
:::

::: resultat
Le carré du bas (côté $[HG]$).
:::

::: attention Erreur fréquente
Choisir un carré voisin.
:::

## Question 2 : Les points $K$ et $E$

::: methode
Plier en pensée les carrés autour du coin.
:::

::: etape
En repliant le carré de gauche, $L$ vient sur $K$ ; à droite, $E$ vient sur $F$.
:::

[IMAGE:tr3787_q2_corrige]

::: resultat
$L$ sur $K$ ; $E$ sur $F$.
:::

::: attention Erreur fréquente
Prendre deux points d'un même carré.
:::

## Question 3 : Les points qui rejoignent $A$

::: methode
Un sommet du cube regroupe jusqu'à trois coins du patron.
:::

::: etape
En fermant le dessus, $B$ puis $H$ viennent sur $A$.
:::

[IMAGE_2]

::: resultat
$B$ et $H$.
:::

::: attention Erreur fréquente
Oublier $H$, au bas du patron.
:::

## Question 4 : Les points qui rejoignent $C$

::: methode
Même raisonnement à droite.
:::

::: etape
$D$ et $G$ viennent sur $C$.
:::

::: resultat
$D$ et $G$.
:::

::: attention Erreur fréquente
Répondre $E$, qui va sur $F$.
:::

## Question 5 : Le côté $[HG]$

::: methode
$[HG]$ est le bord du carré du bas, qui se replie sur le dessus.
:::

::: etape
$H$ va sur $B$ et $G$ va sur $C$.
:::

[IMAGE:tr3787_q5_corrige]

::: resultat
Sur $[BC]$.
:::

::: attention Erreur fréquente
Le coller sur $[AD]$.
:::

::: retenir
Pour savoir quels coins se rejoignent, on replie les carrés un par un, en pensée.
:::
"""

ETAPES[3794] = r"""
## Question 1 : Les dimensions de la boîte

::: methode
On enlève deux carrés de $4$ cm à chaque dimension.
:::

::: etape
$18 - 8 = 10$ ; $14 - 8 = 6$ ; hauteur $4$ cm.
:::

[IMAGE_2]

::: resultat
$10$ cm × $6$ cm × $4$ cm.
:::

::: attention Erreur fréquente
N'enlever qu'un carré par dimension.
:::

## Question 2 : Les faces

::: methode
Sans couvercle : il manque le dessus.
:::

::: etape
Le fond et les quatre bords.
:::

::: resultat
$5$ faces : le fond et quatre bords.
:::

::: attention Erreur fréquente
Compter $6$ faces.
:::

## Question 3 : L'aire de carton

::: methode
Additionner les faces, ou retirer les coins du carton.
:::

::: etape
$60 + 2 \times 40 + 2 \times 24 = 188$ ; $18 \times 14 - 4 \times 16 = 252 - 64 = 188$.
:::

[IMAGE:tr3794_q3_corrige]

::: resultat
$60 + 80 + 48 = 188$ cm², ou $252 - 64 = 188$ cm².
:::

::: attention Erreur fréquente
Oublier un des quatre coins.
:::

## Question 4 : Le volume

::: methode
Longueur × largeur × hauteur.
:::

::: etape
$10 \times 6 \times 4 = 240$.
:::

::: resultat
$240$ cm³.
:::

::: attention Erreur fréquente
Écrire l'unité cm².
:::

## Question 5 : Avec des carrés de $3$ cm

::: methode
Recalculer les dimensions, puis le volume.
:::

::: etape
$18 - 6 = 12$ ; $14 - 6 = 8$ ; $12 \times 8 \times 3 = 288$ et $288 > 240$.
:::

[IMAGE:tr3794_q5_corrige]

::: resultat
Plus : $12 \times 8 \times 3 = 288$ cm³.
:::

::: attention Erreur fréquente
Croire qu'une boîte moins haute contient forcément moins.
:::

::: retenir
Aire : en cm² ; volume : en cm³.
:::
"""

ETAPES[3799] = r"""
## Question 1 : Le nombre total de petits cubes

::: methode
$3$ étages de $3 \times 3$.
:::

::: etape
$3 \times 3 \times 3 = 27$.
:::

::: resultat
$27$.
:::

::: attention Erreur fréquente
Compter seulement les cubes visibles.
:::

## Question 2 : Trois faces peintes

::: methode
Un petit cube a $3$ faces peintes s'il est à un coin.
:::

::: etape
Un cube a $8$ sommets.
:::

[IMAGE:tr3799_q2_corrige]

::: resultat
$8$ (les sommets).
:::

::: attention Erreur fréquente
Compter seulement les coins visibles.
:::

## Question 3 : Deux faces peintes

::: methode
Au milieu de chaque arête.
:::

::: etape
$12$ arêtes, un cube au milieu de chacune.
:::

[IMAGE:tr3799_q3_corrige]

::: resultat
$12$ (un par arête).
:::

::: attention Erreur fréquente
Compter aussi les coins.
:::

## Question 4 : Une face peinte

::: methode
Au centre de chaque face.
:::

::: etape
$6$ faces, un cube au centre de chacune.
:::

[IMAGE:tr3799_q4_corrige]

::: resultat
$6$ (un par face).
:::

::: attention Erreur fréquente
Compter les cubes des bords de face.
:::

## Question 5 : Aucune face peinte

::: methode
Le cube du centre, puis vérifier le total.
:::

::: etape
$27 - (8 + 12 + 6) = 1$ ; contrôle : $8 + 12 + 6 + 1 = 27$.
:::

[IMAGE_2]

::: resultat
$1$ ; $8 + 12 + 6 + 1 = 27$.
:::

::: attention Erreur fréquente
Oublier le cube caché au centre.
:::

::: retenir
Coins : $3$ faces ; milieux d'arêtes : $2$ ; centres de faces : $1$ ; centre : $0$.
:::
"""

ETAPES[3800] = r"""
## Question 1 : Les faces

::: methode
Trois paires de rectangles.
:::

::: etape
$20 \times 10$, $15 \times 10$ et $20 \times 15$, deux fois chacun.
:::

::: resultat
Deux faces de $20 \times 10$, deux de $15 \times 10$, deux de $20 \times 15$ (cm).
:::

::: attention Erreur fréquente
Oublier le dessous.
:::

## Question 2 : L'aire du patron

::: methode
Additionner les six faces.
:::

::: etape
$2 \times 200 + 2 \times 150 + 2 \times 300 = 400 + 300 + 600 = 1\,300$.
:::

[IMAGE:tr3800_q2_corrige]

::: resultat
$1\,300$ cm².
:::

::: attention Erreur fréquente
Ne compter que trois faces.
:::

## Question 3 : Les dimensions du patron

::: methode
Longueur de la bande ; hauteur avec le dessus et le dessous.
:::

::: etape
$15 + 20 + 15 + 20 = 70$ ; $15 + 10 + 15 = 40$ ; $70 \leqslant 70$ et $40 < 50$.
:::

[IMAGE_2]

::: resultat
$70$ cm × $40$ cm : il tient dans la feuille.
:::

::: attention Erreur fréquente
Oublier d'ajouter le dessus et le dessous à la hauteur.
:::

## Question 4 : Le papier restant

::: methode
Aire de la feuille moins aire du patron.
:::

::: etape
$70 \times 50 = 3\,500$ ; $3\,500 - 1\,300 = 2\,200$.
:::

[IMAGE:tr3800_q4_corrige]

::: resultat
$2\,200$ cm².
:::

::: attention Erreur fréquente
Retirer $70 \times 40$, la boîte englobante du patron.
:::

## Question 5 : Le volume

::: methode
Longueur × largeur × hauteur.
:::

::: etape
$20 \times 15 \times 10 = 3\,000$.
:::

::: resultat
$3\,000$ cm³.
:::

::: attention Erreur fréquente
Confondre aire et volume.
:::

::: retenir
Aire du patron = somme des aires des six faces.
:::
"""

ALT = {
    "cours_compter": "Pavé droit en perspective : 4 arêtes en haut (orange), 4 en bas (bleu), 4 verticales (vert) ; 8 sommets.",
    "cours_aire_patron": "Patron en croix d'un pavé de 5 × 3 × 2 cm : faces de 10, 6 et 15 cm², deux fois chacune ; 62 cm².",
    "cours_prisme_hexa": "Prisme à base hexagonale : 8 faces, 12 sommets, 18 arêtes.",
    "cours_boite_ouverte": "Patron d'une boîte sans couvercle de 8 × 5 × 3 cm : fond de 40 cm², deux faces de 24 et deux de 15 ; 118 cm².",
    "tr3788_enonce": "Pavé droit de 4 cm de long, 3 cm de haut et 2 cm de profondeur.",
    "tr3780_q2_corrige": "À gauche, les polyèdres (cube, pyramide, prisme) ; à droite, les solides à surface courbe (cylindre, cône, boule).",
    "tr3780_q5_corrige": "Prisme droit : 2 faces triangulaires en orange et 3 faces rectangulaires en vert.",
    "tr3781_q3_corrige": "Pyramide à base carrée : 4 arêtes de la base en orange, 4 arêtes vers le sommet en vert ; 5 sommets.",
    "tr3781_q5_corrige": "Prisme à base pentagonale : 7 faces, 10 sommets, 15 arêtes.",
    "tr3786_q1_corrige": "Figure 3 avec son bloc 2 × 2 en rouge ; figure 5 avec ses 5 carrés alignés en rouge.",
    "tr3786_q4_corrige": "Figure 6 : les deux carrés du haut ferment tous les deux le dessus ; rien ne ferme le dessous.",
    "tr3797_q1_corrige": "Patron du dé : du 1, on saute un carré vers le bas pour trouver la face opposée, où l'on écrit 6.",
    "tr3797_q5_corrige": "Dé posé sur la table, face 6 dessous : on lit 1 sur le dessus.",
    "tr3788_q1_corrige": "Les six faces du pavé : deux rectangles 4 × 3, deux 2 × 3, deux 4 × 2.",
    "tr3788_q5_corrige": "Patron du pavé 4 × 3 × 2 cm : faces de 12, 6 et 8 cm², deux fois chacune ; 52 cm².",
    "tr3790_q3_corrige": "Le haut de la face de droite mesure 4 cm, le côté du dessus seulement 3,5 cm : il manque 0,5 cm.",
    "tr3790_q5_corrige": "Patron corrigé du pavé 6 × 2 × 4 cm : faces de 12, 8 et 24 cm², deux fois chacune ; 88 cm².",
    "tr3787_q2_corrige": "Patron de cube : L se colle sur K et E sur F au pliage.",
    "tr3787_q5_corrige": "Patron de cube : le côté [HG] du bas se colle sur le côté [BC] du haut.",
    "tr3794_q3_corrige": "Carton de 18 × 14 cm moins quatre coins de 4 × 4 cm : 252 − 64 = 188 cm² ; fond de 60, bords de 40 et 24.",
    "tr3794_q5_corrige": "Deux boîtes : 12 × 8 × 3 = 288 cm³ et 10 × 6 × 4 = 240 cm³.",
    "tr3799_q2_corrige": "Grand cube de 3 × 3 × 3 : les petits cubes des 8 coins, en rouge, ont 3 faces peintes.",
    "tr3799_q3_corrige": "Grand cube de 3 × 3 × 3 : les petits cubes au milieu des 12 arêtes, en orange, ont 2 faces peintes.",
    "tr3799_q4_corrige": "Grand cube de 3 × 3 × 3 : les petits cubes au centre des 6 faces, en vert, ont 1 face peinte.",
    "tr3800_q2_corrige": "Patron de la boîte de 20 × 15 × 10 cm : faces de 200, 150 et 300 cm², deux fois chacune ; 1 300 cm².",
    "tr3800_q4_corrige": "Le patron découpé dans la feuille de 70 × 50 cm ; la partie hachurée est le papier restant, 2 200 cm².",
}
