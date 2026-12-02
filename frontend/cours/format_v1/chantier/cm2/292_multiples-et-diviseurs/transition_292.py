# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 292 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_292_origine : listes de diviseurs et de multiples (sympy), toutes les égalités, une méthode et un résultat
# par question, figures recalculées.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3865: "tr3865_enonce", 3871: "tr3871_enonce", 3873: "tr3873_enonce", 3879: "tr3879_enonce",
          3884: "tr3884_enonce"}

ETAPES = {}

ETAPES[3864] = r"""
## Question 1 : Former les sachets

::: methode
Combien de fois $6$ dans $24$ ?
:::

::: etape
$6\times4=24$ : il ne reste rien.
:::

[IMAGE_2]

::: resultat
$4$ sachets ; $24=6\times4$.
:::

::: attention Erreur fréquente
Répondre $6$ : c'est la taille d'un sachet, pas leur nombre.
:::

## Question 2 : Employer les mots

::: methode
Le produit $24=6\times4$ donne les deux phrases.
:::

::: etape
Le multiple est le grand nombre, le diviseur le petit.
:::

::: resultat
« $24$ est un multiple de $6$ » ; « $6$ est un diviseur de $24$ ».
:::

::: attention Erreur fréquente
Écrire « $24$ divise $6$ » : les mots sont inversés.
:::

## Question 3 : Tester $25$

::: methode
Chercher un reste.
:::

::: etape
$25=6\times4+1$.
:::

[IMAGE:tr3864_q3_corrige]

::: resultat
Non : il reste $1$ jeton.
:::

::: attention Erreur fréquente
Croire qu'un jeton de plus fait un sachet de plus : il en faudrait $30$, car $6\times5=30$.
:::

## Question 4 : Toutes les tailles possibles

::: methode
Chercher les produits égaux à $24$.
:::

::: etape
$24=2\times12=3\times8=4\times6$.
:::

[IMAGE_3]

::: resultat
$2$, $3$, $4$, $6$, $8$ ou $12$ jetons.
:::

::: attention Erreur fréquente
Oublier $8$ et $12$, l'autre nombre de chaque paire.
:::

::: retenir
Un diviseur permet de ranger sans reste ; chaque produit donne deux diviseurs.
:::
"""

ETAPES[3865] = r"""
## Question 1 : Appliquer les trois critères

::: methode
Regarder le chiffre des unités.
:::

::: etape
$120$ finit par $0$, $132$ par $2$, $145$ par $5$.
:::

[IMAGE:tr3865_q1_corrige]

::: resultat
$120$ : par $2$, $5$ et $10$. $132$ : par $2$ seulement. $145$ : par $5$ seulement.
:::

::: attention Erreur fréquente
Regarder le premier chiffre au lieu du dernier.
:::

## Question 2 : Vérifier une affirmation

::: methode
Un contre-exemple suffit.
:::

::: etape
$145$ finit par $5$ : divisible par $5$, mais pas par $10$.
:::

::: resultat
Non, Lina a tort.
:::

::: attention Erreur fréquente
Retourner la phrase : divisible par $10$ entraîne divisible par $5$, pas l'inverse.
:::

## Question 3 : Le plus petit nombre de trois chiffres

::: methode
Divisible par $2$ et par $5$ : finir par $0$.
:::

::: etape
Le plus petit nombre de trois chiffres, $100$, finit par $0$.
:::

::: resultat
$100$.
:::

::: attention Erreur fréquente
Répondre $110$ : $100$ convient déjà.
:::

## Question 4 : Compléter un nombre

::: methode
Pair, mais sans $0$ au bout.
:::

::: etape
Chiffres pairs : $0$, $2$, $4$, $6$, $8$ ; on écarte $0$.
:::

[IMAGE_1]

::: resultat
$132$, $134$, $136$, $138$.
:::

::: attention Erreur fréquente
Garder $130$ : il est divisible par $10$.
:::

::: retenir
Pour $2$, $5$ et $10$, seul le chiffre des unités compte.
:::
"""

