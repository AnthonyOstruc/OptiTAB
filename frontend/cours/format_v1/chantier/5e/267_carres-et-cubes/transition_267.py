# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 267 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_267_origine interdit « (- », « racine » et « \sqrt » (notions de 4e).
SAUVEGARDE = "avant_transition_20261130"

REMPLACE = [
    (2833, "\n5. Un cadenas", "\n\n[IMAGE:en2833]\n\n5. Un cadenas"),
    (2840, "\n4. L'aire d'un disque", "\n\n[IMAGE:en2840]\n\n4. L'aire d'un disque"),
]
ENONCE = {2847: "en2847"}

ETAPES = {}

ETAPES[2831] = r"""
## Question 1 : Compter les carreaux des quatre carrés

::: methode
Un carré de $n$ carreaux de côté contient $n \times n = n^2$ carreaux.
:::

::: etape
Côtés $1$, $2$, $3$ et $4$ : on multiplie le côté par lui-même.
:::

[IMAGE_3]

::: resultat
$1 = 1^2$ ; $4 = 2 \times 2 = 2^2$ ; $9 = 3 \times 3 = 3^2$ ; $16 = 4 \times 4 = 4^2$.
:::

::: attention Erreur fréquente
Compter seulement le tour du carré : on compte tous les carreaux.
:::

## Question 2 : Sans dessiner

::: methode
On élève le côté au carré.
:::

::: etape
$7 \times 7 = 49$ et $10 \times 10 = 100$.
:::

[IMAGE:tr2831_q2]

::: resultat
$7^2 = 49$ carreaux ; $10^2 = 100$ carreaux.
:::

::: attention Erreur fréquente
Calculer $7 \times 2 = 14$ : le carré n'est pas le double.
:::

## Question 3 : Le cube d'arête 3

::: methode
Nombre de petits cubes : une couche ($3 \times 3$), fois le nombre de couches.
:::

::: etape
Couche du haut : $9$ ; $3$ couches : $9 \times 3 = 27$.
:::

[IMAGE_4]

::: resultat
a) $9$ ; b) $3$ ; c) $3 \times 3 \times 3 = 3^3 = 27$ petits cubes.
:::

::: attention Erreur fréquente
Compter seulement les faces visibles : il y a aussi des cubes cachés.
:::

## Question 4 : Les autres cubes

::: methode
Un cube d'arête $n$ contient $n \times n \times n = n^3$ petits cubes.
:::

::: etape
$1 \times 1 \times 1$ ; $2 \times 2 \times 2$ ; $10 \times 10 \times 10$.
:::

::: resultat
$1^3 = 1$ ; $2^3 = 8$ ; $10^3 = 1\,000$ petits cubes.
:::

::: attention Erreur fréquente
Calculer $10 \times 3 = 30$ : le cube n'est pas le triple.
:::

## Question 5 : Aire et volume

::: methode
Aire d'un carré : côté$^2$ ; volume d'un cube : arête$^3$.
:::

::: etape
$4^2 = 16$ et $3^3 = 27$.
:::

::: resultat
$16$ cm² ; $27$ cm³.
:::

::: attention Erreur fréquente
Écrire cm² pour un volume : un volume est en cm³.
:::

::: retenir
$n^2 = n \times n$ (aire d'un carré) et $n^3 = n \times n \times n$ (volume d'un cube).
:::
"""

