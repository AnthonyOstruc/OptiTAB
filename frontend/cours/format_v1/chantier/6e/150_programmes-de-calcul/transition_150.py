# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 150 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_150_origine : programmes appliqués et remontés en fractions exactes ; ni « brevet » ni « priorités ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3822: "tr3822_enonce", 3823: "tr3823_enonce", 3825: "tr3825_enonce", 3828: "tr3828_enonce",
          3829: "tr3829_enonce", 3827: "tr3827_enonce", 3831: "tr3831_enonce", 3842: "tr3842_enonce"}

ETAPES = {}

ETAPES[3822] = r"""
## Question 1 : Avec le nombre $5$

::: methode
Chaque étape s'applique au résultat de l'étape précédente.
:::

::: etape
$5 \times 4 = 20$ ; $20 - 3 = 17$ ; $17 \times 2 = 34$.
:::

[IMAGE_1]

::: resultat
Avec $5$, le résultat est $34$.
:::

::: attention Erreur fréquente
Soustraire $3$ au nombre de départ ($5 - 3$) au lieu de $20$.
:::

## Question 2 : Avec $1$ et avec $2{,}5$

::: methode
Même méthode ; soigner la multiplication du décimal.
:::

::: etape
$1$ : $4$, $1$, $2$. $2{,}5$ : $10$, $7$, $14$.
:::

[IMAGE:tr3822_q2_corrige]

::: resultat
Avec $1$ : $2$. Avec $2{,}5$ : $14$.
:::

::: attention Erreur fréquente
Calculer $2{,}5 \times 4 = 8{,}20$ en oubliant la retenue.
:::

## Question 3 : Le tableau

::: methode
Une colonne pour le nombre choisi, une pour le résultat.
:::

::: etape
| Nombre choisi | Résultat |
|---|---|
| $1$ | $2$ |
| $2{,}5$ | $14$ |
| $5$ | $34$ |
:::

::: resultat
Plus le nombre choisi est grand, plus le résultat est grand.
:::

::: attention Erreur fréquente
Mélanger les lignes : un résultat en face du mauvais nombre.
:::

## Question 4 : En une ligne

::: methode
Le $\times 2$ porte sur tout $5 \times 4 - 3$ : parenthèses.
:::

::: etape
$(5 \times 4 - 3) \times 2 = 17 \times 2 = 34$.
:::

[IMAGE:tr3822_q4_corrige]

::: resultat
$(5 \times 4 - 3) \times 2 = 34$.
:::

::: attention Erreur fréquente
Oublier les parenthèses : on trouverait $14$.
:::

## Question 5 : Obtenir $0$

::: methode
Remonter : de la dernière étape à la première, avec les inverses.
:::

::: etape
$0 \div 2 = 0$ ; $0 + 3 = 3$ ; $3 \div 4 = 0{,}75$.
:::

[IMAGE:tr3822_q5_corrige]

::: resultat
$0{,}75$ ; vérification : $3 - 3 = 0$, puis $0 \times 2 = 0$.
:::

::: attention Erreur fréquente
Commencer par défaire la première étape ($\div 4$).
:::

::: retenir
On applique **étape par étape** ; on **remonte** avec les opérations inverses.
:::
"""

