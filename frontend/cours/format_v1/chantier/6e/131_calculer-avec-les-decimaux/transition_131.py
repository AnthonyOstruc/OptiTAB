# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 131 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_131_origine recalcule toute égalité numérique écrite (au moins 120) et exige que chaque réponse de sa liste
# REP (calculs intermédiaires compris) figure dans les textes : chaque calcul est donc écrit en égalité.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3230: "tr3230_enonce", 3238: "tr3238_enonce", 3239: "tr3239_enonce", 3241: "tr3241_enonce",
          3250: "tr3250_enonce", 3244: "tr3244_enonce"}

ETAPES = {}

ETAPES[3230] = r"""
## Question 1 : Poser les additions

::: methode
Virgule sous virgule, zéros pour compléter, calcul de droite à gauche.
:::

::: etape
$34{,}8 + 7{,}56 = 42{,}36$ ; $5{,}307 + 12{,}9 + 0{,}64 = 18{,}847$.
:::

[IMAGE_1]

::: resultat
a) $42{,}36$ ; b) $18{,}847$.
:::

::: attention Erreur fréquente
Oublier la retenue des dixièmes vers les unités.
:::

## Question 2 : Poser les soustractions

::: methode
On complète par des zéros : $40 = 40{,}00$.
:::

::: etape
$52{,}6 - 18{,}35 = 34{,}25$ ; $40 - 7{,}28 = 32{,}72$.
:::

[IMAGE_2]

::: resultat
a) $34{,}25$ ; b) $32{,}72$.
:::

::: attention Erreur fréquente
Soustraire le plus petit chiffre du plus grand dans chaque colonne.
:::

## Question 3 : Calculer en ligne

::: methode
On cherche les compléments à l'unité ou à $10$.
:::

::: etape
$6{,}5 + 3{,}5 = 10$ ; $9{,}99 + 0{,}01 = 10$ ; $10 - 0{,}4 = 9{,}6$ ; $7{,}25 - 2{,}05 = 5{,}2$.
:::

::: resultat
a) $10$ ; b) $10$ ; c) $9{,}6$ ; d) $5{,}2$.
:::

::: attention Erreur fréquente
Trouver $9{,}100$ en ajoutant les centièmes comme des entiers.
:::

## Question 4 : L'addition de Lina

::: methode
Un ordre de grandeur, puis l'alignement des virgules.
:::

::: etape
$8 + 2 = 10$ ; Lina a calculé $84 + 235 = 319$ ; bon calcul : $8{,}4 + 2{,}35 = 10{,}75$.
:::

[IMAGE_3]

::: resultat
a) Le résultat doit être proche de $8 + 2 = 10$. b) Les virgules n'étaient pas alignées : $8{,}4 + 2{,}35 = 10{,}75$.
:::

::: attention Erreur fréquente
Aligner les derniers chiffres comme pour des entiers.
:::

## Question 5 : Vérifier par une addition

::: methode
Résultat $+$ nombre retiré $=$ nombre de départ.
:::

::: etape
$32{,}72 + 7{,}28 = 40$.
:::

::: resultat
$32{,}72 + 7{,}28 = 40$.
:::

::: attention Erreur fréquente
Additionner $32{,}72$ et $40$.
:::

::: retenir
Addition et soustraction : virgule sous virgule.
:::
"""

