# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 315 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_315_origine : au moins 80 formules extraites et recalculées, divisions posées, une méthode et un résultat par
# question, « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4337] = r"""
## Question 1 : Cinq enfants

::: methode
Partage en $5$ parts égales : on cherche la taille d'une part.
:::

::: etape
$30\div5=6$, car $5\times6=30$. Ici, $5$ est le nombre de parts.
:::

::: resultat
$6$ jetons par enfant.
:::

::: attention Erreur fréquente
Répondre « $6$ pochettes » : ici on cherche des jetons.
:::

## Question 2 : Des pochettes de cinq

::: methode
Groupes de $5$ : on cherche le nombre de groupes.
:::

::: etape
$30=5\times6$. Ici, $5$ est la taille d'une pochette.
:::

[IMAGE_2]

::: resultat
$6$ pochettes complètes.
:::

::: attention Erreur fréquente
Croire que $5$ veut dire la même chose dans les deux questions.
:::

## Question 3 : 32 jetons, puis 3

::: methode
Donner autant à chacun ; ce qui ne fait pas un tour complet est le reste.
:::

::: etape
$32=5\times6+2$ et $2<5$. Avec $3$ jetons : $3=5\times0+3$.
:::

[IMAGE:tr4337_q3_corrige]

::: resultat
$6$ chacun, reste $2$. Avec $3$ jetons : $0$ chacun, reste $3$.
:::

::: attention Erreur fréquente
Donner $7$ jetons à certains : les parts doivent être égales.
:::

## Question 4 : 27 jetons pour 4

::: methode
Chercher dans la table de $4$ le plus grand produit qui ne dépasse pas $27$.
:::

::: etape
$4\times6=24$ et $4\times7=28$. Donc $27=4\times6+3$, avec $3<4$.
:::

[IMAGE_3]

::: resultat
**$6$ jetons** chacun ; il en **reste $3$**.
:::

::: attention Erreur fréquente
Prendre $7$ : il faudrait $28$ jetons.
:::

::: retenir À retenir
Le même calcul répond à deux questions : la taille d'une part, ou le nombre de groupes.
:::
"""

ETAPES[4332] = r"""
## Question 1 : La table de 9

::: methode
Multiplier $9$ par $1$, $2$, $3$, $4$, $5$.
:::

::: etape
$9\times1=9$ ; $9\times2=18$ ; $9\times3=27$ ; $9\times4=36$ ; $9\times5=45$.
:::

[IMAGE_2]

::: resultat
$9$ ; $18$ ; $27$ ; $36$ ; $45$ : on ajoute $9$ à chaque fois.
:::

::: attention Erreur fréquente
Commencer par $0$ : on demande des multiples non nuls.
:::

## Question 2 : Encadrer 65

::: methode
Deux multiples de $9$ qui se suivent, de part et d'autre de $65$.
:::

::: etape
$9\times7=63$ et $9\times8=72$ : $63<65<72$. Donc $65=9\times7+2$.
:::

[IMAGE:tr4332_q2_corrige]

::: resultat
$7$ groupes complets, reste $2$.
:::

::: attention Erreur fréquente
Prendre $72$ : on n'a pas assez pour $8$ groupes.
:::

## Question 3 : 36 dans trois tables

::: methode
Chercher un produit exact pour chaque nombre.
:::

::: etape
$36=4\times9$ ; $36=6\times6$ ; $36=9\times4$.
:::

[IMAGE:tr4332_q3_corrige]

::: resultat
Oui : $36$ est multiple de $4$, de $6$ et de $9$.
:::

::: attention Erreur fréquente
Penser qu'un nombre n'est multiple que d'une seule table.
:::

## Question 4 : Encadrer 50 par 6

::: methode
Encadrer $50$ entre deux multiples consécutifs de $6$.
:::

::: etape
$6\times8=48$ et $6\times9=54$ : $48<50<54$. Donc $50=6\times8+2$.
:::

[IMAGE_3]

::: resultat
$48<50<54$ ; **quotient $8$, reste $2$**.
:::

::: attention Erreur fréquente
Choisir $42$ et $48$ : $50$ n'est pas entre eux.
:::

::: retenir À retenir
Encadrer entre deux multiples consécutifs donne le quotient ; l'écart au plus petit donne le reste.
:::
"""

ETAPES[4336] = r"""
## Question 1 : 6 et 7