ETAPES[3823] = r"""
## Question 1 : Avec le nombre $3$

::: methode
Appliquer chaque programme dans son ordre.
:::

::: etape
A : $3 + 4 = 7$, $7 \times 5 = 35$. B : $3 \times 5 = 15$, $15 + 4 = 19$.
:::

[IMAGE_1]

::: resultat
A donne $35$, B donne $19$.
:::

::: attention Erreur fréquente
Faire les étapes de A dans l'ordre de B.
:::

## Question 2 : Le tableau

::: methode
Les deux programmes pour chaque nombre.
:::

::: etape
| Nombre | A | B |
|---|---|---|
| $0$ | $20$ | $4$ |
| $1{,}5$ | $27{,}5$ | $11{,}5$ |
| $3$ | $35$ | $19$ |
| $10$ | $70$ | $54$ |
:::

::: resultat
Jamais le même résultat : l'ordre compte.
:::

::: attention Erreur fréquente
Croire les programmes « pareils » parce qu'ils ont les mêmes opérations.
:::

## Question 3 : En une ligne

::: methode
Dans A, on multiplie tout « nombre $+ 4$ » : parenthèses.
:::

::: etape
A : $(3 + 4) \times 5$. B : $3 \times 5 + 4$.
:::

[IMAGE:tr3823_q3_corrige]

::: resultat
$(3 + 4) \times 5 = 35$ et $3 \times 5 + 4 = 19$.
:::

::: attention Erreur fréquente
Écrire $3 + 4 \times 5$ pour A : cela fait $23$.
:::

## Question 4 : L'écart

::: methode
Calculer A $-$ B pour chaque nombre.
:::

::: etape
$20 - 4$ ; $27{,}5 - 11{,}5$ ; $35 - 19$ ; $70 - 54$.
:::

::: resultat
Toujours $16$.
:::

::: attention Erreur fréquente
Soustraire dans l'autre sens et trouver une différence impossible.
:::

## Question 5 : Pourquoi toujours $16$ ?

::: methode
Suivre ce que devient le $4$ dans chaque programme.
:::

::: etape
Dans A, le $4$ est multiplié par $5$ : il compte $20$. Dans B, il compte $4$.
:::

[IMAGE:tr3823_q5_corrige]

::: resultat
$20 - 4 = 16$, quel que soit le nombre choisi.
:::

::: attention Erreur fréquente
Croire que l'écart dépend du nombre choisi.
:::

::: retenir
Ajouter **avant** de multiplier fait multiplier aussi le nombre ajouté.
:::
"""

ETAPES[3825] = r"""
## Question 1 : Avec $2$ et $5$

::: methode
Multiplier par $2$ d'abord, puis soustraire $3$.
:::

::: etape
$2 \times 2 - 3 = 1$ ; $5 \times 2 - 3 = 7$.
:::

::: resultat
$2 \to 1$ et $5 \to 7$.
:::

::: attention Erreur fréquente
Soustraire $3$ d'abord : on trouverait $4$ avec $5$.
:::

## Question 2 : Avec $7{,}5$, $10$ et $20$

::: methode
Même programme ; soigner le décimal.
:::

::: etape
$15 - 3 = 12$ ; $20 - 3 = 17$ ; $40 - 3 = 37$.
:::

[IMAGE:tr3825_q2_corrige]

::: resultat
$7{,}5 \to 12$ ; $10 \to 17$ ; $20 \to 37$.
:::

::: attention Erreur fréquente
Écrire $7{,}5 \times 2 = 14{,}10$.
:::

## Question 3 : Le tableau

::: methode
Nombres choisis dans l'ordre croissant.
:::

::: etape
| Nombre | $2$ | $5$ | $7{,}5$ | $10$ | $20$ |
|---|---|---|---|---|---|
| Résultat | $1$ | $7$ | $12$ | $17$ | $37$ |
:::

::: resultat
$+1$ au départ donne $+2$ à l'arrivée.
:::

::: attention Erreur fréquente
Ranger les résultats sans les nombres choisis en face.
:::

## Question 4 : Résultat $9$

::: methode
Remonter : $+ 3$, puis $\div 2$.
:::

::: etape
$9 + 3 = 12$ ; $12 \div 2 = 6$.
:::

[IMAGE_1]

::: resultat
$6$ ; vérification : $6 \times 2 - 3 = 9$.
:::

::: attention Erreur fréquente
Diviser par $2$ avant d'ajouter $3$.
:::

## Question 5 : Résultat $0$

::: methode
Même méthode à partir de $0$.
:::

::: etape
$0 + 3 = 3$ ; $3 \div 2 = 1{,}5$.
:::

[IMAGE:tr3825_q5_corrige]

::: resultat
$1{,}5$ ; vérification : $3 - 3 = 0$.
:::

::: attention Erreur fréquente
Croire qu'aucun nombre ne donne $0$ : le départ peut être décimal.
:::

::: retenir
Un tableau se lit dans les deux sens : on applique, ou on remonte.
:::
"""

