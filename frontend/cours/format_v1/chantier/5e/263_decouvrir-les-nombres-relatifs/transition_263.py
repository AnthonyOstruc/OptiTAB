# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 263 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; 2754 n'a plus d'en-têtes « ## Partie » dans les étapes.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {2759: "en2759"}

ETAPES = {}

ETAPES[2747] = r"""
## Question 1 : Lire le thermomètre

::: methode
On lit la graduation en face du trait ; sous $0$, le nombre est négatif.
:::

::: etape
À $7$ h, le trait est $3$ graduations sous $0$ ; à $14$ h, $5$ au-dessus.
:::

[IMAGE_2]

::: resultat
À $7$ h : $-3$ °C (sous zéro) ; à $14$ h : $5$ °C.
:::

::: attention Erreur fréquente
Lire $3$ °C à $7$ h : sous zéro, on écrit le signe $-$.
:::

## Question 2 : Traduire par un nombre relatif

::: methode
Au-dessus de la référence : $+$ ; en dessous ou avant : $-$.
:::

::: etape
Références : le niveau de la mer, le rez-de-chaussée, la naissance de J.-C.
:::

[IMAGE:tr2747_q2]

::: resultat
a) $+4\,805$ m ; b) $-35$ m ; c) étage $-3$ ; d) année $-52$.
:::

::: attention Erreur fréquente
Oublier le signe $-$ pour une date avant J.-C.
:::

## Question 3 : Trier selon le signe

::: methode
Strictement négatif : signe $-$ et différent de $0$ ; strictement positif : plus grand que $0$.
:::

::: etape
$+3{,}2$ s'écrit aussi $3{,}2$ ; $0$ s'écrit sans signe.
:::

[IMAGE:tr2747_q3]

::: resultat
a) $-7$ ; $-0{,}5$ ; $-15$. b) $12$ ; $3{,}2$ ; $8$. c) $0$, qui est à la fois positif et négatif.
:::

::: attention Erreur fréquente
Oublier $-0{,}5$ : il est proche de $0$, mais strictement négatif.
:::

## Question 4 : Ranger des dates

::: methode
Avant J.-C. : négatif ; après : positif. Puis on range du plus petit au plus grand.
:::

::: etape
Le plus ancien a le plus petit nombre : $-753$.
:::

[IMAGE:tr2747_q4]

::: resultat
$-753 < -52 < 476 < 800$ : Rome, Alésia, fin de l'Empire romain d'Occident, Charlemagne.
:::

::: attention Erreur fréquente
Croire $-52$ plus ancien que $-753$ parce que $52 < 753$.
:::

::: retenir
Le signe $-$ indique « en dessous » ou « avant » une référence ; le signe $+$, « au-dessus » ou « après ».
:::
"""