::: methode
Diviser $96$ : un reste nul signifie « diviseur ».
:::

::: etape
$96=6\times16$, reste $0$. $96=7\times13+5$, reste $5$.
:::

[IMAGE:tr4336_q1_corrige]

::: resultat
$6$ est un diviseur de $96$ ; $7$ n'en est pas un.
:::

::: attention Erreur fréquente
Conclure trop vite : il faut faire la division, pas deviner.
:::

## Question 2 : Tous les diviseurs

::: methode
Tester chaque nombre de $1$ à $10$.
:::

::: etape
$96=2\times48=3\times32=4\times24=8\times12$. $96=9\times10+6$ ; $5$ et $10$ : unités $6$.
:::

[IMAGE_2]

::: resultat
$1$, $2$, $3$, $4$, $6$ et $8$.
:::

::: attention Erreur fréquente
Oublier $1$, qui divise tous les nombres.
:::

## Question 3 : Pair, de 5, de 10

::: methode
Regarder seulement le chiffre des unités.
:::

::: etape
$348$ : unités $8$ ; $725$ : unités $5$ ; $910$ : unités $0$.
:::

[IMAGE:tr4336_q3_corrige]

::: resultat
Pairs : $348$, $910$. Impair : $725$. De $5$ : $725$, $910$. De $10$ : $910$.
:::

::: attention Erreur fréquente
Croire que $725$ est multiple de $10$ parce qu'il l'est de $5$.
:::

## Question 4 : Les diviseurs de 36

::: methode
Tester de $1$ à $10$, garder les restes nuls.
:::

::: etape
$36=2\times18=3\times12=4\times9=6\times6=9\times4$. $36=8\times4+4$ : non.
:::

[IMAGE_3]

::: resultat
**$1$, $2$, $3$, $4$, $6$ et $9$**.
:::

::: attention Erreur fréquente
Garder $8$ : le reste vaut $4$.
:::

::: retenir À retenir
Reste nul : le diviseur divise le nombre. Les critères de $2$, $5$, $10$ se lisent sur les unités.
:::
"""

ETAPES[4335] = r"""
## Question 1 : Entre quelles dizaines ?

::: methode
Encadrer $95$ entre $4\times20$ et $4\times30$.
:::

::: etape
$4\times20=80$ et $4\times30=120$ : $80<95<120$.
:::

[IMAGE:tr4335_q1_corrige]

::: resultat
Le quotient est entre $20$ et $30$ : il a deux chiffres.
:::

::: attention Erreur fréquente
Comparer $95$ à $20$ et $30$ au lieu de $80$ et $120$.
:::

## Question 2 : Poser 95 divisé par 4

::: methode
Dizaines d'abord, puis abaisser les unités.
:::

::: etape
$9=4\times2+1$ ; on abaisse $5$ : $15=4\times3+3$. Contrôle : $4\times23+3=95$.
:::

[IMAGE_2]

::: resultat
Dividende $95$, diviseur $4$, quotient $23$, reste $3$.
:::

::: attention Erreur fréquente
Oublier d'abaisser le $5$ et répondre $2$.
:::

## Question 3 : L'égalité d'Alex

::: methode
Vérifier l'égalité, puis la taille du reste.
:::

::: etape
$4\times22+7=95$ : exact. Mais $7>4$ : $7=4\times1+3$, d'où $95=4\times23+3$.
:::

[IMAGE:tr4335_q3_corrige]

::: resultat
Égalité exacte, division inachevée : quotient $23$, reste $3$.
:::

::: attention Erreur fréquente
S'arrêter dès que l'égalité est juste.
:::

## Question 4 : Poser 87 divisé par 3

::: methode
Poser, puis vérifier par la multiplication.
:::

::: etape
$8=3\times2+2$ ; on abaisse $7$ : $27=3\times9$. Contrôle : $3\times29=87$.
:::

[IMAGE_3]

::: resultat
$87=3\times29$ : **quotient $29$, reste $0$**.
:::

::: attention Erreur fréquente
Oublier la retenue de $2$ dizaines et faire $7\div3$.
:::

::: retenir À retenir
Une division est finie quand l'égalité est vraie ET le reste plus petit que le diviseur.
:::
"""

ETAPES[4338] = r"""
## Question 1 : 4 069 divisé par 8