ETAPES[3824] = r"""
## Question 1 : Les étapes

::: methode
Lire les opérations des flèches, de gauche à droite.
:::

::: etape
$\times 4$, puis $- 6$, puis $\div 2$.
:::

::: resultat
Multiplier par $4$, soustraire $6$, diviser par $2$.
:::

::: attention Erreur fréquente
Lire les flèches de droite à gauche.
:::

## Question 2 : Les opérations inverses

::: methode
Ajouter et soustraire se défont ; multiplier et diviser aussi.
:::

::: etape
$\times 4 \to \div 4$ ; $- 6 \to + 6$ ; $\div 2 \to \times 2$.
:::

[IMAGE:tr3824_q2_corrige]

::: resultat
$\div 4$, $+ 6$ et $\times 2$.
:::

::: attention Erreur fréquente
Prendre $- 4$ comme inverse de $\times 4$.
:::

## Question 3 : Le nombre de départ

::: methode
Partir de $15$, défaire d'abord la dernière étape.
:::

::: etape
$15 \times 2 = 30$ ; $30 + 6 = 36$ ; $36 \div 4 = 9$.
:::

[IMAGE_2]

::: resultat
Le nombre de départ est $9$.
:::

::: attention Erreur fréquente
Commencer par $\div 4$.
:::

## Question 4 : La vérification

::: methode
Appliquer le programme à $9$.
:::

::: etape
$9 \times 4 = 36$ ; $36 - 6 = 30$ ; $30 \div 2 = 15$.
:::

::: resultat
On retrouve $15$.
:::

::: attention Erreur fréquente
Sauter la vérification : une erreur d'ordre passerait inaperçue.
:::

## Question 5 : Obtenir $7$

::: methode
Même remontée, depuis $7$.
:::

::: etape
$7 \times 2 = 14$ ; $14 + 6 = 20$ ; $20 \div 4 = 5$.
:::

[IMAGE:tr3824_q5_corrige]

::: resultat
$5$ ; vérification : $20 - 6 = 14$, $14 \div 2 = 7$.
:::

::: attention Erreur fréquente
Reprendre le $9$ de la question 3 sans recalculer.
:::

::: retenir
Remonter : étapes **à l'envers**, opérations **inverses**, puis vérifier.
:::
"""

ETAPES[3826] = r"""
## Question 1 : Avant et après l'étape effacée

::: methode
Avancer depuis le début, reculer depuis la fin.
:::

::: etape
$4 \times 3 = 12$. Avant $\div 2$ : $10 \times 2 = 20$.
:::

[IMAGE:tr3826_q1_corrige]

::: resultat
L'étape effacée transforme $12$ en $20$.
:::

::: attention Erreur fréquente
Chercher l'étape entre $4$ et $10$.
:::

## Question 2 : Une étape qui convient

::: methode
Une opération simple de $12$ à $20$.
:::

::: etape
$20 - 12 = 8$.
:::

::: resultat
« Ajouter $8$ » convient pour $4$.
:::

::: attention Erreur fréquente
Proposer « ajouter $6$ » en partant de $4$.
:::

## Question 3 : La proposition d'Inès

::: methode
Tester « $\times \dfrac{5}{3}$ » sur $12$.
:::

::: etape
$12 \div 3 \times 5 = 20$.
:::

::: resultat
Les deux conviennent pour $4$ : un seul test ne suffit pas.
:::

::: attention Erreur fréquente
Conclure dès le premier exemple.
:::

## Question 4 : Le test avec $6$

::: methode
Appliquer les deux propositions ; comparer à $13$.
:::

::: etape
$+ 8$ : $18$, $26$, $13$. $\times \dfrac{5}{3}$ : $18$, $30$, $15$.
:::

[IMAGE_2]

::: resultat
L'étape effacée est « ajouter $8$ ».
:::

::: attention Erreur fréquente
Garder une proposition sans la tester sur tous les exemples.
:::

## Question 5 : Avec le nombre $10$

::: methode
Appliquer le programme complet.
:::

::: etape
$10 \times 3 = 30$ ; $30 + 8 = 38$ ; $38 \div 2 = 19$.
:::

[IMAGE:tr3826_q5_corrige]

::: resultat
Avec $10$, on obtient $19$.
:::

::: attention Erreur fréquente
Oublier la dernière étape, $\div 2$.
:::

::: retenir
Avancer, reculer, proposer, puis **tester sur tous les exemples**.
:::
"""

