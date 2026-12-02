# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 328 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_328_origine : au moins 14 calculs extraits et recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4527] = r"""
## Question 1 : Trois plis

::: methode
Imaginer le pliage : tout doit se superposer.
:::

::: etape
Dessin 1 : pli au milieu. Dessin 2 : pli décalé. Dessin 3 : le point noir n'a pas de partenaire.
:::

::: resultat
1 oui ; 2 non ; 3 non.
:::

::: attention Erreur fréquente
Oublier de regarder les détails intérieurs.
:::

## Question 2 : Vérifier par pliage

::: methode
Plier un calque sur la droite.
:::

::: etape
Le contour du dessin 3 se superpose, pas le point noir.
:::

[IMAGE_2]

::: resultat
Le point noir arrive sur un emplacement vide.
:::

::: attention Erreur fréquente
Se contenter du contour.
:::

## Question 3 : La diagonale

::: methode
Ce sont les deux parties qui doivent se superposer par pliage.
:::

::: etape
Plié sur la diagonale, le coin du rectangle dépasse.
:::

[IMAGE:tr4527_q3_corrige]

::: resultat
La diagonale du rectangle non carré n'est pas un axe.
:::

::: attention Erreur fréquente
Confondre « deux parties égales » et « axe de symétrie ».
:::

## Question 4 : Le dessin 4

::: methode
Contour et points se correspondent-ils ?
:::

::: etape
Pli au milieu ; chaque point a son partenaire à la même distance.
:::

[IMAGE_3]

::: resultat
**Oui**, la droite est un axe de tout le dessin.
:::

::: attention Erreur fréquente
Conclure sans vérifier chaque détail.
:::

::: retenir À retenir
Un axe de symétrie superpose exactement tout le dessin, détails compris.
:::
"""

ETAPES[4528] = r"""
## Question 1 : Les axes du carré

::: methode
Essayer les plis horizontaux, verticaux et inclinés.
:::

::: etape
Deux plis passent par les milieux des côtés, deux par les sommets.
:::

[IMAGE:tr4528_q1_corrige]

::: resultat
Le carré a $4$ axes.
:::

::: attention Erreur fréquente
Oublier les deux diagonales.
:::

## Question 2 : Le rectangle non carré

::: methode
Tester aussi les diagonales.
:::

::: etape
Les deux plis par les milieux marchent ; une diagonale fait dépasser les coins.
:::

[IMAGE:tr4528_q2_corrige]

::: resultat
Le rectangle non carré a $2$ axes.
:::

::: attention Erreur fréquente
Compter les diagonales comme axes.
:::

## Question 3 : Le triangle équilatéral

::: methode
Chaque axe relie un sommet au milieu du côté opposé.
:::

::: etape
Trois sommets : trois axes.
:::

[IMAGE_2]

::: resultat
Le triangle équilatéral a $3$ axes ; plusieurs axes sont possibles.
:::

::: attention Erreur fréquente
Croire qu'une figure a au plus un axe.
:::

## Question 4 : Le losange non carré

::: methode
Tester les diagonales et les médianes.
:::

::: etape
Les diagonales marchent ; les plis par les milieux des côtés, non.
:::

[IMAGE_3]

::: resultat
**$2$ axes** : ses deux diagonales.
:::

::: attention Erreur fréquente
Lui donner $4$ axes comme au carré.
:::

::: retenir À retenir
On cherche les axes en essayant tous les plis possibles, même inclinés.
:::
"""

ETAPES[4530] = r"""
## Question 1 : A′, B′ et C′

::: methode
Axe vertical : même ligne, même distance de l'autre côté.
:::

::: etape
A : $3$ carreaux à gauche, donc A′ à $3$ à droite ; B : $1$ ; C est sur le pli.
:::

[IMAGE_2]

::: resultat
A′ à $3$ carreaux ; B′ à $1$ ; C′ $=$ C.
:::

