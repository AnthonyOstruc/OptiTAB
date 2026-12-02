# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 130 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; images d'énoncé ajoutées (ENONCE, sans la réponse). Pas de « ## Partie »
# dans les corrigés (sinon compté comme une question).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3213: "tr3213_enonce", 3211: "tr3211_enonce", 3215: "tr3215_enonce", 3214: "tr3214_enonce",
          3212: "tr3212_enonce"}

ETAPES = {}

ETAPES[3209] = r"""
## Question 1 : Valeur d'un intervalle

::: methode
Écart entre deux nombres écrits $\div$ nombre d'intervalles.
:::

::: etape
De $0$ à $1$ : $10$ intervalles ; $1 \div 10 = 0{,}1$.
:::

[IMAGE:tr3209_q1]

::: resultat
$10$ intervalles ; un intervalle vaut $0{,}1$.
:::

::: attention Erreur fréquente
Compter $11$ traits au lieu de $10$ intervalles.
:::

## Question 2 : Lire les abscisses

::: methode
On part d'une graduation connue et on compte les dixièmes.
:::

::: etape
$A$ : $4$ après $0$ ; $B$ : $3$ après $1$ ; $C$ : $8$ après $1$.
:::

[IMAGE_2]

::: resultat
$A(0{,}4)$ ; $B(1{,}3)$ ; $C(1{,}8)$.
:::

::: attention Erreur fréquente
Repartir de $0$ pour les points placés après $1$.
:::

## Question 3 : Placer $D$ et $E$

::: methode
Partir de la partie entière, puis avancer des dixièmes.
:::

::: etape
$0{,}9$ : $9$ dixièmes après $0$ ; $1{,}5$ : $5$ dixièmes après $1$.
:::

::: resultat
$D$ : $9$ intervalles après $0$ ; $E$ : $5$ intervalles après $1$.
:::

::: attention Erreur fréquente
Placer $E$ à $5$ intervalles de $0$.
:::

## Question 4 : Placer $F(1{,}05)$

::: methode
$1{,}05$ a des centièmes : il tombe entre deux graduations.
:::

::: etape
$1 = 1{,}00$ et $1{,}1 = 1{,}10$ ; $1{,}05$ est à mi-chemin.
:::

[IMAGE:tr3209_q4]

::: resultat
a) $1 < 1{,}05 < 1{,}1$. b) $F$ est au milieu de l'intervalle de $1$ à $1{,}1$.
:::

::: attention Erreur fréquente
Placer $F$ sur la graduation $1{,}5$.
:::

## Question 5 : Ranger les six abscisses

::: methode
Le plus petit est le plus à gauche.
:::

::: etape
On lit les points de gauche à droite.
:::

::: resultat
$0{,}4 < 0{,}9 < 1{,}05 < 1{,}3 < 1{,}5 < 1{,}8$.
:::

::: attention Erreur fréquente
Placer $1{,}05$ après $1{,}3$ à cause de ses deux chiffres.
:::

::: retenir
Sur une demi-droite graduée, on cherche d'abord la valeur d'un intervalle.
:::
"""