ETAPES[3828] = r"""
## Question 1 : Avec le nombre $5$

::: methode
Les quatre étapes dans l'ordre.
:::

::: etape
$11$ ; $22$ ; $10$ ; $5$.
:::

::: resultat
Avec $5$, on obtient $5$.
:::

::: attention Erreur fréquente
Oublier la dernière étape et répondre $10$.
:::

## Question 2 : Avec $8$ et $2{,}5$

::: methode
Même méthode pour chaque nombre.
:::

::: etape
$8$ : $14$, $28$, $16$, $8$. $2{,}5$ : $8{,}5$, $17$, $5$, $2{,}5$.
:::

[IMAGE:tr3828_q2_corrige]

::: resultat
On obtient $8$ et $2{,}5$.
:::

::: attention Erreur fréquente
Calculer $8{,}5 \times 2 = 16{,}10$.
:::

## Question 3 : La conjecture

::: methode
Chercher ce que les résultats ont en commun.
:::

::: etape
Chaque fois, le résultat est le nombre choisi.
:::

::: resultat
Conjecture : le programme redonne toujours le nombre de départ.
:::

::: attention Erreur fréquente
Croire que trois exemples prouvent la conjecture.
:::

## Question 4 : Le schéma en barres

::: methode
Une barre « nombre » ; traduire chaque étape.
:::

::: etape
Deux « nombre » et deux « $6$ » ; on enlève les deux « $6$ » ; on garde la moitié.
:::

[IMAGE_1]

::: resultat
Il reste toujours le nombre choisi.
:::

::: attention Erreur fréquente
Remplacer la barre par un nombre précis.
:::

## Question 5 : Avec « soustraire $6$ »

::: methode
Reprendre le schéma avec une seule barre « $6$ » enlevée.
:::

::: etape
Deux « nombre » et un « $6$ », puis la moitié : nombre $+ 3$.
:::

[IMAGE:tr3828_q5_corrige]

::: resultat
Le résultat devient le nombre choisi plus $3$.
:::

::: attention Erreur fréquente
Penser que le résultat diminue de $6$.
:::

::: retenir
Des exemples font **conjecturer** ; une explication générale **prouve**.
:::
"""

ETAPES[3829] = r"""
## Question 1 : Les associations

::: methode
Addition ou soustraction faite **avant** : entre parenthèses.
:::

::: etape
$1$ : $(5 + 3) \times 2$. $2$ : $5 \times 2 + 3$. $3$ : $(5 - 1) \times 4$. $4$ : $5 \times 4 - 1$.
:::

[IMAGE:tr3829_q1_corrige]

::: resultat
1 ↔ b ; 2 ↔ c ; 3 ↔ d ; 4 ↔ a.
:::

::: attention Erreur fréquente
Associer le programme 1 à c, sans parenthèses.
:::

## Question 2 : Les calculs

::: methode
D'abord les parenthèses ; sinon, la multiplication d'abord.
:::

::: etape
a : $20 - 1$. b : $8 \times 2$. c : $10 + 3$. d : $4 \times 4$.
:::

::: resultat
a $= 19$ ; b $= 16$ ; c $= 13$ ; d $= 16$.
:::

::: attention Erreur fréquente
Calculer b sans parenthèses : $11$.
:::

## Question 3 : Le même résultat

::: methode
Comparer les quatre résultats.
:::

::: etape
b et d valent $16$.
:::

[IMAGE_1]

::: resultat
Les programmes 1 et 3.
:::

::: attention Erreur fréquente
Confondre les lettres et les numéros des programmes.
:::

## Question 4 : Avec le nombre $6$

::: methode
Tester les deux programmes avec $6$.
:::

::: etape
$(6 + 3) \times 2 = 18$ ; $(6 - 1) \times 4 = 20$.
:::

[IMAGE:tr3829_q4_corrige]

::: resultat
Non : $18$ et $20$. Le même résultat avec $5$ était un hasard.
:::

::: attention Erreur fréquente
Conclure qu'ils sont égaux pour tous les nombres.
:::

## Question 5 : Un programme à trois étapes

::: methode
Parenthèses autour des deux premières étapes.
:::

::: etape
$(5 + 3) \times 2 - 5 = 16 - 5$.
:::

::: resultat
$(5 + 3) \times 2 - 5 = 11$.
:::

::: attention Erreur fréquente
Écrire $(5 + 3) \times (2 - 5)$.
:::

::: retenir
Un seul **contre-exemple** suffit à montrer que deux programmes diffèrent.
:::
"""