ETAPES[2833] = r"""
## Question 1 : Écrire avec un exposant

::: methode
L'exposant compte le nombre de facteurs égaux.
:::

::: etape
$2$ facteurs égaux : au carré ; $3$ facteurs : au cube.
:::

::: resultat
a) $11^2$ ; b) $2^3$ ; c) $2{,}3^2$ ; d) $0{,}4^3$.
:::

::: attention Erreur fréquente
Écrire $2 \times 3$ pour $2^3$ : l'exposant n'est pas un facteur.
:::

## Question 2 : Écrire le produit, puis calculer

::: methode
On écrit le produit des facteurs égaux, puis on le calcule.
:::

::: etape
$9 \times 9$ ; $5 \times 5 \times 5$ ; $0{,}3 \times 0{,}3$ ; $1{,}2 \times 1{,}2$ ; $10 \times 10 \times 10$.
:::

[IMAGE:tr2833_q2]

::: resultat
a) $81$ ; b) $125$ ; c) $0{,}09$ ; d) $1{,}44$ ; e) $1\,000$.
:::

::: attention Erreur fréquente
Écrire $0{,}3^2 = 0{,}9$ : on compte $2$ chiffres après la virgule.
:::

## Question 3 : Carré ou double, cube ou triple

::: methode
Le carré : $n \times n$ ; le double : $2 \times n$. Le cube : $n \times n \times n$ ; le triple : $3 \times n$.
:::

::: etape
$7 \times 7$ et $2 \times 7$ ; $3 \times 3 \times 3$ et $3 \times 3$.
:::

[IMAGE:tr2833_q3]

::: resultat
a) $7^2 = 49$ ; b) $2 \times 7 = 14$ ; c) $3^3 = 27$ ; d) $3 \times 3 = 9$.
:::

::: attention Erreur fréquente
Confondre le carré et le double.
:::

## Question 4 : L'erreur de Tom

::: methode
On revient à la définition : $3^2 = 3 \times 3$.
:::

::: etape
Tom a multiplié le nombre par l'exposant.
:::

[IMAGE:tr2833_q4]

::: resultat
Tom a multiplié par l'exposant : $3^2 = 9$ et $4^3 = 64$.
:::

::: attention Erreur fréquente
Calculer $3^2$ comme $3 \times 2$.
:::

## Question 5 : Les codes du cadenas

::: methode
Pour chaque molette, $10$ choix ; on multiplie les choix.
:::

::: etape
$10$ choix, puis $10$, puis $10$.
:::

::: resultat
$10 \times 10 \times 10 = 10^3 = 1\,000$ codes.
:::

::: attention Erreur fréquente
Additionner les choix : $10 + 10 + 10 = 30$.
:::

::: retenir
$n^2$ n'est pas $2n$, et $n^3$ n'est pas $3n$.
:::
"""

ETAPES[2835] = r"""
## Question 1 : Les étapes 1 à 4

::: methode
À l'étape $n$, les points forment un carré de $n$ points de côté.
:::

::: etape
Côtés $1$, $2$, $3$, $4$.
:::

::: resultat
$1 = 1^2$ ; $4 = 2^2$ ; $9 = 3^2$ ; $16 = 4^2$.
:::

::: attention Erreur fréquente
Ajouter toujours le même nombre de points : l'ajout grandit.
:::

## Question 2 : L'étape 5

::: methode
On calcule $5^2$, puis la différence avec l'étape $4$.
:::

::: etape
$5^2 = 25$ et $25 - 16 = 9$.
:::

[IMAGE_2]

::: resultat
$5^2 = 25$ points ; $25 - 16 = 9$ points ajoutés.
:::

::: attention Erreur fréquente
Répondre $20$ points en ajoutant $4$ comme avant.
:::

## Question 3 : Le tableau

::: methode
Étape $n$ : $n^2$ points.
:::

::: etape
$6^2$, $7^2$, … jusqu'à $12^2$.
:::

::: resultat
$36$ ; $49$ ; $64$ ; $81$ ; $100$ ; $121$ ; $144$.
:::

::: attention Erreur fréquente
Écrire $2 \times n$ au lieu de $n^2$.
:::

## Question 4 : Retrouver l'étape

::: methode
On cherche le nombre dont le carré vaut $81$, puis $121$.
:::

::: etape
$9 \times 9 = 81$ et $11 \times 11 = 121$.
:::

::: resultat
Étape $9$ ($9^2 = 81$) ; étape $11$ ($11^2 = 121$).
:::

::: attention Erreur fréquente
Diviser $81$ par $2$.
:::

## Question 5 : Exactement 50 points ?

::: methode
On encadre $50$ entre deux carrés consécutifs.
:::

::: etape
$7^2 = 49$ et $8^2 = 64$.
:::

[IMAGE:tr2835_q5]

::: resultat
Non : $7^2 = 49 < 50 < 64 = 8^2$.
:::

::: attention Erreur fréquente
Croire que tout nombre est un carré parfait.
:::

::: retenir
Les carrés parfaits : $1$, $4$, $9$, $16$, $25$, $36$, $49$, $64$, $81$, $100$…
:::
"""