ETAPES[3210] = r"""
## Question 1 : Compléter avec $<$, $>$ ou $=$

::: methode
Même nombre de chiffres après la virgule, puis comparaison rang par rang.
:::

::: etape
$2{,}50$ et $2{,}15$ : $5 > 1$ aux dixièmes ; $0{,}305$ et $0{,}350$ : $0 < 5$ aux centièmes.
:::

[IMAGE:tr3210_q1]

::: resultat
a) $>$ ; b) $>$ ; c) $<$ ; d) $=$ ; e) $>$ ; f) $<$.
:::

::: attention Erreur fréquente
Comparer $15$ et $5$ comme des entiers.
:::

## Question 2 : L'affirmation de Tom

::: methode
Sur la demi-droite, le plus petit est le plus à gauche.
:::

::: etape
$2{,}15$ est entre $2{,}1$ et $2{,}2$ ; $2{,}5$ est au milieu de $2$ et $3$.
:::

[IMAGE_2]

::: resultat
Tom a tort : $2{,}15$ est à gauche de $2{,}5$, donc $2{,}15 < 2{,}5$.
:::

::: attention Erreur fréquente
Croire qu'un nombre avec plus de chiffres est plus grand.
:::

## Question 3 : Vrai ou faux

::: methode
$\leqslant$ et $\geqslant$ acceptent l'égalité ; $<$ ne l'accepte pas.
:::

::: etape
$4{,}7 = 4{,}70$ ; $5{,}10 > 5{,}09$ ; $6{,}3 = 6{,}3$ ; $0{,}90 > 0{,}89$.
:::

::: resultat
a) Vrai ; b) Vrai ; c) Faux ; d) Faux.
:::

::: attention Erreur fréquente
Dire que $6{,}3 < 6{,}3$ est vrai : un nombre n'est pas strictement inférieur à lui-même.
:::

::: retenir
Pour comparer, on complète avec des zéros et on compare rang par rang.
:::
"""

ETAPES[3213] = r"""
## Question 1 : Compléter le tableau

::: methode
On regarde le chiffre qui suit le rang demandé : $0$ à $4$, on garde ; $5$ à $9$, on monte.
:::

::: etape
$4{,}738$ : dixièmes $7$, donc $5$ à l'unité ; centièmes $3$, donc $4{,}7$ au dixième.
:::

[IMAGE:tr3213_q1]

::: resultat
$4{,}738$ : $5$ ; $4{,}7$ ; $4{,}74$. $12{,}451$ : $12$ ; $12{,}5$ ; $12{,}45$. $9{,}96$ : $10$ ; $10{,}0$ ; $9{,}96$. $0{,}295$ : $0$ ; $0{,}3$ ; $0{,}30$.
:::

::: attention Erreur fréquente
Oublier la retenue : $9{,}96$ s'arrondit au dixième à $10{,}0$.
:::

## Question 2 : Voir l'arrondi sur la demi-droite

::: methode
L'arrondi est la graduation la plus proche ; le milieu sépare les deux cas.
:::

::: etape
Le milieu de $4{,}7$ et $4{,}8$ est $4{,}75$, et $4{,}738$ est avant.
:::

[IMAGE_1]

::: resultat
À gauche du milieu $4{,}75$ : l'arrondi au dixième est $4{,}7$.
:::

::: attention Erreur fréquente
Prendre la graduation de droite parce que $8 > 5$.
:::

## Question 3 : Arrondir des nombres non décimaux

::: methode
On arrondit comme pour un décimal, avec les chiffres connus.
:::

::: etape
$0{,}666\ldots$ : au dixième, le chiffre suivant est $6$, donc $0{,}7$.
:::

[IMAGE:tr3213_q3]

::: resultat
Au dixième puis au centième : $\frac{1}{3} \approx 0{,}3$ et $0{,}33$ ; $\frac{2}{3} \approx 0{,}7$ et $0{,}67$ ; $\frac{5}{6} \approx 0{,}8$ et $0{,}83$.
:::

::: attention Erreur fréquente
Écrire $=$ au lieu de $\approx$.
:::

## Question 4 : La méthode de Sam

::: methode
On arrondit toujours à partir du nombre de départ.
:::

::: etape
$6{,}48$ : chiffre des dixièmes $4$, donc l'arrondi à l'unité est $6$.
:::

[IMAGE_2]

::: resultat
Non : l'arrondi à l'unité de $6{,}48$ est $6$.
:::

::: attention Erreur fréquente
Arrondir en deux fois.
:::

::: retenir
L'arrondi est la valeur la plus proche ; le chiffre qui suit le rang décide.
:::
"""