ETAPES[3231] = r"""
## Question 1 : Valeur du chiffre 7

::: methode
On lit le rang du chiffre dans le tableau.
:::

::: etape
Le $7$ est au rang des centièmes.
:::

::: resultat
$7$ centièmes, soit $0{,}07$.
:::

::: attention Erreur fréquente
Répondre $7$ dixièmes à cause du zéro.
:::

## Question 2 : Compléter le tableau

::: methode
$\times 10$, $\times 100$, $\times 1\,000$ : chaque chiffre avance de $1$, $2$, $3$ rangs.
:::

::: etape
$3{,}07 \times 10 = 30{,}7$ ; $3{,}07 \times 100 = 307$ ; $3{,}07 \times 1\,000 = 3\,070$.
:::

[IMAGE_2]

::: resultat
$30{,}7$ ; $307$ ; $3\,070$.
:::

::: attention Erreur fréquente
Écrire $3{,}070$ pour $3{,}07 \times 1\,000$.
:::

## Question 3 : Le chiffre 7 multiplié par 100

::: methode
$\times 100$ : deux rangs vers la gauche.
:::

::: etape
$0{,}07 \times 100 = 7$ : des centièmes aux unités.
:::

::: resultat
Il devient le chiffre des unités ($7$ unités).
:::

::: attention Erreur fréquente
Le faire avancer d'un seul rang.
:::

## Question 4 : Calculer

::: methode
$\div 10$, $\div 100$, $\div 1\,000$ : les chiffres reculent ; on écrit $0$ unité si besoin.
:::

::: etape
$45{,}2 \div 10 = 4{,}52$ ; $45{,}2 \div 100 = 0{,}452$ ; $6 \div 1\,000 = 0{,}006$ ; $0{,}8 \times 1\,000 = 800$ ; $120 \div 100 = 1{,}2$.
:::

[IMAGE_3]

::: resultat
a) $4{,}52$ ; b) $0{,}452$ ; c) $0{,}006$ ; d) $800$ ; e) $1{,}2$.
:::

::: attention Erreur fréquente
Écrire $0{,}06$ pour $6 \div 1\,000$.
:::

## Question 5 : Compléter les égalités

::: methode
On compte de combien de rangs les chiffres ont bougé.
:::

::: etape
$2{,}5 \times 100 = 250$ ; $0{,}91 \times 10 = 9{,}1$ ; $63 \div 1\,000 = 0{,}063$ ; $48 \div 100 = 0{,}48$.
:::

::: resultat
a) $100$ ; b) $0{,}91$ ; c) $1\,000$ ; d) $48$.
:::

::: attention Erreur fréquente
Répondre $10$ pour $2{,}5 \to 250$ : il faut deux rangs.
:::

## Question 6 : La règle d'Hugo

::: methode
On teste la règle sur un entier, puis sur un décimal.
:::

::: etape
$12 \times 10 = 120$ (la règle marche) ; $1{,}5 \times 10 = 15$.
:::

[IMAGE:tr3231_q6]

::: resultat
Non : $1{,}5 \times 10 = 15$, et non $1{,}50$.
:::

::: attention Erreur fréquente
Appliquer aux décimaux une règle vraie seulement pour les entiers.
:::

::: retenir
$\times 10$ : chaque chiffre avance d'un rang ; $\div 10$ : il recule d'un rang.
:::
"""

ETAPES[3232] = r"""
## Question 1 : Aire d'un petit carré

::: methode
Le carré de $1$ dm² est partagé en $100$.
:::

::: etape
$1 \div 100 = 0{,}01$.
:::

::: resultat
$0{,}01$ dm².
:::

::: attention Erreur fréquente
Répondre $0{,}1$ dm².
:::

## Question 2 : Aire du rectangle coloré

::: methode
On compte les petits carrés.
:::

::: etape
$3 \times 6 = 18$ ; $3 \times 6 \times 0{,}01 = 0{,}18$.
:::

[IMAGE_3]

::: resultat
$18$ petits carrés : $0{,}18$ dm².
:::

::: attention Erreur fréquente
Compter $3 + 6 = 9$ carrés.
:::

## Question 3 : Le produit $0{,}3 \times 0{,}6$

::: methode
L'aire du rectangle est le produit de ses côtés.
:::

::: etape
$0{,}3 \times 0{,}6 = 0{,}18$.
:::

::: resultat
$0{,}3 \times 0{,}6 = 0{,}18$, plus petit que $0{,}3$ et que $0{,}6$.
:::

::: attention Erreur fréquente
Écrire $1{,}8$ : il faut deux chiffres après la virgule.
:::

## Question 4 : Les quatre parties

::: methode
On calcule chaque aire, puis on additionne.
:::

::: etape
$2 \times 1 = 2$ ; $0{,}4 \times 1 = 0{,}4$ ; $2 \times 0{,}3 = 0{,}6$ ; $0{,}4 \times 0{,}3 = 0{,}12$ ; $2 + 0{,}4 + 0{,}6 + 0{,}12 = 3{,}12$.
:::

[IMAGE_4]

::: resultat
$A = 2$, $B = 0{,}4$, $C = 0{,}6$, $D = 0{,}12$ (en cm²) ; total $3{,}12$ cm², donc $2{,}4 \times 1{,}3 = 3{,}12$.
:::

::: attention Erreur fréquente
Oublier la petite partie $D$.
:::

## Question 5 : Avec des millimètres

::: methode
$2{,}4$ cm $= 24$ mm ; $1{,}3$ cm $= 13$ mm ; $1$ cm² $= 100$ mm².
:::

::: etape
$24 \times 13 = 312$ ; $312 \div 100 = 3{,}12$.
:::

[IMAGE:tr3232_q5]

::: resultat
$24 \times 13 = 312$ : l'aire est $312$ mm², soit $3{,}12$ cm².
:::

::: attention Erreur fréquente
Diviser par $10$ au lieu de $100$.
:::

## Question 6 : Avec 0,1

::: methode
$0{,}1 \times 0{,}1 = 0{,}01$.
:::

::: etape
$24 \times 13 = 312$ ; $312 \times 0{,}01 = 3{,}12$.
:::

::: resultat
$312 \times 0{,}01 = 3{,}12$.
:::

::: attention Erreur fréquente
Croire que $0{,}1 \times 0{,}1$ vaut $0{,}1$.
:::

::: retenir
Le produit de deux décimaux est l'aire d'un rectangle.
:::
"""

