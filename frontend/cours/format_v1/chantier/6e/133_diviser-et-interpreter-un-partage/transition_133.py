# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 133 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_133_origine recalcule toute relation écrite (=, \lt, \le, \neq ; au moins 150), interdit de reprendre dans
# les exercices les exemples du cours (853, 875, 29 jetons, 35 billes, 13 €, 2 L, « $18$ : », cahiers…) et le mot
# « équation » ; les critères par 3 et 9 restent hors des exercices.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3251: "tr3251_enonce", 3256: "tr3256_enonce", 3258: "tr3258_enonce", 3260: "tr3260_enonce",
          3262: "tr3262_enonce", 3261: "tr3261_enonce", 3267: "tr3267_enonce", 3268: "tr3268_enonce",
          3271: "tr3271_enonce"}

ETAPES = {}

ETAPES[3251] = r"""
## Question 1 : Valeur d'une part ou nombre de parts ?

::: methode
Regarder ce que l'on connaît : le nombre de parts, ou la taille d'une part.
:::

::: etape
a) $6$ tables et c) $4$ amis : nombre de parts connu. b) boîtes de $6$ et d) morceaux de $15$ cm : taille d'une part connue.
:::

[IMAGE_1]

::: resultat
a) et c) : on cherche la valeur d'une part. b) et d) : on cherche le nombre de parts.
:::

::: attention Erreur fréquente
Se fier au mot « partager » sans regarder ce que l'on connaît.
:::

## Question 2 : Calculer et répondre

::: methode
Une division, puis une phrase qui dit ce que représente le nombre.
:::

::: etape
$48 \div 6 = 8$ car $6 \times 8 = 48$ ; $84 \div 4 = 21$ car $4 \times 21 = 84$ ; $90 \div 15 = 6$ car $15 \times 6 = 90$.
:::

::: resultat
a) $8$ crayons par table ; b) $8$ boîtes ; c) $21$ € chacun ; d) $6$ morceaux.
:::

::: attention Erreur fréquente
Répondre « $8$ » sans dire $8$ quoi.
:::

## Question 3 : Le même calcul, deux sens

::: methode
Relire la question pour nommer le résultat.
:::

::: etape
a) $8$ est un nombre de crayons ; b) $8$ est un nombre de boîtes.
:::

::: resultat
Non : le calcul $48 \div 6 = 8$ est le même, mais les réponses n'ont pas le même sens.
:::

::: attention Erreur fréquente
Écrire la même phrase de réponse pour a) et b).
:::

## Question 4 : Inventer deux problèmes

::: methode
Partage : $56$ objets pour $7$ personnes. Groupes : $56$ objets par groupes de $7$.
:::

::: etape
$56 \div 7 = 8$ car $7 \times 8 = 56$.
:::

::: resultat
Par exemple : $56$ bonbons partagés entre $7$ enfants ($8$ chacun) ; $56$ photos rangées par pages de $7$ ($8$ pages).
:::

::: attention Erreur fréquente
Inventer deux problèmes du même sens (deux partages).
:::

::: retenir
Une division répond à « combien dans chaque part ? » ou à « combien de parts ? ».
:::
"""

