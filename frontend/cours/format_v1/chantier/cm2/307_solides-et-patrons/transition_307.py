# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 307 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_307_origine : inventaires, patrons et assemblages recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4179] = r"""
## Question 1 : A, B et C

::: methode
Regarder la forme des faces ou de la surface.
:::

::: etape
A : six carrés égaux. B : six rectangles. C : aucune arête, toute ronde.
:::

::: resultat
A cube, B pavé droit, C boule.
:::

::: attention Erreur fréquente
Appeler la boule un « cercle » : le cercle est une figure plane.
:::

## Question 2 : D, E, F et G

::: methode
Repérer les bases et les surfaces courbes.
:::

::: etape
D : deux disques et une surface courbe. E : un disque et une pointe. F : une base et des triangles. G : deux triangles et des rectangles.
:::

[IMAGE_2]

::: resultat
D cylindre, E cône, F pyramide, G prisme droit.
:::

::: attention Erreur fréquente
Confondre le cône et la pyramide.
:::

## Question 3 : Les polyèdres

::: methode
Un polyèdre n'a que des faces planes.
:::

::: etape
C, D et E ont une surface courbe : ils sont exclus.
:::

[IMAGE:tr4179_q3_corrige]

::: resultat
Polyèdres : A, B, F, G.
:::

::: attention Erreur fréquente
Compter le cylindre parce qu'il a deux faces planes.
:::

## Question 4 : Des objets familiers

::: methode
Chercher un objet de même forme.
:::

::: etape
Un dé, une boîte de conserve, un cornet, une tente canadienne.
:::

[IMAGE_3]

::: resultat
Cube, cylindre, cône, prisme droit : un objet pour chacun.
:::

::: attention Erreur fréquente
Proposer un objet plat, comme une feuille.
:::

::: retenir À retenir
Polyèdre : seulement des faces planes ; boule, cylindre et cône ont une surface courbe.
:::
"""

ETAPES[4182] = r"""
## Question 1 : L'inventaire du cube

::: methode
Compter dans l'ordre : faces, arêtes, sommets.
:::

::: etape
$6$ faces ; $4$ arêtes en haut, $4$ en bas, $4$ debout ; $8$ sommets.
:::

::: resultat
Cube : $6$ faces, $12$ arêtes, $8$ sommets.
:::

::: attention Erreur fréquente
Oublier les éléments cachés.
:::

## Question 2 : Le pavé

::: methode
Même inventaire, puis comparer les faces.
:::

::: etape
Mêmes nombres ; les faces sont des rectangles.
:::

[IMAGE_2]

::: resultat
Pavé : $6$, $12$, $8$ ; faces rectangulaires.
:::

::: attention Erreur fréquente
Croire qu'un pavé a plus d'arêtes qu'un cube.
:::

## Question 3 : Visible et caché

::: methode
Retirer les arêtes cachées du total.
:::

::: etape
$12-3=9$ arêtes en trait plein.
:::

[IMAGE:tr4182_q3_corrige]

::: resultat
$9$ traits pleins ; les pointillés sont de vraies arêtes.
:::

::: attention Erreur fréquente
Ne compter que les traits pleins.
:::

## Question 4 : Toutes les arêtes

::: methode
$12$ arêtes de même longueur.
:::

::: etape
$12\times3=36$.
:::

[IMAGE_3]

::: resultat
$36$ cm.
:::

::: attention Erreur fréquente
Multiplier par $6$, le nombre de faces.
:::

::: retenir À retenir
Cube et pavé : $6$ faces, $12$ arêtes, $8$ sommets, cachés compris.
:::
"""

ETAPES[4180] = r"""
## Question 1 : Le prisme P

::: methode
Séparer les deux bases des faces latérales.
:::

::: etape
$2$ triangles et $3$ rectangles ; $9$ arêtes ; $3+3=6$ sommets.
:::

