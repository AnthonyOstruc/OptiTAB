# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 136 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_136_origine relit toute chaîne de calcul (au moins 150) : « = » exact, « ≈ » à 0,1 % près (donc jamais
# « π × D = … », toujours ≈), « … » contrôlé comme une troncature ; figures de corrigé nommées « …corrige ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3762: "tr3762_enonce", 3767: "tr3767_enonce"}

ETAPES = {}

ETAPES[3761] = r"""
## Question 1 : Périmètre du carré

::: methode
Quatre côtés égaux : la somme s'écrit aussi comme un produit.
:::

::: etape
$7 + 7 + 7 + 7 = 4 \times 7 = 28$.
:::

[IMAGE_2]

::: resultat
a) $7 + 7 + 7 + 7$ ; b) $4 \times 7 = 28$ : le périmètre du carré est $28$ cm.
:::

::: attention Erreur fréquente
Compter seulement deux côtés.
:::

## Question 2 : Périmètre du rectangle

::: methode
Deux longueurs et deux largeurs : on les regroupe.
:::

::: etape
$9 + 4 + 9 + 4 = 26$ ; $2 \times 9 + 2 \times 4 = 18 + 8 = 26$ ; $2 \times (9 + 4) = 2 \times 13 = 26$.
:::

::: resultat
Le périmètre du rectangle est $26$ cm.
:::

::: attention Erreur fréquente
Oublier les parenthèses : $2 \times 9 + 4$ ne compte qu'une largeur.
:::

## Question 3 : L'erreur de Léo

::: methode
Distinguer le contour (périmètre) et la surface (aire).
:::

::: etape
$9 \times 4 = 36$ compte les carreaux de $1$ cm² ; le contour mesure $2 \times (9 + 4) = 26$.
:::

[IMAGE:tr3761_q3_corrige]

::: resultat
Léo a calculé l'aire ($36$ cm²), pas le périmètre ($26$ cm).
:::

::: attention Erreur fréquente
Multiplier la longueur par la largeur pour un périmètre.
:::

## Question 4 : Comparer

::: methode
Comparer les deux périmètres, puis faire la différence.
:::

::: etape
$28 - 26 = 2$ ; contrôle : $26 + 2 = 28$.
:::

[IMAGE:tr3761_q4_corrige]

::: resultat
Le carré a le plus grand périmètre, de $2$ cm.
:::

::: attention Erreur fréquente
Croire que le rectangle est plus « grand » parce qu'il est plus long.
:::

::: retenir
Carré : $P = 4 \times c$ ; rectangle : $P = 2 \times (L + \ell)$.
:::
"""

ETAPES[3762] = r"""
## Question 1 : Les quotients $P \div D$

::: methode
Diviser le périmètre par le diamètre, puis arrondir au centième.
:::

::: etape
$8{,}2 \div 2{,}6 = 3{,}153\ldots$ ; $23{,}6 \div 7{,}5 = 3{,}146\ldots$ ; $75{,}4 \div 24 = 3{,}141\ldots$
:::

[IMAGE:tr3762_q1_corrige]

::: resultat
Environ $3{,}15$ ; $3{,}15$ ; $3{,}14$.
:::

::: attention Erreur fréquente
Diviser le diamètre par le périmètre.
:::

## Question 2 : Le nombre $\pi$

::: methode
Comparer les trois quotients.
:::

::: etape
Ils sont presque égaux, un peu plus grands que $3$ : $\pi \approx 3{,}14$.
:::

::: resultat
Ils sont proches de $\pi \approx 3{,}14$ ; les écarts viennent des erreurs de mesure à la règle et à la ficelle.
:::

::: attention Erreur fréquente
Croire que $\pi$ change d'un objet à l'autre.
:::

## Question 3 : Le périmètre du plat

::: methode
Le périmètre est proportionnel au diamètre : diamètre doublé, périmètre doublé.
:::

::: etape
$48 = 2 \times 24$ ; $2 \times 75{,}4 = 150{,}8$ ; avec la touche : $\pi \times 48 \approx 150{,}8$.
:::

[IMAGE:tr3762_q3_corrige]

::: resultat
Le tour du plat mesure environ $150{,}8$ cm.
:::

::: attention Erreur fréquente
Ajouter $24$ cm au périmètre au lieu de le doubler.
:::

## Question 4 : La phrase de Noa

::: methode
Comparer $3$ diamètres et le tour mesuré.
:::

::: etape
$3 \times 24 = 72$ ; $75{,}4 - 72 = 3{,}4$ ; contrôle : $72 + 3{,}4 = 75{,}4$.
:::

[IMAGE_1]

::: resultat
Le tour mesure un peu plus de $3$ diamètres : exactement $\pi$ diamètres.
:::

::: attention Erreur fréquente
Prendre $\pi$ égal à $3$ : le résultat est trop petit.
:::

::: retenir
Pour tous les disques, $P \div D$ est le même nombre $\pi$.
:::
"""

