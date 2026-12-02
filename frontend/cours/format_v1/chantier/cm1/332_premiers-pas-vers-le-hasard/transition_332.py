# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 332 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_332_origine : au moins 8 calculs extraits et recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4587] = r"""
## Question 1 : Lancer ou poser

::: methode
Se demander si l'on peut prévoir le numéro.
:::

::: etape
En lançant, on ne sait pas quelle face sortira. En posant la face 4, on la choisit.
:::

[IMAGE:tr4587_q1_corrige]

::: resultat
Le **lancer** est aléatoire ; poser le dé ne l'est pas.
:::

::: attention Erreur fréquente
Croire qu'utiliser un dé suffit pour faire du hasard.
:::

## Question 2 : Les issues

::: methode
Lister chaque face une fois, sans oubli ni doublon.
:::

::: etape
Tom écrit 3 deux fois et ajoute 7, qui n'existe pas sur le dé.
:::

[IMAGE:tr4587_q2_corrige]

::: resultat
Issues : **1, 2, 3, 4, 5, 6**.
:::

::: attention Erreur fréquente
Garder un doublon dans la liste.
:::

## Question 3 : Classer trois évènements

::: methode
Compter les faces qui réalisent chaque évènement.
:::

::: etape
7 : aucune face. 4 : une face sur six. De 1 à 6 : les six faces.
:::

[IMAGE_2]

::: resultat
Obtenir 7 : impossible ; obtenir 4 : possible, pas certain ; de 1 à 6 : certain.
:::

::: attention Erreur fréquente
Dire « impossible » pour obtenir 4 parce que c'est rare.
:::

## Question 4 : Un nombre pair

::: methode
Comparer les faces pour et contre.
:::

::: etape
Pairs : 2, 4, 6. Impairs : 1, 3, 5. Trois contre trois.
:::

[IMAGE_3]

::: resultat
Possible, pas certain ; **une chance sur deux**.
:::

::: attention Erreur fréquente
Oublier le 6 dans les nombres pairs.
:::

::: retenir À retenir
Une expérience est aléatoire si l'on connaît les issues sans pouvoir prévoir le résultat.
:::
"""

ETAPES[4589] = r"""
## Question 1 : La pièce

::: methode
Lister les issues et vérifier l'équilibre.
:::

::: etape
Pile ou face ; la pièce est équilibrée : une issue contre une.
:::

[IMAGE:tr4589_q1_corrige]

::: resultat
Pile a **une chance sur deux**.
:::

::: attention Erreur fréquente
Oublier que la pièce doit être équilibrée.
:::

## Question 2 : Rouge ou noir

::: methode
Compter les cartes de chaque couleur.
:::

::: etape
Rouges : $8+8=16$. Noires : $8+8=16$.
:::

[IMAGE_2]

::: resultat
16 contre 16 : **une chance sur deux**.
:::

::: attention Erreur fréquente
Compter seulement les cœurs comme cartes rouges.
:::

## Question 3 : Cœur ou rouge

::: methode
Comparer les cartes qui réalisent chaque évènement.
:::

::: etape
Cœur : 8 cartes. Rouge : 16 cartes, cœurs compris.
:::

[IMAGE:tr4589_q3_corrige]

::: resultat
Tirer une carte **rouge** est plus probable.
:::

::: attention Erreur fréquente
Penser que cœur et rouge ont la même chance.
:::

## Question 4 : Un pique

::: methode
Comparer les piques aux autres cartes.
:::

::: etape
8 piques ; $32-8=24$ autres cartes.
:::

[IMAGE_3]

::: resultat
**Moins** d'une chance sur deux.
:::

::: attention Erreur fréquente
Répondre « une chance sur quatre familles, donc une sur deux ».
:::

::: retenir À retenir
Une chance sur deux : autant de possibilités pour que contre.
:::
"""

ETAPES[4588] = r"""
## Question 1 : Les issues de couleur

::: methode
Lister les couleurs, puis compter les jetons.
:::

::: etape
Rouge : 1 jeton. Bleu : 3 jetons. $1+3=4$.
:::

::: resultat
Deux issues : rouge (1 jeton) et bleu (3 jetons).
:::

::: attention Erreur fréquente
Compter quatre issues au lieu de deux couleurs.
:::

## Question 2 : Rouge et bleu

::: methode
Comparer les jetons pour et contre.
:::

::: etape
1 rouge contre 3 bleus.
:::

[IMAGE:tr4588_q2_corrige]

::: resultat
Pas la même chance ; tirer rouge : moins d'une chance sur deux, **peu probable**.
:::

::: attention Erreur fréquente
Dire « deux couleurs, donc une chance sur deux ».
:::