ETAPES[3253] = r"""
## Question 1 : Sachets complets et billes restantes

::: methode
Remplir des sachets de $6$ tant que c'est possible.
:::

::: etape
$6 \times 7 = 42$ billes rangées ; $47 - 42 = 5$ billes, trop peu pour un sachet.
:::

[IMAGE_2]

::: resultat
$7$ sachets complets ; il reste $5$ billes.
:::

::: attention Erreur fréquente
Compter un $8^{e}$ sachet qui n'est pas plein.
:::

## Question 2 : Encadrer entre deux multiples

::: methode
Dans la table de $6$, le multiple juste avant $47$ et celui juste après.
:::

::: etape
$6 \times 7 = 42$ et $6 \times 8 = 48$.
:::

::: resultat
$6 \times 7 = 42 \le 47 \lt 48 = 6 \times 8$.
:::

::: attention Erreur fréquente
Prendre deux multiples qui ne se suivent pas, comme $36$ et $48$.
:::

## Question 3 : L'égalité et le vocabulaire

::: methode
$a = b \times q + r$ avec $r \lt b$.
:::

::: etape
$6 \times 7 + 5 = 42 + 5 = 47$ et $5 \lt 6$.
:::

::: resultat
$47 = 6 \times 7 + 5$ : dividende $47$, diviseur $6$, quotient $7$, reste $5$.
:::

::: attention Erreur fréquente
Inverser le diviseur ($6$) et le quotient ($7$).
:::

## Question 4 : L'égalité de Léo

::: methode
Calculer l'égalité, puis tester la condition $r \lt b$.
:::

::: etape
$6 \times 6 + 11 = 36 + 11 = 47$, mais $11 \gt 6$.
:::

[IMAGE:tr3253_q4_corrige]

::: resultat
a) Oui, l'égalité est vraie. b) Non : le reste $11$ n'est pas plus petit que $6$, on peut encore remplir un sachet.
:::

::: attention Erreur fréquente
Croire qu'une égalité vraie est toujours la division euclidienne.
:::

## Question 5 : Remplir un sachet de plus

::: methode
Ce qui manque au sachet suivant : diviseur moins reste.
:::

::: etape
$6 - 5 = 1$ ; contrôle : $47 + 1 = 48 = 6 \times 8$.
:::

::: resultat
Inès doit ajouter $1$ bille.
:::

::: attention Erreur fréquente
Répondre $5$ : c'est ce qui reste, pas ce qui manque.
:::

::: retenir
Le reste est toujours plus petit que le diviseur.
:::
"""

ETAPES[3256] = r"""
## Question 1 : Poser les divisions

::: methode
Prendre à gauche, chercher combien de fois, soustraire, abaisser le chiffre suivant.
:::

::: etape
a) $9 = 4 \times 2 + 1$ ; $11 = 4 \times 2 + 3$ ; $37 = 4 \times 9 + 1$.
b) $14 = 7 \times 2$ ; $3 \lt 7$ donc $0$ au quotient ; $32 = 7 \times 4 + 4$.
c) $60 = 8 \times 7 + 4$ ; $44 = 8 \times 5 + 4$ ; $48 = 8 \times 6$.
:::

[IMAGE_1]

[IMAGE_2]

[IMAGE_3]

::: resultat
a) quotient $229$, reste $1$ ; b) quotient $204$, reste $4$ ; c) quotient $756$, reste $0$.
:::

::: attention Erreur fréquente
En b), oublier le $0$ du quotient quand $3$ ne contient pas $7$.
:::

## Question 2 : Vérifier

::: methode
Calculer $b \times q + r$, puis comparer $r$ et $b$.
:::

::: etape
$4 \times 229 + 1 = 916 + 1 = 917$ ; $7 \times 204 + 4 = 1\,428 + 4 = 1\,432$ ; $8 \times 756 = 6\,048$.
:::

::: resultat
Les trois égalités sont vraies et $1 \lt 4$, $4 \lt 7$, $0 \lt 8$ : les divisions sont justes.
:::

::: attention Erreur fréquente
Vérifier l'égalité mais oublier la condition sur le reste.
:::

## Question 3 : L'erreur de Tom

::: methode
Recalculer $b \times q + r$ avec les nombres de Tom ; un ordre de grandeur suffit.
:::

::: etape
$7 \times 24 + 4 = 168 + 4 = 172$, très loin de $1\,432$. Or $7 \times 200 = 1\,400$ : le quotient est proche de $200$.
:::

[IMAGE:tr3256_q3_corrige]

::: resultat
Faux : $172 \neq 1\,432$. Tom a oublié le $0$ du quotient : c'est $204$.
:::

::: attention Erreur fréquente
Sauter un chiffre au quotient quand le diviseur ne « rentre pas ».
:::

## Question 4 : Multiple et diviseur

::: methode
Reste nul : on parle de multiple et de diviseur.
:::

::: etape
$6\,048 = 8 \times 756$, le reste est $0$.
:::

::: resultat
$6\,048$ est un multiple de $8$ ; $8$ est un diviseur de $6\,048$.
:::

::: attention Erreur fréquente
Inverser les mots : $6\,048$ n'est pas un diviseur de $8$.
:::

::: retenir
Un ordre de grandeur repère vite un zéro oublié au quotient.
:::
"""