ETAPES[3866] = r"""
## Question 1 : Chercher les dimensions

::: methode
Chercher les produits égaux à $18$, dans l'ordre.
:::

::: etape
$18=1\times18=2\times9=3\times6$ ; $4$ et $5$ ne conviennent pas.
:::

[IMAGE_2]

::: resultat
$1\times18$, $2\times9$, $3\times6$.
:::

::: attention Erreur fréquente
Compter $6\times3$ comme un autre rectangle : c'est le même, tourné.
:::

## Question 2 : Donner la liste complète

::: methode
Chaque paire donne deux diviseurs.
:::

::: etape
On rassemble les nombres des trois paires et on les range.
:::

::: resultat
$1$ ; $2$ ; $3$ ; $6$ ; $9$ ; $18$. Trois rectangles.
:::

::: attention Erreur fréquente
Oublier $1$ et $18$, la paire du rectangle en ligne.
:::

## Question 3 : Avec dix-neuf carrés

::: methode
Chercher les produits égaux à $19$.
:::

::: etape
$19=1\times19$ ; avec $2$ rangées, $19=2\times9+1$.
:::

[IMAGE:tr3866_q3_corrige]

::: resultat
Un seul rectangle, de $1$ sur $19$.
:::

::: attention Erreur fréquente
Répondre « aucun » : la ligne de $19$ carrés est un rectangle.
:::

## Question 4 : Avec vingt carrés

::: methode
Même méthode avec $20$.
:::

::: etape
$20=1\times20=2\times10=4\times5$ ; $3$ ne convient pas.
:::

[IMAGE_3]

::: resultat
Trois rectangles ; diviseurs : $1$ ; $2$ ; $4$ ; $5$ ; $10$ ; $20$.
:::

::: attention Erreur fréquente
Ajouter $3$ : $20=3\times6+2$.
:::

::: retenir
Les rectangles de $n$ carrés donnent les paires de diviseurs de $n$.
:::
"""

ETAPES[3871] = r"""
## Question 1 : Tester $8$

::: methode
Chercher un produit exact.
:::

::: etape
$8\times12=96$.
:::

[IMAGE:tr3871_q1_corrige]

::: resultat
Oui : $8$ divise $96$.
:::

::: attention Erreur fréquente
Répondre non parce que la table de $8$ s'arrête à $80$ : on la prolonge.
:::

## Question 2 : Tester $7$

::: methode
Encadrer par la table de $7$.
:::

::: etape
$7\times13=91$ et $7\times14=98$ : $93=7\times13+2$.
:::

[IMAGE:tr3871_q2_corrige]

::: resultat
Non : il reste $2$.
:::

::: attention Erreur fréquente
Juger sur le chiffre des unités : il ne sert que pour $2$, $5$ et $10$.
:::

## Question 3 : Trouver quatre diviseurs

::: methode
Deux produits donnent quatre diviseurs.
:::

::: etape
$60=2\times30=5\times12$.
:::

::: resultat
Par exemple $2$, $5$, $12$ et $30$.
:::

::: attention Erreur fréquente
Écrire deux fois le même nombre : il en faut quatre différents.
:::

## Question 4 : Tester $6$ et $9$

::: methode
Tester chacun par un produit.
:::

::: etape
$60=6\times10$ ; $9\times6=54$ et $9\times7=63$, donc $60=9\times6+6$.
:::

[IMAGE_1]

::: resultat
$6$ divise $60$ ; $9$ ne divise pas $60$.
:::

::: attention Erreur fréquente
Croire que $9$ divise $60$ parce que $6$ le divise.
:::

::: retenir
Produit exact : oui. Reste non nul : non.
:::
"""

ETAPES[3873] = r"""
## Question 1 : Compléter la recherche

::: methode
Chercher toutes les paires, dans l'ordre.
:::

::: etape
$24=1\times24=2\times12=3\times8=4\times6$.
:::

[IMAGE:tr3873_q1_corrige]

::: resultat
$1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $8$ ; $12$ ; $24$. Noé avait oublié $8$ et $12$.
:::

::: attention Erreur fréquente
Garder seulement le premier nombre de chaque paire.
:::

## Question 2 : Étudier $25$

::: methode
Une paire de deux nombres égaux ne compte qu'une fois.
:::

::: etape
$25=1\times25=5\times5$ ; $2$, $3$ et $4$ ne conviennent pas.
:::

::: resultat
Non : $1$ ; $5$ ; $25$.
:::

::: attention Erreur fréquente
Écrire $5$ deux fois dans la liste.
:::

## Question 3 : Tous les diviseurs de $40$

::: methode
Les paires, dans l'ordre.
:::

::: etape
$40=1\times40=2\times20=4\times10=5\times8$.
:::

[IMAGE:tr3873_q3_corrige]

::: resultat
$1$ ; $2$ ; $4$ ; $5$ ; $8$ ; $10$ ; $20$ ; $40$.
:::

::: attention Erreur fréquente
Oublier les grands nombres des paires : $8$, $10$, $20$.
:::

## Question 4 : Des nombres à deux diviseurs

::: methode
Chercher un produit autre que $1$ fois le nombre.
:::

::: etape
$21=3\times7$ et $27=3\times9$ ; pour $23$ et $29$, aucun.
:::

[IMAGE_1]

::: resultat
$23$ et $29$.
:::

::: attention Erreur fréquente
Garder $21$ ou $27$ parce qu'ils sont impairs.
:::

::: retenir
Une liste complète se construit par paires, sans doublon.
:::
"""