ETAPES[3765] = r"""
## Question 1 : Diamètre et rayon

::: methode
$D = 2 \times R$, donc $R = D \div 2$.
:::

::: etape
$2 \times 3 = 6$ ; $7 \div 2 = 3{,}5$.
:::

[IMAGE:tr3765_q1_corrige]

::: resultat
Diamètre de $\mathcal{C}_1$ : $6$ cm ; rayon de $\mathcal{C}_2$ : $3{,}5$ cm.
:::

::: attention Erreur fréquente
Confondre le rayon et le diamètre.
:::

## Question 2 : Périmètre de $\mathcal{C}_1$

::: methode
$P = \pi \times D$, avec $\pi \approx 3{,}14$.
:::

::: etape
$D = 2 \times 3 = 6$ ; $P \approx 3{,}14 \times 6 = 18{,}84$.
:::

[IMAGE_2]

::: resultat
Le périmètre de $\mathcal{C}_1$ est d'environ $18{,}84$ cm.
:::

::: attention Erreur fréquente
Écrire « $=$ » au lieu de « $\approx$ » avec $3{,}14$.
:::

## Question 3 : Périmètre de $\mathcal{C}_2$

::: methode
Touche $\pi$ de la calculatrice, puis arrondi au dixième.
:::

::: etape
$\pi \times 7 = 21{,}991\ldots$ ; au dixième : $\pi \times 7 \approx 22{,}0$.
:::

::: resultat
Le périmètre de $\mathcal{C}_2$ est d'environ $22{,}0$ cm.
:::

::: attention Erreur fréquente
Multiplier par le rayon $3{,}5$ au lieu du diamètre $7$.
:::

## Question 4 : L'erreur de Mia

::: methode
Vérifier quelle longueur Mia a multipliée par $3{,}14$.
:::

::: etape
$3{,}14 \times 3 = 9{,}42$ et $2 \times 9{,}42 = 18{,}84$.
:::

[IMAGE:tr3765_q4_corrige]

::: resultat
Mia a multiplié le rayon au lieu du diamètre : elle n'obtient que la moitié du périmètre.
:::

::: attention Erreur fréquente
Utiliser $\pi \times R$ : c'est la longueur d'un demi-cercle.
:::

## Question 5 : Le cercle $\mathcal{C}_3$

::: methode
Rayon doublé, diamètre doublé, donc périmètre doublé.
:::

::: etape
$6 = 2 \times 3$ ; $2 \times 18{,}84 = 37{,}68$ ; contrôle : $3{,}14 \times 12 = 37{,}68$.
:::

[IMAGE:tr3765_q5_corrige]

::: resultat
Le périmètre de $\mathcal{C}_3$ est d'environ $37{,}68$ cm.
:::

::: attention Erreur fréquente
Ajouter $3$ cm au périmètre au lieu de le doubler.
:::

::: retenir
$P = \pi \times D = 2 \times \pi \times R$ ; avec $3{,}14$, on écrit $\approx$.
:::
"""