ETAPES[3258] = r"""
## Question 1 : La table de 24

::: methode
Ajouter $24$ à chaque fois.
:::

::: etape
$24 + 24 = 48$ ; $48 + 24 = 72$ ; … ; $192 + 24 = 216$.
:::

::: resultat
$24$, $48$, $72$, $96$, $120$, $144$, $168$, $192$, $216$.
:::

::: attention Erreur fréquente
Se tromper sur un multiple : toute la division devient fausse.
:::

## Question 2 : $1\,000 \div 24$

::: methode
$10 \lt 24$ : on commence avec $100$.
:::

::: etape
$100 = 24 \times 4 + 4$ ; on abaisse le $0$ : $40 = 24 \times 1 + 16$.
:::

[IMAGE_1]

::: resultat
$1\,000 = 24 \times 41 + 16$ avec $16 \lt 24$.
:::

::: attention Erreur fréquente
Commencer avec $10$, qui ne contient pas $24$.
:::

## Question 3 : $3\,785 \div 37$

::: methode
Multiples de $37$ : $37$, $74$, $111$…
:::

::: etape
$37 = 37 \times 1$ ; on abaisse le $8$ : $8 \lt 37$, on écrit $0$ ; on abaisse le $5$ : $85 = 37 \times 2 + 11$.
:::

[IMAGE_2]

::: resultat
$3\,785 = 37 \times 102 + 11$ avec $11 \lt 37$.
:::

::: attention Erreur fréquente
Trouver $12$ au quotient en oubliant le $0$.
:::

## Question 4 : Avec la calculatrice

::: methode
La partie entière de l'affichage est le quotient ; le reste vaut $a - b \times q$.
:::

::: etape
Quotient $120$ ; $58 \times 120 = 6\,960$ ; $7\,000 - 6\,960 = 40$.
:::

[IMAGE:tr3258_q4_corrige]

::: resultat
Quotient $120$, reste $40$ : $7\,000 = 58 \times 120 + 40$ avec $40 \lt 58$.
:::

::: attention Erreur fréquente
Prendre les chiffres après la virgule ($6896$) pour le reste.
:::

## Question 5 : $1\,010 \div 24$ sans poser

::: methode
$1\,010$, c'est $1\,000 + 10$ : on ajoute $10$ au reste de la question 2.
:::

::: etape
$1\,010 = 24 \times 41 + 26$, mais $26 \gt 24$ : encore un groupe, car $26 = 24 + 2$.
:::

::: resultat
$1\,010 = 24 \times 42 + 2$ : quotient $42$, reste $2$.
:::

::: attention Erreur fréquente
Garder le reste $26$, plus grand que le diviseur.
:::

::: retenir
Avec un diviseur à deux chiffres, on écrit d'abord sa table.
:::
"""

ETAPES[3260] = r"""
## Question 1 : L'album photo

::: methode
Écrire $250 = 12 \times q + r$, puis lire chaque question.
:::

::: etape
$12 \times 20 = 240$ ; $250 - 240 = 10$ ; donc $250 = 12 \times 20 + 10$.
:::

[IMAGE_1]

::: resultat
a) $20$ pages complètes ; b) $21$ pages ; c) $10$ photos, et $12 - 10 = 2$ places libres.
:::

::: attention Erreur fréquente
Répondre $20$ pages en tout : la dernière page, incomplète, compte aussi.
:::

## Question 2 : Les bouquets

::: methode
Bouquets complets : le quotient.
:::

::: etape
$18 \times 16 = 288$ ; $295 - 288 = 7$.
:::

::: resultat
$295 = 18 \times 16 + 7$ : $16$ bouquets, il reste $7$ roses.
:::

::: attention Erreur fréquente
Compter un $17^{e}$ bouquet qui n'aurait que $7$ roses.
:::

## Question 3 : Le ruban

::: methode
Même unité : $2$ m, c'est $200$ cm.
:::

::: etape
$15 \times 13 = 195$ ; $200 - 195 = 5$.
:::

::: resultat
$200 = 15 \times 13 + 5$ : $13$ morceaux, il reste $5$ cm.
:::

::: attention Erreur fréquente
Diviser $2$ par $15$ sans convertir les mètres en centimètres.
:::

## Question 4 : La durée de la saison

::: methode
Faire des groupes de $60$ minutes.
:::

::: etape
$60 \times 8 = 480$ ; $500 - 480 = 20$.
:::

[IMAGE:tr3260_q4_corrige]

::: resultat
$500 = 60 \times 8 + 20$ : la saison dure $8$ h $20$ min.
:::

::: attention Erreur fréquente
Lire $5$ h : une heure fait $60$ minutes, pas $100$.
:::

## Question 5 : Les cartes

::: methode
Le plus possible à chacun : le quotient ; la pioche : le reste.
:::

::: etape
$6 \times 26 = 156$ ; $157 - 156 = 1$.
:::

::: resultat
$157 = 6 \times 26 + 1$ : $26$ cartes chacun, $1$ carte dans la pioche.
:::

::: attention Erreur fréquente
Donner $27$ cartes : il n'y en a pas assez pour les $6$ joueurs.
:::

::: retenir
Groupes complets : le quotient. Tout ranger : le quotient $+ 1$. Ce qui reste : le reste.
:::
"""

