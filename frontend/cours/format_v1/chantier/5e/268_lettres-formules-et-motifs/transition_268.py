# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 268 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_268_origine recalcule toute égalité numérique écrite entre $ : les erreurs
# fréquentes ne contiennent donc jamais d'égalité fausse (on écrit « écrire 47 pour 4 × 7 »).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {2872: "en2872"}

ETAPES = {}

ETAPES[2854] = r"""
## Question 1 : Traduire des phrases

::: methode
On repère l'opération : double $\to \times 2$ ; diminué de $\to -$ ; carré $\to x \times x$ ; quart $\to \div 4$.
:::

::: etape
Le nombre s'écrit devant la lettre : $2 \times x$ s'écrit $2x$.
:::

[IMAGE:tr2854_q1]

::: resultat
a) $2x$ ; b) $x - 4$ ; c) $3x + 1$ ; d) $x^2$ ; e) $x \div 4$.
:::

::: attention Erreur fréquente
Confondre le carré $x^2$ et le double $2x$.
:::

## Question 2 : Supprimer les signes $\times$

::: methode
On supprime $\times$ devant une lettre ou une parenthèse, jamais entre deux nombres.
:::

::: etape
Le nombre passe devant la lettre : $x \times 9$ s'écrit $9x$ ; $1 \times y$ s'écrit $y$.
:::

[IMAGE:tr2854_q2]

::: resultat
a) $6x$ ; b) $9x$ ; c) $ab$ ; d) $5(x + 2)$ ; e) $y$ ; f) $28$.
:::

::: attention Erreur fréquente
Écrire $47$ pour $4 \times 7$.
:::

## Question 3 : Rétablir les signes $\times$

::: methode
Entre un nombre et une lettre, entre deux lettres, devant une parenthèse : un $\times$ est caché.
:::

::: etape
$x^2 = x \times x$, donc $2x^2 = 2 \times x \times x$.
:::

::: resultat
a) $7 \times y$ ; b) $3 \times a \times b$ ; c) $2 \times x \times x$ ; d) $4 \times (y + 1)$.
:::

::: attention Erreur fréquente
Écrire $2x \times 2x$ pour $2x^2$ : seul $x$ est au carré.
:::

## Question 4 : Deux expressions qui se ressemblent

::: methode
La parenthèse se calcule d'abord ; on remplace $x$ par $3$.
:::

::: etape
$2(3 + 5) = 2 \times 8 = 16$ ; $2 \times 3 + 5 = 6 + 5 = 11$.
:::

[IMAGE_1]

::: resultat
$2(x + 5)$ : le double de la somme de $x$ et de $5$, il vaut $16$. $2x + 5$ : le double de $x$ augmenté de $5$, il vaut $11$.
:::

::: attention Erreur fréquente
Oublier de doubler le $5$ dans $2(x + 5)$.
:::

::: retenir
$2x = 2 \times x$ et $x^2 = x \times x$ ; jamais de $\times$ caché entre deux nombres.
:::
"""