ETAPES[3874] = r"""
## Question 1 : Construire les deux listes

::: methode
Les paires de chaque nombre.
:::

::: etape
$20=1\times20=2\times10=4\times5$ ; $30=1\times30=2\times15=3\times10=5\times6$.
:::

::: resultat
$20$ : $1$, $2$, $4$, $5$, $10$, $20$. $30$ : $1$, $2$, $3$, $5$, $6$, $10$, $15$, $30$.
:::

::: attention Erreur fréquente
Oublier $6$ et $15$ pour $30$.
:::

## Question 2 : Garder les nombres communs

::: methode
Garder ce qui est dans les deux listes.
:::

::: etape
$6$ divise $30$, mais $20=6\times3+2$.
:::

[IMAGE_2]

::: resultat
$1$ ; $2$ ; $5$ ; $10$. $6$ ne convient pas.
:::

::: attention Erreur fréquente
Garder $6$ parce qu'il est dans une des listes.
:::

## Question 3 : Le plus grand diviseur commun

::: methode
Le plus grand nombre de la liste commune.
:::

::: etape
Parmi $1$, $2$, $5$ et $10$.
:::

::: resultat
$10$.
:::

::: attention Erreur fréquente
Répondre $30$ : il ne divise pas $20$.
:::

## Question 4 : Les sacs de billes

::: methode
Le plus grand nombre de sacs : le plus grand diviseur commun.
:::

::: etape
$20\div10=2$ et $30\div10=3$.
:::

[IMAGE_3]

::: resultat
$10$ sacs, chacun avec $2$ billes et $3$ calots.
:::

::: attention Erreur fréquente
Faire $5$ sacs : c'est possible, mais ce n'est pas le plus grand nombre.
:::

::: retenir
Le plus grand nombre de groupes identiques : le plus grand diviseur commun.
:::
"""

ETAPES[3879] = r"""
## Question 1 : Choisir les commandes

::: methode
Lire le chiffre des unités.
:::

::: etape
$1\,240$ finit par $0$, $1\,375$ par $5$, $2\,418$ par $8$.
:::

[IMAGE:tr3879_q1_corrige]

::: resultat
Par $10$ : $1\,240$. Par $5$ : $1\,240$ et $1\,375$. Par $2$ : $1\,240$ et $2\,418$.
:::

::: attention Erreur fréquente
Oublier $1\,240$ dans les paquets de $5$ et de $2$.
:::

## Question 2 : Choisir l'unité

::: methode
Le chiffre des unités décide.
:::

::: etape
Par $5$ : $0$ ou $5$. Par $10$ : $0$.
:::

[IMAGE:tr3879_q2_corrige]

::: resultat
Paquets de $5$ : $0$ ou $5$ ; paquets de $10$ : $0$.
:::

::: attention Erreur fréquente
Accepter $5$ pour les paquets de $10$.
:::

## Question 3 : Compter les paquets de $10$

::: methode
Le nombre de dizaines : cacher le dernier chiffre.
:::

::: etape
$1\,240=124\times10$.
:::

::: resultat
$124$ paquets.
:::

::: attention Erreur fréquente
Répondre $12$ : c'est le nombre de centaines.
:::

## Question 4 : Compter les paquets de $5$

::: methode
Découper $1\,375$ en morceaux faciles.
:::

::: etape
$1\,000\div5=200$ ; $350\div5=70$ ; $25\div5=5$ ; $200+70+5=275$.
:::

[IMAGE_1]

::: resultat
$275$ paquets ; contrôle : $275\times5=1\,375$.
:::

::: attention Erreur fréquente
Diviser seulement $1\,000$ et oublier le reste.
:::

::: retenir
Le chiffre des unités dit si l'on peut ; une division dit combien de paquets.
:::
"""