ETAPES[2842] = r"""
## Question 1 : Les carrés parfaits

::: methode
Un carré parfait est le carré d'un entier ; sinon, il tombe entre deux carrés.
:::

::: etape
$5^2 = 25$, $7^2 = 49$, $10^2 = 100$, $12^2 = 144$ ; $30$ et $80$ tombent entre deux carrés.
:::

[IMAGE:tr2842_q1]

::: resultat
$25 = 5^2$ ; $49 = 7^2$ ; $100 = 10^2$ ; $144 = 12^2$. $30$ et $80$ ne sont pas des carrés parfaits ($25 < 30 < 36$ et $64 < 80 < 81$).
:::

::: attention Erreur fréquente
Croire $80$ carré parfait parce qu'il finit par $0$ comme $100$.
:::

## Question 2 : Compléter

::: methode
On cherche le nombre qui, multiplié par lui-même ($2$ ou $3$ fois), donne le résultat.
:::

::: etape
$9 \times 9 = 81$ ; $3 \times 3 \times 3 = 27$ ; $0{,}5 \times 0{,}5 = 0{,}25$.
:::

::: resultat
a) $9$ ; b) $3$ ; c) $10$ ; d) $0{,}5$ ; e) $5$.
:::

::: attention Erreur fréquente
Diviser par l'exposant : $81 \div 2$ ou $27 \div 3$.
:::

## Question 3 : À la fois carré et cube

::: methode
On liste les cubes ($8$, $27$, $64$) et on cherche un carré parmi eux.
:::

::: etape
$8$ et $27$ ne sont pas des carrés ; $64 = 8 \times 8$.
:::

[IMAGE:tr2842_q3]

::: resultat
$64 = 8^2 = 4^3$.
:::

::: attention Erreur fréquente
Proposer $1$ : il n'est pas entre $2$ et $100$.
:::

## Question 4 : L'affirmation de Lina

::: methode
Un seul contre-exemple suffit.
:::

::: etape
$9 + 16 = 25 = 5^2$, mais $4 + 9 = 13$, qui n'est pas un carré.
:::

::: resultat
a) $9 + 16 = 25 = 5^2$. b) $4 + 9 = 13$, qui n'est pas un carré parfait : Lina a tort.
:::

::: attention Erreur fréquente
Croire qu'un exemple qui marche prouve la règle.
:::

## Question 5 : Ranger des puissances

::: methode
On calcule chaque puissance, puis on range.
:::

::: etape
$1$ ; $8$ ; $9$ ; $100$ ; $125$.
:::

[IMAGE:tr2842_q5]

::: resultat
$1^3 < 2^3 < 3^2 < 10^2 < 5^3$.
:::

::: attention Erreur fréquente
Ranger selon l'exposant ou selon le nombre du bas.
:::

::: retenir
Pour comparer des puissances, on les calcule d'abord.
:::
"""

ETAPES[2838] = r"""
## Question 1 : A et B

::: methode
La puissance passe avant la multiplication ; les parenthèses d'abord.
:::

::: etape
$A = 2 \times 36 - 9$ ; $B = 12^2 - 9 = 144 - 9$.
:::

[IMAGE:tr2838_q1]

::: resultat
$A = 63$ ; $B = 135$.
:::

::: attention Erreur fréquente
Calculer $2 \times 6 = 12$ avant le carré dans $A$.
:::

## Question 2 : C, D et E

::: methode
Sans parenthèses, le carré ne porte que sur le nombre juste avant.
:::

::: etape
$C = 2 + 16$ ; $D = 6^2$ ; $E = 4 + 16$.
:::

::: resultat
$C = 18$ ; $D = 36$ ; $E = 20$.
:::

::: attention Erreur fréquente
Croire que $C$ vaut $6^2$.
:::

## Question 3 : F et G

::: methode
Les puissances d'abord, puis les multiplications, puis l'addition ou la soustraction.
:::

::: etape
$F = 1\,000 - 4 \times 27$ ; $G = 2 \times 9 + 5 \times 8$.
:::

[IMAGE:tr2838_q3]

::: resultat
$F = 892$ ; $G = 58$.
:::

::: attention Erreur fréquente
Calculer $4 \times 3 = 12$ avant le cube.
:::

## Question 4 : H

::: methode
La parenthèse, puis les puissances.
:::

::: etape
$H = 5^3 - 5^2 = 125 - 25$.
:::

::: resultat
$H = 100$.
:::

::: attention Erreur fréquente
Calculer $7^3 - 2^3$ : on calcule d'abord la parenthèse.
:::

## Question 5 : L'affirmation de Sacha

::: methode
On compare les valeurs de $D$ et de $E$.
:::

::: etape
$D = 36$ et $E = 20$ : il manque les deux rectangles du carré.
:::

[IMAGE_1]

::: resultat
Non : $D = 36$ et $E = 20$.
:::

::: attention Erreur fréquente
Mettre au carré chaque nombre d'une somme.
:::

::: retenir
Priorités : parenthèses, puis puissances, puis $\times$ et $\div$, puis $+$ et $-$.
:::
"""