ETAPES[2752] = r"""
## Question 1 : Valeur d'un intervalle

::: methode
Écart entre deux nombres écrits $\div$ nombre d'intervalles.
:::

::: etape
De $0$ à $1$ : $2$ intervalles, et $1 \div 2 = 0{,}5$.
:::

[IMAGE:tr2752_q1]

::: resultat
$2$ intervalles ; un intervalle vaut $0{,}5$.
:::

::: attention Erreur fréquente
Compter les traits ($3$) au lieu des intervalles ($2$).
:::

## Question 2 : Lire les abscisses

::: methode
On compte les intervalles depuis $0$, puis on met le signe.
:::

::: etape
$A$ : $5$ intervalles à gauche ; $B$ : $1$ à gauche ; $C$ : $3$ à droite.
:::

::: resultat
$A(-2{,}5)$ ; $B(-0{,}5)$ ; $C(1{,}5)$.
:::

::: attention Erreur fréquente
Oublier le signe $-$ d'un point à gauche de l'origine.
:::

## Question 3 : Placer les points

::: methode
Distance à zéro $\div 0{,}5$ : le nombre d'intervalles ; à gauche si le nombre est négatif.
:::

::: etape
$3 \div 0{,}5 = 6$ ; $2 \div 0{,}5 = 4$ ; $1{,}5 \div 0{,}5 = 3$.
:::

[IMAGE_2]

::: resultat
$E$ : $6$ intervalles à gauche de $0$ ; $F$ : $4$ à droite ; $G$ : $3$ à gauche.
:::

::: attention Erreur fréquente
Placer $E$ à $3$ intervalles : un intervalle vaut $0{,}5$, pas $1$.
:::

## Question 4 : Le plus proche, le plus éloigné

::: methode
On compare les distances à zéro.
:::

::: etape
$B$ : $0{,}5$ ; $C$ et $G$ : $1{,}5$ ; $F$ : $2$ ; $A$ : $2{,}5$ ; $E$ : $3$.
:::

[IMAGE:tr2752_q4]

::: resultat
Le plus proche : $B$ ; le plus éloigné : $E$.
:::

::: attention Erreur fréquente
Choisir $F$, le plus à droite : $E$ est plus loin de $0$.
:::

::: retenir
Un intervalle vaut l'écart entre deux nombres écrits divisé par le nombre d'intervalles.
:::
"""

ETAPES[2748] = r"""
## Question 1 : Compléter le tableau

::: methode
Distance à zéro : le nombre sans son signe. Opposé : même distance, signe contraire.
:::

::: etape
Par exemple $-2{,}75$ : signe $-$, distance $2{,}75$, opposé $2{,}75$.
:::

[IMAGE:tr2748_q1]

::: resultat
Distances à zéro : $6$ ; $4{,}5$ ; $0{,}8$ ; $13$ ; $2{,}75$. Opposés : $6$ ; $-4{,}5$ ; $0{,}8$ ; $-13$ ; $2{,}75$.
:::

::: attention Erreur fréquente
Garder le même signe pour l'opposé : l'opposé de $4{,}5$ est $-4{,}5$.
:::

## Question 2 : Opposés sur la droite graduée

::: methode
L'opposé est à la même distance de $0$, de l'autre côté.
:::

::: etape
$M$ est à $5$ à gauche, donc $P$ à $5$ à droite ; $N$ est à $2$ à droite, donc $Q$ à $2$ à gauche.
:::

[IMAGE_2]

::: resultat
a) $M(-5)$ et $N(2)$. b) $P(5)$ et $Q(-2)$.
:::

::: attention Erreur fréquente
Placer $P$ du même côté que $M$.
:::

## Question 3 : Vrai ou faux

::: methode
On revient aux définitions de la distance à zéro et de l'opposé.
:::

::: etape
Une distance est toujours positive ; $5$ et $-5$ ont la même distance à zéro sans être égaux.
:::

[IMAGE:tr2748_q3]

::: resultat
a) Faux : c'est $9$. b) Vrai. c) Vrai. d) Faux : $5 \neq -5$.
:::

::: attention Erreur fréquente
Donner une distance à zéro négative.
:::

::: retenir
Deux nombres opposés ont la même distance à zéro et des signes contraires.
:::
"""