ETAPES[3763] = r"""
## Question 1 : Le côté du carré

::: methode
Quatre côtés égaux : $c = P \div 4$.
:::

::: etape
$34 \div 4 = 8{,}5$ ; vérification : $4 \times 8{,}5 = 34$.
:::

[IMAGE_2]

::: resultat
Le côté du carré mesure $8{,}5$ cm.
:::

::: attention Erreur fréquente
Diviser par $2$ au lieu de $4$.
:::

## Question 2 : La largeur du rectangle

::: methode
Demi-périmètre, puis on retire la longueur.
:::

::: etape
$46 \div 2 = 23$ ; $23 - 14 = 9$ ; vérification : $2 \times (14 + 9) = 46$.
:::

[IMAGE:tr3763_q2_corrige]

::: resultat
La largeur mesure $9$ m.
:::

::: attention Erreur fréquente
Retirer $14$ de $46$ sans diviser par $2$.
:::

## Question 3 : Le cadre

::: methode
Même unité d'abord : $1$ m vaut $100$ cm.
:::

::: etape
$100 \div 2 = 50$ ; $50 - 18 = 32$ ; vérification : $2 \times (32 + 18) = 100$.
:::

[IMAGE:tr3763_q3_corrige]

::: resultat
La longueur du cadre mesure $32$ cm.
:::

::: attention Erreur fréquente
Calculer avec $1$ et $18$ sans convertir.
:::

## Question 4 : Même périmètre

::: methode
Périmètre du rectangle, puis côté du carré.
:::

::: etape
$2 \times (11 + 5) = 32$ ; $32 \div 4 = 8$ ; vérification : $4 \times 8 = 32$.
:::

[IMAGE_3]

::: resultat
Le côté du carré mesure $8$ cm.
:::

::: attention Erreur fréquente
Prendre la moyenne de $11$ et $5$ sans passer par le périmètre.
:::

::: retenir
On vérifie toujours en recalculant le périmètre.
:::
"""

ETAPES[5572] = r"""
## Question 1 : Le demi-cercle

::: methode
Demi-cercle : $\pi \times D \div 2$.
:::

::: etape
$3{,}14 \times 10 \div 2 = 15{,}7$.
:::

[IMAGE_2]

::: resultat
Le demi-cercle mesure environ $15{,}7$ cm.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 2 : Le périmètre du demi-disque

::: methode
Le contour : l'arc et le diamètre $[AB]$.
:::

::: etape
$15{,}7 + 10 = 25{,}7$, soit $3{,}14 \times 10 \div 2 + 10 = 25{,}7$.
:::

::: resultat
Le périmètre du demi-disque est d'environ $25{,}7$ cm.
:::

::: attention Erreur fréquente
Oublier le diamètre qui ferme la figure.
:::

## Question 3 : L'erreur de Tom

::: methode
Suivre tout le contour du demi-disque.
:::

::: etape
$3{,}14 \times 10 = 31{,}4$ et $31{,}4 \div 2 = 15{,}7$ : c'est seulement l'arc.
:::

[IMAGE:tr5572_q3_corrige]

::: resultat
Tom a oublié le diamètre $[AB]$ dans le contour.
:::

::: attention Erreur fréquente
Confondre demi-cercle (l'arc) et demi-disque (l'arc et le diamètre).
:::

## Question 4 : Le quart de disque

::: methode
Quart de cercle : $2 \times \pi \times R \div 4$, puis on ajoute deux rayons.
:::

::: etape
$2 \times 3{,}14 \times 4 \div 4 = 6{,}28$ ; $6{,}28 + 4 + 4 = 14{,}28$.
:::

::: resultat
a) Environ $6{,}28$ cm. b) Environ $14{,}28$ cm.
:::

::: attention Erreur fréquente
N'ajouter qu'un seul rayon.
:::

::: retenir
Demi-disque : arc et diamètre ; quart de disque : arc et deux rayons.
:::
"""