::: resultat
P : $5$ faces, $9$ arêtes, $6$ sommets.
:::

::: attention Erreur fréquente
Oublier la base arrière, cachée.
:::

## Question 2 : La pyramide Q

::: methode
Une base, puis les faces qui montent au sommet.
:::

::: etape
$1$ carré et $4$ triangles ; $4+4=8$ arêtes ; $4+1=5$ sommets.
:::

[IMAGE_2]

::: resultat
Q : $5$ faces, $8$ arêtes, $5$ sommets.
:::

::: attention Erreur fréquente
Oublier le sommet principal.
:::

## Question 3 : Ce qui les distingue

::: methode
Chercher une information différente.
:::

::: etape
Tous deux ont $5$ faces, mais P a $6$ sommets et Q en a $5$.
:::

[IMAGE:tr4180_q3_corrige]

::: resultat
« Cinq faces » ne suffit pas ; les sommets les distinguent.
:::

::: attention Erreur fréquente
Conclure avec une seule information.
:::

## Question 4 : Pyramide à base triangulaire

::: methode
Base triangulaire et sommet principal.
:::

::: etape
$1+3=4$ faces ; $3+3=6$ arêtes ; $3+1=4$ sommets.
:::

[IMAGE_3]

::: resultat
$4$ faces, $6$ arêtes, $4$ sommets.
:::

::: attention Erreur fréquente
Garder les nombres de la pyramide à base carrée.
:::

::: retenir À retenir
Un prisme a deux bases égales ; une pyramide a une base et un sommet principal.
:::
"""

ETAPES[4190] = r"""
## Question 1 : La disposition A

::: methode
Imaginer le pliage carré par carré.
:::

::: etape
Une ligne de quatre fait le tour ; les deux autres ferment le dessus et le dessous.
:::

[IMAGE_2]

::: resultat
A forme un cube.
:::

::: attention Erreur fréquente
Décider sans imaginer le pliage.
:::

## Question 2 : La bande B

::: methode
Suivre la bande au pliage.
:::

::: etape
$1$, $2$, $3$, $4$ font le tour ; $5$ et $6$ retombent sur $1$ et $2$.
:::

[IMAGE:tr4190_q2_corrige]

::: resultat
B ne ferme ni le dessus ni le dessous.
:::

::: attention Erreur fréquente
Penser que six carrés font toujours un cube.
:::

## Question 3 : Le rectangle C

::: methode
Regarder les points où se touchent les carrés.
:::

::: etape
Quatre carrés autour d'un même point ; un sommet de cube n'en réunit que $3$.
:::

[IMAGE:tr4190_q3_corrige]

::: resultat
C ne convient pas : on vérifie le pliage, pas seulement le nombre.
:::

::: attention Erreur fréquente
Choisir C parce qu'il « ressemble » à une boîte.
:::

## Question 4 : Un septième carré

::: methode
Un cube a exactement $6$ faces.
:::

::: etape
Le septième carré se pose sur une face déjà fermée.
:::

[IMAGE_3]

::: resultat
Non : il se superpose.
:::

::: attention Erreur fréquente
Le prendre pour une languette de collage.
:::

::: retenir À retenir
Un patron de cube : six carrés qui deviennent six faces différentes au pliage.
:::
"""

ETAPES[4183] = r"""
## Question 1 : Tracer et contrôler

::: methode
Carrés de $2$ carreaux de côté, même disposition.
:::

::: etape
Contrôler les angles droits et les côtés de $2$ cm avant de découper.
:::

::: resultat
Six carrés de $2$ cm, disposés comme le modèle.
:::

::: attention Erreur fréquente
Prendre des carrés d'un seul carreau.
:::

## Question 2 : Les faces opposées

::: methode
Sur une ligne de trois, le premier et le troisième sont opposés.
:::

::: etape
$1$ et $3$ ; $2$ et $4$ ; $5$ et $6$.
:::

[IMAGE_2]