ETAPES[2840] = r"""
## Question 1 : A et B pour x = 2

::: methode
On remplace $x$ par $2$ et on respecte les priorités.
:::

::: etape
$A = 5 \times 4 - 4$ ; $B = 10^2 - 4$.
:::

[IMAGE:tr2840_q1]

::: resultat
$A = 16$ ; $B = 96$.
:::

::: attention Erreur fréquente
Calculer $5x^2$ comme $(5x)^2$.
:::

## Question 2 : Pour x = 1,5

::: methode
On calcule $x^2$, puis $x^3 = x^2 \times x$.
:::

::: etape
$1{,}5 \times 1{,}5 = 2{,}25$ ; $2{,}25 \times 1{,}5 = 3{,}375$ ; $2 \times 2{,}25 + 3 = 7{,}5$.
:::

::: resultat
$x^2 = 2{,}25$ ; $x^3 = 3{,}375$ ; $2x^2 + 3 = 7{,}5$.
:::

::: attention Erreur fréquente
Calculer $1{,}5^2 = 3$ : c'est $1{,}5 \times 1{,}5$.
:::

## Question 3 : Tester l'égalité x² = 2x

::: methode
On calcule les deux membres pour chaque valeur.
:::

::: etape
$x = 3$ : $9$ et $6$ ; $x = 2$ : $4$ et $4$ ; $x = 0$ : $0$ et $0$.
:::

[IMAGE:tr2840_q3]

::: resultat
a) Fausse pour $3$ ($9 \neq 6$) ; vraie pour $2$ et pour $0$. b) Non, $x = 3$ est un contre-exemple.
:::

::: attention Erreur fréquente
Conclure « toujours vraie » après deux essais réussis.
:::

## Question 4 : L'aire du disque

::: methode
On remplace $r$ par $5$, puis on calcule le carré d'abord.
:::

::: etape
$5^2 = 25$ ; $3{,}14 \times 25 = 78{,}5$.
:::

[IMAGE:tr2840_q4]

::: resultat
Environ $78{,}5$ cm².
:::

::: attention Erreur fréquente
Calculer $3{,}14 \times 5 \times 2$ : c'est $r^2$, pas $2r$.
:::

::: retenir
$5x^2 = 5 \times x \times x$, mais $(5x)^2 = 5x \times 5x$.
:::
"""