::: attention Erreur fréquente
Compter depuis le bord du quadrillage.
:::

## Question 2 : Les distances

::: methode
Distance au pli, deux fois.
:::

::: etape
$3+3=6$ ; $1+1=2$ ; C est déjà sur le pli.
:::

[IMAGE:tr4530_q2_corrige]

::: resultat
AA′ : $6$ carreaux ; BB′ : $2$ ; C fixe.
:::

::: attention Erreur fréquente
Répondre $3$ pour AA′.
:::

## Question 3 : L'élève

::: methode
Deux contrôles : la ligne et la distance.
:::

::: etape
La distance est juste, mais la ligne a changé.
:::

[IMAGE:tr4530_q3_corrige]

::: resultat
Même ligne et même distance au pli obligatoires : son point ne convient pas.
:::

::: attention Erreur fréquente
Ne contrôler que la distance.
:::

## Question 4 : Le point D

::: methode
Même ligne, $2$ carreaux de l'autre côté.
:::

::: etape
$2+2=4$.
:::

[IMAGE_3]

::: resultat
D′ à **$2$ carreaux à gauche** ; DD′ $=$ **$4$ carreaux**.
:::

::: attention Erreur fréquente
Placer D′ à droite.
:::

::: retenir À retenir
Axe vertical : même ligne, même nombre de carreaux de part et d'autre.
:::
"""

ETAPES[4532] = r"""
## Question 1 : A′ et B′

::: methode
Axe horizontal : même colonne, on compte verticalement.
:::

::: etape
A : $1$ carreau au-dessus, donc A′ $1$ au-dessous ; B : $3$, donc B′ $3$ au-dessous.
:::

[IMAGE:tr4532_q1_corrige]

::: resultat
A′ à $1$ carreau au-dessous ; B′ à $3$, dans les mêmes colonnes.
:::

::: attention Erreur fréquente
Compter horizontalement.
:::

## Question 2 : Le segment image

::: methode
Relier A′ et B′, puis plier.
:::

::: etape
[A′B′] se superpose à [AB].
:::

[IMAGE_2]

::: resultat
[A′B′] ; même longueur que [AB].
:::

::: attention Erreur fréquente
Croire que l'image est plus courte.
:::

## Question 3 : Les distances

::: methode
Distance au pli, deux fois.
:::

::: etape
$1+1=2$ ; $3+3=6$. L'élève a gardé la ligne au lieu de la colonne.
:::

::: resultat
AA′ : $2$ carreaux ; BB′ : $6$ ; même colonne.
:::

::: attention Erreur fréquente
Garder la même ligne avec un axe horizontal.
:::

## Question 4 : Le segment [CD]

::: methode
Même colonne, au-dessus du pli.
:::

::: etape
C′ à $2$ carreaux au-dessus ; D′ à $1$.
:::

[IMAGE_3]

::: resultat
[C′D′] **au-dessus** du pli, dans les mêmes colonnes.
:::

::: attention Erreur fréquente
Laisser l'image sous le pli.
:::

::: retenir À retenir
Axe horizontal : même colonne, même nombre de carreaux au-dessus et au-dessous.
:::
"""

ETAPES[4531] = r"""
## Question 1 : Les sommets

::: methode
Chaque sommet passe à droite, même ligne, même distance.
:::

::: etape
Mur à $3$ carreaux, coin du toit à $4$ ; le haut du toit et le bas sur le pli.
:::

[IMAGE:tr4531_q1_corrige]

::: resultat
Sommets à $4$ et $3$ carreaux à droite ; points du pli fixes.
:::

::: attention Erreur fréquente
Déplacer les points du pli.
:::

## Question 2 : Compléter

::: methode
Relier les images dans le même ordre ; la fenêtre aussi.
:::

::: etape
Pas de trait au milieu : l'axe n'est pas un trait de la maison.
:::

[IMAGE_2]

::: resultat
Demi-contour et fenêtre ajoutés à droite.
:::