ETAPES[2861] = r"""
## Question 1 : Calculer pour $x = 4$

::: methode
On remplace $x$ par $4$, on rétablit les $\times$, puis on respecte les priorités.
:::

::: etape
$3 \times 4 + 5$ ; $4^2 + 2$ ; $2 \times (4 - 1)$ ; $5 \times 4^2 = 5 \times 16$.
:::

[IMAGE:tr2861_q1]

::: resultat
$A = 17$, $B = 18$, $C = 6$, $D = 80$.
:::

::: attention Erreur fréquente
Coller le $3$ et le $4$ en $34$ : il faut rétablir le $\times$.
:::

## Question 2 : Calculer pour $x = 2{,}5$

::: methode
Même méthode avec un nombre décimal.
:::

::: etape
$3 \times 2{,}5 + 5 = 7{,}5 + 5 = 12{,}5$ ; $2{,}5^2 + 2 = 6{,}25 + 2 = 8{,}25$.
:::

::: resultat
$A = 12{,}5$ et $B = 8{,}25$.
:::

::: attention Erreur fréquente
Calculer $2{,}5^2$ comme $2 \times 2{,}5$ : c'est $2{,}5 \times 2{,}5$.
:::

## Question 3 : L'erreur de Paul

::: methode
Dans $5x^2$, le carré ne porte que sur $x$.
:::

::: etape
$5 \times 4^2 = 5 \times 16 = 80$.
:::

[IMAGE_1]

::: resultat
Seul $x$ est au carré : $D = 80$, et non $(5 \times 4)^2 = 400$.
:::

::: attention Erreur fréquente
Confondre $5x^2$ et $(5x)^2$.
:::

## Question 4 : Tester l'égalité

::: methode
On calcule séparément les deux membres.
:::

::: etape
$x = 4$ : $3 \times 4 + 5 = 17$ et $4^2 + 1 = 17$. $x = 2$ : $3 \times 2 + 5 = 11$ et $2^2 + 1 = 5$.
:::

[IMAGE:tr2861_q4]

::: resultat
a) Vraie ($17 = 17$). b) Fausse ($11 \neq 5$).
:::

::: attention Erreur fréquente
Remplacer $x$ dans un seul des deux membres.
:::

## Question 5 : L'affirmation de Zoé

::: methode
Un seul contre-exemple suffit à prouver qu'elle a tort.
:::

::: etape
Pour $x = 2$, l'égalité est fausse (question 4).
:::

::: resultat
Non : $x = 2$ est un contre-exemple.
:::

::: attention Erreur fréquente
Conclure « toujours vraie » après un essai réussi ($x = 4$).
:::

::: retenir
Une égalité se teste valeur par valeur ; un contre-exemple suffit à la mettre en défaut.
:::
"""

ETAPES[2852] = r"""
## Question 1 : Compter les premières étapes

::: methode
On compte les allumettes sur le dessin, puis l'écart entre deux étapes.
:::

::: etape
$3$, $5$, $7$ : $5 - 3 = 2$ et $7 - 5 = 2$.
:::

::: resultat
$3$, $5$ et $7$ allumettes ; on en ajoute $2$ à chaque étape.
:::

::: attention Erreur fréquente
Compter deux fois une allumette commune à deux triangles.
:::

## Question 2 : Compléter le tableau

::: methode
On ajoute $2$ d'une étape à la suivante.
:::

::: etape
$7 + 2 = 9$ ; $9 + 2 = 11$.
:::

[IMAGE:tr2852_q2]

::: resultat
$3$ ; $5$ ; $7$ ; $9$ ; $11$.
:::

::: attention Erreur fréquente
Ajouter $3$ allumettes, comme pour un triangle seul.
:::

## Question 3 : Écrire la formule

::: methode
On découpe : $1$ allumette, puis $2$ par triangle.
:::

::: etape
À l'étape $n$ : $1 + 2 \times n$.
:::

[IMAGE_2]

::: resultat
$N = 2n + 1$.
:::

::: attention Erreur fréquente
Écrire $N = n + 2$ : on ajoute $2$ à chaque étape, donc $2n$.
:::

## Question 4 : Les étapes $10$ et $50$

::: methode
On remplace $n$ dans la formule.
:::

::: etape
$2 \times 10 + 1 = 21$ ; $2 \times 50 + 1 = 101$.
:::

::: resultat
$21$ allumettes à l'étape $10$ ; $101$ à l'étape $50$.
:::

::: attention Erreur fréquente
Oublier la première allumette : répondre $20$.
:::

## Question 5 : L'affirmation de Tom

::: methode
On calcule l'étape $20$, puis on la compare au double de l'étape $10$.
:::

::: etape
$2 \times 20 + 1 = 41$ et $2 \times 21 = 42$.
:::

[IMAGE:tr2852_q5]

::: resultat
Non : $41$ allumettes à l'étape $20$, et non $2 \times 21 = 42$.
:::

::: attention Erreur fréquente
Croire que doubler le numéro de l'étape double le nombre d'allumettes.
:::

::: retenir
Formule d'un motif : découper l'étape $n$, puis vérifier sur les premières étapes.
:::
"""

