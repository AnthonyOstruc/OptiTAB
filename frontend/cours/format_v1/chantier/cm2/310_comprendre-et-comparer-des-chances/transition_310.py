# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 310 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_310_origine : issues et chances recalculées, au moins 15 égalités, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images. Pas de \frac (le contrôle refuse « rac{ »).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4242] = r"""
## Question 1 : Toutes les issues

::: methode
Lister les faces, dans l'ordre.
:::

::: etape
$1$, $2$, $3$, $4$, $5$, $6$ ; le dé est équilibré.
:::

::: resultat
Six issues, qui ont les mêmes chances.
:::

::: attention Erreur fréquente
Oublier une face en listant.
:::

## Question 2 : Trois conditions

::: methode
Lister les favorables, puis compter.
:::

::: etape
Pairs : $2$, $4$, $6$. Multiples de $3$ : $3$, $6$. Diviseurs de $10$ : $1$, $2$, $5$.
:::

[IMAGE_2]

::: resultat
$3$ sur $6$ ; $2$ sur $6$ ; $3$ sur $6$.
:::

::: attention Erreur fréquente
Oublier $1$ parmi les diviseurs de $10$.
:::

## Question 3 : Certain ou impossible

::: methode
Compter les faces qui conviennent.
:::

::: etape
De $1$ à $6$ : toutes. Le $8$ : aucune.
:::

[IMAGE:tr4242_q3_corrige]

::: resultat
Certain : $6$ sur $6$ ; impossible : $0$ sur $6$.
:::

::: attention Erreur fréquente
Écrire « $1$ sur $6$ » pour le $8$.
:::

## Question 4 : Un évènement et son contraire

::: methode
Les deux comptes font le total.
:::

::: etape
Plus que $4$ : $5$ et $6$. Sinon : $1$, $2$, $3$, $4$. $2+4=6$.
:::

[IMAGE_3]

::: resultat
$2$ chances sur $6$ ; $4$ chances sur $6$.
:::

::: attention Erreur fréquente
Compter le $4$ comme supérieur à $4$.
:::

::: retenir À retenir
Lister les issues, puis compter les favorables : « a chances sur b ».
:::
"""

ETAPES[4243] = r"""
## Question 1 : Les issues équiprobables

::: methode
Ce sont les jetons qui ont les mêmes chances.
:::

::: etape
$2+3+5=10$ jetons identiques au toucher.
:::

::: resultat
$10$ jetons ; chaque jeton a la même chance.
:::

::: attention Erreur fréquente
Croire que chaque couleur a $1$ chance sur $3$.
:::

## Question 2 : Les favorables

::: methode
Compter les jetons de chaque couleur.
:::

::: etape
Rouge $2$, vert $3$, bleu $5$, sur $10$.
:::

[IMAGE_2]

::: resultat
Rouge $2$ sur $10$, vert $3$ sur $10$, bleu $5$ sur $10$.
:::

::: attention Erreur fréquente
Oublier d'écrire le total.
:::

## Question 3 : Bleu et pas bleu

::: methode
Comparer à la moitié de $10$.
:::

::: etape
Bleu : $5$. Pas bleu : $2+3=5$. Et $10\div2=5$.
:::

[IMAGE:tr4243_q3_corrige]

::: resultat
Autant : une chance sur deux chacun.
:::

::: attention Erreur fréquente
Dire « bleu plus probable » parce qu'il y a plus de bleus que de rouges.
:::

## Question 4 : Un sac modifié

::: methode
Changer le nombre favorable et le total.
:::

::: etape
Rouges : $2+2=4$ ; total : $10+2=12$.
:::

[IMAGE_3]

::: resultat
Rouge $4$ sur $12$ ; bleu $5$ sur $12$.
:::

::: attention Erreur fréquente
Garder le total de $10$.
:::