ETAPES[2749] = r"""
## Question 1 : Lire des coordonnées

::: methode
L'abscisse se lit sur l'axe horizontal, puis l'ordonnée sur l'axe vertical.
:::

::: etape
$A$ : $3$ à droite, $2$ en haut ; $C$ : $2$ à gauche, $3$ en bas ; $E$ est sur l'axe vertical.
:::

::: resultat
$A(3\,;\,2)$, $B(-4\,;\,3)$, $C(-2\,;\,-3)$, $D(4\,;\,-1)$, $E(0\,;\,3)$, $F(-3\,;\,0)$.
:::

::: attention Erreur fréquente
Inverser abscisse et ordonnée : $(2\,;\,3)$ n'est pas le point $A$.
:::

## Question 2 : Placer des points

::: methode
Depuis $O$ : horizontalement de l'abscisse, puis verticalement de l'ordonnée.
:::

::: etape
$G$ : $1$ à gauche, $4$ en haut ; $H$ : $2$ à droite, $4$ en bas ; $K$ : $5$ à gauche, $2$ en bas.
:::

[IMAGE_2]

::: resultat
Les points $G$, $H$ et $K$ sont placés en vert sur la figure.
:::

::: attention Erreur fréquente
Commencer par se déplacer verticalement de l'abscisse.
:::

## Question 3 : Signe des coordonnées

::: methode
Abscisse négative : à gauche de l'axe vertical ; ordonnée négative : sous l'axe horizontal.
:::

::: etape
À gauche : $B$, $C$, $F$ ; en dessous : $C$, $D$.
:::

[IMAGE:tr2749_q3]

::: resultat
a) $B$, $C$, $F$ ; b) $C$, $D$.
:::

::: attention Erreur fréquente
Compter $F(-3\,;\,0)$ en b) : l'ordonnée $0$ n'est pas strictement négative.
:::

## Question 4 : Points sur les axes

::: methode
Sur l'axe des ordonnées, l'abscisse vaut $0$ ; sur l'axe des abscisses, l'ordonnée vaut $0$.
:::

::: etape
$E(0\,;\,3)$ et $F(-3\,;\,0)$.
:::

::: resultat
$E$ a une abscisse nulle, $F$ une ordonnée nulle.
:::

::: attention Erreur fréquente
Croire $E$ sur l'axe des abscisses parce que son abscisse est nulle.
:::

## Question 5 : Le point $M$

::: methode
Abscisse opposée, même ordonnée : $M$ est le symétrique de $A$ par rapport à l'axe des ordonnées.
:::

::: etape
L'opposé de $3$ est $-3$ ; l'ordonnée reste $2$.
:::

[IMAGE:tr2749_q5]

::: resultat
$M(-3\,;\,2)$.
:::

::: attention Erreur fréquente
Changer aussi l'ordonnée : $(-3\,;\,-2)$ est un autre point.
:::

::: retenir
$M(\text{abscisse}\,;\,\text{ordonnée})$ : l'abscisse toujours en premier.
:::
"""

ETAPES[2751] = r"""
## Question 1 : Comparer deux nombres

::: methode
Un négatif est plus petit qu'un positif ; entre deux négatifs, le plus petit est le plus loin de zéro.
:::

::: etape
a) $4{,}3 < 4{,}7$ ; c) $9{,}5 < 12$ ; d) $1{,}05 < 1{,}50$ (distances à zéro).
:::

[IMAGE_2]

::: resultat
a) $>$ ; b) $<$ ; c) $>$ ; d) $>$.
:::

::: attention Erreur fréquente
Comparer comme des positifs : $-4{,}7 > -4{,}3$ est faux.
:::

## Question 2 : Ordre croissant

::: methode
Les négatifs d'abord, du plus loin de zéro au plus proche, puis les positifs.
:::

::: etape
$-12$, $-9{,}5$, $-7$, $-4{,}5$, $-1$, puis $2{,}5$ et $5$.
:::

[IMAGE_1]

::: resultat
$-12 < -9{,}5 < -7 < -4{,}5 < -1 < 2{,}5 < 5$ : la plus froide est Montréal, la plus chaude Rome.
:::

::: attention Erreur fréquente
Mettre $-1$ en premier parce que $1$ est petit.
:::

## Question 3 : Ordre décroissant

::: methode
Du plus grand au plus petit : le négatif le plus proche de zéro d'abord.
:::

::: etape
On relit la question 2 à l'envers, sans les positifs.
:::

::: resultat
$-1 > -4{,}5 > -7 > -9{,}5 > -12$.
:::

::: attention Erreur fréquente
Écrire $<$ : dans l'ordre décroissant, on utilise $>$.
:::

## Question 4 : L'affirmation de Lina

::: methode
On compare $-7$ et $-4{,}5$, pas $7$ et $4{,}5$.
:::

::: etape
$-7$ est plus loin de zéro : $-7 < -4{,}5$.
:::

[IMAGE:tr2751_q4]

::: resultat
Non : $-7 < -4{,}5$, il fait plus froid à Helsinki.
:::

::: attention Erreur fréquente
Oublier les signes $-$, comme Lina.
:::

## Question 5 : Encadrer et intercaler

::: methode
On encadre par deux entiers consécutifs, puis on cherche un nombre entre deux décimaux.
:::

::: etape
$-9{,}5$ est entre $-10$ et $-9$ ; entre $-4{,}7$ et $-4{,}3$ : $-4{,}6$, $-4{,}5$, $-4{,}4$.
:::

[IMAGE:tr2751_q5]

::: resultat
a) $-10 < -9{,}5 < -9$. b) Par exemple $-4{,}4$ °C.
:::

::: attention Erreur fréquente
Écrire $-9 < -9{,}5 < -10$ : le plus petit, $-10$, va à gauche.
:::

::: retenir
Entre deux nombres négatifs, le plus petit est le plus éloigné de zéro.
:::
"""