ETAPES[2845] = r"""
## Question 1 : Les dalles le long d'un côté

::: methode
On divise le côté de la terrasse par le côté d'une dalle.
:::

::: etape
$4{,}5 \div 0{,}5 = 9$.
:::

::: resultat
$9$ dalles.
:::

::: attention Erreur fréquente
Calculer $4{,}5 \times 0{,}5$.
:::

## Question 2 : Le nombre total de dalles

::: methode
$9$ rangées de $9$ dalles : $9^2$.
:::

::: etape
$9 \times 9 = 81$.
:::

[IMAGE_2]

::: resultat
$9^2 = 81$ dalles.
:::

::: attention Erreur fréquente
Compter seulement $2 \times 9 = 18$ dalles.
:::

## Question 3 : Les aires

::: methode
Aire d'un carré : côté$^2$ ; on vérifie avec le nombre de dalles.
:::

::: etape
$4{,}5^2 = 20{,}25$ ; $0{,}5^2 = 0{,}25$ ; $81 \times 0{,}25 = 20{,}25$.
:::

::: resultat
$4{,}5^2 = 20{,}25$ m² ; $0{,}5^2 = 0{,}25$ m² ; $81 \times 0{,}25 = 20{,}25$ m².
:::

::: attention Erreur fréquente
Écrire $0{,}5^2 = 1$ ou $0{,}5^2 = 2{,}5$.
:::

## Question 4 : Les boîtes

::: methode
On cherche le nombre de boîtes de $20$ qui suffit pour $81$ dalles.
:::

::: etape
$4 \times 20 = 80 < 81$ : il faut $5$ boîtes, soit $100$ dalles.
:::

[IMAGE:tr2845_q4]

::: resultat
$5$ boîtes ; il reste $19$ dalles.
:::

::: attention Erreur fréquente
Acheter $4$ boîtes : il manquerait une dalle.
:::

## Question 5 : L'agrandissement

::: methode
Nouveau côté : $5 \div 0{,}5 = 10$ dalles.
:::

::: etape
$10^2 = 100$ ; $100 - 81 = 19$ ; $5^2 - 4{,}5^2 = 25 - 20{,}25$.
:::

[IMAGE:tr2845_q5]

::: resultat
a) $10^2 = 100$ dalles ; b) $25 - 20{,}25 = 4{,}75$ m² ; c) oui, il faut $19$ dalles de plus et il en reste $19$.
:::

::: attention Erreur fréquente
Croire que $0{,}5$ m de plus ajoute une seule rangée de $9$ dalles.
:::

::: retenir
Un carré de $n$ dalles de côté en contient $n^2$.
:::
"""

ETAPES[2851] = r"""
## Question 1 : Le long d'une arête

::: methode
On divise l'arête de la boîte par l'arête d'un petit cube.
:::

::: etape
$30 \div 5 = 6$.
:::

::: resultat
$6$ petits cubes.
:::

::: attention Erreur fréquente
Calculer $30 - 5 = 25$.
:::

## Question 2 : Une couche, puis toute la boîte

::: methode
Une couche : $6^2$ ; la boîte : $6$ couches, soit $6^3$.
:::

::: etape
$6 \times 6 = 36$ ; $36 \times 6 = 216$.
:::

[IMAGE_2]

::: resultat
Une couche : $6^2 = 36$ ; la boîte : $6^3 = 216$ petits cubes.
:::

::: attention Erreur fréquente
Oublier les couches : $36$ n'est qu'une couche.
:::

## Question 3 : Le volume de la boîte

::: methode
Volume d'un cube : arête$^3$ ; $1$ L $= 1\,000$ cm³.
:::

::: etape
$30 \times 30 \times 30 = 27\,000$ ; $27\,000 \div 1\,000 = 27$.
:::

::: resultat
$30^3 = 27\,000$ cm³, soit $27$ L.
:::

::: attention Erreur fréquente
Calculer $30 \times 3 = 90$.
:::

## Question 4 : Vérifier avec les petits cubes

::: methode
Volume d'un petit cube, fois le nombre de petits cubes.
:::

::: etape
$5^3 = 125$ ; $216 \times 125 = 27\,000$.
:::

::: resultat
$5^3 = 125$ cm³ ; $216 \times 125 = 27\,000$ cm³.
:::

::: attention Erreur fréquente
Prendre $5^2 = 25$ : c'est l'aire d'une face.
:::

## Question 5 : Sans la couche du haut

::: methode
Il reste $5$ couches de $36$ petits cubes.
:::

::: etape
$5 \times 36 = 180$ ; $180 \times 125 = 22\,500$ cm³.
:::

[IMAGE:tr2851_q5]

::: resultat
$180$ petits cubes ; $22\,500$ cm³ $= 22{,}5$ L.
:::

::: attention Erreur fréquente
Retirer seulement $6$ petits cubes : une couche en compte $36$.
:::

::: retenir
Un cube de $n$ petits cubes d'arête en contient $n^3$, rangés en $n$ couches de $n^2$.
:::
"""