ETAPES[3262] = r"""
## Question 1 : Les critères de divisibilité

::: methode
On regarde seulement le chiffre des unités.
:::

::: etape
$345$ et $735$ finissent par $5$ ; $1\,270$ par $0$ ; $8\,006$ par $6$ ; $4\,441$ par $1$.
:::

::: resultat
Par $2$ : $1\,270$ et $8\,006$. Par $5$ : $345$, $1\,270$ et $735$. Par $10$ : $1\,270$. $4\,441$ : aucun.
:::

::: attention Erreur fréquente
Regarder le premier chiffre au lieu du chiffre des unités.
:::

## Question 2 : Diviseurs et multiples

::: methode
Diviser, puis regarder si le reste est nul.
:::

::: etape
$91 = 7 \times 13$ ; $100 = 8 \times 12 + 4$ ; $132 = 6 \times 22$ ; $252 = 9 \times 28$.
:::

::: resultat
a) Oui ; b) Non, le reste est $4$ ; c) Oui ; d) Oui.
:::

::: attention Erreur fréquente
Répondre « non » pour $91$ sans essayer la table de $7$.
:::

## Question 3 : Les diviseurs de 28

::: methode
Chercher les produits égaux à $28$ en testant $1$, $2$, $3$…
:::

::: etape
$28 = 1 \times 28 = 2 \times 14 = 4 \times 7$ ; mais $28 = 3 \times 9 + 1$, $28 = 5 \times 5 + 3$ et $28 = 6 \times 4 + 4$.
:::

[IMAGE_1]

::: resultat
Les diviseurs de $28$ : $1$, $2$, $4$, $7$, $14$, $28$.
:::

::: attention Erreur fréquente
Oublier $1$ et $28$.
:::

## Question 4 : Les équipes

::: methode
Chercher les tailles d'équipe de $2$ à $10$ qui divisent $36$.
:::

::: etape
$36 = 2 \times 18 = 3 \times 12 = 4 \times 9 = 6 \times 6 = 9 \times 4$ ; $5$, $7$, $8$ et $10$ laissent un reste.
:::

[IMAGE:tr3262_q4_corrige]

::: resultat
$18$ équipes de $2$, $12$ de $3$, $9$ de $4$, $6$ de $6$ ou $4$ de $9$.
:::

::: attention Erreur fréquente
Oublier les équipes de $9$ élèves.
:::

## Question 5 : Vrai ou faux

::: methode
Un critère prouve « vrai » ; un seul contre-exemple prouve « faux ».
:::

::: etape
a) unités $5$ : critère de $5$. b) $6$ est pair, mais $6 = 4 \times 1 + 2$. c) unités $0$ : critères de $2$ et de $5$.
:::

::: resultat
a) Vrai ; b) Faux ; c) Vrai.
:::

::: attention Erreur fréquente
Croire qu'un exemple qui marche ($8$) suffit à prouver b).
:::

::: retenir
Reste nul : le nombre est un multiple, le diviseur le divise.
:::
"""