::: resultat
Paires : 1/3, 2/4, 5/6.
:::

::: attention Erreur fréquente
Associer deux carrés voisins.
:::

## Question 3 : Former le cube

::: methode
Plier le long des côtés communs.
:::

::: etape
Chaque arête mesure $2$ cm ; les languettes se collent dessous.
:::

[IMAGE:tr4183_q3_corrige]

::: resultat
Arêtes de $2$ cm ; une languette n'est pas une face.
:::

::: attention Erreur fréquente
Compter les languettes comme des faces.
:::

## Question 4 : L'aire du patron

::: methode
Compter les carreaux de chaque carré.
:::

::: etape
$2\times2=4$ carreaux ; $6\times4=24$.
:::

[IMAGE_3]

::: resultat
$4$ carreaux par carré ; $24$ cm².
:::

::: attention Erreur fréquente
Écrire $24$ cm au lieu de $24$ cm².
:::

::: retenir À retenir
Un patron de cube a six carrés égaux ; les languettes servent seulement à coller.
:::
"""

ETAPES[4184] = r"""
## Question 1 : Classer les rectangles

::: methode
Regrouper les rectangles de mêmes dimensions.
:::

::: etape
A et C : $4\times2$. B et D : $3\times2$. E et F : $4\times3$.
:::

::: resultat
Deux rectangles de chaque sorte.
:::

::: attention Erreur fréquente
Confondre $4\times2$ et $3\times2$.
:::

## Question 2 : Les faces opposées

::: methode
Suivre la bande au pliage.
:::

::: etape
A est en face de C, B en face de D ; E et F ferment les deux bouts.
:::

[IMAGE_2]

::: resultat
A/C, B/D, E/F.
:::

::: attention Erreur fréquente
Associer A et B, qui sont voisins.
:::

## Question 3 : Les bords qui se rejoignent

::: methode
Comparer les longueurs des bords qui se touchent.
:::

::: etape
Bords de $3$ cm avec $3$ cm, de $4$ cm avec $4$ cm.
:::

[IMAGE:tr4184_q3_corrige]

::: resultat
Les bords se correspondent : le pavé se ferme.
:::

::: attention Erreur fréquente
Vérifier les aires au lieu des longueurs des bords.
:::

## Question 4 : La longueur de la bande

::: methode
Additionner les largeurs de A, B, C, D.
:::

::: etape
$4+3+4+3=14$ : c'est le tour de E.
:::

[IMAGE_3]

::: resultat
$14$ cm, le tour de la face E.
:::

::: attention Erreur fréquente
Additionner les hauteurs de $2$ cm.
:::

::: retenir À retenir
Patron de pavé : trois paires de rectangles, et des bords de même longueur qui se rejoignent.
:::
"""

ETAPES[4198] = r"""
## Question 1 : La face sans partenaire

::: methode
Chercher la paire incomplète.
:::

::: etape
E n'a plus de face opposée : il manque F, de même taille.
:::

::: resultat
Paire E/F ; F mesure $4$ cm sur $3$ cm.
:::

::: attention Erreur fréquente
Choisir la dimension de A, sa voisine.
:::

## Question 2 : Choisir la pièce

::: methode
Comparer chaque pièce à l'ouverture.
:::

::: etape
X couvre tout ; Y est trop petite ; Z est trop étroite.
:::

[IMAGE:tr4198_q2_corrige]

::: resultat
La pièce X.
:::

::: attention Erreur fréquente
Choisir Z parce qu'elle a aussi $4$ cm.
:::

## Question 3 : La bonne position

::: methode
Placer la pièce à l'emplacement prévu, puis plier.
:::

::: etape
Côté de $4$ cm contre A ; elle se replie en face de E.
:::

[IMAGE_2]

::: resultat
X à la place de F ; pliage contrôlé.
:::

::: attention Erreur fréquente
La coller ailleurs : six rectangles ne suffisent pas.
:::