::: retenir À retenir
Chaque jeton est une issue : on compte les jetons, pas les couleurs.
:::
"""

ETAPES[4246] = r"""
## Question 1 : La roue A

::: methode
Quatre secteurs égaux : quatre issues équiprobables.
:::

::: etape
Numéros $1$, $2$, $3$, $4$ ; un seul secteur porte le $2$.
:::

::: resultat
$1$, $2$, $3$, $4$ ; numéro $2$ : $1$ sur $4$.
:::

::: attention Erreur fréquente
Compter les traits au lieu des secteurs.
:::

## Question 2 : L'erreur de Lina

::: methode
Vérifier la taille des secteurs.
:::

::: etape
Le $1$ occupe une moitié, le $2$ et le $3$ un quart.
:::

[IMAGE:tr4246_q2_corrige]

::: resultat
Tailles différentes : pas les mêmes chances.
:::

::: attention Erreur fréquente
Compter les numéros sans regarder les tailles.
:::

## Question 3 : Quatre quarts

::: methode
Partager la moitié en deux quarts égaux.
:::

::: etape
Le $1$ a deux quarts, le $2$ et le $3$ un quart : $2+1+1=4$.
:::

[IMAGE_2]

::: resultat
$1$ : $2$ sur $4$ ; $2$ et $3$ : $1$ sur $4$ chacun.
:::

::: attention Erreur fréquente
Oublier de partager le grand secteur.
:::

## Question 4 : « 2 ou 3 »

::: methode
Réunir les quarts favorables.
:::

::: etape
$1+1=2$ quarts.
:::

[IMAGE_3]

::: resultat
$2$ sur $4$, autant que le $1$.
:::

::: attention Erreur fréquente
Répondre $1$ sur $3$.
:::

::: retenir À retenir
Des secteurs de tailles différentes n'ont pas les mêmes chances : on partage en parts égales.
:::
"""

ETAPES[4249] = r"""
## Question 1 : Rois et figures

::: methode
Lister par famille.
:::

::: etape
Un roi par famille : $4$. Trois figures par famille : $3\times4=12$.
:::

::: resultat
$4$ sur $52$ ; $12$ sur $52$.
:::

::: attention Erreur fréquente
Compter seulement les rois parmi les figures.
:::

## Question 2 : Rang et famille

::: methode
Croiser le rang et la couleur.
:::

::: etape
As de cœur, as de carreau ; un seul neuf de trèfle.
:::

[IMAGE_2]

::: resultat
$2$ sur $52$ ; $1$ sur $52$.
:::

::: attention Erreur fréquente
Compter les quatre as.
:::

## Question 3 : Comparer

::: methode
Même total : comparer, puis regarder la moitié.
:::

::: etape
Piques $13$, as $4$ ; $52\div2=26$.
:::

[IMAGE:tr4249_q3_corrige]

::: resultat
Pique plus probable qu'as ; les deux sous la moitié.
:::

::: attention Erreur fréquente
Croire qu'un pique a plus d'une chance sur deux.
:::

## Question 4 : Une carte rouge

::: methode
Réunir cœur et carreau.
:::

::: etape
$13+13=26$, la moitié de $52$.
:::

[IMAGE_3]

::: resultat
$26$ sur $52$ : une chance sur deux.
:::

::: attention Erreur fréquente
Oublier le carreau.
:::

::: retenir À retenir
Avec beaucoup d'issues, on les organise : famille, rang, couleur.
:::
"""

ETAPES[4255] = r"""
## Question 1 : Les deux sacs

::: methode
Compter les rouges et le total de chaque sac.
:::

::: etape
A : $3+3=6$. B : $4+6=10$.
:::

::: resultat
A : $3$ sur $6$ ; B : $4$ sur $10$.
:::

::: attention Erreur fréquente
Comparer seulement $3$ et $4$ rouges.
:::

## Question 2 : La moitié

::: methode
Comparer chaque compte à la moitié du sac.
:::