::: methode
Abaisser un chiffre à la fois ; trop petit, on écrit $0$.
:::

::: etape
$40=8\times5$ ; on abaisse $6$ : $6<8$, on écrit $0$ ; on abaisse $9$ : $69=8\times8+5$.
:::

[IMAGE_3]

::: resultat
Quotient $508$, reste $5$. Le $0$ garde les dizaines à leur place.
:::

::: attention Erreur fréquente
Oublier le zéro et écrire $58$.
:::

## Question 2 : 43 875 divisé par 6

::: methode
Partager, multiplier, soustraire, abaisser.
:::

::: etape
$43=6\times7+1$ ; $18=6\times3$ ; $7=6\times1+1$ ; $15=6\times2+3$.
:::

[IMAGE_4]

::: resultat
Quotient $7\,312$, reste $3$.
:::

::: attention Erreur fréquente
Ne pas abaisser le chiffre suivant après un reste nul.
:::

## Question 3 : Vérifier

::: methode
Diviseur fois quotient, plus reste ; puis comparer le reste au diviseur.
:::

::: etape
$8\times508+5=4\,069$ et $5<8$. $6\times7\,312+3=43\,875$ et $3<6$.
:::

::: resultat
Les deux divisions sont justes.
:::

::: attention Erreur fréquente
Oublier d'ajouter le reste.
:::

## Question 4 : 2 345 divisé par 5

::: methode
Poser, puis vérifier par la multiplication.
:::

::: etape
$23=5\times4+3$ ; $34=5\times6+4$ ; $45=5\times9$. Contrôle : $5\times469=2\,345$.
:::

[IMAGE_5]

::: resultat
$2\,345=5\times469$ : **quotient $469$, reste $0$**.
:::

::: attention Erreur fréquente
Commencer par $2$ alors que $2<5$.
:::

::: retenir À retenir
Après le début du quotient, chaque chiffre abaissé donne un chiffre, même $0$.
:::
"""

ETAPES[4341] = r"""
## Question 1 : Des moitiés connues

::: methode
Chercher le nombre qui, doublé, redonne le nombre de départ.
:::

::: etape
$9+9=18$ ; $35+35=70$ ; $75+75=150$ ; $300+300=600$ ; $600+600=1\,200$.
:::

::: resultat
$9$ ; $35$ ; $75$ ; $300$ ; $600$.
:::

::: attention Erreur fréquente
Écrire $85$ pour la moitié de $150$.
:::

## Question 2 : Moitié et quart

::: methode
Le quart : la moitié de la moitié.
:::

::: etape
$860\div2=430$. $248\div2=124$, puis $124\div2=62$.
:::

[IMAGE_2]

::: resultat
Moitié de $860$ : $430$. Quart de $248$ : $62$.
:::

::: attention Erreur fréquente
S'arrêter à $124$, qui n'est qu'une moitié.
:::

## Question 3 : Estimer 1 596 divisé par 4

::: methode
Calculer avec $1\,600$, puis exactement avec deux moitiés.
:::

::: etape
$1\,600\div4=400$. $1\,596\div2=798$ ; $798\div2=399$ ; $399\times4=1\,596$.
:::

[IMAGE:tr4341_q3_corrige]

::: resultat
Estimation $400$ ; valeur exacte $399$, une unité de moins.
:::

::: attention Erreur fréquente
Donner l'estimation comme résultat exact.
:::

## Question 4 : Le quart de 520

::: methode
Deux moitiés successives.
:::

::: etape
$520\div2=260$ ; $260\div2=130$. Contrôle : $4\times130=520$.
:::

[IMAGE_3]

::: resultat
Le quart de $520$ est **$130$**.
:::

::: attention Erreur fréquente
Diviser par $2$ une seule fois.
:::

::: retenir À retenir
Diviser par $4$, c'est prendre deux fois la moitié ; un double vérifie chaque moitié.
:::
"""

ETAPES[4342] = r"""
## Question 1 : Boîtes complètes

::: methode
Grouper par $6$ : diviser $254$ par $6$.
:::

::: etape
$6\times42=252$ et $6\times43=258$. Donc $254=6\times42+2$, avec $2<6$.
:::

::: resultat
$42$ boîtes complètes ; $2$ œufs restent.
:::

::: attention Erreur fréquente
Répondre $43$ : la $43^e$ boîte n'est pas pleine.
:::