ETAPES[2849] = r"""
## Question 1 : Aire et volume de départ

::: methode
Aire : côté$^2$ ; volume : arête$^3$.
:::

::: etape
$3^2 = 9$ et $2^3 = 8$.
:::

::: resultat
$9$ cm² ; $8$ cm³.
:::

::: attention Erreur fréquente
Calculer $3 \times 2 = 6$ pour l'aire.
:::

## Question 2 : Doubler le côté du carré

::: methode
On calcule la nouvelle aire, puis on la compare à l'ancienne.
:::

::: etape
$6^2 = 36$ et $36 \div 9 = 4$.
:::

[IMAGE_2]

::: resultat
a) $36$ cm² ; b) multipliée par $4$ ; c) le nouveau carré contient $4$ carrés de départ, pas $2$.
:::

::: attention Erreur fréquente
Croire que l'aire double quand le côté double.
:::

## Question 3 : Doubler l'arête du cube

::: methode
On calcule le nouveau volume, puis on le compare.
:::

::: etape
$4^3 = 64$ et $64 \div 8 = 8$.
:::

[IMAGE_3]

::: resultat
$4^3 = 64$ cm³ : le volume est multiplié par $8$.
:::

::: attention Erreur fréquente
Croire que le volume double, ou qu'il est multiplié par $4$.
:::

## Question 4 : Tripler

::: methode
Côté $\times 3$ : aire $\times 3^2$ ; arête $\times 3$ : volume $\times 3^3$.
:::

::: etape
$3^2 = 9$ et $3^3 = 27$.
:::

[IMAGE:tr2849_q4]

::: resultat
Aire multipliée par $3^2 = 9$ ; volume multiplié par $3^3 = 27$.
:::

::: attention Erreur fréquente
Multiplier l'aire par $3$.
:::

## Question 5 : Retrouver le côté et l'arête

::: methode
On cherche le nombre dont le carré vaut $144$, puis celui dont le cube vaut $1\,000$.
:::

::: etape
$12 \times 12 = 144$ et $10 \times 10 \times 10 = 1\,000$.
:::

::: resultat
$12$ cm ($12^2 = 144$) ; $10$ cm ($10^3 = 1\,000$).
:::

::: attention Erreur fréquente
Diviser $144$ par $2$ ou $1\,000$ par $3$.
:::

::: retenir
Longueurs $\times k$ : aires $\times k^2$, volumes $\times k^3$.
:::
"""

ETAPES[2847] = r"""
## Question 1 : Avec le nombre 5

::: methode
On suit les étapes dans l'ordre.
:::

::: etape
A : $25$, $75$, $68$ ; B : $15$, $225$, $218$.
:::

[IMAGE_1]

::: resultat
A : $68$ ; B : $218$.
:::

::: attention Erreur fréquente
Mélanger l'ordre des étapes : il change le résultat.
:::

## Question 2 : Avec le nombre 2,5

::: methode
Mêmes étapes avec $2{,}5$.
:::

::: etape
A : $6{,}25$, $18{,}75$, $11{,}75$ ; B : $7{,}5$, $56{,}25$, $49{,}25$.
:::

::: resultat
A : $11{,}75$ ; B : $49{,}25$.
:::

::: attention Erreur fréquente
Calculer $2{,}5^2 = 5$.
:::

## Question 3 : Avec la lettre x

::: methode
On écrit chaque étape avec $x$.
:::

::: etape
A : $x^2$, puis $3x^2$, puis $3x^2 - 7$ ; B : $3x$, puis $(3x)^2$, puis $(3x)^2 - 7$.
:::

::: resultat
A : $3x^2 - 7$ ; B : $(3x)^2 - 7$.
:::

::: attention Erreur fréquente
Oublier les parenthèses de $(3x)^2$.
:::

## Question 4 : L'affirmation de Léa

::: methode
On applique les deux programmes à $0$.
:::

::: etape
A : $3 \times 0 - 7$ ; B : $0^2 - 7$.
:::

::: resultat
Avec $0$, les deux programmes donnent $-7$ : Léa a tort.
:::

::: attention Erreur fréquente
Croire qu'une phrase avec « jamais » se prouve par des exemples.
:::

## Question 5 : Remonter les programmes

::: methode
On remonte le programme en faisant les opérations inverses.
:::

::: etape
A : $293 + 7 = 300$ ; $300 \div 3 = 100 = 10^2$. B : $893 + 7 = 900 = 30^2$ ; $30 \div 3 = 10$.
:::

[IMAGE:tr2847_q5]

::: resultat
a) $10$ ; b) $10$.
:::

::: attention Erreur fréquente
Remonter dans le même ordre au lieu de l'ordre inverse.
:::

::: retenir
$3x^2$ et $(3x)^2$ sont deux calculs différents.
:::
"""