ETAPES[3216] = r"""
## Question 1 : Encadrer au dixième

::: methode
On repère les deux graduations au dixième qui entourent $M$.
:::

::: etape
$M$ est entre $5{,}3$ et $5{,}4$.
:::

::: resultat
$5{,}3 < x_M < 5{,}4$.
:::

::: attention Erreur fréquente
Encadrer par $5$ et $6$ : c'est un encadrement à l'unité.
:::

## Question 2 : Lire sur l'agrandissement

::: methode
Un dixième partagé en $10$ : un centième.
:::

::: etape
$0{,}1 \div 10 = 0{,}01$ ; $M$ : $7$ centièmes après $5{,}3$ ; $K$ : $1$.
:::

[IMAGE_2]

::: resultat
a) $0{,}01$. b) $M(5{,}37)$ et $K(5{,}31)$.
:::

::: attention Erreur fréquente
Lire $M(5{,}7)$.
:::

## Question 3 : Placer $N$ et $R$

::: methode
$5{,}35$ : $5$ centièmes ; $5{,}325$ : milieu de deux centièmes.
:::

::: etape
$5{,}32 < 5{,}325 < 5{,}33$.
:::

[IMAGE:tr3216_q3]

::: resultat
$N$ : $5$ intervalles après $5{,}3$ ; $R$ : au milieu entre $5{,}32$ et $5{,}33$.
:::

::: attention Erreur fréquente
Placer $R$ à $25$ intervalles.
:::

## Question 4 : Arrondi au dixième de $M$

::: methode
On compare les distances de $M$ à $5{,}3$ et à $5{,}4$.
:::

::: etape
$7$ centièmes jusqu'à $5{,}3$ ; $3$ centièmes jusqu'à $5{,}4$.
:::

[IMAGE:tr3216_q4]

::: resultat
$5{,}4$, car $M$ est plus proche de $5{,}4$ ($3$ centièmes) que de $5{,}3$ ($7$ centièmes).
:::

::: attention Erreur fréquente
Garder $5{,}3$ parce que $M$ est « dans » l'intervalle de $5{,}3$.
:::

::: retenir
Un zoom partage un dixième en dix centièmes.
:::
"""

ETAPES[3217] = r"""
## Question 1 : Ordre croissant

::: methode
On écrit les temps avec deux chiffres après la virgule, puis on compare.
:::

::: etape
$30{,}98$ ; $31{,}05$ ; $31{,}40$ ; $31{,}45$ ; $31{,}50$ ; $31{,}50$.
:::

[IMAGE_1]

::: resultat
$30{,}98 < 31{,}05 < 31{,}4 < 31{,}45 < 31{,}5 = 31{,}50$.
:::

::: attention Erreur fréquente
Placer $31{,}45$ après $31{,}5$ parce que $45 > 5$.
:::

## Question 2 : Le classement

::: methode
Le meilleur a le plus petit temps.
:::

::: etape
On suit l'ordre croissant ; $31{,}5 = 31{,}50$.
:::

::: resultat
Chloé, Bastien, Zoé, Hugo, puis Inès et Malik ex æquo (même temps).
:::

::: attention Erreur fréquente
Classer le plus grand temps en tête.
:::

## Question 3 : Les qualifiés

::: methode
« inférieur ou égal » : $\leqslant$.
:::

::: etape
$31{,}45$ est accepté ; $31{,}5$ ne l'est pas.
:::

[IMAGE:tr3217_q3]

::: resultat
Temps $\leqslant 31{,}45$ s : Chloé, Bastien, Zoé et Hugo.
:::

::: attention Erreur fréquente
Exclure Hugo, qui fait exactement $31{,}45$ s.
:::

## Question 4 : Ordre décroissant

::: methode
Trois chiffres après la virgule, puis du plus grand au plus petit.
:::

::: etape
$4{,}900$ ; $4{,}190$ ; $4{,}100$ ; $4{,}091$ ; $4{,}090$.
:::

[IMAGE:tr3217_q4]

::: resultat
$4{,}9 > 4{,}19 > 4{,}1 > 4{,}091 > 4{,}09$.
:::

::: attention Erreur fréquente
Croire que $4{,}091$ est le plus grand parce qu'il a le plus de chiffres.
:::

::: retenir
Ordre croissant avec $<$, décroissant avec $>$.
:::
"""