::: attention Erreur fréquente
Tracer un trait vertical au milieu.
:::

## Question 3 : Largeurs et contrôles

::: methode
Distance au pli, deux fois.
:::

::: etape
$3+3=6$ ; $4+4=8$. On contrôle les positions, puis on plie.
:::

[IMAGE:tr4531_q3_corrige]

::: resultat
Mur $6$ carreaux ; toit $8$ ; contrôler positions et pliage.
:::

::: attention Erreur fréquente
Donner $3$ et $4$, la moitié seulement.
:::

## Question 4 : Le sapin

::: methode
Mêmes règles ; pointe et bas du tronc fixes.
:::

::: etape
Chaque sommet passe à droite, même ligne, même distance.
:::

[IMAGE_3]

::: resultat
Sapin complété ; **points du pli fixes**.
:::

::: attention Erreur fréquente
Décaler la pointe.
:::

::: retenir À retenir
Pour compléter un dessin, on place les images des sommets avant de relier.
:::
"""

ETAPES[4533] = r"""
## Question 1 : P′ et Q′

::: methode
Axe horizontal : même colonne de points.
:::

::: etape
P : $2$ intervalles au-dessus, donc P′ $2$ au-dessous ; Q : $1$.
:::

::: resultat
P′ à $2$ intervalles au-dessous ; Q′ à $1$ ; S et T fixes.
:::

::: attention Erreur fréquente
Compter les points au lieu des intervalles.
:::

## Question 2 : Compléter le motif

::: methode
Relier dans le même ordre : S, P′, Q′, T.
:::

::: etape
Le point noir passe aussi de l'autre côté.
:::

[IMAGE_2]

::: resultat
Contour inférieur et point intérieur ajoutés.
:::

::: attention Erreur fréquente
Oublier le point noir.
:::

## Question 3 : De P à P′

::: methode
Compter les intervalles, puis les points.
:::

::: etape
$2+2=4$ intervalles ; $4+1=5$ points.
:::

[IMAGE:tr4533_q3_corrige]

::: resultat
$4$ intervalles ; $5$ points alignés.
:::

::: attention Erreur fréquente
Répondre $4$ points.
:::

## Question 4 : Le point R

::: methode
Axe vertical : même ligne.
:::

::: etape
$3+3=6$ intervalles ; $6+1=7$ points.
:::

[IMAGE_3]

::: resultat
R′ à **$3$ intervalles à droite** ; **$7$ points** alignés.
:::

::: attention Erreur fréquente
Compter $6$ points.
:::

::: retenir À retenir
Sur papier pointé, on compte les intervalles : il y a un point de plus.
:::
"""

ETAPES[4535] = r"""
## Question 1 : Contrôler

::: methode
Pour chaque point : même ligne et même distance.
:::

::: etape
A′ et B′ conviennent ; X est à $1$ carreau du pli, C à $2$.
:::

[IMAGE:tr4535_q1_corrige]

::: resultat
A′ et B′ corrects ; X trop près du pli.
:::

::: attention Erreur fréquente
Contrôler seulement la ligne.
:::

## Question 2 : Corriger

::: methode
C′ à la même distance que C.
:::

::: etape
$2-1=1$ : déplacer X d'un carreau vers la droite.
:::

[IMAGE_2]

::: resultat
C′ à $2$ carreaux à droite ; déplacer X d'un intervalle à droite.
:::

::: attention Erreur fréquente
Déplacer X vers le pli.
:::

## Question 3 : Pliage ou longueurs ?

::: methode
Seul le pliage prouve la symétrie.
:::

::: etape
Une copie glissée a les mêmes longueurs, mais elle n'est pas retournée.
:::

::: resultat
Le pliage valide le triangle ; les longueurs seules ne suffisent pas.
:::

::: attention Erreur fréquente
Croire qu'une copie de même taille est le symétrique.
:::

## Question 4 : Le triangle GHI