ETAPES[2856] = r"""
## Question 1 : Formules des périmètres

::: methode
Périmètre : somme des côtés ; des côtés codés pareil ont la même longueur.
:::

::: etape
Carré : $4$ côtés $c$ ; rectangle : $2$ longueurs $L$ et $2$ largeurs $\ell$.
:::

[IMAGE_2]

::: resultat
Carré : $P = 4c$ ; rectangle : $P = 2L + 2\ell$ ; triangle : $P = 3a$ ; hexagone : $P = 6b$.
:::

::: attention Erreur fréquente
Écrire $P = L + \ell$ : il y a deux longueurs et deux largeurs.
:::

## Question 2 : Formules des aires

::: methode
Rectangle : longueur $\times$ largeur ; carré : côté $\times$ côté.
:::

::: etape
$c \times c = c^2$ et $L \times \ell = L\ell$.
:::

::: resultat
Carré : $A = c^2$ ; rectangle : $A = L\ell$.
:::

::: attention Erreur fréquente
Écrire $A = 2c$ pour le carré.
:::

## Question 3 : Calculer avec les mesures données

::: methode
On remplace chaque lettre par sa mesure.
:::

::: etape
$2 \times 8{,}5 + 2 \times 4 = 17 + 8 = 25$ ; $8{,}5 \times 4 = 34$.
:::

[IMAGE:tr2856_q3]

::: resultat
Carré : $24$ cm et $36$ cm$^2$ ; rectangle : $25$ cm et $34$ cm$^2$ ; triangle : $21$ cm ; hexagone : $21$ cm.
:::

::: attention Erreur fréquente
Oublier les unités : cm pour un périmètre, cm$^2$ pour une aire.
:::

## Question 4 : Périmètre et aire du carré

::: methode
On calcule $4c$ et $c^2$ pour chaque valeur.
:::

::: etape
$c = 4$ : $4 \times 4 = 16$ et $4^2 = 16$. $c = 6$ : $4 \times 6 = 24$ et $6^2 = 36$.
:::

[IMAGE:tr2856_q4]

::: resultat
a) Vraie pour $c = 4$, fausse pour $c = 6$. b) Non : une longueur et une aire ne s'additionnent pas.
:::

::: attention Erreur fréquente
Croire que $4c = c^2$ est toujours vraie.
:::

::: retenir
Périmètre en cm, aire en cm$^2$ : deux grandeurs différentes.
:::
"""

ETAPES[2853] = r"""
## Question 1 : Avec le nombre $5$

::: methode
On suit les étapes dans l'ordre.
:::

::: etape
A : $5 \times 4 = 20$, puis $20 + 3 = 23$. B : $5 + 3 = 8$, puis $8 \times 4 = 32$.
:::

[IMAGE:tr2853_q1]

::: resultat
A : $23$ ; B : $32$.
:::

::: attention Erreur fréquente
Faire les étapes de B dans l'ordre de A.
:::

## Question 2 : Avec le nombre $2{,}5$

::: methode
Mêmes étapes avec $2{,}5$.
:::

::: etape
A : $2{,}5 \times 4 = 10$, puis $13$. B : $2{,}5 + 3 = 5{,}5$, puis $5{,}5 \times 4 = 22$.
:::

[IMAGE:tr2853_q2]

::: resultat
A : $13$ ; B : $22$.
:::

::: attention Erreur fréquente
Multiplier seulement la partie entière : $2 \times 4$.
:::

## Question 3 : Avec le nombre $x$

::: methode
On écrit chaque étape avec $x$ ; une somme que l'on multiplie va entre parenthèses.
:::

::: etape
A : $x$, $4x$, $4x + 3$. B : $x$, $x + 3$, $4(x + 3)$.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
A : $4x + 3$ ; B : $4(x + 3)$.
:::

::: attention Erreur fréquente
Écrire $x + 3 \times 4$ pour B : sans parenthèses, seul $3$ est multiplié.
:::

## Question 4 : Du calcul au programme

::: methode
On lit l'expression en suivant les priorités.
:::

::: etape
$5x - 2$ : d'abord $\times 5$. $5(x - 2)$ : d'abord la parenthèse.
:::

[IMAGE:tr2853_q4]

::: resultat
$5x - 2$ : multiplier par $5$, puis soustraire $2$. $5(x - 2)$ : soustraire $2$, puis multiplier par $5$.
:::

::: attention Erreur fréquente
Donner le même programme pour les deux expressions.
:::

## Question 5 : Le programme C

::: methode
« Multiplier par lui-même » : $x \times x = x^2$.
:::

::: etape
$1{,}5 \times 1{,}5 = 2{,}25$ ; $2{,}25 + 6 = 8{,}25$.
:::

[IMAGE:tr2853_q5]

::: resultat
$x^2 + 6$ ; pour $x = 1{,}5$ : $8{,}25$.
:::

::: attention Erreur fréquente
Écrire $2x + 6$ : multiplier par lui-même n'est pas doubler.
:::

::: retenir
Quand on multiplie une somme, on met des parenthèses : $4(x + 3)$.
:::
"""