ETAPES[3238] = r"""
## Question 1 : Le lien avec la division

::: methode
$0{,}1 = \frac{1}{10}$ : prendre un dixième.
:::

::: etape
$0{,}01 = \frac{1}{100}$ ; $0{,}001 = \frac{1}{1\,000}$.
:::

::: resultat
a) $10$ ; b) $100$ ; c) $1\,000$.
:::

::: attention Erreur fréquente
Croire que $\times 0{,}1$ revient à $\times 10$.
:::

## Question 2 : Calculer

::: methode
On divise par $10$, $100$ ou $1\,000$.
:::

::: etape
$45 \times 0{,}1 = 4{,}5$ ; $9{,}6 \times 0{,}1 = 0{,}96$ ; $380 \times 0{,}01 = 3{,}8$ ; $3{,}8 \times 0{,}01 = 0{,}038$ ; $2\,500 \times 0{,}001 = 2{,}5$ ; $16{,}4 \times 0{,}001 = 0{,}0164$.
:::

[IMAGE_1]

::: resultat
a) $4{,}5$ ; b) $0{,}96$ ; c) $3{,}8$ ; d) $0{,}038$ ; e) $2{,}5$ ; f) $0{,}0164$.
:::

::: attention Erreur fréquente
Oublier les zéros : $0{,}38$ pour $3{,}8 \times 0{,}01$.
:::

## Question 3 : Les égalités de Sami

::: methode
On refait chaque calcul en divisant.
:::

::: etape
$7{,}2 \times 0{,}1 = 0{,}72$ ; $0{,}5 \times 0{,}01 = 0{,}005$ ; $340 \times 0{,}001 = 0{,}34$.
:::

[IMAGE:tr3238_q3]

::: resultat
a) Faux : $0{,}72$. b) Juste. c) Faux : $0{,}34$.
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de diviser.
:::

## Question 4 : Compléter

::: methode
Plus grand : $\times 10$ ou $\times 100$ ; plus petit : $\times 0{,}1$ ou $\times 0{,}01$.
:::

::: etape
$56 \times 0{,}1 = 5{,}6$ ; $0{,}9 \times 10 = 9$ ; $4{,}3 \times 0{,}01 = 0{,}043$ ; $12 \times 100 = 1\,200$.
:::

::: resultat
a) $0{,}1$ ; b) $10$ ; c) $0{,}01$ ; d) $100$.
:::

::: attention Erreur fréquente
Choisir $0{,}1$ pour $4{,}3 \to 0{,}043$ : il faut reculer de deux rangs.
:::

## Question 5 : Changer d'unité

::: methode
On multiplie par le coefficient donné.
:::

::: etape
$85 \times 0{,}01 = 0{,}85$ ; $75 \times 0{,}01 = 0{,}75$ ; $350 \times 0{,}001 = 0{,}35$.
:::

[IMAGE:tr3238_q5]

::: resultat
a) $0{,}85$ m ; b) $0{,}75$ L ; c) $0{,}35$ kg.
:::

::: attention Erreur fréquente
Écrire $3{,}5$ kg pour $350$ g.
:::

::: retenir
$\times 0{,}1$, $\times 0{,}01$, $\times 0{,}001$ : on divise par $10$, $100$, $1\,000$.
:::
"""