## Question 4 : Ce que Z ne couvre pas

::: methode
Comparer les largeurs : $3$ cm et $2$ cm.
:::

::: etape
$3-2=1$ : une bande de $1$ cm reste ouverte.
:::

[IMAGE_3]

::: resultat
Une bande de $4$ cm sur $1$ cm.
:::

::: attention Erreur fréquente
Oublier la longueur de $4$ cm de la bande.
:::

::: retenir À retenir
Une face manquante a les dimensions de sa face opposée ; on contrôle aussi sa position.
:::
"""

ETAPES[4199] = r"""
## Question 1 : Par étages

::: methode
Compter un étage, puis multiplier par le nombre d'étages.
:::

::: etape
$3\times2=6$ par étage ; $6+6=12$.
:::

::: resultat
$6$ par étage ; $12$ cubes.
:::

::: attention Erreur fréquente
Compter seulement les cubes visibles.
:::

## Question 2 : Face et dessus

::: methode
Dessiner un carré par cube visible dans chaque direction.
:::

::: etape
Face : $3$ colonnes, $2$ rangées. Dessus : $3$ colonnes, $2$ rangées.
:::

[IMAGE_2]

::: resultat
Face : $3$ sur $2$ ; dessus : $3$ sur $2$.
:::

::: attention Erreur fréquente
Dessiner la vue en perspective.
:::

## Question 3 : Les côtés

::: methode
Chaque vue de côté montre $2$ sur $2$.
:::

::: etape
Un même cube apparaît dans plusieurs vues : $6+6+4+4=20$, pas $12$.
:::

[IMAGE:tr4199_q3_corrige]

::: resultat
Gauche et droite : $2$ sur $2$ ; on n'additionne pas les vues.
:::

::: attention Erreur fréquente
Additionner les carrés de toutes les vues.
:::

## Question 4 : Un étage en moins

::: methode
Retirer un étage complet.
:::

::: etape
$12-6=6$ ; vu d'en haut, les places restent les mêmes.
:::

[IMAGE_3]

::: resultat
$6$ cubes ; la vue de dessus ne change pas.
:::

::: attention Erreur fréquente
Dire que la vue de dessus perd une rangée.
:::

::: retenir À retenir
On compte les cubes par étages ; les vues montrent des faces, pas des cubes.
:::
"""

ETAPES[4195] = r"""
## Question 1 : Cinq faces et six sommets

::: methode
Croiser les deux informations.
:::

::: etape
Le prisme C a $5$ faces et $6$ sommets ; la pyramide D n'a que $5$ sommets.
:::

::: resultat
C.
:::

::: attention Erreur fréquente
Choisir D, qui a aussi $5$ faces.
:::

## Question 2 : Tout le portrait

::: methode
Vérifier faces, arêtes et sommets.
:::

::: etape
D : $5$ faces, $8$ arêtes, $5$ sommets.
:::

[IMAGE_2]

::: resultat
D.
:::

::: attention Erreur fréquente
Ne vérifier qu'une partie du portrait.
:::

## Question 3 : Un portrait insuffisant

::: methode
Chercher tous les solides qui conviennent.
:::

::: etape
A et B ont $6$ faces et $8$ sommets. Question : « Vos faces sont-elles toutes des carrés égaux ? »
:::

::: resultat
A ou B ; la question sur les carrés les sépare.
:::

::: attention Erreur fréquente
Choisir A sans pouvoir le justifier.
:::

## Question 4 : Un portrait pour le cube

::: methode
Donner une propriété que seul le cube possède.
:::

::: etape
Seul le cube a six faces carrées de même taille.
:::

[IMAGE_3]

::: resultat
« J'ai six faces, toutes des carrés de même taille. »
:::

::: attention Erreur fréquente
Écrire « $6$ faces » : le pavé aussi.
:::