## Question 2 : Tout emporter

::: methode
Le reste n'est pas nul : il faut une boîte de plus.
:::

::: etape
$42+1=43$ boîtes ; la dernière contient les $2$ œufs restants.
:::

[IMAGE_2]

::: resultat
Au minimum $43$ boîtes.
:::

::: attention Erreur fréquente
Laisser les $2$ œufs sans boîte.
:::

## Question 3 : Compléter les boîtes

::: methode
Places vides de la dernière boîte : $6$ moins le reste.
:::

::: etape
$6-2=4$ œufs. Contrôle : $254+4=258=43\times6$.
:::

[IMAGE:tr4342_q3_corrige]

::: resultat
Il faut ajouter $4$ œufs.
:::

::: attention Erreur fréquente
Répondre $2$ : c'est ce qui est déjà dans la boîte.
:::

## Question 4 : 100 objets, boîtes de 8

::: methode
Diviser, puis lire chaque question.
:::

::: etape
$8\times12=96$ et $8\times13=104$. Donc $100=8\times12+4$.
:::

[IMAGE_3]

::: resultat
**$12$ boîtes pleines** ; **$13$ boîtes** pour tout emporter.
:::

::: attention Erreur fréquente
Donner la même réponse aux deux questions.
:::

::: retenir À retenir
Quotient = boîtes pleines ; reste non nul : une boîte de plus pour tout emporter.
:::
"""

ETAPES[4344] = r"""
## Question 1 : Chaque ressource

::: methode
Diviser chaque stock par la quantité d'un bracelet.
:::

::: etape
Fils : $11$. $58=6\times9+4$ ; $47=4\times11+3$ ; $35=3\times11+2$.
:::

::: resultat
Limites : $11$ ; $9$ ; $11$ ; $11$ bracelets.
:::

::: attention Erreur fréquente
Diviser $58$ par $4$ au lieu de $6$.
:::

## Question 2 : Le maximum

::: methode
Toutes les ressources doivent suffire : garder la plus petite limite.
:::

::: etape
Les rouges limitent à $9$. Pour $10$ bracelets : $6\times10=60>58$.
:::

[IMAGE_2]

::: resultat
$9$ bracelets au maximum : les perles rouges manquent.
:::

::: attention Erreur fréquente
Prendre la plus grande limite, $11$.
:::

## Question 3 : Les restes

::: methode
Stock moins consommation pour $9$ bracelets.
:::

::: etape
$11-9=2$ ; $58-54=4$ ; $47-36=11$ ; $35-27=8$.
:::

[IMAGE:tr4344_q3_corrige]

::: resultat
$2$ fils, $4$ rouges, $11$ bleues, $8$ vertes.
:::

::: attention Erreur fréquente
Calculer les restes pour $11$ bracelets.
:::

## Question 4 : 12 rouges de plus

::: methode
Recalculer la limite rouge, puis reprendre la plus petite.
:::

::: etape
$58+12=70=6\times11+4$. Toutes les limites valent $11$ ; le $12^e$ manque de fil.
:::

[IMAGE_3]

::: resultat
On peut fabriquer **$11$ bracelets**.
:::

::: attention Erreur fréquente
Répondre $12$ sans regarder les fils.
:::

::: retenir À retenir
Avec plusieurs ressources, c'est la plus petite limite qui décide.
:::
"""

ETAPES[4343] = r"""
## Question 1 : La petite boîte

::: methode
« Quatre fois moins » : diviser par $4$.
:::

::: etape
$384\div4=96$. Contrôle : $4\times96=384$.
:::

[IMAGE_2]

::: resultat
La petite boîte contient $96$ images.
:::

::: attention Erreur fréquente
Calculer $384-4$.
:::

## Question 2 : Réunir

::: methode
Additionner les deux boîtes.
:::

::: etape
$384+96=480$.
:::

::: resultat
$480$ images réunies.
:::

::: attention Erreur fréquente
Oublier la petite boîte.
:::

## Question 3 : Six enfants

::: methode
Partager $480$ en $6$ parts égales.
:::

::: etape
$480\div6=80$, car $6\times80=480$ : reste $0$.
:::

[IMAGE:tr4343_q3_corrige]

::: resultat
$80$ images chacun ; il n'en reste aucune.
:::