ETAPES[3764] = r"""
## Question 1 : Figure 1

::: methode
Trois côtés du carré et le demi-cercle ; le côté du haut est intérieur.
:::

::: etape
$4 + 4 + 4 = 3 \times 4 = 12$ ; $3{,}14 \times 4 \div 2 = 6{,}28$ ; $12 + 6{,}28 = 18{,}28$.
:::

[IMAGE_2]

::: resultat
Environ $18{,}28$ cm.
:::

::: attention Erreur fréquente
Compter le côté du haut, qui est un trait intérieur.
:::

## Question 2 : Figure 2

::: methode
Deux longueurs et deux demi-cercles, qui forment un cercle entier.
:::

::: etape
$2 \times 10 = 20$ ; $3{,}14 \times 6 = 18{,}84$ ; $20 + 18{,}84 = 38{,}84$.
:::

[IMAGE_3]

::: resultat
Environ $38{,}84$ cm.
:::

::: attention Erreur fréquente
Compter aussi les deux largeurs de $6$ cm, qui sont intérieures.
:::

## Question 3 : Figure 3

::: methode
Trois côtés entiers, le reste du côté du haut et le demi-cercle creusé.
:::

::: etape
$8 + 5 + 5 = 18$ ; $8 - 4 = 4$ ; $18 + 4 + 6{,}28 = 28{,}28$.
:::

[IMAGE_4]

::: resultat
Environ $28{,}28$ cm.
:::

::: attention Erreur fréquente
Compter le côté du haut en entier ($8$ cm) en plus de l'arc.
:::

## Question 4 : Comparer

::: methode
Comparer avec le rectangle, et regarder ce qui change sur le contour.
:::

::: etape
$2 \times (8 + 5) = 26$ ; $28{,}28 - 26 = 2{,}28$ ; l'arc remplace $4$ cm de segment : $6{,}28 - 4 = 2{,}28$.
:::

[IMAGE:tr3764_q4_corrige]

::: resultat
Le périmètre augmente d'environ $2{,}28$ cm, alors que la surface diminue.
:::

::: attention Erreur fréquente
Croire que creuser une figure diminue toujours son périmètre.
:::

::: retenir
Figure composée : on additionne seulement les morceaux du contour.
:::
"""

ETAPES[3766] = r"""
## Question 1 : Le demi-cercle

::: methode
Demi-cercle de diamètre $20$ m : $\pi \times D \div 2$.
:::

::: etape
$3{,}14 \times 20 \div 2 = 31{,}4$.
:::

::: resultat
Le demi-cercle mesure environ $31{,}4$ m.
:::

::: attention Erreur fréquente
Prendre le cercle entier ($62{,}8$ m).
:::

## Question 2 : La longueur de grillage

::: methode
Le contour (sans le côté intérieur de $20$ m), moins l'entrée.
:::

::: etape
$2 \times 30 + 20 = 80$ ; $80 + 31{,}4 = 111{,}4$ ; $111{,}4 - 4 = 107{,}4$.
:::

[IMAGE_2]

::: resultat
Il faut poser environ $107{,}4$ m de grillage.
:::

::: attention Erreur fréquente
Compter le côté de $20$ m qui touche le demi-disque.
:::

## Question 3 : Le nombre de rouleaux

::: methode
Le premier nombre de rouleaux suffisant.
:::

::: etape
$4 \times 25 = 100$ et $100 \lt 107{,}4$ ; $5 \times 25 = 125$ et $107{,}4 \le 125$ ; $125 - 107{,}4 = 17{,}6$.
:::

[IMAGE:tr3766_q3_corrige]

::: resultat
Il faut $5$ rouleaux ; il restera environ $17{,}6$ m de grillage.
:::

::: attention Erreur fréquente
Arrondir $107{,}4 \div 25$ au plus proche ($4$) : il manquerait du grillage.
:::

## Question 4 : Le prix

::: methode
Nombre de rouleaux multiplié par le prix d'un rouleau.
:::

::: etape
$5 \times 39{,}90 = 199{,}50$.
:::

::: resultat
Le prix à payer est de $199{,}50$ €.
:::

::: attention Erreur fréquente
Payer au mètre : le grillage se vend par rouleaux entiers.
:::

## Question 5 : Avec la touche $\pi$

::: methode
Refaire le calcul avec la touche $\pi$, puis comparer à $125$ m.
:::

::: etape
$\pi \times 10 \approx 31{,}416$ ; $80 + \pi \times 10 - 4 \approx 107{,}42$ ; $107{,}42 \lt 125$.
:::

::: resultat
Non, il faut toujours $5$ rouleaux (environ $107{,}42$ m).
:::

::: attention Erreur fréquente
Croire qu'un résultat un peu différent change forcément la réponse.
:::

::: retenir
Achat par rouleaux : on prend le premier nombre entier suffisant.
:::
"""