ALT = {
    "tr2831_q2": "Deux carrés quadrillés : 7 × 7 = 49 carreaux et 10 × 10 = 100 carreaux.",
    "tr2833_q2": "Carré de côté 1 en 100 centièmes : le carré de côté 0,3 en contient 9, donc 0,3² = 0,09.",
    "tr2833_q3": "Un carré de 7 sur 7 (49 carreaux) et un rectangle de 7 sur 2 (14 carreaux).",
    "tr2833_q4": "Un carré de 3 sur 3 (9) et un rectangle de 3 sur 2 (6) : 3² = 9, pas 6.",
    "en2833": "Un cadenas à trois molettes, chacune portant les chiffres de 0 à 9.",
    "tr2835_q5": "Droite graduée : 50 est entre 7² = 49 et 8² = 64.",
    "tr2842_q1": "Cartes : 25, 49, 100 et 144 sont des carrés ; 30 et 80 tombent entre deux carrés.",
    "tr2842_q3": "Un carré de 8 sur 8 et un cube de 4 petits cubes d'arête : 64 = 8² = 4³.",
    "tr2842_q5": "Puissances rangées : 1³ = 1 < 2³ = 8 < 3² = 9 < 10² = 100 < 5³ = 125.",
    "tr2838_q1": "A = 2 × 6² − 9 = 63 et B = (2 × 6)² − 9 = 135.",
    "tr2838_q3": "F = 10³ − 4 × 3³ = 892 et G = 2 × 3² + 5 × 2³ = 58.",
    "tr2840_q1": "Pour x = 2 : A = 5 × 2² − 4 = 16 et B = (5 × 2)² − 4 = 96.",
    "tr2840_q3": "Tableau de x², 2x pour x = 0, 2, 3 : égaux pour 0 et 2, pas pour 3.",
    "tr2840_q4": "Disque de rayon 5 cm : aire 3,14 × 5² = 78,5 cm².",
    "en2840": "Un disque de rayon 5 cm.",
    "tr2845_q4": "Cinq boîtes de 20 dalles : 81 posées, 19 restent.",
    "tr2845_q5": "Carré de 10 sur 10 dalles : les 81 dalles de départ et une bande de 19 dalles en plus.",
    "tr2851_q5": "Pavé de 6 sur 6 sur 5 petits cubes : 5 couches de 36, soit 180.",
    "tr2849_q4": "Carré au côté triplé : 9 carrés de départ ; cube à l'arête triplée : 27 cubes de départ.",
    "tr2847_q5": "Programmes remontés : 293 + 7 = 300, ÷ 3 = 100 = 10² ; 893 + 7 = 900 = 30², ÷ 3 = 10.",
    "en2847": "Programmes A et B : nombre, au carré, × 3, − 7 ; nombre, × 3, au carré, − 7.",
    "cours_carre_double": "Un carré de 5 sur 5 (25 carreaux) et un rectangle de 5 sur 2 (10 carreaux).",
    "cours_carres_parfaits": "Droite graduée de 0 à 100 avec les carrés parfaits 1, 4, 9, 16, 25, 36, 49, 64, 81, 100.",
    "cours_cubes_parfaits": "Cubes de 1, 2 et 3 petits cubes d'arête : 1, 8 et 27 petits cubes.",
    "cours_decimal": "Carré de côté 1 : le carré de côté 0,5 en est le quart, 0,5² = 0,25.",
    "cours_agrandir": "Carré de côté 2 (aire 4) et carré de côté 4 (aire 16 = 4 × 4).",
    "cours_carre5": "Un carré de 5 carreaux de côté : 5² = 25 carreaux.",
    "cours_cube4": "Un cube de 4 petits cubes d'arête : 4³ = 64 petits cubes.",
    "schema_carre_cube": "Carré : côté × côté ; cube : arête × arête × arête.",
    "cours_dm3": "Un cube de 1 dm d'arête : 1 dm³ = 1 000 cm³ = 1 L.",
    "cours_priorite_carre": "4 × 3² = 36 carreaux contre (4 × 3)² = 144 carreaux.",
}