ETAPES[3827] = r"""
## Question 1 : Le programme de A

::: methode
Le prix au km se multiplie ; la prise en charge s'ajoute une fois.
:::

::: etape
Nombre de km $\times 1{,}5$, puis $+ 3$.
:::

[IMAGE_1]

::: resultat
Prix A $=$ km $\times 1{,}5 + 3$ (en €).
:::

::: attention Erreur fréquente
Ajouter $3$ avant de multiplier.
:::

## Question 2 : Deux courses avec A

::: methode
Appliquer le programme.
:::

::: etape
$4 \times 1{,}5 + 3 = 9$ ; $10 \times 1{,}5 + 3 = 18$.
:::

::: resultat
$9$ € et $18$ €.
:::

::: attention Erreur fréquente
Oublier la prise en charge.
:::

## Question 3 : Avec $24$ €

::: methode
Remonter : $- 3$, puis $\div 1{,}5$.
:::

::: etape
$24 - 3 = 21$ ; $21 \div 1{,}5 = 14$.
:::

[IMAGE:tr3827_q3_corrige]

::: resultat
$14$ km ; vérification : $21 + 3 = 24$.
:::

::: attention Erreur fréquente
Diviser $24$ par $1{,}5$ sans enlever les $3$ €.
:::

## Question 4 : La compagnie B

::: methode
Prix B $=$ km $\times 2$, puis comparer.
:::

::: etape
$4$ km : $8$ € ($< 9$). $10$ km : $20$ € ($> 18$).
:::

::: resultat
B moins chère pour $4$ km ; A pour $10$ km.
:::

::: attention Erreur fréquente
Conclure sur une seule distance.
:::

## Question 5 : Le même prix

::: methode
Comparer kilomètre par kilomètre.
:::

::: etape
$5$ km : $10{,}5$ et $10$. $6$ km : $12$ et $12$. $7$ km : $13{,}5$ et $14$.
:::

[IMAGE:tr3827_q5_corrige]

::: resultat
$6$ km, pour $12$ € chacune.
:::

::: attention Erreur fréquente
S'arrêter au premier tableau sans chercher l'égalité.
:::

::: retenir
Un programme sert à calculer, à remonter et à comparer deux offres.
:::
"""