ETAPES[3211] = r"""
## Question 1 : Encadrer $23{,}186$

::: methode
On garde les chiffres jusqu'au rang, puis on ajoute $1$ au dernier.
:::

::: etape
Unité : $23$ ; dixième : $23{,}1$ ; centième : $23{,}18$.
:::

[IMAGE_1]

::: resultat
a) $23 < 23{,}186 < 24$ ; b) $23{,}1 < 23{,}186 < 23{,}2$ ; c) $23{,}18 < 23{,}186 < 23{,}19$.
:::

::: attention Erreur fréquente
Écrire $23{,}1 < 23{,}186 < 23{,}9$.
:::

## Question 2 : Intercaler

::: methode
On ajoute un chiffre après la virgule.
:::

::: etape
$4{,}60 < 4{,}65 < 4{,}70$ ; $0{,}390 < 0{,}395 < 0{,}400$.
:::

[IMAGE:tr3211_q2]

::: resultat
Par exemple : a) $4{,}65$ ; b) $0{,}395$ ; c) $12{,}005$.
:::

::: attention Erreur fréquente
Proposer $4{,}65$ entre $0{,}39$ et $0{,}4$.
:::

## Question 3 : L'affirmation de Lina

::: methode
Un contre-exemple suffit.
:::

::: etape
$4{,}6 < 4{,}65 < 4{,}7$.
:::

::: resultat
Non : par exemple $4{,}65$ est entre $4{,}6$ et $4{,}7$ ; il y a une infinité de nombres entre eux.
:::

::: attention Erreur fréquente
Raisonner comme avec des entiers.
:::

## Question 4 : Les nombres à deux chiffres après la virgule

::: methode
$4{,}6 = 4{,}60$ et $4{,}7 = 4{,}70$ ; on compte les centièmes strictement entre.
:::

::: etape
De $4{,}61$ à $4{,}69$.
:::

[IMAGE:tr3211_q4]

::: resultat
$4{,}61$ ; $4{,}62$ ; … ; $4{,}69$ : $9$ nombres.
:::

::: attention Erreur fréquente
Compter $4{,}60$ ou $4{,}70$, qui ne sont pas strictement entre.
:::

::: retenir
Entre deux décimaux différents, il y a toujours d'autres décimaux.
:::
"""

ETAPES[3215] = r"""
## Question 1 : La division de $47$ par $3$

::: methode
On pose la division et on continue après la virgule.
:::

::: etape
$47 = 3 \times 15 + 2$ ; puis le reste vaut toujours $2$.
:::

::: resultat
$47 \div 3 = 15{,}666\ldots$ : le chiffre $6$ se répète sans fin (reste toujours $2$).
:::

::: attention Erreur fréquente
S'arrêter à $15$ et oublier les $2$ € restants.
:::

## Question 2 : Arrondis de la part

::: methode
Le chiffre qui suit le rang décide.
:::

::: etape
$15{,}666\ldots$ : chaque chiffre suivant est $6$.
:::

[IMAGE_1]

::: resultat
$16$ à l'unité ; $15{,}7$ au dixième ; $15{,}67$ au centième.
:::

::: attention Erreur fréquente
Tronquer : $15{,}6$ au lieu de $15{,}7$.
:::

## Question 3 : Chacun paie $15{,}67$ €

::: methode
On multiplie par $3$ et on compare à $47$.
:::

::: etape
$3 \times 15{,}67 = 47{,}01$.
:::

[IMAGE:tr3215_q3]

::: resultat
$3 \times 15{,}67 = 47{,}01$ € : un centime de trop.
:::

::: attention Erreur fréquente
Croire qu'un arrondi donne toujours le total exact.
:::

## Question 4 : Chacun paie $15{,}66$ €

::: methode
On multiplie par $3$, puis on soustrait de $47$.
:::

::: etape
$3 \times 15{,}66 = 46{,}98$ ; $47 - 46{,}98 = 0{,}02$.
:::

::: resultat
$3 \times 15{,}66 = 46{,}98$ € : il manquerait $0{,}02$ €.
:::

::: attention Erreur fréquente
Répondre $0{,}2$ € en oubliant un rang.
:::

## Question 5 : Payer exactement $47$ €

::: methode
Répartir le centime de différence.
:::

::: etape
$15{,}67 + 15{,}67 + 15{,}66 = 47$.
:::

[IMAGE:tr3215_q5]

::: resultat
Deux amis paient $15{,}67$ € et le troisième $15{,}66$ € : $47$ € exactement.
:::

::: attention Erreur fréquente
Faire payer $16$ € à chacun.
:::

::: retenir
Un nombre arrondi n'est pas le nombre exact.
:::
"""