::: etape
$6\div2=3$ : A fait la moitié. $10\div2=5$ : B a $4$, moins.
:::

[IMAGE:tr4255_q2_corrige]

::: resultat
A : une chance sur deux ; B : moins ; choisir A.
:::

::: attention Erreur fréquente
Choisir B parce qu'il a plus de rouges.
:::

## Question 3 : Sur $30$

::: methode
Ramener les deux totaux à $30$.
:::

::: etape
$3\times5=15$ sur $30$ ; $4\times3=12$ sur $30$.
:::

[IMAGE_2]

::: resultat
$15$ contre $12$ : le total compte aussi.
:::

::: attention Erreur fréquente
Multiplier seulement le total.
:::

## Question 4 : Équilibrer B

::: methode
Ajouter des rouges jusqu'à la moitié.
:::

::: etape
$4+2=6$ et $10+2=12$ : $12\div2=6$.
:::

[IMAGE_3]

::: resultat
Ajouter $2$ rouges.
:::

::: attention Erreur fréquente
Ajouter $1$ rouge : $5$ sur $11$, pas la moitié.
:::

::: retenir À retenir
Pour comparer, on regarde le favorable et le total, ou on ramène à un même total.
:::
"""

ETAPES[4251] = r"""
## Question 1 : Un nouveau lancer

::: methode
Lister les issues d'un lancer.
:::

::: etape
Pile ou face, pièce équilibrée.
:::

[IMAGE_2]

::: resultat
Pile : $1$ sur $2$ ; face : $1$ sur $2$.
:::

::: attention Erreur fréquente
Tenir compte des trois piles.
:::

## Question 2 : Mila a-t-elle raison ?

::: methode
Les lancers sont indépendants.
:::

::: etape
La pièce ne se souvient pas des lancers précédents.
:::

::: resultat
Non : les résultats précédents ne changent rien.
:::

::: attention Erreur fréquente
Croire que face doit « rattraper ».
:::

## Question 3 : Chance et résultat

::: methode
Une chance n'impose pas un résultat.
:::

::: etape
Dix lancers peuvent donner $6$ piles et $4$ faces : $6+4=10$.
:::

[IMAGE:tr4251_q3_corrige]

::: resultat
Non ; dans un sac, remettre le jeton et mélanger.
:::

::: attention Erreur fréquente
Prévoir exactement $5$ piles.
:::

## Question 4 : Encore un lancer

::: methode
Même pièce, mêmes conditions.
:::

::: etape
Le cinquième lancer est indépendant des quatre premiers.
:::

[IMAGE_3]

::: resultat
$1$ chance sur $2$.
:::

::: attention Erreur fréquente
Penser que pile est devenu « moins probable ».
:::

::: retenir À retenir
Une pièce équilibrée n'a pas de mémoire : chaque lancer donne $1$ chance sur $2$.
:::
"""

ETAPES[4252] = r"""
## Question 1 : Chaque chemin

::: methode
Une branche par issue, à chaque lancer.
:::

::: etape
$2\times2=4$ chemins : PP, PF, FP, FF.
:::

[IMAGE_2]

::: resultat
(P ; P), (P ; F), (F ; P), (F ; F) ; l'ordre compte.
:::

::: attention Erreur fréquente
Confondre (P ; F) et (F ; P).
:::

## Question 2 : Exactement et au moins

::: methode
Tester chaque couple.
:::

::: etape
Exactement un P : PF, FP. Au moins un P : PP, PF, FP.
:::

[IMAGE:tr4252_q2_corrige]

::: resultat
$2$ sur $4$ ; $3$ sur $4$.
:::

::: attention Erreur fréquente
Oublier PP dans « au moins un ».
:::

## Question 3 : Deux résultats identiques

::: methode
Chercher PP et FF.
:::

::: etape
PP et FF : $2$ couples.
:::