ETAPES[3881] = r"""
## Question 1 : Lister les possibilités

::: methode
Le nombre de sachets divise $18$ et $24$.
:::

::: etape
Diviseurs de $18$ : $1$, $2$, $3$, $6$, $9$, $18$. Diviseurs de $24$ : $1$, $2$, $3$, $4$, $6$, $8$, $12$, $24$.
:::

[IMAGE_2]

::: resultat
$1$, $2$, $3$ ou $6$ sachets.
:::

::: attention Erreur fréquente
Partager le total, $42$ : $7$ divise $42$, mais pas $18$.
:::

## Question 2 : Composer le plus grand nombre de sachets

::: methode
Le plus grand diviseur commun, puis la composition.
:::

::: etape
$18\div6=3$ ; $24\div6=4$.
:::

[IMAGE_3]

::: resultat
$6$ sachets de $3$ ronds et $4$ carrés : $6\times3=18$ et $6\times4=24$.
:::

::: attention Erreur fréquente
Confondre le nombre de sachets et le contenu d'un sachet.
:::

## Question 3 : Trois sachets

::: methode
Partager chaque collection en $3$.
:::

::: etape
$18\div3=6$ ; $24\div3=8$.
:::

[IMAGE:tr3881_q3_corrige]

::: resultat
$6$ ronds et $8$ carrés dans chaque sachet.
:::

::: attention Erreur fréquente
Partager seulement les ronds.
:::

## Question 4 : Quatre sachets ?

::: methode
Chercher un reste.
:::

::: etape
$18=4\times4+2$.
:::

[IMAGE_4]

::: resultat
Il resterait $2$ ronds : $4$ ne divise pas $18$.
:::

::: attention Erreur fréquente
Tester seulement $24$ : $4$ divise $24$, mais pas $18$.
:::

::: retenir
Le nombre de sachets identiques divise chaque collection.
:::
"""

ETAPES[3882] = r"""
## Question 1 : Écrire les longueurs

::: methode
Écrire la table de chaque longueur.
:::

::: etape
On s'arrête avant $50$ : $6\times9=54$ et $8\times7=56$ dépassent.
:::

::: resultat
$6$, $12$, $18$, $24$, $30$, $36$, $42$, $48$ cm ; $8$, $16$, $24$, $32$, $40$, $48$ cm.
:::

::: attention Erreur fréquente
Ajouter $54$ ou $56$ : c'est plus que $50$ cm.
:::

## Question 2 : Comparer et construire

::: methode
Garder les nombres des deux listes.
:::

::: etape
$24$ et $48$ ; $24=6\times4=8\times3$.
:::

[IMAGE_2]

::: resultat
$24$ cm et $48$ cm. Pour $24$ cm : $4$ baguettes de $6$ cm ou $3$ de $8$ cm.
:::

::: attention Erreur fréquente
Calculer $6+8=14$ : un chemin n'a qu'une sorte de baguettes.
:::

## Question 3 : Avec $6$ cm et $9$ cm

::: methode
Écrire la table de $9$ et tester chaque nombre avec $6$.
:::

::: etape
$9$ non ; $18=6\times3$ oui.
:::

[IMAGE:tr3882_q3_corrige]

::: resultat
$18$ cm.
:::

::: attention Erreur fréquente
Répondre $54$, soit $6\times9$ : c'est commun, mais pas le plus court.
:::

## Question 4 : Un chemin de $48$ cm

::: methode
Diviser $48$ par chaque longueur.
:::

::: etape
$48\div6=8$ ; $48\div8=6$.
:::

[IMAGE_3]

::: resultat
$8$ baguettes de $6$ cm, ou $6$ baguettes de $8$ cm.
:::

::: attention Erreur fréquente
Échanger les deux nombres de baguettes.
:::

::: retenir
Une même longueur avec deux sortes de baguettes : un multiple commun.
:::
"""