ETAPES[2859] = r"""
## Question 1 : La formule de B2

::: methode
$x$ est dans A2 ; une formule commence par $=$ ; le $\times$ s'écrit `*`.
:::

::: etape
$3 \times x + 4$ devient `=3*A2+4`.
:::

[IMAGE:tr2859_q1]

::: resultat
`=3*A2+4`.
:::

::: attention Erreur fréquente
Écrire `3x+4` : le tableur ne connaît pas la lettre $x$.
:::

## Question 2 : La formule de C2

::: methode
$x^2 = x \times x$.
:::

::: etape
A2 multiplié par lui-même.
:::

::: resultat
`=A2*A2` (ou `=A2^2`).
:::

::: attention Erreur fréquente
Écrire `=2*A2` : c'est le double, pas le carré.
:::

## Question 3 : Recopier vers le bas

::: methode
En recopiant vers le bas, le numéro de ligne augmente de $1$ à chaque ligne.
:::

::: etape
B3 : `=3*A3+4` ; B4 : `=3*A4+4`.
:::

[IMAGE:tr2859_q3]

::: resultat
`=3*A5+4`.
:::

::: attention Erreur fréquente
Croire que la formule garde A2 sur toutes les lignes.
:::

## Question 4 : Les nombres affichés

::: methode
On calcule $3x + 4$ et $x^2$ pour $x$ de $0$ à $5$.
:::

::: etape
Par exemple $3 \times 5 + 4 = 19$ et $5^2 = 25$.
:::

[IMAGE_2]

::: resultat
B : $4$ ; $7$ ; $10$ ; $13$ ; $16$ ; $19$. C : $0$ ; $1$ ; $4$ ; $9$ ; $16$ ; $25$.
:::

::: attention Erreur fréquente
Oublier le $+ 4$ pour $x = 0$ : $3 \times 0 + 4 = 4$.
:::

## Question 5 : Tester l'égalité avec la feuille

::: methode
On cherche une ligne où B et C affichent le même nombre.
:::

::: etape
Ligne $x = 4$ : $3 \times 4 + 4 = 16$ et $4^2 = 16$.
:::

::: resultat
Pour $x = 4$ ($16 = 16$).
:::

::: attention Erreur fréquente
Comparer des cellules de lignes différentes.
:::

## Question 6 : L'erreur de Sami

::: methode
Dans un tableur, le signe `*` n'est jamais sous-entendu.
:::

::: etape
`=3A2+4` : il manque `*` entre $3$ et A2.
:::

[IMAGE:tr2859_q6]

::: resultat
Le signe `*` est obligatoire dans un tableur : `=3*A2+4`.
:::

::: attention Erreur fréquente
Écrire la formule comme en maths, avec un $\times$ caché.
:::

::: retenir
Tableur : `=` au début, `*` pour $\times$, la cellule remplace la lettre.
:::
"""