ETAPES[3767] = r"""
## Question 1 : Le demi-périmètre

::: methode
Longueur et largeur forment un demi-tour.
:::

::: etape
$20 \div 2 = 10$.
:::

[IMAGE:tr3767_q1_corrige]

::: resultat
La longueur et la largeur mesurent ensemble $10$ cm.
:::

::: attention Erreur fréquente
Diviser $20$ par $4$ comme pour un carré.
:::

## Question 2 : La liste

::: methode
Chercher deux nombres entiers de somme $10$, sans compter deux fois le même rectangle.
:::

::: etape
$1 + 9 = 2 + 8 = 3 + 7 = 4 + 6 = 5 + 5 = 10$.
:::

[IMAGE_1]

::: resultat
$1 \times 9$, $2 \times 8$, $3 \times 7$, $4 \times 6$ et $5 \times 5$ (en cm) : $5$ rectangles.
:::

::: attention Erreur fréquente
Compter $2 \times 8$ et $8 \times 2$ comme deux rectangles différents.
:::

## Question 3 : Le carré

::: methode
Longueur égale à la largeur.
:::

::: etape
$5 + 5 = 10$ ; $4 \times 5 = 20$ ; $2 \times (5 + 5) = 20$.
:::

::: resultat
Le carré de côté $5$ cm : son périmètre est bien $20$ cm.
:::

::: attention Erreur fréquente
Oublier que le carré est un rectangle particulier.
:::

## Question 4 : Les aires

::: methode
Aire d'un rectangle : longueur multipliée par largeur.
:::

::: etape
$1 \times 9 = 9$ ; $2 \times 8 = 16$ ; $3 \times 7 = 21$ ; $4 \times 6 = 24$ ; $5 \times 5 = 25$.
:::

::: resultat
Aires : $9$, $16$, $21$, $24$ et $25$ cm². Même périmètre ne veut pas dire même aire.
:::

::: attention Erreur fréquente
Croire que deux figures de même périmètre ont la même aire.
:::

::: retenir
Périmètre et aire sont deux grandeurs différentes.
:::
"""