ETAPES[3239] = r"""
## Question 1 : Utiliser $47 \times 32 = 1\,504$

::: methode
Même produit sans virgules ; on compte les chiffres après la virgule.
:::

::: etape
$4{,}7 \times 32 = 150{,}4$ ; $4{,}7 \times 3{,}2 = 15{,}04$ ; $0{,}47 \times 3{,}2 = 1{,}504$ ; $0{,}47 \times 0{,}32 = 0{,}1504$.
:::

[IMAGE:tr3239_q1]

::: resultat
a) $150{,}4$ ; b) $15{,}04$ ; c) $1{,}504$ ; d) $0{,}1504$.
:::

::: attention Erreur fréquente
Compter les chiffres d'un seul facteur.
:::

## Question 2 : Poser les multiplications

::: methode
Ordre de grandeur, produit sans virgules, puis la virgule.
:::

::: etape
$7 \times 5 = 35$ ; $68 \times 5 = 340$ ; $68 \times 40 = 2\,720$ ; $6{,}8 \times 4{,}5 = 30{,}6$. Puis $12 \times 0{,}4 = 4{,}8$ ; $124 \times 5 = 620$ ; $124 \times 30 = 3\,720$ ; $12{,}4 \times 0{,}35 = 4{,}34$.
:::

[IMAGE_1]

[IMAGE_2]

::: resultat
a) Ordre de grandeur $35$ ; $6{,}8 \times 4{,}5 = 30{,}6$. b) Ordre de grandeur $4{,}8$ ; $12{,}4 \times 0{,}35 = 4{,}34$.
:::

::: attention Erreur fréquente
Aligner les virgules dans une multiplication posée.
:::

## Question 3 : Placer la virgule

::: methode
On compte les chiffres après la virgule et on contrôle.
:::

::: etape
$52 \times 43 = 2\,236$, donc $5{,}2 \times 4{,}3 = 22{,}36$ ; $86 \times 26 = 2\,236$, donc $0{,}86 \times 2{,}6 = 2{,}236$.
:::

::: resultat
$5{,}2 \times 4{,}3 = 22{,}36$ (environ $20$) ; $0{,}86 \times 2{,}6 = 2{,}236$ (environ $3$).
:::

::: attention Erreur fréquente
Placer la virgule au même endroit dans les deux produits.
:::

## Question 4 : Vrai ou faux

::: methode
Un contre-exemple suffit.
:::

::: etape
$8 \times 0{,}5 = 4$, plus petit que $8$ ; de même $0{,}4 \times 0{,}2 = 0{,}08$.
:::

[IMAGE:tr3239_q4]

::: resultat
Faux : $8 \times 0{,}5 = 4 < 8$.
:::

::: attention Erreur fréquente
Écrire $0{,}4 \times 0{,}2 = 0{,}8$.
:::

::: retenir
Le produit a autant de chiffres après la virgule que les deux facteurs réunis.
:::
"""