ETAPES[2759] = r"""
## Question 1 : De gauche à droite

::: methode
L'ordre croissant des abscisses est l'ordre des points de gauche à droite.
:::

::: etape
Les négatifs $-4{,}5$ et $-3{,}2$, puis $0{,}7$ et $3{,}2$.
:::

[IMAGE_1]

::: resultat
$-4{,}5 < -3{,}2 < 0{,}7 < 3{,}2$ : $A$, $C$, $D$, $B$.
:::

::: attention Erreur fréquente
Placer $C$ avant $A$ parce que $3{,}2 < 4{,}5$.
:::

## Question 2 : Du plus éloigné au plus proche de l'origine

::: methode
On compare les distances à zéro, sans les signes.
:::

::: etape
$4{,}5$ ; $3{,}2$ ; $3{,}2$ ; $0{,}7$.
:::

[IMAGE:tr2759_q2]

::: resultat
$A$ ($4{,}5$), puis $B$ et $C$ à égalité ($3{,}2$), puis $D$ ($0{,}7$).
:::

::: attention Erreur fréquente
Garder les signes : ici, seule la distance à zéro compte.
:::

## Question 3 : Abscisses opposées

::: methode
Deux opposés ont la même distance à zéro et des signes contraires.
:::

::: etape
$3{,}2$ et $-3{,}2$.
:::

::: resultat
$B$ et $C$ : leurs abscisses $3{,}2$ et $-3{,}2$ sont opposées.
:::

::: attention Erreur fréquente
Choisir $B$ et $D$ : ils sont tous deux positifs.
:::

## Question 4 : Le point $E$

::: methode
L'opposé de $0{,}7$ est $-0{,}7$ ; on le compare ensuite à $-3{,}2$.
:::

::: etape
$-3{,}2 < -0{,}7$ : $E$ est à droite de $C$.
:::

[IMAGE:tr2759_q4]

::: resultat
$E(-0{,}7)$, à droite de $C$.
:::

::: attention Erreur fréquente
Croire $E$ à gauche de $C$ parce que $0{,}7 < 3{,}2$.
:::

## Question 5 : Ordre décroissant

::: methode
Le plus proche de zéro d'abord ; on compare les distances à zéro en complétant les décimales.
:::

::: etape
$0{,}70 < 3{,}00 < 3{,}20 < 3{,}25 < 3{,}52$.
:::

[IMAGE:tr2759_q5]

::: resultat
$-0{,}7 > -3 > -3{,}2 > -3{,}25 > -3{,}52$.
:::

::: attention Erreur fréquente
Croire $-3{,}2 < -3{,}25$ parce que $3{,}2$ a moins de chiffres.
:::

::: retenir
L'ordre croissant est l'ordre de gauche à droite sur la droite graduée.
:::
"""