## Question 3 : Ajouter des rouges

::: methode
Chercher autant de rouges que de bleus.
:::

::: etape
Il faut 3 rouges : $3-1=2$ à ajouter.
:::

[IMAGE_2]

::: resultat
**2 rouges** : 3 rouges et 3 bleus.
:::

::: attention Erreur fréquente
Ajouter 3 rouges et obtenir 4 contre 3.
:::

## Question 4 : Trois couleurs

::: methode
Comparer les rouges à tous les autres jetons.
:::

::: etape
2 rouges contre $2+2=4$ autres.
:::

[IMAGE_3]

::: resultat
Non : moins d'une chance sur deux.
:::

::: attention Erreur fréquente
Comparer les rouges aux bleus seulement.
:::

::: retenir À retenir
On compare l'évènement à toutes les autres possibilités.
:::
"""

ETAPES[4590] = r"""
## Question 1 : Les résultats

::: methode
Compter les secteurs de chaque résultat.
:::

::: etape
Perdu : 4 secteurs ; bonbon : 3 ; peluche : 1.
:::

[IMAGE:tr4590_q1_corrige]

::: resultat
Perdu, bonbon, peluche ; pas la même chance.
:::

::: attention Erreur fréquente
Dire « trois résultats, donc même chance ».
:::

## Question 2 : Gagner un lot

::: methode
Secteurs gagnants contre secteurs perdants.
:::

::: etape
$3+1=4$ gagnants contre 4 perdants.
:::

[IMAGE_2]

::: resultat
**Une chance sur deux**.
:::

::: attention Erreur fréquente
Oublier la peluche dans les lots.
:::

## Question 3 : Bonbon ou peluche

::: methode
Comparer les secteurs B et L.
:::

::: etape
Bonbon : 3 secteurs ; peluche : 1 secteur.
:::

::: resultat
Le **bonbon** est plus probable ; la peluche reste possible.
:::

::: attention Erreur fréquente
Dire que la peluche est impossible.
:::

## Question 4 : La roue repeinte

::: methode
Recompter gagnants et perdants.
:::

::: etape
$3+3=6$ gagnants contre 2 perdants.
:::

[IMAGE_3]

::: resultat
Oui : plus d'une chance sur deux, **probable**.
:::

::: attention Erreur fréquente
Dire « certain » alors que 2 secteurs perdent.
:::

::: retenir À retenir
Sur une roue à secteurs égaux, on compte les secteurs.
:::
"""

ETAPES[4591] = r"""
## Question 1 : Les perdants

::: methode
Retirer les gagnants du total.
:::

::: etape
$500-10=490$.
:::

::: resultat
**490 perdants** ; deux résultats : gagner ou perdre.
:::

::: attention Erreur fréquente
Confondre billets gagnants et perdants.
:::

## Question 2 : L'erreur de Jules

::: methode
Comparer les billets pour et contre.
:::

::: etape
10 gagnants contre 490 perdants.
:::

[IMAGE_2]

::: resultat
Jules se trompe : gagner a beaucoup moins d'une chance sur deux.
:::

::: attention Erreur fréquente
Croire que deux résultats ont toujours la même chance.
:::

## Question 3 : Classer

::: methode
Placer chaque évènement entre impossible et certain.
:::

::: etape
Gagner : 10 sur 500. Perdre : 490 sur 500. Tous les billets sont gagnants ou perdants.
:::

[IMAGE:tr4591_q3_corrige]

::: resultat
Gagner : peu probable ; perdre : probable ; gagnant ou perdant : certain. Gagner n'est pas impossible.
:::

::: attention Erreur fréquente
Dire « impossible » pour gagner.
:::

## Question 4 : Une autre tombola

::: methode
Comparer gagnants et perdants.
:::

::: etape
$500-250=250$ perdants : 250 contre 250.
:::

[IMAGE_3]

::: resultat
Oui, **une chance sur deux**.
:::

::: attention Erreur fréquente
Comparer 250 à 500 au lieu de 250 à 250.
:::

::: retenir À retenir
Peu probable ne veut pas dire impossible.
:::
"""

ETAPES[4592] = r"""
## Question 1 : Les numéros

::: methode
Chercher les faces qui réalisent chaque évènement.
:::

::: etape
A : aucune. B : 6. C : 2, 4, 6. D : 1 à 6.
:::

[IMAGE:tr4592_q1_corrige]

::: resultat
0, 1, 3 et 6 faces.
:::

::: attention Erreur fréquente
Oublier le 6 dans les pairs.
:::

## Question 2 : Ranger et placer

::: methode
Moins de faces, plus à gauche.
:::