ETAPES[2872] = r"""
## Question 1 : Le prix de $4$ entrées

::: methode
Libre : $5$ € par entrée. Carte : $12$ €, puis $3$ € par entrée.
:::

::: etape
$5 \times 4 = 20$ ; $12 + 3 \times 4 = 12 + 12 = 24$.
:::

[IMAGE:tr2872_q1]

::: resultat
Libre : $20$ € ; Carte : $24$ €.
:::

::: attention Erreur fréquente
Oublier le prix de la carte ($12$ €).
:::

## Question 2 : Les formules

::: methode
On remplace le nombre d'entrées par $n$.
:::

::: etape
Libre : $5 \times n$ ; Carte : $12 + 3 \times n$.
:::

::: resultat
$L = 5n$ et $C = 3n + 12$.
:::

::: attention Erreur fréquente
Écrire $C = 15n$ : les $12$ € de la carte se paient une seule fois.
:::

## Question 3 : Le tableau des prix

::: methode
On calcule $5n$ et $3n + 12$ pour chaque valeur de $n$.
:::

::: etape
Par exemple $n = 10$ : $5 \times 10 = 50$ et $3 \times 10 + 12 = 42$.
:::

::: resultat
$L$ : $10$ ; $20$ ; $30$ ; $40$ ; $50$. $C$ : $18$ ; $24$ ; $30$ ; $36$ ; $42$.
:::

::: attention Erreur fréquente
Ajouter $12$ avant de multiplier par $3$ : la multiplication passe d'abord.
:::

## Question 4 : Tester l'égalité pour $n = 6$

::: methode
On calcule les deux membres pour $n = 6$.
:::

::: etape
$5 \times 6 = 30$ et $3 \times 6 + 12 = 30$.
:::

[IMAGE:tr2872_q4]

::: resultat
Vraie ($30 = 30$) : pour $6$ entrées, les deux tarifs coûtent $30$ €.
:::

::: attention Erreur fréquente
Conclure que les deux tarifs coûtent toujours le même prix.
:::

## Question 5 : L'affirmation d'Emma

::: methode
On cherche un contre-exemple dans le tableau.
:::

::: etape
Pour $n = 2$ : $10$ € avec Libre contre $18$ € avec Carte.
:::

[IMAGE_1]

::: resultat
Non : pour $2$ entrées, Libre coûte $10$ € et Carte $18$ €.
:::

::: attention Erreur fréquente
Regarder seulement les grandes valeurs de $n$.
:::

## Question 6 : $15$ entrées

::: methode
On calcule les deux prix pour $n = 15$, puis leur différence.
:::

::: etape
$5 \times 15 = 75$ ; $3 \times 15 + 12 = 57$ ; $75 - 57 = 18$.
:::

[IMAGE:tr2872_q6]

::: resultat
Le tarif Carte : $57$ € au lieu de $75$ €, soit $18$ € d'économie.
:::

::: attention Erreur fréquente
Oublier les $12$ € de la carte et trouver $45$ €.
:::

::: retenir
Formule de prix : partie fixe, plus prix d'une unité $\times n$.
:::
"""

ETAPES[2866] = r"""
## Question 1 : Compter les premières étapes

::: methode
On compte les carreaux gris côté par côté.
:::

::: etape
$3 + 3 + 1 + 1 = 8$ ; $4 + 4 + 2 + 2 = 12$ ; $5 + 5 + 3 + 3 = 16$.
:::

::: resultat
$8$, $12$ et $16$ carreaux gris.
:::

::: attention Erreur fréquente
Compter deux fois les carreaux des coins.
:::

## Question 2 : La formule

::: methode
$4$ côtés de $n$ carreaux, plus $4$ coins.
:::

::: etape
$4 \times n + 4$.
:::

[IMAGE_2]

::: resultat
$G = 4n + 4$.
:::

::: attention Erreur fréquente
Oublier les $4$ coins : $G = 4n$.
:::

## Question 3 : Vérifier la formule

::: methode
On remplace $n$ par $1$, $2$, $3$ et on compare au comptage.
:::

::: etape
$4 \times 1 + 4 = 8$ ; $4 \times 2 + 4 = 12$ ; $4 \times 3 + 4 = 16$.
:::

::: resultat
On retrouve $8$, $12$ et $16$ : la formule est juste.
:::

::: attention Erreur fréquente
Vérifier sur une seule étape.
:::

## Question 4 : Les étapes $10$ et $25$

::: methode
On remplace $n$ dans $4n + 4$.
:::

::: etape
$4 \times 10 + 4 = 44$ ; $4 \times 25 + 4 = 104$.
:::

::: resultat
$44$ à l'étape $10$ ; $104$ à l'étape $25$.
:::

::: attention Erreur fréquente
Ajouter avant de multiplier : $4 \times (10 + 4) = 56$.
:::

## Question 5 : Utiliser $64$ carreaux

::: methode
On remonte la formule : on enlève $4$, puis on divise par $4$.
:::

::: etape
$64 - 4 = 60$ ; $60 \div 4 = 15$ ; contrôle : $4 \times 15 + 4 = 64$.
:::

[IMAGE:tr2866_q5]

::: resultat
À l'étape $15$.
:::

::: attention Erreur fréquente
Diviser $64$ par $4$ sans enlever les coins : $16$.
:::

## Question 6 : Exactement $50$ carreaux ?

::: methode
On remonte : $50 - 4$ doit être un multiple de $4$.
:::

::: etape
$4 \times 11 + 4 = 48$ et $4 \times 12 + 4 = 52$ : $50$ est entre les deux.
:::

[IMAGE:tr2866_q6]

::: resultat
Non : $50 - 4 = 46$ n'est pas divisible par $4$ ($48$ à l'étape $11$, $52$ à l'étape $12$).
:::

::: attention Erreur fréquente
Donner une étape qui n'est pas un entier, comme $11{,}5$.
:::

::: retenir
Pour retrouver l'étape, on remonte la formule avec les opérations inverses.
:::
"""