ETAPES[3240] = r"""
## Question 1 : Regrouper

::: methode
On regroupe les nombres qui font un compte rond.
:::

::: etape
$3{,}7 + 8{,}4 + 6{,}3 = 18{,}4$ ; $12{,}5 + 4{,}8 + 7{,}5 + 0{,}2 = 25$ ; $2{,}5 \times 7{,}3 \times 4 = 73$ ; $0{,}5 \times 19{,}6 \times 2 = 19{,}6$.
:::

::: resultat
a) $18{,}4$ ; b) $25$ ; c) $73$ ; d) $19{,}6$.
:::

::: attention Erreur fréquente
Calculer dans l'ordre sans voir que $2{,}5 \times 4 = 10$.
:::

## Question 2 : Multiplier par 5, 50, 0,5 ou 0,25

::: methode
$\times 5$ : $\times 10$ puis moitié ; $\times 0{,}5$ : moitié ; $\times 0{,}25$ : quart.
:::

::: etape
$6{,}4 \times 5 = 32$ ; $6{,}4 \times 0{,}5 = 3{,}2$ ; $4{,}8 \times 50 = 240$ ; $18 \times 0{,}25 = 4{,}5$.
:::

[IMAGE:tr3240_q2]

::: resultat
a) $32$ ; b) $3{,}2$ ; c) $240$ ; d) $4{,}5$.
:::

::: attention Erreur fréquente
Confondre $\times 0{,}5$ et $\times 5$.
:::

## Question 3 : Nombres proches d'un entier

::: methode
$9{,}9 = 10 - 0{,}1$ ; $1{,}9 = 2 - 0{,}1$ ; $0{,}99 = 1 - 0{,}01$.
:::

::: etape
$15{,}6 + 9{,}9 = 25{,}5$ ; $23{,}4 - 1{,}9 = 21{,}5$ ; $7{,}35 + 0{,}99 = 8{,}34$.
:::

[IMAGE_1]

::: resultat
a) $25{,}5$ ; b) $21{,}5$ ; c) $8{,}34$.
:::

::: attention Erreur fréquente
Ajouter le petit écart au lieu de le retirer.
:::

## Question 4 : Multiplier par 11 ou par 9

::: methode
$\times 11$ : $\times 10$ plus une fois ; $\times 9$ : $\times 10$ moins une fois.
:::

::: etape
$3{,}2 \times 11 = 35{,}2$ ; $4{,}5 \times 9 = 40{,}5$.
:::

[IMAGE:tr3240_q4]

::: resultat
a) $35{,}2$ ; b) $40{,}5$.
:::

::: attention Erreur fréquente
Retirer $9$ au lieu du nombre.
:::

## Question 5 : L'erreur d'Inès

::: methode
$9{,}9$, c'est $10$ moins $0{,}1$.
:::

::: etape
Inès calcule $15{,}6 + 10 + 0{,}1 = 25{,}7$ ; il fallait retirer $0{,}1$.
:::

::: resultat
Il fallait retirer $0{,}1$ et non l'ajouter : $15{,}6 + 9{,}9 = 25{,}5$.
:::

::: attention Erreur fréquente
Arrondir sans corriger ensuite.
:::

::: retenir
En calcul mental, on transforme le calcul pour le rendre simple.
:::
"""

ETAPES[3241] = r"""
## Question 1 : Poser les divisions

::: methode
On écrit la virgule au quotient en abaissant les dixièmes ; on ajoute des zéros si besoin.
:::

::: etape
$8{,}46 \div 3 = 2{,}82$ ; $25{,}2 \div 6 = 4{,}2$ ; $7{,}5 \div 4 = 1{,}875$.
:::

[IMAGE_1]

[IMAGE_2]

::: resultat
a) $2{,}82$ ; b) $4{,}2$ ; c) $1{,}875$.
:::

::: attention Erreur fréquente
S'arrêter à $1{,}87$ alors que le reste n'est pas nul.
:::

## Question 2 : Vérifier par une multiplication

::: methode
Quotient $\times$ diviseur $=$ dividende.
:::

::: etape
$1\,875 \times 4 = 7\,500$, avec $3$ chiffres après la virgule.
:::

::: resultat
$2{,}82 \times 3 = 8{,}46$ ; $4{,}2 \times 6 = 25{,}2$ ; $1{,}875 \times 4 = 7{,}5$.
:::

::: attention Erreur fréquente
Vérifier avec une addition.
:::

## Question 3 : La division de Noé

::: methode
On vérifie par une multiplication.
:::

::: etape
$0{,}9 \times 8 = 7{,}2$ ; $0{,}72 \div 8 = 0{,}09$.
:::

[IMAGE_3]

::: resultat
a) $0{,}9 \times 8 = 7{,}2 \neq 0{,}72$. b) $0{,}72 \div 8 = 0{,}09$ : Noé a oublié le $0$ des dixièmes.
:::

::: attention Erreur fréquente
Oublier d'écrire $0$ au quotient quand le diviseur ne « rentre » pas.
:::

## Question 4 : Le côté du carré

::: methode
Un carré a $4$ côtés égaux : côté $=$ périmètre $\div 4$.
:::

::: etape
$9{,}8 \div 4 = 2{,}45$ ; contrôle : $2{,}45 \times 4 = 9{,}8$.
:::

[IMAGE:tr3241_q4]

::: resultat
$9{,}8 \div 4 = 2{,}45$ cm.
:::

::: attention Erreur fréquente
Diviser par $2$.
:::

::: retenir
On vérifie une division par une multiplication.
:::
"""