ETAPES[3214] = r"""
## Question 1 : Arrondir les prix à l'unité

::: methode
Chiffre des dixièmes : $0$ à $4$, on garde ; $5$ à $9$, on monte.
:::

::: etape
$2{,}95$ : $9$, donc $3$ ; $4{,}10$ : $1$, donc $4$.
:::

::: resultat
$3$ € ; $4$ € ; $7$ € ; $8$ €.
:::

::: attention Erreur fréquente
Garder la partie entière : $2$ € pour $2{,}95$ €.
:::

## Question 2 : Ordre de grandeur du total

::: methode
On additionne les arrondis de tête.
:::

::: etape
$3 + 4 + 7 + 8 = 22$.
:::

::: resultat
Environ $3 + 4 + 7 + 8 = 22$ €.
:::

::: attention Erreur fréquente
Croire que l'ordre de grandeur est le prix exact.
:::

## Question 3 : Le résultat plausible

::: methode
On garde le résultat proche de l'ordre de grandeur, puis on vérifie.
:::

::: etape
$2{,}239$ et $223{,}9$ sont très loin de $22$.
:::

[IMAGE_1]

::: resultat
$22{,}39$ € (Bilal) ; calcul exact : $2{,}95 + 4{,}10 + 6{,}85 + 8{,}49 = 22{,}39$.
:::

::: attention Erreur fréquente
Mal placer la virgule en posant l'addition.
:::

## Question 4 : Léo a $22$ €

::: methode
Près d'une limite, on compare avec le prix exact.
:::

::: etape
$22{,}39 - 22 = 0{,}39$.
:::

[IMAGE:tr3214_q4]

::: resultat
Non : $22{,}39 > 22$, il manque $0{,}39$ €.
:::

::: attention Erreur fréquente
Conclure « oui » avec l'ordre de grandeur $22$ €.
:::

## Question 5 : Les feutres de sa sœur

::: methode
On majore : chaque boîte coûte moins de $10$ €.
:::

::: etape
$3 \times 10 = 30$, et $30 < 35$.
:::

[IMAGE:tr3214_q5]

::: resultat
$9{,}80 < 10$, donc le total est inférieur à $30$ €, lui-même inférieur à $35$ €.
:::

::: attention Erreur fréquente
Croire qu'il faut toujours le calcul exact.
:::

::: retenir
Un ordre de grandeur sert à prévoir et à contrôler un résultat.
:::
"""