::: retenir À retenir
Un bon portrait croise plusieurs informations pour ne laisser qu'un solide.
:::
"""

ETAPES[4196] = r"""
## Question 1 : Dessus et face

::: methode
Dessus : places occupées. Face : hauteurs visibles.
:::

::: etape
Les $4$ cases du dessus sont pleines ; à droite, la vue de face montre $1$ cube.
:::

[IMAGE:tr4196_q1_corrige]

::: resultat
$4$ places ; les piles de droite ont $1$ cube.
:::

::: attention Erreur fréquente
Compter les carrés de la vue de face comme des cubes.
:::

## Question 2 : Les hauteurs

::: methode
Utiliser aussi la vue de gauche.
:::

::: etape
À gauche, la pile haute est à l'avant : $2$ cubes devant à gauche.
:::

[IMAGE_2]

::: resultat
$2$ cubes devant à gauche ; $1$ sur chacune des trois autres places.
:::

::: attention Erreur fréquente
Placer la pile de $2$ derrière.
:::

## Question 3 : Compter et vérifier

::: methode
Additionner les piles, puis comparer chaque vue.
:::

::: etape
$2+1+1+1=5$ ; dessus, face, gauche et droite concordent.
:::

::: resultat
$5$ cubes ; les quatre vues sont retrouvées.
:::

::: attention Erreur fréquente
Vérifier une seule vue.
:::

## Question 4 : Un cube de plus

::: methode
Ajouter le cube et relire chaque vue.
:::

::: etape
$5+1=6$ ; la pile de derrière à droite monte, les places au sol ne changent pas.
:::

[IMAGE_3]

::: resultat
$6$ cubes ; seule la vue de dessus ne change pas.
:::

::: attention Erreur fréquente
Croire que la vue de dessus montre la hauteur.
:::

::: retenir À retenir
Croiser les vues : le dessus donne les places, les côtés donnent les hauteurs.
:::
"""

ALT = {
    "cours_paires_opposees": "Patron en croix et cube : faces de même couleur opposées, 1 et 3, 2 et 4, 5 et 6.",
    "cours_patrons_multiples": "Trois patrons différents du même cube.",
    "cours_etages": "Bloc de 3 sur 2 sur 2 séparé en deux étages de 6 cubes : 12 cubes.",
    "cours_plan_hauteurs": "Vue de dessus avec les hauteurs des piles : 2, 1, 1 et 1, soit 5 cubes.",
    "307_cours_familles": "Les sept solides : cube, pavé droit, boule, cylindre, cône, pyramide et prisme droit.",
    "tr4179_q3_corrige": "Boule, cylindre et cône ont une surface courbe : ce ne sont pas des polyèdres.",
    "tr4182_q3_corrige": "Cube : 9 arêtes visibles en vert et 3 arêtes cachées en pointillés orange.",
    "tr4180_q3_corrige": "Prisme aux 6 sommets numérotés et pyramide aux 5 sommets numérotés.",
    "tr4190_q2_corrige": "Bande de six carrés : 5 retombe sur 1 et 6 sur 2, le dessus et le dessous restent ouverts.",
    "tr4190_q3_corrige": "Rectangle de six carrés : quatre carrés autour d'un même point ; un sommet de cube n'en réunit que trois.",
    "tr4183_q3_corrige": "Patron de cube avec des languettes grises : elles servent à coller, ce ne sont pas des faces.",
    "tr4184_q3_corrige": "Patron du pavé : les bords qui se rejoignent ont la même longueur, 3 cm ou 4 cm.",
    "tr4198_q2_corrige": "Ouverture de 4 cm sur 3 cm : X la ferme, Y est trop petite, Z trop étroite.",
    "tr4199_q3_corrige": "Le cube orange du coin se voit dans la vue de face, de dessus et de droite.",
    "tr4196_q1_corrige": "Vue de dessus avec 4 places occupées et vue de face : à droite, un seul cube de haut.",
}