ETAPES[3250] = r"""
## Question 1 : Prix de chaque article

::: methode
Quantité $\times$ prix unitaire.
:::

::: etape
$15 \times 34 = 510$, donc $1{,}5 \times 3{,}4 = 5{,}1$ ; $225 \times 28 = 6\,300$, donc $2{,}25 \times 2{,}8 = 6{,}3$ ; $35 \times 186 = 6\,510$, donc $0{,}35 \times 18{,}6 = 6{,}51$ ; $3 \times 1{,}15 = 3{,}45$.
:::

::: resultat
Tomates $5{,}10$ € ; pommes $6{,}30$ € ; fromage $6{,}51$ € ; baguettes $3{,}45$ €.
:::

::: attention Erreur fréquente
Additionner la quantité et le prix.
:::

## Question 2 : Dépense totale

::: methode
Ordre de grandeur, puis somme exacte.
:::

::: etape
$5 + 6 + 7 + 3 = 21$ ; $5{,}1 + 6{,}3 = 11{,}4$ ; $6{,}51 + 3{,}45 = 9{,}96$ ; $5{,}1 + 6{,}3 + 6{,}51 + 3{,}45 = 21{,}36$.
:::

::: resultat
Environ $21$ € ; exactement $21{,}36$ €.
:::

::: attention Erreur fréquente
Mal aligner $5{,}1$ et $6{,}51$.
:::

## Question 3 : La monnaie

::: methode
Somme donnée $-$ dépense.
:::

::: etape
$20 + 10 = 30$ ; $30 - 21{,}36 = 8{,}64$.
:::

[IMAGE_1]

::: resultat
$30 - 21{,}36 = 8{,}64$ €.
:::

::: attention Erreur fréquente
Rendre la monnaie sur $20$ € seulement.
:::

## Question 4 : L'étiquette du fromage

::: methode
$0{,}35$ kg, c'est moins qu'un demi-kilo.
:::

::: etape
$18{,}6 \div 2 = 9{,}3$ ; $0{,}35 \times 20 = 7$ ; $1\,860 \times 35 = 65\,100$ : la virgule a été mal placée.
:::

[IMAGE:tr3250_q4]

::: resultat
$0{,}35$ kg coûte moins de $9{,}30$ € ; le bon prix est $6{,}51$ € (virgule mal placée).
:::

::: attention Erreur fréquente
Ne pas contrôler un prix avec un ordre de grandeur.
:::

::: retenir
Un ordre de grandeur repère une virgule mal placée.
:::
"""