ETAPES[3212] = r"""
## Question 1 : L'indice 1

::: methode
On liste les nombres à deux chiffres après la virgule, strictement entre $6{,}40$ et $6{,}60$.
:::

::: etape
De $6{,}41$ à $6{,}59$ : $59 - 41 + 1 = 19$.
:::

::: resultat
$19$ nombres, de $6{,}41$ à $6{,}59$.
:::

::: attention Erreur fréquente
Compter $6{,}40$ et $6{,}60$.
:::

## Question 2 : L'indice 2

::: methode
Arrondi au dixième $6{,}5$ : entre le milieu $6{,}45$ (compris) et $6{,}55$ (exclu).
:::

::: etape
De $6{,}45$ à $6{,}54$.
:::

[IMAGE:tr3212_q2]

::: resultat
De $6{,}45$ à $6{,}54$ ($10$ nombres).
:::

::: attention Erreur fréquente
Oublier $6{,}45$, qui s'arrondit bien à $6{,}5$.
:::

## Question 3 : L'indice 3

::: methode
Arrondi à l'unité $6$ : le nombre est plus petit que $6{,}5$.
:::

::: etape
On garde ceux de la liste qui sont avant $6{,}5$.
:::

[IMAGE:tr3212_q3]

::: resultat
$6{,}45$ ; $6{,}46$ ; $6{,}47$ ; $6{,}48$ ; $6{,}49$.
:::

::: attention Erreur fréquente
Garder $6{,}5$, qui s'arrondit à $7$.
:::

## Question 4 : Les indices 4 et 5

::: methode
Centièmes pairs, puis strictement plus grand que $6{,}47$.
:::

::: etape
Pairs : $6{,}46$ ; $6{,}48$ ; au-dessus de $6{,}47$ : $6{,}48$.
:::

[IMAGE_1]

::: resultat
Le nombre mystère est $6{,}48$.
:::

::: attention Erreur fréquente
Garder $6{,}46$, qui est plus petit que $6{,}47$.
:::

## Question 5 : Vérification

::: methode
On reprend chaque indice un par un.
:::

::: etape
$6{,}4 < 6{,}48 < 6{,}6$ ; arrondis $6{,}5$ et $6$ ; $8$ est pair ; $6{,}48 > 6{,}47$.
:::

::: resultat
$6{,}48$ vérifie les cinq indices.
:::

::: attention Erreur fréquente
Oublier de vérifier un indice.
:::

::: retenir
On élimine les candidats indice après indice.
:::
"""

ETAPES[3229] = r"""
## Question 1 : Valeur d'un intervalle et lecture

::: methode
Écart entre deux nombres écrits $\div$ nombre d'intervalles.
:::

::: etape
De $3{,}30$ à $3{,}50$ : $20$ intervalles ; $0{,}2 \div 20 = 0{,}01$.
:::

[IMAGE_2]

::: resultat
Un intervalle vaut $0{,}01$ m ; Léa : $3{,}36$ m ; Nathan : $3{,}47$ m.
:::

::: attention Erreur fréquente
Croire qu'un intervalle vaut $0{,}1$ m.
:::

## Question 2 : Ordre décroissant et podium

::: methode
Deux chiffres après la virgule, puis du plus grand au plus petit.
:::

::: etape
$3{,}50$ ; $3{,}47$ ; $3{,}40$ ; $3{,}40$ ; $3{,}36$ ; $3{,}09$.
:::

::: resultat
$3{,}5 > 3{,}47 > 3{,}4 = 3{,}40 > 3{,}36 > 3{,}09$ ; podium : Emma, Nathan, puis Sami et Yanis ex æquo.
:::

::: attention Erreur fréquente
Classer Nathan devant Emma parce que $47 > 5$.
:::

## Question 3 : Arrondis au dixième

::: methode
On regarde le chiffre des centièmes.
:::

::: etape
$3{,}36$ : $6$, donc $3{,}4$ ; $3{,}47$ : $7$, donc $3{,}5$ ; $3{,}09$ : $9$, donc $3{,}1$.
:::

::: resultat
Léa $3{,}4$ ; Nathan $3{,}5$ ; Sami $3{,}4$ ; Jade $3{,}1$ ; Yanis $3{,}4$ ; Emma $3{,}5$.
:::

::: attention Erreur fréquente
Arrondir $3{,}09$ à $3{,}0$.
:::

## Question 4 : Qui a gagné ?

::: methode
On compare les arrondis affichés.
:::

::: etape
Emma et Nathan affichent $3{,}5$.
:::

::: resultat
Non : Emma et Nathan affichent tous les deux $3{,}5$.
:::

::: attention Erreur fréquente
Croire que l'arrondi garde toute l'information.
:::

## Question 5 : Le saut de Paul

::: methode
Centièmes strictement entre $3{,}47$ et $3{,}50$.
:::

::: etape
$3{,}48$ et $3{,}49$.
:::

[IMAGE:tr3229_q5]

::: resultat
$3{,}48$ m ou $3{,}49$ m.
:::

::: attention Erreur fréquente
Proposer $3{,}5$ : il doit sauter moins loin qu'Emma.
:::

## Question 6 : Encadrer le saut de Léa

::: methode
On garde les chiffres jusqu'au rang, puis on ajoute $1$ au dernier.
:::

::: etape
Unité : $3$ et $4$ ; dixième : $3{,}3$ et $3{,}4$.
:::

::: resultat
$3 < 3{,}36 < 4$ ; $3{,}3 < 3{,}36 < 3{,}4$.
:::

::: attention Erreur fréquente
Confondre encadrement et arrondi.
:::

::: retenir
Un arrondi peut cacher l'écart entre deux mesures.
:::
"""