ETAPES[3261] = r"""
## Question 1 : Partager 23 €

::: methode
Euros entiers : division euclidienne ; puis on continue avec les centimes.
:::

::: etape
$23 = 4 \times 5 + 3$ ; les $3$ € restants : $3 \div 4 = 0{,}75$.
:::

[IMAGE:tr3261_q1_corrige]

::: resultat
a) $5$ € chacune, il reste $3$ €. b) $23 \div 4 = 5{,}75$ € ; contrôle : $5{,}75 \times 4 = 23$.
:::

::: attention Erreur fréquente
Écrire $5{,}3$ € en collant le reste après la virgule.
:::

## Question 2 : Le jus dans 8 verres

::: methode
Poser $1{,}8 \div 8$ en ajoutant des zéros.
:::

::: etape
$1{,}8 \div 8 = 0{,}225$ ; contrôle : $0{,}225 \times 8 = 1{,}8$ ; en centilitres : $0{,}225 \times 100 = 22{,}5$.
:::

[IMAGE_1]

::: resultat
$0{,}225$ L par verre, soit $22{,}5$ cL.
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de $100$ : $1$ L fait $100$ cL.
:::

## Question 3 : Des verres de 25 cL

::: methode
Même unité : $1{,}8$ L, c'est $180$ cL ; puis des groupes de $25$ cL.
:::

::: etape
$25 \times 7 = 175$ ; $180 - 175 = 5$.
:::

[IMAGE_2]

::: resultat
$180 = 25 \times 7 + 5$ : $7$ verres pleins, il reste $5$ cL.
:::

::: attention Erreur fréquente
Diviser $1{,}8$ par $25$ sans convertir.
:::

## Question 4 : Le ruban de 10 m

::: methode
Poser $10 \div 3$ et regarder les restes.
:::

::: etape
Le reste $1$ revient sans fin : $3{,}333\ldots$ Au centième, $\dfrac{10}{3} \approx 3{,}33$ ; or $3 \times 3{,}33 = 9{,}99$.
:::

[IMAGE_3]

::: resultat
a) La division ne s'arrête pas. b) $\dfrac{10}{3}$ m, environ $3{,}33$ m. c) Non : $3 \times 3{,}33 = 9{,}99$, pas $10$.
:::

::: attention Erreur fréquente
Écrire « égal » pour une valeur arrondie : on écrit $\approx$.
:::

::: retenir
Si la division ne s'arrête pas, la valeur exacte est une fraction.
:::
"""

ETAPES[3267] = r"""
## Question 1 : Le nombre de cars

::: methode
Tout le monde monte ; s'il y a un reste, on ajoute un car.
:::

::: etape
$214 + 18 = 232$ personnes ; $232 = 56 \times 4 + 8$.
:::

[IMAGE_1]

::: resultat
$4$ cars pleins et $8$ personnes de plus : il faut $5$ cars.
:::

::: attention Erreur fréquente
Oublier les $18$ accompagnateurs, ou réserver $4$ cars.
:::

## Question 2 : Les places libres

::: methode
Places offertes moins personnes transportées.
:::

::: etape
$5 \times 56 = 280$ ; $280 - 232 = 48$.
:::

[IMAGE_2]

::: resultat
Il restera $48$ places libres.
:::

::: attention Erreur fréquente
Répondre $8$ : c'est le nombre de passagers du $5^{e}$ car.
:::

## Question 3 : Les guides

::: methode
Au plus $9$ élèves par guide : chaque élève doit avoir un guide.
:::

::: etape
$214 = 9 \times 23 + 7$ : les $7$ derniers élèves forment un groupe de plus.
:::

[IMAGE:tr3267_q3_corrige]

::: resultat
Il faut au minimum $24$ guides.
:::

::: attention Erreur fréquente
Répondre $23$ guides : $7$ élèves seraient sans guide.
:::

## Question 4 : La part de chaque élève

::: methode
Calculatrice, arrondi, puis vérification par une multiplication.
:::

::: etape
$1\,550 \div 214 \approx 7{,}24$ ; $7{,}24 \times 214 = 1\,549{,}36$ et $1\,550 - 1\,549{,}36 = 0{,}64$ ; $7{,}25 \times 214 = 1\,551{,}5$.
:::

::: resultat
a) Environ $7{,}24$ €. b) Non, il manque $0{,}64$ € : on demande $7{,}25$ € à chaque élève.
:::

::: attention Erreur fréquente
Arrondir au plus près quand il faut payer toute la dépense.
:::

## Question 5 : L'heure d'arrivée

::: methode
Écrire $95$ min en heures et minutes.
:::

::: etape
$95 = 60 \times 1 + 35$ ; $8$ h $10$ min, plus $1$ h $35$ min.
:::

::: resultat
Les cars arrivent à $9$ h $45$.
:::

::: attention Erreur fréquente
Ajouter $95$ aux minutes comme si une heure faisait $100$ minutes.
:::

::: retenir
Pour transporter tout le monde : le quotient $+ 1$.
:::
"""