ETAPES[2750] = r"""
## Question 1 : Les arrêts en sous-sol

::: methode
Les sous-sols ont des numéros négatifs.
:::

::: etape
Parmi $5$ ; $-2$ ; $0$ ; $3$ ; $-3$ ; $7$, les négatifs sont $-2$ et $-3$.
:::

::: resultat
Aux niveaux $-2$ et $-3$.
:::

::: attention Erreur fréquente
Compter le rez-de-chaussée $0$ comme un sous-sol.
:::

## Question 2 : Du plus bas au plus haut

::: methode
Plus bas veut dire plus petit : on range dans l'ordre croissant.
:::

::: etape
Le niveau $-3$ est sous le niveau $-2$.
:::

[IMAGE_2]

::: resultat
$-3 < -2 < 0 < 3 < 5 < 7$.
:::

::: attention Erreur fréquente
Ranger $-2$ avant $-3$.
:::

## Question 3 : De l'étage $-2$ à l'étage $3$

::: methode
On compte les étages jusqu'au $0$, puis du $0$ à l'arrivée.
:::

::: etape
De $-2$ à $0$ : $2$ étages ; de $0$ à $3$ : $3$ étages.
:::

[IMAGE:tr2750_q3]

::: resultat
$2 + 3 = 5$ étages.
:::

::: attention Erreur fréquente
Calculer $3 - 2 = 1$ : on traverse le rez-de-chaussée.
:::

## Question 4 : L'affirmation du gardien

::: methode
Entre deux négatifs, le plus petit est le plus éloigné de zéro.
:::

::: etape
$-3$ est plus loin de $0$ que $-2$ : $-3 < -2$.
:::

::: resultat
Non : $-3 < -2$, le niveau $-3$ est plus bas.
:::

::: attention Erreur fréquente
Comparer $3$ et $2$ en oubliant le signe.
:::

## Question 5 : Le plus proche du rez-de-chaussée

::: methode
On compare les distances à zéro.
:::

::: etape
Étage $4$ : distance $4$ ; étage $-2$ : distance $2$.
:::

::: resultat
Le premier ascenseur (étage $-2$).
:::

::: attention Erreur fréquente
Choisir l'étage $4$ parce qu'il est positif.
:::

## Question 6 : Le niveau opposé

::: methode
L'opposé de $3$ est $-3$ ; on compte de $-3$ à $3$.
:::

::: etape
$3 + 3 = 6$ étages.
:::

[IMAGE:tr2750_q6]

::: resultat
Niveau $-3$ ; $6$ étages.
:::

::: attention Erreur fréquente
Répondre $0$ : $3$ et $-3$ ne sont pas au même niveau.
:::

::: retenir
D'un niveau négatif à un niveau positif, on additionne les deux distances à zéro.
:::
"""