::: methode
Image de chaque sommet, puis relier.
:::

::: etape
G′ à $4$ carreaux à droite ; H′ et I′ à $1$.
:::

[IMAGE_3]

::: resultat
Triangle **G′H′I′** construit à droite du pli.
:::

::: attention Erreur fréquente
Relier les sommets dans le désordre.
:::

::: retenir À retenir
On contrôle chaque sommet image : même ligne et même distance au pli.
:::
"""

ETAPES[4537] = r"""
## Question 1 : Colorier

::: methode
Chaque case a sa jumelle à droite.
:::

::: etape
Même ligne, même nombre de cases jusqu'au pli.
:::

[IMAGE_2]

::: resultat
Six cases vertes complètent exactement le motif.
:::

::: attention Erreur fréquente
Glisser le motif au lieu de le retourner.
:::

## Question 2 : Deux correspondances

::: methode
Compter les cases jusqu'au pli.
:::

::: etape
Contre le pli à gauche : contre le pli à droite. Quatrième case : quatrième case.
:::

[IMAGE:tr4537_q2_corrige]

::: resultat
Case contre le pli vers case contre le pli ; quatrième vers quatrième.
:::

::: attention Erreur fréquente
Placer la case lointaine contre le pli.
:::

## Question 3 : Combien de cases ?

::: methode
Une jumelle pour chaque case.
:::

::: etape
$6+6=12$ ; les places comptent, pas seulement le nombre.
:::

::: resultat
$6$ cases ajoutées ; $12$ au total ; positions indispensables.
:::

::: attention Erreur fréquente
Ajouter six cases n'importe où.
:::

## Question 4 : Trois cases contre le pli

::: methode
Contre le pli à gauche, contre le pli à droite.
:::

::: etape
Les trois cases voisines du pli, côté droit, même ligne.
:::

[IMAGE_3]

::: resultat
Les **$3$ cases contre le pli** à droite.
:::

::: attention Erreur fréquente
Laisser un vide contre le pli.
:::

::: retenir À retenir
Chaque case a une jumelle sur la même ligne, à la même distance du pli.
:::
"""

ETAPES[4538] = r"""
## Question 1 : Selon l'axe vertical

::: methode
Retourner le motif de l'autre côté de l'axe vertical.
:::

::: etape
Le nouveau motif apparaît en haut à gauche.
:::

[IMAGE:tr4538_q1_corrige]

::: resultat
Deux motifs dans la moitié supérieure.
:::

::: attention Erreur fréquente
Placer le nouveau motif en bas.
:::

## Question 2 : Selon l'axe horizontal

::: methode
Retourner tout le dessin obtenu.
:::

::: etape
Les deux motifs du haut ont chacun leur image en bas.
:::

[IMAGE_2]

::: resultat
Deux motifs ajoutés en bas.
:::

::: attention Erreur fréquente
Ne retourner que le motif de départ.
:::

## Question 3 : Le compte final

::: methode
Compter motifs et sommets.
:::

::: etape
$4$ motifs ; $4\times5=20$ sommets. Sans le quart en bas à gauche, l'axe horizontal ne marche pas.
:::

::: resultat
$4$ motifs ; $20$ sommets ; les quatre quarts sont nécessaires.
:::

::: attention Erreur fréquente
S'arrêter à trois motifs.
:::

## Question 4 : Le point M

::: methode
Image par chaque axe, puis par les deux.
:::

::: etape
M à droite et en haut : images à gauche, en bas, et en bas à gauche.
:::

[IMAGE_3]

::: resultat
**$4$ points** en tout.
:::

::: attention Erreur fréquente
Oublier le point en bas à gauche.
:::

::: retenir À retenir
Avec deux axes, on reflète d'abord selon l'un, puis tout le dessin selon l'autre.
:::
"""

ETAPES[4541] = r"""
## Question 1 : D′, E′ et F′

::: methode
Axe horizontal : même colonne, même distance au pli.
:::