ETAPES[3831] = r"""
## Question 1 : Le schéma fléché

::: methode
Une case par nombre, une flèche par étape.
:::

::: etape
Nombre $\xrightarrow{\times 5}$ … $\xrightarrow{- 8}$ … $\xrightarrow{\div 3}$ $9$.
:::

::: resultat
$\times 5$, $- 8$, $\div 3$, résultat $9$.
:::

::: attention Erreur fréquente
Écrire $+ 8$ au lieu de $- 8$ (« j'enlève »).
:::

## Question 2 : Le nombre de Sacha

::: methode
Remonter avec les opérations inverses.
:::

::: etape
$9 \times 3 = 27$ ; $27 + 8 = 35$ ; $35 \div 5 = 7$.
:::

[IMAGE_1]

::: resultat
$7$ ; vérification : $35 - 8 = 27$, $27 \div 3 = 9$.
:::

::: attention Erreur fréquente
Oublier de vérifier.
:::

## Question 3 : L'erreur de Léa

::: methode
Refaire son calcul, puis vérifier.
:::

::: etape
$9 \div 5 = 1{,}8$ ; $9{,}8$ ; $29{,}4$, qui ne redonne pas $9$.
:::

[IMAGE:tr3831_q3_corrige]

::: resultat
$29{,}4$ est faux : elle n'a pas inversé l'ordre.
:::

::: attention Erreur fréquente
Inverser les opérations sans inverser l'ordre.
:::

## Question 4 : Le résultat $4$

::: methode
Remonter depuis $4$.
:::

::: etape
$4 \times 3 = 12$ ; $12 + 8 = 20$ ; $20 \div 5 = 4$.
:::

::: resultat
Sacha a pensé à $4$.
:::

::: attention Erreur fréquente
Recopier le $7$ de la question 2.
:::

## Question 5 : Une surprise

::: methode
Comparer le nombre pensé et le résultat.
:::

::: etape
$4 \times 5 = 20$ ; $20 - 8 = 12$ ; $12 \div 3 = 4$.
:::

[IMAGE:tr3831_q5_corrige]

::: resultat
Avec $4$, le programme redonne $4$ ; avec $7$, il donne $9$.
:::

::: attention Erreur fréquente
Croire que c'est vrai pour tous les nombres.
:::

::: retenir
Défaire les étapes **dans l'ordre inverse**, puis vérifier.
:::
"""

ETAPES[3842] = r"""
## Question 1 : Avec le nombre $0$

::: methode
Chaque programme dans son ordre.
:::

::: etape
A : $0 \times 2 + 7 = 7$. B : $(0 + 2) \times 3 = 6$.
:::

::: resultat
A : $7$ ; B : $6$.
:::

::: attention Erreur fréquente
Calculer B sans parenthèses : faux dès le nombre $1$.
:::

## Question 2 : Le tableau

::: methode
Les deux résultats pour chaque nombre.
:::

::: etape
| Nombre | A | B |
|---|---|---|
| $0$ | $7$ | $6$ |
| $1$ | $9$ | $9$ |
| $2$ | $11$ | $12$ |
| $3$ | $13$ | $15$ |
| $4$ | $15$ | $18$ |
:::

::: resultat
A devant pour $0$, égalité pour $1$, puis B devant.
:::

::: attention Erreur fréquente
Recopier une colonne dans l'autre.
:::

## Question 3 : Le même résultat

::: methode
Chercher une ligne à égalité.
:::

::: etape
Pour $1$ : $9$ et $9$.
:::

[IMAGE_1]

::: resultat
Le nombre $1$, avec le résultat $9$.
:::

::: attention Erreur fréquente
Répondre $9$ (le résultat) au lieu de $1$ (le nombre).
:::

## Question 4 : De combien augmente chaque résultat ?

::: methode
Lire l'écart entre deux lignes successives.
:::

::: etape
A : $+ 2$ à chaque fois. B : $+ 3$ à chaque fois.
:::

[IMAGE:tr3842_q4_corrige]

::: resultat
Au-delà de $1$, B est devant, et l'écart grandit de $1$ à chaque fois.
:::

::: attention Erreur fréquente
Conclure « A est toujours devant » avec le seul $0$.
:::

## Question 5 : Avec $0{,}5$

::: methode
Appliquer les deux programmes au décimal.
:::

::: etape
A : $1 + 7 = 8$. B : $2{,}5 \times 3 = 7{,}5$.
:::

[IMAGE:tr3842_q5_corrige]

::: resultat
Le programme A ($8$ contre $7{,}5$).
:::

::: attention Erreur fréquente
Écrire $2{,}5 \times 3 = 6{,}15$.
:::

::: retenir
Un tableau montre où deux programmes sont égaux et comment l'écart évolue.
:::
"""