ALT = {
    "tr3213_enonce": "Demi-droite graduée en centièmes de 4,7 à 4,8, sans point placé.",
    "tr3211_enonce": "Demi-droite graduée en dixièmes de 23 à 24, sans point placé.",
    "tr3215_enonce": "Une addition de 47 € et trois amis qui paient chacun un tiers.",
    "tr3214_enonce": "Quatre fournitures et leur prix : cahier 2,95 €, stylos 4,10 €, classeur 6,85 €, trousse 8,49 €.",
    "tr3212_enonce": "Demi-droite graduée en centièmes de 6,4 à 6,6, sans point placé.",
    "tr3209_q1": "Demi-droite de 0 à 1 en 10 intervalles : un intervalle vaut 0,1.",
    "tr3209_q4": "Zoom de 1 à 1,1 : F(1,05) au milieu.",
    "tr3210_q1": "Comparaisons rang par rang : 2,50 et 2,15, 12,09 et 12,10, 0,305 et 0,350, chiffre décisif encadré.",
    "tr3213_q1": "Demi-droite de 9 à 10 : 9,96 tout près de 10.",
    "tr3213_q3": "Zoom de 0,6 à 0,7 : 2/3 = 0,666… après le milieu 0,65.",
    "tr3216_q3": "Zoom de 5,3 à 5,4 : N(5,35) et R(5,325).",
    "tr3216_q4": "M(5,37) à 7 centièmes de 5,3 et 3 centièmes de 5,4 : arrondi 5,4.",
    "tr3217_q3": "Les temps sur une droite et la limite 31,45 s : Chloé, Bastien, Zoé et Hugo qualifiés.",
    "tr3217_q4": "Les longueurs écrites avec trois chiffres après la virgule, zéros ajoutés en gris.",
    "tr3211_q2": "Zoom de 4,6 à 4,7 : 4,65 entre les deux.",
    "tr3211_q4": "Les neuf nombres 4,61 à 4,69 entre 4,6 et 4,7.",
    "tr3215_q3": "Droite près de 47 : 3 × 15,66 = 46,98 et 3 × 15,67 = 47,01.",
    "tr3215_q5": "Trois amis paient 15,67 €, 15,67 € et 15,66 € : 47 €.",
    "tr3214_q4": "Droite : 22 € en poche, 22,39 € à payer.",
    "tr3214_q5": "Barre de 3 × 9,80 € avant 30 €, elle-même avant 35 €.",
    "tr3212_q2": "Les nombres de 6,45 à 6,54, dont l'arrondi au dixième est 6,5.",
    "tr3212_q3": "Les nombres de 6,45 à 6,49, dont l'arrondi à l'unité est 6.",
    "tr3229_q5": "Entre Nathan (3,47) et Emma (3,5) : 3,48 et 3,49.",
    "cours_ranger": "Droite de 5 à 6 : 5,08 < 5,18 < 5,8 = 5,80 < 5,801.",
    "cours_intercaler": "Zoom de 1,7 à 1,8 : 1,75 entre les deux.",
    "cours_unite": "Droite de 8 à 9 : 8,463 avant le milieu 8,5, arrondi à l'unité 8.",
    "cours_symboles": "Les symboles <, >, ⩽, ⩾, leur lecture et un exemple chacun.",
    "cours_non_decimal": "Zoom de 0,3 à 0,4 : 1/3 = 0,333…, au dixième 0,3, au centième 0,33.",
}