ETAPES[2753] = r"""
## Question 1 : Lire les altitudes

::: methode
Au-dessus de la mer : positif ; en dessous : négatif.
:::

::: etape
On lit chaque altitude sur le schéma.
:::

[IMAGE_2]

::: resultat
Falaise $70$ m ; mouette $40$ m ; bateau $0$ m ; plongeuse $-30$ m ; épave $-50$ m ; sous-marin $-70$ m.
:::

::: attention Erreur fréquente
Oublier le signe $-$ sous la mer.
:::

## Question 2 : Ordre croissant

::: methode
Du plus bas au plus haut.
:::

::: etape
Le sous-marin est le plus bas, la falaise la plus haute.
:::

::: resultat
$-70 < -50 < -30 < 0 < 40 < 70$.
:::

::: attention Erreur fréquente
Placer $-30$ avant $-50$.
:::

## Question 3 : Même distance au niveau de la mer

::: methode
Même distance à zéro, de part et d'autre de $0$ : des altitudes opposées.
:::

::: etape
Falaise $70$ m et sous-marin $-70$ m.
:::

::: resultat
Le sous-marin : altitudes opposées ($70$ et $-70$).
:::

::: attention Erreur fréquente
Répondre l'épave : $50 \neq 70$.
:::

## Question 4 : La remontée de la plongeuse

::: methode
De $-30$ à $0$, on monte de la distance à zéro de $-30$.
:::

::: etape
La distance à zéro de $-30$ est $30$.
:::

::: resultat
$30$ m.
:::

::: attention Erreur fréquente
Répondre $-30$ m : une montée se mesure par un nombre positif.
:::

## Question 5 : Écart entre la mouette et la plongeuse

::: methode
L'une au-dessus, l'autre en dessous : on additionne les distances à zéro.
:::

::: etape
$40 + 30 = 70$
:::

[IMAGE:tr2753_q5]

::: resultat
$70$ m.
:::

::: attention Erreur fréquente
Calculer $40 - 30 = 10$ : la plongeuse est sous la mer.
:::

## Question 6 : L'altitude du poisson

::: methode
Le milieu de $-50$ et $-30$ est $-40$ : le poisson est entre $-50$ et $-40$.
:::

::: etape
Par exemple $-45$ : $-50 < -45 < -40$.
:::

[IMAGE:tr2753_q6]

::: resultat
Par exemple $-45$ m (entre $-50$ m et $-40$ m).
:::

::: attention Erreur fréquente
Choisir $-35$ m : il est plus près de la plongeuse.
:::

::: retenir
L'écart entre une altitude positive et une négative est la somme de leurs distances à zéro.
:::
"""

ETAPES[2765] = r"""
## Question 1 : Indices 1 et 2

::: methode
$x$ est négatif et sa distance à zéro est entre $2{,}4$ et $2{,}6$.
:::

::: etape
$x$ est donc entre $-2{,}6$ et $-2{,}4$.
:::

[IMAGE:tr2765_q1]

::: resultat
$-2{,}6 < x < -2{,}4$.
:::

::: attention Erreur fréquente
Écrire $-2{,}4 < x < -2{,}6$ : le plus petit, $-2{,}6$, va à gauche.
:::

## Question 2 : Indice 3

::: methode
« Plus grand que $-2{,}5$ » : à droite de $-2{,}5$.
:::

::: etape
On garde la partie de l'intervalle à droite de $-2{,}5$.
:::

[IMAGE_1]

::: resultat
$-2{,}5 < x < -2{,}4$.
:::

::: attention Erreur fréquente
Garder $-2{,}6 < x < -2{,}5$ : ces nombres sont plus petits que $-2{,}5$.
:::

## Question 3 : Des nombres possibles

::: methode
On choisit des nombres entre $-2{,}5$ et $-2{,}4$.
:::

::: etape
$-2{,}45$, $-2{,}42$ et $-2{,}48$ conviennent.
:::

::: resultat
Par exemple $-2{,}45$ ; $-2{,}42$ ; $-2{,}48$ : $x$ n'est pas encore connu.
:::

::: attention Erreur fréquente
Proposer $-2{,}55$ : il est plus petit que $-2{,}5$.
:::

## Question 4 : Indice 4

::: methode
Deux décimales, chiffre des centièmes $5$, entre $-2{,}5$ et $-2{,}4$.
:::

::: etape
Seul $-2{,}45$ s'écrit $-2{,}4\ldots5$ dans cet intervalle.
:::

::: resultat
$x = -2{,}45$.
:::

::: attention Erreur fréquente
Répondre $-2{,}55$ : il ne vérifie pas l'indice $3$.
:::

::: retenir
On resserre un encadrement indice après indice.
:::
"""