ETAPES[2867] = r"""
## Question 1 : Compter les chaises

::: methode
Une chaise par côté libre de chaque table.
:::

::: etape
$1$ table : $4$ chaises ; chaque table ajoutée en apporte $2$.
:::

::: resultat
$4$, $6$, $8$ et $10$ chaises.
:::

::: attention Erreur fréquente
Compter $4$ chaises par table : les côtés collés n'en ont pas.
:::

## Question 2 : La formule

::: methode
On découpe : en haut, en bas, aux deux bouts.
:::

::: etape
$n$ en haut, $n$ en bas, $2$ aux bouts.
:::

[IMAGE_3]

::: resultat
$C = 2n + 2$ : $n$ chaises en haut, $n$ en bas, et $2$ aux bouts.
:::

::: attention Erreur fréquente
Écrire $C = 4n$.
:::

## Question 3 : Traduire le programme

::: methode
On écrit chaque étape avec $n$ ; parenthèses avant de multiplier une somme.
:::

::: etape
$n$, puis $n + 2$, puis $(n + 2) \times 2$.
:::

[IMAGE_4]

::: resultat
$2(n + 2)$.
:::

::: attention Erreur fréquente
Écrire $n + 2 \times 2$ sans parenthèses.
:::

## Question 4 : Le programme est-il correct ?

::: methode
On teste le programme avec $3$ tables et on compare au dessin.
:::

::: etape
$(3 + 2) \times 2 = 10$, mais on compte $8$ chaises.
:::

[IMAGE:tr2867_q4]

::: resultat
Non : pour $3$ tables, le programme donne $10$ au lieu de $8$.
:::

::: attention Erreur fréquente
Croire un programme juste sans le tester.
:::

## Question 5 : La formule du tableur

::: methode
A2 remplace $n$ ; une formule commence par $=$ ; le $\times$ s'écrit `*`.
:::

::: etape
$2n + 2$ devient `=2*A2+2`.
:::

[IMAGE:tr2867_q5]

::: resultat
`=2*A2+2`.
:::

::: attention Erreur fréquente
Oublier le `*` : `=2A2+2` est refusé.
:::

## Question 6 : $30$ tables

::: methode
On remplace $n$ par $30$ dans la bonne formule.
:::

::: etape
$2 \times 30 + 2 = 62$.
:::

::: resultat
$62$ chaises.
:::

::: attention Erreur fréquente
Utiliser le programme faux : $2 \times (30 + 2) = 64$.
:::

## Question 7 : Exactement $50$ chaises

::: methode
On remonte : on enlève $2$, puis on divise par $2$.
:::

::: etape
$50 - 2 = 48$ ; $48 \div 2 = 24$ ; contrôle : $2 \times 24 + 2 = 50$.
:::

[IMAGE:tr2867_q7]

::: resultat
$24$ tables.
:::

::: attention Erreur fréquente
Diviser $50$ par $2$ sans enlever les chaises des bouts : $25$.
:::

::: retenir
On vérifie une formule sur le dessin avant de s'en servir.
:::
"""