ALT = {
    "cours_inverses": "Étapes et opérations qui les défont : + 5 et − 5 ; × 3 et ÷ 3.",
    "cours_parentheses": "(5 + 3) × 2 : on calcule d'abord 5 + 3 = 8, résultat 16 ; 5 × 2 + 3 : d'abord 5 × 2 = 10, résultat 13.",
    "cours_essais": "Programme × 3 puis + 4 : avec 5, 19 ; avec 8, 28 ; avec 7, 25, le résultat voulu.",
    "cours_abonnement": "Prix pour 1 à 4 séances : avec abonnement 16, 20, 24, 28 € ; sans abonnement 10, 20, 30, 40 € ; égalité pour 2 séances.",
    "tr3822_enonce": "Schéma fléché vide : nombre choisi, × 4, − 3, × 2, résultat.",
    "tr3823_enonce": "Programme A : + 4 puis × 5 ; programme B : × 5 puis + 4.",
    "tr3825_enonce": "Schéma fléché vide : nombre choisi, × 2, − 3, résultat.",
    "tr3828_enonce": "Schéma fléché vide à quatre étapes : + 6, × 2, − 12, ÷ 2.",
    "tr3829_enonce": "Quatre programmes et quatre écritures en une ligne, à associer.",
    "tr3827_enonce": "Un taxi ; compagnie A : 3 € puis 1,50 € par km ; compagnie B : 2 € par km.",
    "tr3831_enonce": "Bulle de pensée : je pense à un nombre ; j'obtiens 9.",
    "tr3842_enonce": "Programme A : × 2 puis + 7 ; programme B : + 2 puis × 3.",
    "tr3822_q2_corrige": "Avec 1 : 4, 1, 2. Avec 2,5 : 10, 7, 14.",
    "tr3822_q4_corrige": "(5 × 4 − 3) × 2 = 34, avec 17 entre parenthèses ; sans parenthèses on trouverait 14.",
    "tr3822_q5_corrige": "On remonte depuis 0 : ÷ 2 donne 0, + 3 donne 3, ÷ 4 donne 0,75.",
    "tr3823_q3_corrige": "A : (3 + 4) × 5 = 35 ; B : 3 × 5 + 4 = 19.",
    "tr3823_q5_corrige": "Schéma en barres : A contient cinq fois le nombre et cinq fois 4 ; B cinq fois le nombre et un seul 4 ; écart 16.",
    "tr3825_q2_corrige": "7,5 donne 15 puis 12 ; 10 donne 20 puis 17 ; 20 donne 40 puis 37.",
    "tr3825_q5_corrige": "On remonte depuis 0 : + 3 donne 3, ÷ 2 donne 1,5.",
    "tr3824_q2_corrige": "× 4 se défait par ÷ 4 ; − 6 par + 6 ; ÷ 2 par × 2.",
    "tr3824_q5_corrige": "On remonte depuis 7 : × 2 donne 14, + 6 donne 20, ÷ 4 donne 5.",
    "tr3826_q1_corrige": "4 × 3 = 12 en avançant ; 10 × 2 = 20 en reculant ; l'étape effacée va de 12 à 20.",
    "tr3826_q5_corrige": "Avec 10 : 30, 38, puis 19.",
    "tr3828_q2_corrige": "Avec 8 : 14, 28, 16, 8. Avec 2,5 : 8,5, 17, 5, 2,5.",
    "tr3828_q5_corrige": "Barres : deux nombres et deux 6 ; on enlève un 6 ; la moitié donne le nombre et 3.",
    "tr3829_q1_corrige": "Programmes reliés à leur écriture : 1 et b, 2 et c, 3 et d, 4 et a.",
    "tr3829_q4_corrige": "Avec 6 : le programme 1 donne 18, le programme 3 donne 20.",
    "tr3827_q3_corrige": "On remonte depuis 24 € : − 3 donne 21, ÷ 1,5 donne 14 km.",
    "tr3827_q5_corrige": "Prix A et B pour 4 à 7 km : 9 et 8, 10,5 et 10, 12 et 12, 13,5 et 14.",
    "tr3831_q3_corrige": "Léa : 9, 1,8, 9,8, 29,4 (faux). Juste : 9, 27, 35, 7.",
    "tr3831_q5_corrige": "Avec 4 : 20, 12, puis 4 ; on retrouve le nombre pensé.",
    "tr3842_q4_corrige": "Résultats de A et B pour 0 à 4 : A monte de 2 à chaque fois, B de 3 ; égalité pour 1.",
    "tr3842_q5_corrige": "Avec 0,5 : A donne 1 puis 8 ; B donne 2,5 puis 7,5.",
}