::: resultat
$2$ sur $4$, autant qu'« exactement un P ».
:::

::: attention Erreur fréquente
Compter seulement PP.
:::

## Question 4 : Aucun pile

::: methode
C'est le contraire de « au moins un pile ».
:::

::: etape
Seul FF : $4-3=1$.
:::

[IMAGE_3]

::: resultat
$1$ sur $4$ ; avec « au moins un pile », on fait $4$ sur $4$.
:::

::: attention Erreur fréquente
Répondre $0$ sur $4$.
:::

::: retenir À retenir
Un arbre garde l'ordre : deux lancers donnent quatre couples équiprobables.
:::
"""

ETAPES[4254] = r"""
## Question 1 : Les seize couples

::: methode
Ligne : premier tour ; colonne : second.
:::

::: etape
$4\times4=16$ cases ; (2 ; 3) occupe une seule case.
:::

[IMAGE_2]

::: resultat
$16$ couples ; (2 ; 3) : $1$ sur $16$.
:::

::: attention Erreur fréquente
Confondre (2 ; 3) et (3 ; 2).
:::

## Question 2 : La somme 5

::: methode
Calculer la somme de chaque case.
:::

::: etape
$1+4=5$, $2+3=5$, $3+2=5$, $4+1=5$.
:::

[IMAGE:tr4254_q2_corrige]

::: resultat
$4$ sur $16$.
:::

::: attention Erreur fréquente
Oublier les couples inversés.
:::

## Question 3 : Toutes les sommes ?

::: methode
Compter les cases de chaque somme.
:::

::: etape
Somme $2$ : seulement $1+1$. Somme $5$ : $4$ cases.
:::

::: resultat
Non : $1$ sur $16$ contre $4$ sur $16$.
:::

::: attention Erreur fréquente
Croire que les $7$ sommes ont les mêmes chances.
:::

## Question 4 : Les doubles

::: methode
Lire la diagonale du tableau.
:::

::: etape
(1 ; 1), (2 ; 2), (3 ; 3), (4 ; 4).
:::

[IMAGE_3]

::: resultat
$4$ chances sur $16$.
:::

::: attention Erreur fréquente
Compter aussi (1 ; 4).
:::

::: retenir À retenir
Un tableau recense tous les couples : on compte les cases favorables sur $16$.
:::
"""

ETAPES[4257] = r"""
## Question 1 : Colorier

::: methode
$3$ favorables sur $8$.
:::

::: etape
$3$ verts et $5$ bleus : $3+5=8$ ; tirer sans regarder, après mélange.
:::

[IMAGE_2]

::: resultat
$3$ verts et $5$ bleus.
:::

::: attention Erreur fréquente
Colorier $3$ bleus.
:::

## Question 2 : Bleu et moitié

::: methode
Compter les bleus, puis comparer à $8\div2=4$.
:::

::: etape
Bleu : $5$ sur $8$. Vert : $3$, moins que $4$.
:::

::: resultat
Bleu $5$ sur $8$ ; vert sous la moitié.
:::

::: attention Erreur fréquente
Oublier de comparer à $4$.
:::

## Question 3 : Le minimum

::: methode
Atteindre $4$ verts sur $8$.
:::

::: etape
$3+1=4$ : un seul jeton bleu devient vert.
:::

[IMAGE:tr4257_q3_corrige]

::: resultat
Recolorier $1$ jeton ; sans changement, on reste à $3$ sur $8$.
:::

::: attention Erreur fréquente
Ajouter un jeton : on doit en garder $8$.
:::

## Question 4 : Trois chances sur quatre

::: methode
Ramener $3$ sur $4$ à un total de $8$.
:::

::: etape
$3\times2=6$ et $4\times2=8$.
:::

[IMAGE_3]

::: resultat
$6$ jetons verts.
:::

::: attention Erreur fréquente
Colorier $3$ verts.
:::