ETAPES[2868] = r"""
## Question 1 : La formule du périmètre

::: methode
Périmètre d'un rectangle : $2$ largeurs et $2$ longueurs.
:::

::: etape
Largeur $x$ ; longueur $x + 5$.
:::

::: resultat
$P = 2x + 2(x + 5)$.
:::

::: attention Erreur fréquente
Écrire $2x + 5$ : la longueur entière $x + 5$ compte deux fois.
:::

## Question 2 : La formule de l'aire

::: methode
Aire : longueur $\times$ largeur.
:::

::: etape
$x \times (x + 5)$.
:::

::: resultat
$A = x(x + 5)$.
:::

::: attention Erreur fréquente
Oublier les parenthèses : $x \times x + 5$.
:::

## Question 3 : Pour $x = 4$

::: methode
On remplace $x$ par $4$ ; la longueur vaut $4 + 5 = 9$.
:::

::: etape
$2 \times 4 + 2 \times 9 = 8 + 18 = 26$ ; $4 \times 9 = 36$.
:::

[IMAGE_3]

::: resultat
$P = 26$ m et $A = 36$ m$^2$.
:::

::: attention Erreur fréquente
Prendre $5$ m pour la longueur au lieu de $9$ m.
:::

## Question 4 : Le tableur

::: methode
A2 remplace $x$ ; on recopie vers le bas.
:::

::: etape
Pour $x = 6$ : $2 \times 6 + 2 \times 11 = 34$ et $6 \times 11 = 66$.
:::

[IMAGE_4]

::: resultat
a) `=A2*(A2+5)`. b) B : $22$ ; $26$ ; $30$ ; $34$. C : $24$ ; $36$ ; $50$ ; $66$.
:::

::: attention Erreur fréquente
Écrire `=A2*A2+5` : il manque les parenthèses.
:::

## Question 5 : $34$ mètres de grillage

::: methode
On cherche $34$ dans la colonne du périmètre, puis on teste l'égalité.
:::

::: etape
$x = 6$ : $2 \times 6 + 2 \times 11 = 12 + 22 = 34$.
:::

[IMAGE:tr2868_q5]

::: resultat
$x = 6$ : $2 \times 6 + 2 \times 11 = 34$, l'égalité est vraie.
:::

::: attention Erreur fréquente
Chercher $34$ dans la colonne de l'aire.
:::

## Question 6 : L'affirmation de la sœur

::: methode
On calcule l'aire et le périmètre pour $x = 5$.
:::

::: etape
$5 \times 10 = 50$ ; $2 \times 5 + 2 \times 10 = 30$.
:::

[IMAGE:tr2868_q6]

::: resultat
Fausse : $A = 50$ m$^2$ et $P = 30$ m.
:::

::: attention Erreur fréquente
Comparer des m$^2$ et des m comme une même grandeur.
:::

::: retenir
Une formule de périmètre ou d'aire se contrôle sur un exemple chiffré.
:::
"""