ETAPES[5573] = r"""
## Question 1 : Le rayon

::: methode
Le rayon est la moitié du diamètre.
:::

::: etape
$70 \div 2 = 35$.
:::

::: resultat
Le rayon de la roue mesure $35$ cm.
:::

::: attention Erreur fréquente
Doubler le diamètre au lieu de le diviser.
:::

## Question 2 : Un tour de roue

::: methode
Un tour fait avancer du périmètre de la roue : $\pi \times D$.
:::

::: etape
$D = 2 \times 35 = 70$ ; $3{,}14 \times 70 = 219{,}8$.
:::

[IMAGE_2]

::: resultat
Le vélo avance d'environ $219{,}8$ cm à chaque tour.
:::

::: attention Erreur fréquente
Croire qu'un tour fait avancer du diamètre ($70$ cm).
:::

## Question 3 : Cent tours

::: methode
Multiplier, puis convertir en mètres : $1$ m vaut $100$ cm.
:::

::: etape
$100 \times 219{,}8 = 21\,980$ ; $21\,980 \div 100 = 219{,}8$.
:::

::: resultat
En $100$ tours, le vélo parcourt environ $219{,}8$ m.
:::

::: attention Erreur fréquente
Oublier la conversion et répondre en centimètres.
:::

## Question 4 : Le trajet de Sarah

::: methode
Distance parcourue en mètres, puis comparaison avec $1\,500$ m.
:::

::: etape
$700 \times 219{,}8 = 153\,860$ ; $153\,860 \div 100 = 1\,538{,}6$ ; $1\,538{,}6 \gt 1\,500$.
:::

[IMAGE:tr5573_q4_corrige]

::: resultat
Oui : environ $1\,538{,}6$ m, plus que $1\,500$ m : Sarah est arrivée.
:::

::: attention Erreur fréquente
Comparer des centimètres avec des mètres.
:::

## Question 5 : La roue du tricycle

::: methode
Diamètre deux fois plus petit : tour deux fois plus court.
:::

::: etape
$3{,}14 \times 35 = 109{,}9$ ; $219{,}8 \div 109{,}9 = 2$ ; $100 \times 2 = 200$.
:::

[IMAGE:tr5573_q5_corrige]

::: resultat
La roue du tricycle fait $200$ tours.
:::

::: attention Erreur fréquente
Répondre $50$ tours : une petite roue doit tourner plus.
:::

::: retenir
Un tour de roue fait avancer du périmètre de la roue.
:::
"""

ETAPES[3760] = r"""
## Question 1 : La formule du tour

::: methode
Découper le tour : deux lignes droites et deux demi-cercles.
:::

::: etape
$2 \times 85 = 170$ ; les deux demi-cercles de diamètre $D$ forment un cercle : $\pi \times D$.
:::

[IMAGE_2]

::: resultat
Un tour mesure $2 \times 85 + \pi \times D$.
:::

::: attention Erreur fréquente
Compter quatre demi-cercles, ou les largeurs de la pelouse.
:::

## Question 2 : Projet A

::: methode
Remplacer $D$ par $73$, avec $\pi \approx 3{,}14$.
:::

::: etape
$3{,}14 \times 73 = 229{,}22$ ; $170 + 229{,}22 = 399{,}22$ ; avec la touche : $\pi \times 73 \approx 229{,}34$.
:::

::: resultat
Environ $399{,}22$ m, moins de $400$ m : la piste A ne sera pas homologuée.
:::

::: attention Erreur fréquente
Arrondir $399{,}22$ à $400$ pour conclure.
:::

## Question 3 : Projet B

::: methode
Même calcul avec $D = 73{,}6$, puis comparaison avec $400$ et $402{,}3$.
:::

::: etape
$3{,}14 \times 73{,}6 = 231{,}104$ ; $170 + 231{,}104 = 401{,}104$ ; $400 \le 401{,}104 \le 402{,}3$.
:::

[IMAGE:tr3760_q3_corrige]

::: resultat
Environ $401{,}1$ m : la piste B sera homologuée.
:::

::: attention Erreur fréquente
Vérifier seulement le minimum de $400$ m et oublier le maximum.
:::

## Question 4 : La pelouse

::: methode
Rectangle de $85$ m sur $73{,}6$ m ; comparer $2 \times D$ et $\pi \times D$.
:::

::: etape
$2 \times (85 + 73{,}6) = 317{,}2$ ; $2 \times 73{,}6 = 147{,}2$ et $147{,}2 \lt 231{,}104$.
:::

[IMAGE_3]

::: resultat
$317{,}2$ m : plus petit, car $2 \times D$ est plus petit que $\pi \times D$.
:::

::: attention Erreur fréquente
Croire que la pelouse et la piste ont le même tour.
:::

## Question 5 : La bordure

::: methode
Le premier nombre entier d'éléments suffisant.
:::

::: etape
$401 \lt 401{,}104 \le 402$ ; $402 - 401{,}104 = 0{,}896$.
:::

::: resultat
Il faut $402$ éléments de bordure.
:::

::: attention Erreur fréquente
Arrondir au plus proche ($401$) : il manquerait un morceau.
:::

::: retenir
Tour de piste : deux lignes droites et un cercle complet.
:::
"""