ETAPES[3268] = r"""
## Question 1 : Les rangs de salades

::: methode
Tester chaque taille de rang de $5$ à $10$ : le reste doit être nul.
:::

::: etape
$84 = 6 \times 14 = 7 \times 12$ ; mais $84 = 5 \times 16 + 4$, $84 = 8 \times 10 + 4$, $84 = 9 \times 9 + 3$ et $84 = 10 \times 8 + 4$.
:::

[IMAGE_1]

::: resultat
$14$ rangs de $6$ salades ou $12$ rangs de $7$ salades.
:::

::: attention Erreur fréquente
S'arrêter à la première possibilité trouvée.
:::

## Question 2 : Les graines

::: methode
Multiples de $10$ entre $100$ et $150$, puis test de la division par $7$.
:::

::: etape
$100 = 7 \times 14 + 2$ ; $110 = 7 \times 15 + 5$ ; $120 = 7 \times 17 + 1$ ; $130 = 7 \times 18 + 4$ ; $140 = 7 \times 20$ ; $150 = 7 \times 21 + 3$.
:::

[IMAGE:tr3268_q2_corrige]

::: resultat
Le sachet contient $140$ graines.
:::

::: attention Erreur fréquente
Prendre un multiple de $7$ (comme $105$) sans vérifier qu'il est multiple de $10$.
:::

## Question 3 : Les cagettes de tomates

::: methode
Une masse se partage : division décimale.
:::

::: etape
$13{,}5 \div 6 = 2{,}25$ ; contrôle : $2{,}25 \times 6 = 13{,}5$.
:::

::: resultat
Chaque cagette contient $2{,}25$ kg de tomates.
:::

::: attention Erreur fréquente
S'arrêter au quotient entier $2$ et perdre $1{,}5$ kg.
:::

## Question 4 : Les bottes de radis

::: methode
Bottes complètes : le quotient ; ce qui manque : $12$ moins le reste.
:::

::: etape
$158 = 12 \times 13 + 2$ ; $12 - 2 = 10$.
:::

[IMAGE:tr3268_q4_corrige]

::: resultat
a) $13$ bottes complètes ; b) il manque $10$ radis.
:::

::: attention Erreur fréquente
Répondre $2$ : c'est ce qui reste, pas ce qui manque.
:::

::: retenir
Ce qui manque pour un groupe de plus : le diviseur moins le reste.
:::
"""

ETAPES[3271] = r"""
## Question 1 : Les boîtes de dossards

::: methode
Chaque coureur doit avoir un dossard : le quotient $+ 1$.
:::

::: etape
$347 = 25 \times 13 + 22$ ; $14 \times 25 = 350$ ; $350 - 347 = 3$.
:::

[IMAGE_1]

::: resultat
Il faut $14$ boîtes ; $3$ dossards seront en trop.
:::

::: attention Erreur fréquente
Commander $13$ boîtes : $22$ coureurs n'auraient pas de dossard.
:::

## Question 2 : Les bouteilles d'eau

::: methode
Des bouteilles entières : division euclidienne.
:::

::: etape
$8 \times 52 = 416$ ; $420 - 416 = 4$.
:::

[IMAGE:tr3271_q2_corrige]

::: resultat
$420 = 8 \times 52 + 4$ : $52$ bouteilles par stand, $4$ en réserve.
:::

::: attention Erreur fréquente
Donner $52{,}5$ bouteilles : on ne coupe pas une bouteille.
:::

## Question 3 : Les tours du stade

::: methode
Même unité : $5$ km, c'est $5\,000$ m.
:::

::: etape
$5\,000 = 400 \times 12 + 200$ ; $200$ m, c'est la moitié d'un tour.
:::

[IMAGE_2]

::: resultat
$5\,000 \div 400 = 12{,}5$ : $12$ tours complets et un demi-tour.
:::

::: attention Erreur fréquente
Diviser $5$ par $400$ sans convertir.
:::

## Question 4 : Les dons

::: methode
Des euros se partagent au centime : on continue après la virgule.
:::

::: etape
$2\,082 = 4 \times 520 + 2$ ; les $2$ € restants font $20$ dixièmes, et $20 \div 4 = 5$.
:::

[IMAGE_3]

::: resultat
$2\,082 \div 4 = 520{,}5$ : $520{,}50$ € par association ; contrôle : $520{,}5 \times 4 = 2\,082$.
:::

::: attention Erreur fréquente
Écrire $520{,}2$ en collant le reste après la virgule.
:::

## Question 5 : Les équipes de relais

::: methode
Tester $3$, $4$, $5$ et $6$ : le reste doit être nul.
:::

::: etape
$45 = 3 \times 15 = 5 \times 9$ ; mais $45 = 4 \times 11 + 1$ et $45 = 6 \times 7 + 3$.
:::

[IMAGE:tr3271_q5_corrige]

::: resultat
$15$ équipes de $3$ ou $9$ équipes de $5$.
:::

::: attention Erreur fréquente
Garder les équipes de $4$ : un élève serait isolé.
:::

::: retenir
Lire chaque question : quotient, quotient $+ 1$, reste ou quotient décimal.
:::
"""