::: retenir À retenir
Fabriquer un sac : le nombre de jetons favorables donne les chances.
:::
"""

ETAPES[4262] = r"""
## Question 1 : Chaque jeu

::: methode
Compter dans chaque expérience.
:::

::: etape
A : $3$ verts sur $8$. B : $(1;4)$, $(2;3)$, $(3;2)$, $(4;1)$ sur $16$.
:::

::: resultat
A : $3$ sur $8$ ; B : $4$ sur $16$.
:::

::: attention Erreur fréquente
Compter $7$ sommes possibles pour B.
:::

## Question 2 : Sur $16$

::: methode
Ramener A à $16$ issues.
:::

::: etape
$3\times2=6$ et $8\times2=16$ : $6$ sur $16$.
:::

[IMAGE:tr4262_q2_corrige]

::: resultat
A : $6$ sur $16$, plus que $4$ sur $16$.
:::

::: attention Erreur fréquente
Comparer $3$ et $4$ directement.
:::

## Question 3 : Rééquilibrer B

::: methode
Il faut $6$ couples gagnants.
:::

::: etape
$6-4=2$ : ajouter (1 ; 1) et (4 ; 4), par exemple.
:::

[IMAGE_2]

::: resultat
Deux couples de plus : $6$ sur $16$, comme A.
:::

::: attention Erreur fréquente
Ajouter un couple déjà gagnant.
:::

## Question 4 : Rééquilibrer A

::: methode
Ajouter des verts jusqu'à la moitié.
:::

::: etape
$3+2=5$ et $8+2=10$ : $10\div2=5$.
:::

[IMAGE_3]

::: resultat
Ajouter $2$ verts.
:::

::: attention Erreur fréquente
Ajouter $1$ vert : $4$ sur $9$.
:::

::: retenir À retenir
Pour comparer deux jeux, on ramène leurs chances à un même total.
:::
"""

ALT = {
    "cours_compter": "Sac de 5 jetons dont 2 rouges entourés : 2 chances sur 5.",
    "cours_contraire": "Dé : pairs 2, 4, 6 en vert et impairs 1, 3, 5 en orange, 3 sur 6 chacun.",
    "cours_meme_total": "3 sur 8 et 6 sur 16 : la même part sur deux bandes de même longueur.",
    "cours_remise": "Sac remis : rouge 2 sur 5 comme avant ; sans remise : rouge 1 sur 4.",
    "cours_moitie": "Bandes de 6 : 2 sur 6 moins, 3 sur 6 autant, 4 sur 6 plus qu'une chance sur deux.",
    "tr4242_q3_corrige": "Faces de 1 à 6 toutes favorables : 6 sur 6 ; pas de face 8 : 0 sur 6.",
    "tr4243_q3_corrige": "Dix jetons : 5 bleus entourés de vert, 5 autres d'orange, une chance sur deux chacun.",
    "tr4246_q2_corrige": "Roue B : le 1 occupe la moitié, le 2 et le 3 un quart chacun.",
    "tr4249_q3_corrige": "Sur 52 cartes : 13 piques et 4 as, tous deux sous la moitié, 26.",
    "tr4255_q2_corrige": "Sac A : 3 rouges sur 6, la moitié ; sac B : 4 sur 10, moins que la moitié.",
    "tr4251_q3_corrige": "Dix lancers possibles : 6 piles et 4 faces.",
    "tr4252_q2_corrige": "Tableau des quatre couples : exactement un P pour 2, au moins un P pour 3.",
    "tr4254_q2_corrige": "Tableau des sommes des deux tours : la somme 5 dans 4 cases sur 16.",
    "tr4257_q3_corrige": "Huit jetons : 3 verts et 5 bleus, puis un bleu recolorié, 4 verts et 4 bleus.",
    "tr4262_q2_corrige": "Jeu A : 6 sur 16 ; jeu B : 4 sur 16 ; A donne plus de chances.",
}