ETAPES[3249] = r"""
## Question 1 : Périmètre du jardin

::: methode
Rectangle : $2 \times (L + \ell)$.
:::

::: etape
$2 \times (8{,}5 + 6{,}4) = 29{,}8$.
:::

::: resultat
$29{,}8$ m.
:::

::: attention Erreur fréquente
Additionner seulement deux côtés.
:::

## Question 2 : Le grillage

::: methode
$1$ cm $= 0{,}01$ m ; on retire le portail du périmètre.
:::

::: etape
$120 \times 0{,}01 = 1{,}2$ ; $29{,}8 - 1{,}2 = 28{,}6$ ; $286 \times 235 = 67\,210$, donc $28{,}6 \times 2{,}35 = 67{,}21$.
:::

[IMAGE:tr3249_q2]

::: resultat
a) $1{,}2$ m ; b) $28{,}6$ m ; c) $67{,}21$ €.
:::

::: attention Erreur fréquente
Retirer $120$ m au lieu de $1{,}2$ m.
:::

## Question 3 : Aires du jardin et du potager

::: methode
Aire d'un rectangle : $L \times \ell$.
:::

::: etape
$85 \times 64 = 5\,440$, donc $8{,}5 \times 6{,}4 = 54{,}4$ ; $45 \times 32 = 1\,440$, donc $4{,}5 \times 3{,}2 = 14{,}4$.
:::

[IMAGE_2]

::: resultat
Jardin : $54{,}4$ m² ; potager : $14{,}4$ m².
:::

::: attention Erreur fréquente
Confondre aire et périmètre.
:::

## Question 4 : Aire du gazon

::: methode
Jardin moins potager.
:::

::: etape
$54{,}4 - 14{,}4 = 40$.
:::

::: resultat
$40$ m².
:::

::: attention Erreur fréquente
Ajouter l'aire du potager.
:::

## Question 5 : Le compost

::: methode
Masse $=$ aire $\times 2{,}5$ ; prix $=$ masse $\times 0{,}85$.
:::

::: etape
$144 \times 25 = 3\,600$, donc $14{,}4 \times 2{,}5 = 36$ ; $36 \times 85 = 3\,060$, donc $36 \times 0{,}85 = 30{,}6$.
:::

[IMAGE:tr3249_q5]

::: resultat
$36$ kg de compost, pour $30{,}60$ €.
:::

::: attention Erreur fréquente
Calculer le compost pour tout le jardin.
:::

## Question 6 : Les graines de gazon

::: methode
Masse $=$ aire du gazon $\times 0{,}035$.
:::

::: etape
$40 \times 0{,}035 = 1{,}4$.
:::

::: resultat
$1{,}4$ kg de graines.
:::

::: attention Erreur fréquente
Écrire $14$ kg.
:::

::: retenir
Un produit de décimaux se calcule sans virgules, puis on place la virgule.
:::
"""

ETAPES[3244] = r"""
## Question 1 : Le prix de la farine

::: methode
$0{,}95 = 1 - 0{,}05$.
:::

::: etape
$4 \times 0{,}95 = 4 - 0{,}2 = 3{,}8$.
:::

::: resultat
$4 \times 0{,}95 = 4 - 0{,}2 = 3{,}80$ €.
:::

::: attention Erreur fréquente
Retirer $0{,}05$ une seule fois.
:::

## Question 2 : Les autres achats et le total

::: methode
Quantité $\times$ prix, puis somme ; ordre de grandeur pour contrôler.
:::

::: etape
$6 \times 1{,}08 = 6{,}48$ ; $3 \times 2{,}15 = 6{,}45$ ; $75 \times 16 = 1\,200$, donc $0{,}75 \times 1{,}6 = 1{,}2$. Puis $3{,}8 + 6{,}48 = 10{,}28$ ; $6{,}45 + 1{,}2 = 7{,}65$ ; $3{,}8 + 6{,}48 + 6{,}45 + 1{,}2 + 7{,}9 = 25{,}83$ (environ $4 + 6 + 6 + 1 + 8 = 25$).
:::

[IMAGE_1]

::: resultat
Lait $6{,}48$ € ; œufs $6{,}45$ € ; sucre $1{,}20$ € ; total $25{,}83$ €.
:::

::: attention Erreur fréquente
Oublier le pot de pâte à tartiner.
:::

## Question 3 : La recette

::: methode
Nombre de crêpes $\times$ prix d'une crêpe.
:::

::: etape
$120 \times 0{,}8 = 96$.
:::

::: resultat
$96$ €.
:::

::: attention Erreur fréquente
Écrire $9{,}6$ €.
:::

## Question 4 : Le bénéfice

::: methode
Recette $-$ dépenses.
:::

::: etape
$96 - 25{,}83 = 70{,}17$.
:::

[IMAGE:tr3244_q4]

::: resultat
$70{,}17$ €.
:::

::: attention Erreur fréquente
Additionner recette et dépenses.
:::

## Question 5 : Le partage

::: methode
On divise par $3$, puis on vérifie.
:::

::: etape
$70{,}17 \div 3 = 23{,}39$ ; $23{,}39 \times 3 = 70{,}17$.
:::

[IMAGE:tr3244_q5]

::: resultat
$23{,}39$ € par association.
:::

::: attention Erreur fréquente
Oublier le $0$ des dixièmes dans le quotient.
:::

## Question 6 : Le lait suffit-il ?

::: methode
Volume pour une crêpe $\times$ nombre de crêpes.
:::

::: etape
$0{,}045 \times 100 = 4{,}5$ ; $0{,}045 \times 20 = 0{,}9$ ; $0{,}045 \times 120 = 5{,}4$ ; $6 - 5{,}4 = 0{,}6$.
:::

[IMAGE:tr3244_q6]

::: resultat
$4{,}5$ L et $5{,}4$ L : les $6$ L suffisent.
:::

::: attention Erreur fréquente
Comparer $5{,}4$ L au nombre de bouteilles sans unité.
:::

::: retenir
Un problème se résout étape par étape, avec un contrôle à chaque calcul.
:::
"""