ALT = {
    "cours_encadrement": "Demi-droite graduée de 6 en 6 : 29 est entre 24 = 6 × 4 et 30 = 6 × 5 ; reste 5.",
    "cours_criteres": "Critères de divisibilité : par 2 si le chiffre des unités est 0, 2, 4, 6 ou 8 ; par 5 si c'est 0 ou 5 ; par 10 si c'est 0.",
    "cours_reste_unite": "Droite graduée de 4,16 à 4,17 : 4,1666… est plus près de 4,17, donc 25/6 ≈ 4,17.",
    "cours_tables": "Treize tables de 8 places : 12 tables complètes, une 13e table avec 6 personnes et 2 places libres ; 102 = 8 × 12 + 6.",
    "tr3251_enonce": "Quatre cartes : a) 48 crayons sur 6 tables ; b) 48 crayons par boîtes de 6 ; c) 84 € pour 4 amis ; d) ruban de 90 cm en morceaux de 15 cm.",
    "tr3256_enonce": "Trois potences à compléter : 917 divisé par 4, 1 432 divisé par 7, 6 048 divisé par 8.",
    "tr3258_enonce": "Table de 24 à compléter : 24 × 1 à 24 × 9, cases des résultats vides.",
    "tr3260_enonce": "Une page d'album de 12 photos ; Maya a 250 photos.",
    "tr3262_enonce": "Les nombres 345, 1 270, 8 006, 735 et 4 441, chiffre des unités en orange.",
    "tr3261_enonce": "Une bouteille de 1,8 L de jus et 8 verres vides.",
    "tr3267_enonce": "Un car de 56 places ; 214 élèves et 18 accompagnateurs.",
    "tr3268_enonce": "Trois cartes : 84 salades à planter ; 13,5 kg de tomates pour 6 cagettes ; 158 radis en bottes de 12.",
    "tr3271_enonce": "Piste du stade : un tour mesure 400 m ; course de 5 km ; 347 coureurs.",
    "tr3253_q4_corrige": "Six sachets de 6 billes et 11 billes de côté : on peut encore remplir un sachet avec 6 d'entre elles.",
    "tr3256_q3_corrige": "Deux barres à la même échelle : 1 432 et 172 = 7 × 24 + 4, bien trop petit ; il manque le 0 du quotient.",
    "tr3258_q4_corrige": "Droite graduée : 6 960 = 58 × 120, puis 7 000, puis 7 018 = 58 × 121 ; reste 40.",
    "tr3260_q4_corrige": "Barre de 500 minutes : 8 blocs d'une heure et 20 minutes ; 500 = 60 × 8 + 20.",
    "tr3262_q4_corrige": "Tableau : 2, 3, 4, 6 et 9 élèves par équipe donnent 18, 12, 9, 6 et 4 équipes ; 5, 7, 8 et 10 ne conviennent pas.",
    "tr3261_q1_corrige": "Barre de 23 € : 4 parts de 5 € et 3 € restants, partagés en 4 parts de 0,75 € ; chacune reçoit 5,75 €.",
    "tr3267_q3_corrige": "Barre de 214 élèves : 23 groupes de 9 et 7 élèves de plus, qui forment un 24e groupe.",
    "tr3268_q2_corrige": "Droite graduée de 100 à 150 : multiples de 10 en points, multiples de 7 en traits orange ; seul 140 est les deux.",
    "tr3268_q4_corrige": "Barre de 158 radis : 13 bottes de 12, 2 radis restants et 10 radis manquants pour une 14e botte.",
    "tr3271_q2_corrige": "Barre de 420 bouteilles : 8 stands de 52 et 4 bouteilles en réserve.",
    "tr3271_q5_corrige": "Tableau : 3 coureurs par équipe donnent 15 équipes, 5 coureurs 9 équipes ; 4 et 6 laissent un reste.",
}