ETAPES[2754] = r"""
## Question 1 : Températures strictement négatives

::: methode
Strictement négative : sous $0$, avec le signe $-$.
:::

::: etape
$-7$ (6 h), $-4{,}5$ (9 h), $-2$ (18 h) et $-5{,}5$ (21 h).
:::

::: resultat
À $6$ h, $9$ h, $18$ h et $21$ h.
:::

::: attention Erreur fréquente
Oublier $18$ h : $-2$ est proche de $0$, mais négatif.
:::

## Question 2 : Ordre croissant

::: methode
Les négatifs du plus loin au plus près de zéro, puis les positifs.
:::

::: etape
Distances à zéro des négatifs : $7 > 5{,}5 > 4{,}5 > 2$.
:::

[IMAGE_2]

::: resultat
$-7 < -5{,}5 < -4{,}5 < -2 < 1{,}5 < 3$ : le plus froid à $6$ h.
:::

::: attention Erreur fréquente
Placer $-2$ avant $-7$.
:::

## Question 3 : $21$ h ou $9$ h ?

::: methode
On compare $-5{,}5$ et $-4{,}5$.
:::

::: etape
$-5{,}5$ est plus loin de zéro : $-5{,}5 < -4{,}5$.
:::

::: resultat
Vrai : $-5{,}5 < -4{,}5$, il fait plus froid à $21$ h.
:::

::: attention Erreur fréquente
Comparer $5{,}5$ et $4{,}5$ sans les signes.
:::

## Question 4 : La plus proche de $0$ °C

::: methode
On compare les distances à zéro.
:::

::: etape
$7$ ; $4{,}5$ ; $1{,}5$ ; $3$ ; $2$ ; $5{,}5$ : la plus petite est $1{,}5$.
:::

[IMAGE:tr2754_q4]

::: resultat
À $12$ h.
:::

::: attention Erreur fréquente
Répondre $18$ h : $2 > 1{,}5$.
:::

## Question 5 : Lire des coordonnées

::: methode
L'abscisse sur l'axe horizontal, puis l'ordonnée.
:::

::: etape
$C$ : $3$ à gauche, $2$ en haut ; $P$ : $4$ à gauche, $3$ en bas.
:::

::: resultat
$C(-3\,;\,2)$, $T(2\,;\,4)$, $R(4\,;\,-1)$, $P(-4\,;\,-3)$.
:::

::: attention Erreur fréquente
Écrire $C(2\,;\,-3)$ en inversant l'ordre.
:::

## Question 6 : Placer le poste de secours

::: methode
Depuis $O$ : $2$ vers la gauche, puis $1$ vers le bas.
:::

::: etape
$S(-2\,;\,-1)$ est sous l'axe horizontal, à gauche de l'axe vertical.
:::

[IMAGE_3]

::: resultat
Le poste de secours $S$ est placé en vert sur le plan.
:::

::: attention Erreur fréquente
Aller vers la droite : l'abscisse $-2$ est négative.
:::

## Question 7 : La fontaine

::: methode
Abscisse opposée à celle de $R(4\,;\,-1)$, même ordonnée.
:::

::: etape
L'opposé de $4$ est $-4$ ; l'ordonnée reste $-1$.
:::

::: resultat
$F(-4\,;\,-1)$.
:::

::: attention Erreur fréquente
Changer aussi l'ordonnée.
:::

## Question 8 : Ordonnées strictement négatives

::: methode
On regarde le second nombre des coordonnées.
:::

::: etape
$R$ ($-1$), $P$ ($-3$), $S$ ($-1$) et $F$ ($-1$).
:::

::: resultat
$R$, $P$, $S$ et $F$.
:::

::: attention Erreur fréquente
Regarder l'abscisse au lieu de l'ordonnée.
:::

::: retenir
Dans un repère, on donne toujours l'abscisse, puis l'ordonnée.
:::
"""