ALT = {
    "tr2854_q1": "Bandes : 2x = deux bandes x ; 3x + 1 = trois bandes x et 1 ; x ÷ 4 = un quart de la bande x.",
    "tr2854_q2": "Cartes : 6x, 9x, ab, 5(x + 2), y ; 4 × 7 = 28 et non 47.",
    "tr2861_q1": "Tableau : A = 17, B = 18, C = 6 et D = 80 pour x = 4.",
    "tr2861_q4": "Deux balances : pour x = 4, 17 et 17 en équilibre ; pour x = 2, 11 et 5, la balance penche.",
    "tr2852_q2": "Tableau des étapes 1 à 5 : 3, 5, 7, 9, 11 allumettes, + 2 à chaque étape.",
    "tr2852_q5": "Bandes : étape 10 = 1 + 20, étape 20 = 1 + 40 = 41, deux fois l'étape 10 = 42.",
    "tr2856_q3": "Tableau des périmètres et aires : carré 24 cm et 36 cm², rectangle 25 cm et 34 cm², triangle et hexagone 21 cm.",
    "tr2856_q4": "Carrés de côté 4 (4c = 16, c² = 16) et de côté 6 (4c = 24, c² = 36).",
    "tr2853_q1": "Programmes avec 5 : A donne 20 puis 23 ; B donne 8 puis 32.",
    "tr2853_q2": "Programmes avec 2,5 : A donne 10 puis 13 ; B donne 5,5 puis 22.",
    "tr2853_q4": "Deux chaînes : x, 5x, 5x − 2 et x, x − 2, 5(x − 2).",
    "tr2853_q5": "Programme C : x, x², x² + 6 ; avec 1,5 : 2,25 puis 8,25.",
    "tr2859_q1": "Traduction de 3 × x + 4 en =3*A2+4 : x devient A2, le signe × devient *.",
    "tr2859_q3": "Cellules B2 à B5 : la formule recopiée devient =3*A5+4 en B5.",
    "tr2859_q6": "=3A2+4 est refusé ; =3*A2+4 est correcte.",
    "en2872": "Deux cartes : tarif Libre 5 € l'entrée ; tarif Carte 12 € par an puis 3 € l'entrée.",
    "tr2872_q1": "Bandes pour 4 entrées : Libre 4 × 5 = 20 € ; Carte 12 + 4 × 3 = 24 €.",
    "tr2872_q4": "Balance en équilibre pour 6 entrées : 30 € de chaque côté.",
    "tr2872_q6": "Bandes pour 15 entrées : Libre 75 €, Carte 57 €, économie de 18 €.",
    "tr2866_q5": "Chaîne n, 4n, 4n + 4, puis on remonte : 64, 60, 15.",
    "tr2866_q6": "Droite graduée : 44, 48, 52, 56 sont atteints aux étapes 10 à 13 ; 50 n'est atteint par aucune étape.",
    "tr2867_q4": "Trois tables entourées de 8 chaises ; le programme du cuisinier donne 10.",
    "tr2867_q5": "Tableur : B2 contient =2*A2+2 et affiche 62 pour 30 tables.",
    "tr2867_q7": "Chaîne n, 2n, 2n + 2, puis on remonte : 50, 48, 24 tables.",
    "tr2868_q5": "Rectangle de 6 m sur 11 m : périmètre 2 × 6 + 2 × 11 = 34 m.",
    "tr2868_q6": "Rectangle de 5 m sur 10 m : aire 50 m², périmètre 30 m.",
    "cours_barres": "Bandes : a + 9, 5 × a = 5a, et a ÷ 3 = un tiers de la bande a.",
    "cours_signe_x": "Cartes : 5 × a = 5a, a × b = ab, 2 × (a + 1) = 2(a + 1) ; 4 × 7 = 28, pas 47.",
    "cours_escalade": "Bande : adhésion 15 € puis 10 séances à 4 €, soit 15 + 40 = 55 €.",
    "cours_calcul_E": "E = 5 × 3² − 2 × 3 + 1 : accolades 45 et 6, puis E = 40.",
    "cours_rectangle": "Rectangle de longueur L et de largeur ℓ ; carré de côté c.",
    "cours_motif": "Carrés accolés en allumettes : une allumette orange puis 3 vertes par carré.",
    "cours_programme": "Programme : choisir x, ajouter 4, multiplier par 5 : x, x + 4, 5(x + 4).",
    "cours_tableur": "Feuille de tableur : B2 contient =3*A2+1 ; colonne B : 4, 7, 10, 13, 16.",
    "cours_double_somme": "Bandes : 2(a + 1) compte le 1 deux fois, 2a + 1 une seule fois.",
    "cours_carre_double": "Carré de 6 sur 6 (36 carreaux) et deux bandes de 6 (12 carreaux) : a² ≠ 2a.",
    "cours_balance": "Balances : pour x = 4, 13 = 13 ; pour x = 2, 5 ≠ 9.",
}