::: etape
A (0) ; B (1) ; C (3) ; D (6).
:::

[IMAGE_2]

::: resultat
A, B, C, D : A tout à gauche, D tout à droite.
:::

::: attention Erreur fréquente
Mettre B tout à gauche.
:::

## Question 3 : C et B

::: methode
Comparer chaque évènement à son contraire.
:::

::: etape
C : 3 faces contre 3. B : 1 face contre 5, mais possible.
:::

::: resultat
C au milieu ; B à gauche du milieu, sans être impossible.
:::

::: attention Erreur fréquente
Confondre peu probable et impossible.
:::

## Question 4 : L'évènement E

::: methode
Compter les faces plus grandes que 4.
:::

::: etape
5 et 6 : 2 faces contre 4.
:::

[IMAGE_3]

::: resultat
E entre **B et C**.
:::

::: attention Erreur fréquente
Compter le 4 comme plus grand que 4.
:::

::: retenir À retenir
Sur le segment, plus un évènement a d'issues, plus il est à droite.
:::
"""

ETAPES[4593] = r"""
## Question 1 : La croix

::: methode
Lire la position de la croix sur le segment.
:::

::: etape
La croix est au milieu : une chance sur deux.
:::

::: resultat
**3 verts et 3 rouges**.
:::

::: attention Erreur fréquente
Prendre le milieu pour « certain ».
:::

## Question 2 : Colorier

::: methode
Faire deux groupes égaux.
:::

::: etape
$3+3=6$ ; 3 contre 3.
:::

[IMAGE_2]

::: resultat
3 verts, 3 rouges ; l'ordre des jetons ne compte pas.
:::

::: attention Erreur fréquente
Croire qu'une seule disposition convient.
:::

## Question 3 : Un échange

::: methode
Recompter après l'échange.
:::

::: etape
2 verts contre 4 rouges.
:::

[IMAGE:tr4593_q3_corrige]

::: resultat
Non : moins d'une chance sur deux, à gauche du milieu.
:::

::: attention Erreur fréquente
Garder une chance sur deux.
:::

## Question 4 : Vert certain

::: methode
Aucun jeton ne doit donner autre chose.
:::

::: etape
6 verts, aucun rouge.
:::

[IMAGE_3]

::: resultat
Six verts ; croix **tout à droite**.
:::

::: attention Erreur fréquente
Laisser un rouge et dire « certain ».
:::

::: retenir À retenir
On construit une chance en choisissant le nombre de jetons de chaque couleur.
:::
"""

ETAPES[4595] = r"""
## Question 1 : Les zones

::: methode
Lister les couleurs et comparer les tailles.
:::

::: etape
Bleu et orange ; la zone bleue est bien plus grande.
:::

::: resultat
Deux issues ; tailles différentes.
:::

::: attention Erreur fréquente
Compter les zones sans regarder leur taille.
:::

## Question 2 : La plus probable

::: methode
La plus grande zone est la plus probable.
:::

::: etape
Le bleu occupe plus de la moitié de la roue.
:::

[IMAGE_2]

::: resultat
**Bleu** ; plus d'une chance sur deux.
:::

::: attention Erreur fréquente
Dire « certain » pour le bleu.
:::

## Question 3 : L'erreur de Nina

::: methode
Comparer les tailles des zones, pas le nombre de couleurs.
:::

::: etape
Deux couleurs, mais une grande zone et une petite.
:::

[IMAGE:tr4595_q3_corrige]

::: resultat
Nina se trompe : il faut comparer les tailles.
:::

::: attention Erreur fréquente
Croire que deux couleurs donnent autant de chances.
:::

## Question 4 : Égaliser

::: methode
Faire deux zones de même taille.
:::

::: etape
Partager la roue en deux moitiés.
:::

[IMAGE_3]

::: resultat
Une moitié bleue, une moitié orange.
:::

::: attention Erreur fréquente
Garder des zones inégales.
:::

::: retenir À retenir
Sur une roue, c'est la taille des zones qui compte.
:::
"""

ETAPES[4594] = r"""
## Question 1 : La pluie

::: methode
Séparer le nombre d'issues et leurs chances.
:::

::: etape
Deux issues : pluie ou pas. Rien ne dit qu'elles ont la même chance.
:::

::: resultat
Non : on ne peut pas en déduire une chance sur deux.
:::

::: attention Erreur fréquente
Croire que deux issues donnent toujours une chance sur deux.
:::

## Question 2 : La pièce truquée

::: methode
Lire ce que dit l'énoncé sur chaque face.
:::

::: etape
Face est favorisée ; pile reste possible.
:::

[IMAGE:tr4594_q2_corrige]

::: resultat
Face plus probable, mais **pas certain**.
:::