ALT = {
    "tr2747_q2": "Traductions : 4 805 m au-dessus de la mer donne +4 805 m, 35 m sous la mer −35 m, 3e sous-sol étage −3, 52 avant J.-C. année −52.",
    "tr2747_q3": "Droite graduée : −15, −7 et −0,5 à gauche de 0 (strictement négatifs), 3,2, 8 et 12 à droite (strictement positifs).",
    "tr2747_q4": "Frise des dates : −753 Rome, −52 Alésia, 476 fin de l'Empire romain, 800 Charlemagne.",
    "tr2752_q1": "Entre 0 et 1 : deux intervalles de 0,5.",
    "tr2752_q4": "Droite graduée des points A, B, C, E, F, G : B est à 0,5 de l'origine, E à 3, le plus loin.",
    "tr2748_q1": "Tableau : signe, distance à zéro et opposé de −6, 4,5, −0,8, 13 et −2,75.",
    "tr2748_q3": "Droite graduée : −9 et 9 sont tous deux à la distance 9 de zéro.",
    "tr2749_q3": "Repère : B, C, F à gauche de l'axe vertical (abscisse négative) ; C, D sous l'axe horizontal (ordonnée négative).",
    "tr2749_q5": "Repère : A(3 ; 2) et M(−3 ; 2), à 3 unités de part et d'autre de l'axe des ordonnées.",
    "tr2751_q4": "Thermomètre : Oslo −4,5 °C au-dessus de Helsinki −7 °C ; il fait plus froid à Helsinki.",
    "tr2751_q5": "Deux zooms de droite graduée : −9,5 entre −10 et −9 ; −4,4 entre −4,7 et −4,3.",
    "tr2759_q2": "Barres des distances à zéro : A 4,5, B et C 3,2, D 0,7.",
    "tr2759_q4": "Droite graduée : C(−3,2), E(−0,7) et D(0,7) ; E est à droite de C.",
    "tr2759_q5": "Zoom de −3,6 à −2,9 : −3,52, −3,25, −3,2 et −3 ; −0,7 est bien plus à droite.",
    "en2759": "Droite graduée de −5 à 4, graduée de 0,5 en 0,5.",
    "tr2750_q3": "Échelle des étages : de −2 à 0, 2 étages, puis de 0 à 3, 3 étages : 5 étages.",
    "tr2750_q6": "Échelle des étages : la salle de sport au niveau 3 et le local à vélos au niveau −3, séparés de 6 étages.",
    "tr2753_q5": "Échelle des altitudes : mouette à 40 m, plongeuse à −30 m ; écart 40 + 30 = 70 m.",
    "tr2753_q6": "Droite de −52 à −28 : épave −50, plongeuse −30, milieu −40 ; le poisson à −45 m.",
    "tr2765_q1": "Zoom de −2,7 à −2,3 : x entre −2,6 et −2,4, puis entre −2,5 et −2,4 avec l'indice 3.",
    "tr2754_q4": "Droite graduée des six températures : 1,5 °C à 12 h est la plus proche de 0.",
    "cours_situations": "Situations traduites : −4 °C, +1 200 m, −20 m, étage −2, année −300, −45 €.",
    "cours_lire_abscisse": "Droite graduée de 0,5 en 0,5 : F est à 3 intervalles à gauche de 0, F(−1,5).",
    "cours_axes": "Repère : le point (4 ; 0) sur l'axe des abscisses et le point (0 ; −3) sur l'axe des ordonnées.",
    "cours_negatifs": "Zoom de −4,8 à −4 : −4,7 est à gauche de −4,15, donc −4,7 < −4,15.",
    "cours_encadrer": "Zoom de −4 à −3 : −4 < −3,6 < −3.",
    "cours_thermometre": "Thermomètre : 6 °C l'après-midi au-dessus de zéro, −4 °C la nuit sous zéro.",
    "cours_droite": "Droite graduée avec origine, sens et unité ; points E(−4), F(−1,5) et G(2,5).",
    "cours_opposes": "−3,5 et 3,5 sont opposés : même distance à zéro, de part et d'autre de 0.",
    "cours_repere": "Repère du plan avec P(2 ; 3), Q(−4 ; 1), R(−3 ; −2) et S(4 ; −2).",
    "cours_comparer": "Droite graduée : −8 est à gauche de −3, donc −8 < −3.",
}