ETAPES[3884] = r"""
## Question 1 : Choisir le nombre de lots

::: methode
Le nombre de lots divise $12$ et $20$.
:::

::: etape
$12=5\times2+2$ : $5$ ne convient pas. Diviseurs communs : $1$, $2$, $4$.
:::

[IMAGE:tr3884_q1_corrige]

::: resultat
Non pour $5$ ; $1$, $2$ ou $4$ lots.
:::

::: attention Erreur fréquente
Accepter $5$ parce qu'il divise $20$.
:::

## Question 2 : Composer les lots

::: methode
Partager chaque couleur par $4$.
:::

::: etape
$12\div4=3$ ; $20\div4=5$.
:::

[IMAGE:tr3884_q2_corrige]

::: resultat
$4$ lots, chacun avec $3$ rubans bleus et $5$ jaunes.
:::

::: attention Erreur fréquente
Choisir $2$ lots : c'est possible, mais pas le plus grand nombre.
:::

## Question 3 : Retrouver les clignotements communs

::: methode
Les multiples communs de $9$ et de $12$ jusqu'à $60$.
:::

::: etape
$9$, $18$, $27$, $36$, $45$, $54$ et $12$, $24$, $36$, $48$, $60$.
:::

[IMAGE_1]

::: resultat
À $36$ secondes seulement.
:::

::: attention Erreur fréquente
Compter l'instant $0$ : la question dit « après le départ ».
:::

## Question 4 : Tester le billet

::: methode
Le chiffre des unités.
:::

::: etape
$3\,450$ finit par $0$.
:::

[IMAGE_2]

::: resultat
Oui : par $2$, par $5$ et par $10$.
:::

::: attention Erreur fréquente
Répondre non pour $2$ : $0$ est pair.
:::

::: retenir
Un partage : des diviseurs communs. Un rendez-vous : des multiples communs.
:::
"""

ALT = {
    "cours_test7": "Bonds de 7 jusqu'à 84 : 84 = 7 × 12 ; 86 est 2 plus loin, 7 ne divise pas 86.",
    "cours_criteres": "Tableau : 2 350 divisible par 2, 5 et 10 ; 1 275 seulement par 5 ; 408 seulement par 2.",
    "cours_paires36": "Diviseurs de 36 reliés par paires : 1 et 36, 2 et 18, 3 et 12, 4 et 9 ; 6 avec lui-même.",
    "cours_trousses": "Huit trousses de 2 crayons bleus et 3 crayons rouges : 16 bleus et 24 rouges.",
    "cours_bus": "Bus toutes les 10 min, tramway toutes les 15 min : ensemble à 30 min et à 60 min.",
    "tr3865_enonce": "Tableau à compléter : 120, 132 et 145, divisibles par 2, par 5, par 10 ?",
    "tr3871_enonce": "96 objets en boîtes de 8 ? 93 objets en boîtes de 7 ? 60 objets en boîtes de 6 ou de 9 ?",
    "tr3873_enonce": "La liste de Noé : 1, 2, 3, 4, 6, 24.",
    "tr3879_enonce": "Trois commandes : 1 240, 1 375 et 2 418 étiquettes.",
    "tr3884_enonce": "12 rubans bleus, 20 rubans jaunes ; lampe A toutes les 9 s, lampe B toutes les 12 s ; billet 3 450.",
    "tr3864_q3_corrige": "25 jetons : 4 sachets de 6 et 1 jeton qui reste.",
    "tr3865_q1_corrige": "120 : oui par 2, 5 et 10 ; 132 : oui par 2 seulement ; 145 : oui par 5 seulement.",
    "tr3866_q3_corrige": "19 carrés : un seul rectangle de 1 sur 19 ; en 2 rangées de 9, un carré de trop.",
    "tr3871_q1_corrige": "96 carrés en 8 rangées de 12, sans reste.",
    "tr3871_q2_corrige": "93 carrés : 7 rangées de 13 et 2 carrés de reste.",
    "tr3873_q1_corrige": "Diviseurs de 24 reliés par paires : 1 et 24, 2 et 12, 3 et 8, 4 et 6 ; 8 et 12 entourés.",
    "tr3873_q3_corrige": "Diviseurs de 40 reliés par paires : 1 et 40, 2 et 20, 4 et 10, 5 et 8.",
    "tr3879_q1_corrige": "1 240 : par 10, 5 et 2 ; 1 375 : par 5 seulement ; 2 418 : par 2 seulement.",
    "tr3879_q2_corrige": "Chiffre des unités de 1 37… : 0 ou 5 pour des paquets de 5, 0 seulement pour des paquets de 10.",
    "tr3881_q3_corrige": "Trois sachets de 6 ronds et 8 carrés.",
    "tr3882_q3_corrige": "Bonds de 6 et de 9 jusqu'à 36 : longueurs communes 18 et 36 ; la plus courte est 18 cm.",
    "tr3884_q1_corrige": "Diviseurs de 12 et de 20 : communs 1, 2 et 4.",
    "tr3884_q2_corrige": "Quatre lots de 3 rubans bleus et 5 rubans jaunes.",
}