::: attention Erreur fréquente
Dire que pile est impossible.
:::

## Question 3 : Après trois piles

::: methode
La pièce n'a pas de mémoire.
:::

::: etape
Pièce équilibrée : pile et face gardent la même chance.
:::

[IMAGE_2]

::: resultat
Aucune des deux prédictions n'est garantie.
:::

::: attention Erreur fréquente
Croire que face « doit » arriver.
:::

## Question 4 : Pile ou face

::: methode
Chercher les issues qui réalisent l'évènement.
:::

::: etape
« Pile ou face » : les deux issues. « Pile » : une sur deux.
:::

[IMAGE_3]

::: resultat
Pile ou face : **certain** ; pile : une chance sur deux.
:::

::: attention Erreur fréquente
Dire « probable » pour un évènement certain.
:::

::: retenir À retenir
Possible n'est pas certain, et les résultats passés ne décident pas du suivant.
:::
"""

ETAPES[4601] = r"""
## Question 1 : Compter

::: methode
Lister les couleurs, puis compter chaque groupe.
:::

::: etape
Rouge, vert, noir ; $2+3+5=10$ jetons.
:::

[IMAGE:tr4601_q1_corrige]

::: resultat
A : 2 ; B : 3 ; C : 5 ; D : 10 jetons.
:::

::: attention Erreur fréquente
Oublier une couleur dans le total.
:::

## Question 2 : Ranger

::: methode
Moins de jetons, plus à gauche.
:::

::: etape
A (2), B (3), C (5), D (10).
:::

[IMAGE_2]

::: resultat
A, B, C, D ; D certain ; C une chance sur deux.
:::

::: attention Erreur fréquente
Placer C après le milieu.
:::

## Question 3 : Noir ou pas noir

::: methode
Comparer noirs et non-noirs.
:::

::: etape
5 noirs ; $2+3=5$ non-noirs.
:::

[IMAGE:tr4601_q3_corrige]

::: resultat
Même chance ; noir n'est pas obligatoire.
:::

::: attention Erreur fréquente
Croire que la couleur la plus nombreuse sort forcément.
:::

## Question 4 : Deux rouges de plus

::: methode
Recompter les non-noirs.
:::

::: etape
5 noirs contre $4+3=7$ non-noirs.
:::

[IMAGE_3]

::: resultat
Non : moins d'une chance sur deux.
:::

::: attention Erreur fréquente
Garder 5 contre 5.
:::

::: retenir À retenir
On compte les jetons pour et contre avant de comparer.
:::
"""

ALT = {
    "cours_tr_aleatoire": "Un dé lancé, résultat inconnu : 1, 2, 3, 4, 5 ou 6.",
    "cours_tr_issues": "Quatre jetons : 2 rouges, 1 bleu, 1 vert ; issues rouge, bleu, vert.",
    "cours_tr_trois": "Avec un dé : obtenir 7 impossible, obtenir 4 possible, de 1 à 6 certain.",
    "cours_tr_comparer": "1 jeton vert et 4 jaunes : vert placé avant le milieu du segment.",
    "cours_tr_memoire": "Trois piles de suite, puis pile ou face : encore une chance sur deux.",
    "tr4587_q1_corrige": "Lancer le dé : aléatoire ; poser la face 4 : choisi.",
    "tr4587_q2_corrige": "Liste de Tom : 3 en doublon et 7 impossible en orange ; issues 1 à 6.",
    "tr4589_q1_corrige": "Pièce équilibrée : pile et face, une issue contre une.",
    "tr4589_q3_corrige": "32 cartes : 8 cœurs contre 24 ; 16 rouges contre 16 noires.",
    "tr4588_q2_corrige": "1 rouge et 3 bleus : rouge avant le milieu, peu probable.",
    "tr4590_q1_corrige": "Secteurs : perdu 4, bonbon 3, peluche 1.",
    "tr4591_q3_corrige": "Segment : gagner près de la gauche, perdre près de la droite.",
    "tr4592_q1_corrige": "A : aucun numéro ; B : 6 ; C : 2, 4, 6 ; D : 1 à 6.",
    "tr4593_q3_corrige": "2 verts et 4 rouges : vert avant le milieu du segment.",
    "tr4595_q3_corrige": "Zone bleue grande, zone orange petite : bleu plus probable.",
    "tr4594_q2_corrige": "Pièce truquée : face plus probable, pile possible.",
    "tr4601_q1_corrige": "Sac de 10 jetons : 2 rouges, 3 verts, 5 noirs.",
    "tr4601_q3_corrige": "5 jetons noirs contre 5 non-noirs (2 rouges et 3 verts).",
}