ALT = {
    "tr3230_enonce": "L'addition de Lina : 8,4 et 2,35 alignés par leurs derniers chiffres, résultat 3,19.",
    "tr3238_enonce": "Un ruban de 85 cm, une bouteille de 75 cL et un paquet de 350 g.",
    "tr3239_enonce": "Rectangle de 4,7 sur 3,2 dont on cherche l'aire, et l'égalité 47 × 32 = 1 504.",
    "tr3241_enonce": "Un carré de périmètre 9,8 cm dont on cherche le côté.",
    "tr3250_enonce": "Les articles du marché : tomates, pommes, fromage, baguettes, avec quantités et prix.",
    "tr3244_enonce": "Les achats du stand de crêpes : farine, lait, œufs, sucre, pâte à tartiner, avec leurs prix.",
    "tr3231_q6": "Tableau de numération : 1,5 × 10 = 15, chaque chiffre avance d'un rang.",
    "tr3232_q5": "Rectangle de 24 mm sur 13 mm : 312 mm² = 3,12 cm².",
    "tr3238_q3": "Tableau de numération : 7,2 × 0,1 = 0,72, les chiffres reculent d'un rang.",
    "tr3238_q5": "85 cm × 0,01 = 0,85 m ; 75 cL × 0,01 = 0,75 L ; 350 g × 0,001 = 0,35 kg.",
    "tr3239_q1": "À partir de 47 × 32 = 1 504 : 150,4 ; 15,04 ; 1,504 ; 0,1504 selon le nombre de chiffres après la virgule.",
    "tr3239_q4": "Barres : 8 et 8 × 0,5 = 4, plus petit que 8.",
    "tr3240_q2": "6,4 × 10 = 64, puis la moitié : 32.",
    "tr3240_q4": "3,2 × 11 = 32 + 3,2 = 35,2 ; 4,5 × 9 = 45 − 4,5 = 40,5.",
    "tr3241_q4": "Carré de côté 2,45 cm : 9,8 ÷ 4 = 2,45.",
    "tr3250_q4": "Droite de 0 à 70 € : 6,51 €, la moitié de 18,60 € et l'étiquette fausse 65,10 €.",
    "tr3249_q2": "Plan du jardin de 8,5 m sur 6,4 m : grillage en vert sauf le portail de 1,2 m ; 28,6 m.",
    "tr3249_q5": "14,4 m² × 2,5 = 36 kg ; 36 × 0,85 = 30,60 €.",
    "tr3244_q4": "Barre de la recette 96 € : dépenses 25,83 € et bénéfice 70,17 €.",
    "tr3244_q5": "Le bénéfice de 70,17 € partagé en trois parts de 23,39 €.",
    "tr3244_q6": "Six litres de lait : 5,4 L pour 120 crêpes, il reste 0,6 L.",
    "cours_complements": "Bande de 100 centièmes : 0,65 et 0,35 font 1.",
    "cours_virgules": "4,25 a 2 chiffres après la virgule, 3,6 en a 1 : le produit 15,300 en a 3, soit 15,3.",
}