::: etape
D et E : $1$ carreau sous le pli, donc $1$ au-dessus ; F : $3$, donc $3$ au-dessus.
:::

::: resultat
D′ et E′ à $1$ carreau au-dessus ; F′ à $3$.
:::

::: attention Erreur fréquente
Garder la même ligne.
:::

## Question 2 : Le triangle image

::: methode
Relier D′, E′, F′, puis plier.
:::

::: etape
Le pliage superpose les deux triangles ; un point de l'axe ne bouge pas.
:::

[IMAGE_2]

::: resultat
Triangle D′E′F′ construit ; points du pli fixes.
:::

::: attention Erreur fréquente
Déplacer un point situé sur l'axe.
:::

## Question 3 : La copie de l'élève

::: methode
Comparer le déplacement de chaque sommet.
:::

::: etape
D′E′ $=4$ carreaux. D et E : $1+1=2$ ; F : $3+3=6$, pas $2$.
:::

[IMAGE:tr4541_q3_corrige]

::: resultat
D′E′ : $4$ carreaux ; F doit remonter de $6$ carreaux, pas de $2$.
:::

::: attention Erreur fréquente
Déplacer tous les sommets de la même quantité.
:::

## Question 4 : Le triangle GHI

::: methode
Même colonne, sous le pli.
:::

::: etape
G et H : $2$ carreaux au-dessus, donc $2$ au-dessous ; I : $4$, donc $4$ au-dessous.
:::

[IMAGE_3]

::: resultat
G′ et H′ à **$2$ carreaux** sous le pli, I′ à **$4$**.
:::

::: attention Erreur fréquente
Garder I′ à $2$ carreaux.
:::

::: retenir À retenir
Un symétrique n'est pas une copie déplacée : chaque point a sa propre distance au pli.
:::
"""

ALT = {
    "cours_tr_pliage": "Maison symétrique sur quadrillage : pliée sur l'axe, les deux moitiés se superposent.",
    "cours_tr_distance": "Point A à 2 carreaux à gauche de l'axe et son image A' à 2 carreaux à droite.",
    "cours_tr_horizontal": "Axe horizontal : P et son image P' dans la même colonne.",
    "cours_tr_sur_axe": "Point C sur l'axe : il est sa propre image.",
    "cours_tr_cases": "Une case à 2 cases du pli et sa jumelle verte à 2 cases de l'autre côté.",
    "tr4527_q3_corrige": "Rectangle plié sur sa diagonale : le coin replié dépasse, pas d'axe.",
    "tr4528_q1_corrige": "Carré et ses quatre axes verts : deux médianes et deux diagonales.",
    "tr4528_q2_corrige": "Rectangle non carré : deux axes verts ; la diagonale orange n'est pas un axe.",
    "tr4530_q2_corrige": "A et A' à 6 carreaux l'un de l'autre, B et B' à 2 carreaux.",
    "tr4530_q3_corrige": "A' juste en vert ; le point orange une ligne trop haut est faux.",
    "tr4532_q1_corrige": "Axe horizontal : A et B descendent dans leur colonne jusqu'à A' et B'.",
    "tr4531_q1_corrige": "Demi-maison et images vertes de ses sommets ; les points du pli restent fixes.",
    "tr4531_q3_corrige": "Maison complète : mur de 6 carreaux et toit de 8.",
    "tr4533_q3_corrige": "Papier pointé : de P à P', 4 intervalles et 5 points alignés.",
    "tr4535_q1_corrige": "A' et B' justes ; X orange à 1 carreau du pli ; C' à 2 carreaux.",
    "tr4537_q2_corrige": "Correspondances : case contre le pli et case la plus éloignée avec leurs jumelles vertes.",
    "tr4538_q1_corrige": "Motif en haut à droite et son image verte en haut à gauche.",
    "tr4541_q3_corrige": "Triangle image vert juste et copie orange glissée de 2 carreaux, fausse pour F.",
}