::: attention Erreur fréquente
Diviser $384$ au lieu de $480$.
:::

## Question 4 : Une autre boîte de 520

::: methode
Diviser par $4$, puis additionner.
:::

::: etape
$520\div4=130$ ; $520+130=650$.
:::

[IMAGE_3]

::: resultat
Petite boîte : **$130$ images** ; réunies : **$650$ images**.
:::

::: attention Erreur fréquente
Multiplier par $4$ au lieu de diviser.
:::

::: retenir À retenir
« Quatre fois moins » se calcule par une division par $4$.
:::
"""

ETAPES[4345] = r"""
## Question 1 : Multiples de 5, pairs

::: methode
Lister de $5$ en $5$, puis garder les unités $0$.
:::

::: etape
$165$, $170$, $175$, $180$, $185$. Pairs : $170$ et $180$.
:::

[IMAGE:tr4345_q1_corrige]

::: resultat
Les candidats sont $170$ et $180$.
:::

::: attention Erreur fréquente
Garder $160$ et $190$ : « strictement entre » les exclut.
:::

## Question 2 : Le reste 5

::: methode
Diviser chaque candidat par $7$.
:::

::: etape
$170=7\times24+2$ : reste $2$. $180=7\times25+5$ : reste $5$.
:::

[IMAGE_2]

::: resultat
L'entier est $180$, le seul candidat qui convient.
:::

::: attention Erreur fréquente
S'arrêter au premier candidat sans le tester.
:::

## Question 3 : Ajouter 7

::: methode
Ajouter $7$, c'est ajouter un groupe de $7$.
:::

::: etape
$180+7=187=7\times26+5$.
:::

::: resultat
Le quotient passe de $25$ à $26$ ; le reste reste $5$.
:::

::: attention Erreur fréquente
Ajouter $7$ au reste : il serait trop grand.
:::

## Question 4 : Entre 195 et 225

::: methode
Mêmes filtres : multiples de $5$, pairs, puis reste par $7$.
:::

::: etape
Pairs : $200$, $210$, $220$. $200=7\times28+4$ ; $210=7\times30$ ; $220=7\times31+3$.
:::

[IMAGE_3]

::: resultat
L'entier cherché est **$200$**.
:::

::: attention Erreur fréquente
Garder $210$ : son reste est $0$.
:::

::: retenir À retenir
Plusieurs conditions : filtrer pas à pas, puis tester chaque candidat restant.
:::
"""

ALT = {
    "cours_reste_petit": "Vingt-trois jetons en cinq paquets de quatre et trois jetons restants, moins que quatre.",
    "cours_verifier": "Huit paquets de six et deux jetons : cinquante égale six fois huit plus deux.",
    "315_cours_multiples7": "Ligne des multiples de sept, cinquante placé entre quarante-neuf et cinquante-six.",
    "tr4337_q3_corrige": "Trente-deux jetons partagés en cinq parts de six, deux jetons restants.",
    "tr4332_q2_corrige": "Multiples de neuf jusqu'à soixante-douze, soixante-cinq entre soixante-trois et soixante-douze.",
    "tr4332_q3_corrige": "Trois rectangles de trente-six cases : quatre fois neuf, six fois six, neuf fois quatre.",
    "tr4336_q1_corrige": "96 divisé par 6 donne 16 reste 0 ; 96 divisé par 7 donne 13 reste 5.",
    "tr4336_q3_corrige": "Tableau des unités de 348, 725 et 910 : pair, multiple de 5, multiple de 10.",
    "tr4335_q1_corrige": "Droite graduée : 95 placé entre 4 fois 20, soit 80, et 4 fois 30, soit 120.",
    "tr4335_q3_corrige": "88 et sept jetons : quatre forment un paquet de plus, il en reste trois.",
    "tr4341_q3_corrige": "Deux moitiés successives : 1 600 donne 400, 1 596 donne 399.",
    "tr4342_q3_corrige": "Dernière boîte de six places : deux œufs et quatre places vides.",
    "tr4343_q3_corrige": "480 images partagées en six parts de 80, sans reste.",
    "tr4345_q1_corrige": "Multiples de 5 entre 160 et 190 ; les pairs 170 et 180 en vert.",
    "tr4344_q3_corrige": "Barres des stocks : partie utilisée pour neuf bracelets et restes 2, 4, 11 et 8.",
}