ALT = {
    "cours_demi_perimetre": "Rectangle de 12 m sur 7,5 m : le demi-tour en orange mesure 12 + 7,5 = 19,5 m, le tour 2 × 19,5 = 39 m.",
    "cours_retrouver": "Carré de périmètre 30 cm : 4 côtés de 7,5 cm ; rectangle de demi-périmètre 25 m : 16 m + 9 m.",
    "cours_proportionnel": "Deux disques : diamètre D et tour P ; diamètre 2 × D et tour 2 × P.",
    "cours_pi_valeur": "Droite graduée de 3,1 à 3,2 : π = 3,14159… est tout près de 3,14, son arrondi au centième.",
    "cours_rayon_moitie": "Cercle de rayon R : le demi-cercle en orange mesure π × R, le cercle entier π × D = 2 × π × R.",
    "cours_dalles": "Droite graduée de 18 à 19,5 m : 37 dalles font 18,5 m, le bassin 18,84 m, 38 dalles 19 m.",
    "tr3762_enonce": "Un disque dont on mesure le diamètre D à la règle, un autre dont on mesure le tour P avec une ficelle.",
    "tr3767_enonce": "Un rectangle de périmètre 20 cm, de longueur et de largeur inconnues.",
    "tr3761_q3_corrige": "Rectangle de 9 cm sur 4 cm : 36 carreaux (l'aire, 36 cm²) et un contour de 26 cm (le périmètre).",
    "tr3761_q4_corrige": "Barres : carré 28 cm, rectangle 26 cm ; le carré a 2 cm de plus.",
    "tr3762_q1_corrige": "Quotients P ÷ D : pièce 3,15 ; boîte 3,15 ; assiette 3,14, tous proches de π.",
    "tr3762_q3_corrige": "Deux disques : assiette de 24 cm et tour 75,4 cm ; plat de 48 cm et tour 2 × 75,4 = 150,8 cm.",
    "tr3765_q1_corrige": "Cercle C1 de rayon 3 cm et de diamètre 6 cm ; cercle C2 de diamètre 7 cm et de rayon 3,5 cm.",
    "tr3765_q4_corrige": "Cercle de rayon 3 cm : 3,14 × 3 = 9,42 cm ne donne que le demi-cercle ; le cercle entier fait 18,84 cm.",
    "tr3765_q5_corrige": "Rayon 3 cm, P ≈ 18,84 cm ; rayon 6 cm, P ≈ 2 × 18,84 = 37,68 cm.",
    "tr3763_q2_corrige": "Demi-périmètre de 23 m : longueur 14 m et largeur 23 − 14 = 9 m.",
    "tr3763_q3_corrige": "Demi-périmètre de 50 cm : largeur 18 cm et longueur 50 − 18 = 32 cm.",
    "tr3764_q4_corrige": "Rectangle creusé d'un demi-disque : l'arc de 6,28 cm remplace 4 cm de segment, d'où 2,28 cm de plus.",
    "tr3766_q3_corrige": "Cinq rouleaux de 25 m (125 m) ; 107,4 m à poser ; reste 17,6 m.",
    "tr3767_q1_corrige": "Rectangle : longueur plus largeur forment un demi-tour de 20 ÷ 2 = 10 cm.",
    "tr5572_q3_corrige": "Demi-disque : arc d'environ 15,7 cm et diamètre de 10 cm oublié par Tom ; P ≈ 25,7 cm.",
    "tr5573_q4_corrige": "Droite graduée de 1 400 à 1 600 m : le collège à 1 500 m, 700 tours à 1 538,6 m.",
    "tr5573_q5_corrige": "Roue de 70 cm (219,8 cm par tour) et roue de 35 cm (109,9 cm par tour) : 2 tours pour 1.",
    "tr3760_q3_corrige": "Droite graduée de 398 à 403 m : A à 399,22 m hors de la zone verte, B à 401,1 m dans la zone de 400 à 402,3 m.",
}
