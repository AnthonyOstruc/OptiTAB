# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 262 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; 2744 n'a plus d'en-têtes « ## Partie » dans les étapes (ils comptaient
# comme des questions).
SAUVEGARDE = "avant_transition_20261130"

REMPLACE = [
    (2744, "**Partie A : le transport**", "[IMAGE:en2744]\n\n**Partie A : le transport**"),
]
ENONCE = {2738: "en2738", 2737: "en2737", 2745: "en2745"}

ETAPES = {}

ETAPES[2731] = r"""
## Question 1 : Nommer les termes de la division

::: methode
Dans $a = b \times q + r$ : $a$ est le dividende, $b$ le diviseur, $q$ le quotient, $r$ le reste.
:::

::: etape
On lit la potence : $347$ à gauche, $9$ en haut à droite, $38$ dessous, $5$ en bas.
:::

[IMAGE_2]

::: resultat
$347$ est le **dividende**, $9$ le **diviseur**, $38$ le **quotient** et $5$ le **reste**.
:::

::: attention Erreur fréquente
Confondre diviseur et quotient : le diviseur est le nombre par lequel on divise.
:::

## Question 2 : Écrire et contrôler l'égalité

::: methode
Dividende $=$ diviseur $\times$ quotient $+$ reste, avec reste $<$ diviseur.
:::

::: etape
$9 \times 38 = 342$ et $342 + 5 = 347$ ; de plus $5 < 9$.
:::

::: resultat
$347 = 9 \times 38 + 5$, avec $5 < 9$.
:::

::: attention Erreur fréquente
Oublier de vérifier que le reste est plus petit que le diviseur.
:::

## Question 3 : Diviser $254$ par $6$

::: methode
Dans $25$, combien de fois $6$ ? Puis on abaisse le $4$.
:::

::: etape
$25 = 6 \times 4 + 1$ ; on abaisse le $4$ : $14 = 6 \times 2 + 2$.
:::

[IMAGE_3]

::: resultat
Le quotient est $42$ et le reste est $2$ : $254 = 6 \times 42 + 2$.
:::

::: attention Erreur fréquente
Écrire le quotient $4$ : chaque chiffre abaissé donne un chiffre du quotient.
:::

## Question 4 : Choisir la bonne égalité

::: methode
Les deux égalités sont justes : on garde celle dont le reste est plus petit que $6$.
:::

::: etape
Avec le reste $8$, on peut encore faire un paquet de $6$.
:::

[IMAGE:tr2731_q4]

::: resultat
C'est $254 = 6 \times 42 + 2$ : quotient $42$, reste $2$.
:::

::: attention Erreur fréquente
Choisir une égalité juste dont le reste est trop grand.
:::

## Question 5 : En déduire la division de $260$ par $6$

::: methode
$260 = 254 + 6$ : on ajoute un paquet de $6$.
:::

::: etape
$260 = 6 \times 42 + 2 + 6 = 6 \times 43 + 2$
:::

[IMAGE:tr2731_q5]

::: resultat
Quotient $43$, reste $2$.
:::

::: attention Erreur fréquente
Ajouter $6$ au reste : $2 + 6 = 8$ dépasserait le diviseur.
:::

::: retenir
$a = b \times q + r$ avec $r < b$ : le reste est toujours plus petit que le diviseur.
:::
"""

ETAPES[2726] = r"""
## Question 1 : Multiple ou diviseur ?

::: methode
Si $a = b \times k$, alors $a$ est un multiple de $b$ et $b$ est un diviseur de $a$.
:::

::: etape
$42 = 6 \times 7$ ; $35 = 5 \times 7$ ; $90 = 9 \times 10$.
:::

[IMAGE:tr2726_q1]

::: resultat
a) multiple ; b) diviseur ; c) diviseur ; d) multiple.
:::

::: attention Erreur fréquente
Inverser les deux mots : $6$ est un diviseur de $42$, pas un multiple.
:::

## Question 2 : Les multiples de $8$ entre $50$ et $100$

::: methode
On parcourt la table de $8$.
:::

::: etape
$8 \times 6 = 48 < 50$ ; de $8 \times 7 = 56$ à $8 \times 12 = 96$ ; $8 \times 13 = 104 > 100$.
:::

[IMAGE:tr2726_q2]

::: resultat
$56$ ; $64$ ; $72$ ; $80$ ; $88$ ; $96$.
:::

::: attention Erreur fréquente
Ajouter $48$ ou $104$, qui sont en dehors de l'intervalle.
:::

## Question 3 : Justifier par une division euclidienne

::: methode
$b$ divise $a$ quand le reste de la division de $a$ par $b$ est nul.
:::

::: etape
$91 = 7 \times 13 + 0$ et $100 = 7 \times 14 + 2$.
:::

[IMAGE:tr2726_q3]

::: resultat
a) Oui, $91 = 7 \times 13$ est un multiple de $7$. b) Non, $7$ ne divise pas $100$ (reste $2$).
:::

::: attention Erreur fréquente
Conclure sans regarder le reste : c'est lui qui décide.
:::

## Question 4 : Vrai ou faux

::: methode
On essaie d'écrire le premier nombre comme le second fois un entier.
:::

::: etape
$0 = 8 \times 0$ ; $37 = 1 \times 37$ ; et $24 = 6 \times 4$.
:::

::: resultat
a) Vrai ; b) vrai ; c) faux : $24$ est un **multiple** de $6$.
:::

::: attention Erreur fréquente
Croire que $0$ n'est multiple de rien : $0 = 8 \times 0$.
:::

::: retenir
$a = b \times k$ : $a$ est un **multiple** de $b$, $b$ est un **diviseur** de $a$.
:::
"""

ETAPES[2730] = r"""
## Question 1 : Compléter le tableau

::: methode
Dernier chiffre pour $2$, $5$, $10$ ; deux derniers pour $4$ ; somme des chiffres pour $3$ et $9$.
:::

::: etape
Sommes : $9$, $12$, $18$, $13$. Deux derniers chiffres : $60$, $45$, $18$, $16$.
:::

[IMAGE:tr2730_q1]

::: resultat
$360$ : oui partout. $1\,245$ : oui pour $3$ et $5$. $2\,718$ : oui pour $2$, $3$ et $9$. $5\,116$ : oui pour $2$ et $4$.
:::

::: attention Erreur fréquente
Tester $3$ ou $9$ sur le dernier chiffre : on regarde la **somme** des chiffres.
:::

## Question 2 : Pair, mais divisible par $4$ ?

::: methode
Pour $4$, on regarde le nombre formé par les deux derniers chiffres.
:::

::: etape
$18 = 4 \times 4 + 2$ : $18$ n'est pas divisible par $4$.
:::

[IMAGE:tr2730_q2]

::: resultat
Non : $2\,718$ est pair, mais il n'est pas divisible par $4$, car $18$ ne l'est pas.
:::

::: attention Erreur fréquente
Croire qu'un nombre pair est toujours divisible par $4$.
:::

## Question 3 : Divisible par $2$, $5$ et $9$

::: methode
Par $2$ et $5$, il finit par $0$ ; par $9$, la somme de ses chiffres est un multiple de $9$.
:::

::: etape
On essaie $100$, $110$, $120$… : la première somme égale à $9$ est celle de $180$.
:::

[IMAGE:tr2730_q3]

::: resultat
Le plus petit est $180$.
:::

::: attention Erreur fréquente
Répondre $90$ : il n'a que deux chiffres.
:::

::: retenir
$2$, $5$, $10$ : dernier chiffre ; $4$ : deux derniers chiffres ; $3$, $9$ : somme des chiffres.
:::
"""

ETAPES[2738] = r"""
## Question 1 : Les dimensions possibles

::: methode
On écrit $36$ comme produit de deux entiers, par paires, en testant $1$, $2$, $3$…
:::

::: etape
$36 = 1 \times 36 = 2 \times 18 = 3 \times 12 = 4 \times 9 = 6 \times 6$ ; $5$ ne divise pas $36$.
:::

[IMAGE_1]

::: resultat
Cinq rectangles : $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ et $6 \times 6$ (en cm).
:::

::: attention Erreur fréquente
Compter $4 \times 9$ et $9 \times 4$ deux fois : c'est le même rectangle.
:::

## Question 2 : Les diviseurs de $36$

::: methode
Chaque rectangle donne deux diviseurs : ses deux côtés.
:::

::: etape
On range les côtés dans l'ordre ; $6$ ne s'écrit qu'une fois.
:::

::: resultat
Les diviseurs de $36$ sont : $1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $9$ ; $12$ ; $18$ ; $36$ (neuf diviseurs).
:::

::: attention Erreur fréquente
Oublier $1$ et $36$ : tout nombre a ces deux diviseurs.
:::

## Question 3 : Les périmètres

::: methode
Périmètre d'un rectangle : $2 \times (L + \ell)$.
:::

::: etape
$2 \times 37 = 74$ ; $2 \times 20 = 40$ ; $2 \times 15 = 30$ ; $2 \times 13 = 26$ ; $2 \times 12 = 24$.
:::

[IMAGE:tr2738_q3]

::: resultat
Le carré de $6$ cm de côté a le plus petit périmètre : $24$ cm. Des rectangles de même aire n'ont donc pas tous le même périmètre.
:::

::: attention Erreur fréquente
Croire que même aire veut dire même périmètre.
:::

## Question 4 : Une aire de $37$ cm²

::: methode
On cherche les produits égaux à $37$.
:::

::: etape
$2$, $3$, $4$, $5$, $6$ ne divisent pas $37$, et $7 \times 7 = 49 > 37$.
:::

[IMAGE:tr2738_q4]

::: resultat
Un seul rectangle : $1 \times 37$. Le nombre $37$ n'a que deux diviseurs, $1$ et $37$ : c'est un **nombre premier**.
:::

::: attention Erreur fréquente
Oublier le rectangle $1 \times 37$ et répondre « aucun ».
:::

::: retenir
Pour trouver tous les diviseurs, on cherche les produits **par paires**, en testant $1$, $2$, $3$… dans l'ordre.
:::
"""

ETAPES[2737] = r"""
## Question 1 : Le nombre $4\square2$

::: methode
Par $3$ (ou $9$) : la somme $4 + \square + 2$ doit être un multiple de $3$ (ou de $9$).
:::

::: etape
$6 + \square$ vaut $6$, $9$, $12$ ou $15$ : $\square = 0$, $3$, $6$ ou $9$. Par $5$, il faudrait finir par $0$ ou $5$.
:::

[IMAGE:tr2737_q1]

::: resultat
a) $402$ ; $432$ ; $462$ ; $492$. b) $432$. c) Non, c'est impossible.
:::

::: attention Erreur fréquente
Oublier $\square = 0$ : $402$ convient aussi.
:::

## Question 2 : Le nombre $57\square$

::: methode
Par $4$ : on regarde les deux derniers chiffres, $7\square$.
:::

::: etape
$72 = 4 \times 18$ et $76 = 4 \times 19$. Sommes : $5 + 7 + 2 = 14$ et $5 + 7 + 6 = 18$.
:::

[IMAGE:tr2737_q2]

::: resultat
$572$ et $576$ sont divisibles par $4$ ; seul $576$ est aussi divisible par $3$.
:::

::: attention Erreur fréquente
Tester le dernier chiffre seul : $74$ finit par $4$, mais $74 = 4 \times 18 + 2$.
:::

## Question 3 : Le nombre $2\square5$

::: methode
La somme $2 + \square + 5$ doit être un multiple de $9$.
:::

::: etape
$7 + \square = 9$ donne $\square = 2$ ($7 + \square = 18$ est impossible).
:::

::: resultat
$\square = 2$ : $225 = 9 \times 25$ ; il est divisible par $5$, pas par $10$.
:::

::: attention Erreur fréquente
Croire qu'un nombre divisible par $5$ l'est par $10$ : il doit finir par $0$.
:::

::: retenir
Un nombre divisible par $9$ l'est aussi par $3$ ; l'inverse est faux.
:::
"""

ETAPES[2728] = r"""
## Question 1 : Les cas de $1$ et de $2$

::: methode
Un nombre premier a **exactement deux** diviseurs : $1$ et lui-même.
:::

::: etape
$1$ n'a qu'un diviseur ; $2$ en a deux, $1$ et $2$.
:::

::: resultat
a) $1$ n'a qu'un seul diviseur, il n'est pas premier. b) Oui, $2$ est premier : c'est le seul nombre premier pair.
:::

::: attention Erreur fréquente
Croire que $1$ est premier.
:::

## Question 2 : Le crible d'Ératosthène

::: methode
On raye $1$, puis les multiples de $2$, $3$, $5$ et $7$ autres qu'eux-mêmes.
:::

::: etape
$7 \times 7 = 49$ : après $7$, il n'y a plus rien à rayer avant $50$.
:::

[IMAGE_2]

::: resultat
Les $15$ nombres premiers inférieurs à $50$ : $2$ ; $3$ ; $5$ ; $7$ ; $11$ ; $13$ ; $17$ ; $19$ ; $23$ ; $29$ ; $31$ ; $37$ ; $41$ ; $43$ ; $47$.
:::

::: attention Erreur fréquente
Rayer $2$, $3$, $5$ ou $7$ : on ne raye que leurs **autres** multiples.
:::

## Question 3 : Premier ou non ?

::: methode
On cherche un diviseur parmi $2$, $3$, $5$, $7$ ; les critères aident.
:::

::: etape
$5 + 1 = 6$ et $5 + 7 = 12$ : $51$ et $57$ sont divisibles par $3$. $91 = 7 \times 13$.
:::

[IMAGE:tr2728_q3]

::: resultat
$51$, $57$ et $91$ ne sont pas premiers ; $97$ est premier.
:::

::: attention Erreur fréquente
Croire $91$ premier : $91 = 7 \times 13$.
:::

## Question 4 : L'affirmation de Léo

::: methode
Un seul contre-exemple suffit à montrer qu'une affirmation est fausse.
:::

::: etape
$9$ est impair et $9 = 3 \times 3$.
:::

[IMAGE:tr2728_q4]

::: resultat
Léo a tort : $9$ est impair mais n'est pas premier (de même $15$, $21$, $91$…).
:::

::: attention Erreur fréquente
Donner des exemples qui marchent ($3$, $5$, $7$) : ils ne prouvent rien.
:::

::: retenir
Premier : exactement deux diviseurs. $1$ n'est pas premier ; $2$ est le seul premier pair.
:::
"""

ETAPES[2729] = r"""
## Question 1 : Diviser $38$ par $6$

::: methode
On cherche combien de fois $6$ est contenu dans $38$.
:::

::: etape
$6 \times 6 = 36 \leqslant 38 < 42 = 6 \times 7$ ; $38 - 36 = 2$.
:::

::: resultat
$38 = 6 \times 6 + 2$ : quotient $6$, reste $2$.
:::

::: attention Erreur fréquente
Écrire $38 = 6 \times 5 + 8$ : le reste $8$ dépasse $6$.
:::

## Question 2 : Les boîtes pleines

::: methode
Le quotient donne les boîtes pleines, le reste les œufs restants.
:::

::: etape
Quotient $6$, reste $2$.
:::

[IMAGE_2]

::: resultat
Elle remplit $6$ boîtes et il reste $2$ œufs.
:::

::: attention Erreur fréquente
Confondre quotient et reste : $2$ n'est pas un nombre de boîtes.
:::

## Question 3 : Tout ranger

::: methode
Le reste n'est pas nul : il faut une boîte de plus.
:::

::: etape
$6 + 1 = 7$ boîtes ; la dernière a $2$ œufs, donc $6 - 2 = 4$ places vides.
:::

[IMAGE:tr2729_q3]

::: resultat
Il lui faut $7$ boîtes ; $4$ places restent vides dans la dernière.
:::

::: attention Erreur fréquente
Répondre $6$ boîtes : les $2$ derniers œufs doivent aussi être rangés.
:::

## Question 4 : Les boîtes de $12$

::: methode
Division euclidienne de $245$ par $12$ ; seules les boîtes pleines se vendent.
:::

::: etape
$245 = 12 \times 20 + 5$ ; $20 \times 4 = 80$.
:::

[IMAGE:tr2729_q4]

::: resultat
Elle vend $20$ boîtes et reçoit $80$ € ; $5$ œufs ne sont pas vendus.
:::

::: attention Erreur fréquente
Compter $21$ boîtes : la dernière n'est pas pleine.
:::

## Question 5 : Partager entre $3$ épiceries

::: methode
Division euclidienne de $20$ boîtes par $3$.
:::

::: etape
$20 = 3 \times 6 + 2$
:::

[IMAGE:tr2729_q5]

::: resultat
Chaque épicerie reçoit $6$ boîtes et il en reste $2$ à la ferme.
:::

::: attention Erreur fréquente
Partager les $245$ œufs : ce sont les $20$ boîtes qu'on partage.
:::

::: retenir
Quotient : les groupes complets ; reste : ce qui reste ; pour tout ranger, quotient $+ 1$ contenants.
:::
"""

ETAPES[2727] = r"""
## Question 1 : $4$ sachets ? $3$ sachets ?

::: methode
Le nombre de sachets doit diviser $18$ **et** $30$.
:::

::: etape
$18 = 4 \times 4 + 2$ : impossible. $18 = 3 \times 6$ et $30 = 3 \times 10$.
:::

[IMAGE:tr2727_q1]

::: resultat
$4$ sachets : impossible. $3$ sachets : possible, avec $6$ sucettes et $10$ caramels par sachet.
:::

::: attention Erreur fréquente
Oublier de vérifier les caramels : $3$ doit aussi diviser $30$.
:::

## Question 2 : Les diviseurs de $18$ et de $30$

::: methode
On cherche les produits par paires.
:::

::: etape
$18 = 1 \times 18 = 2 \times 9 = 3 \times 6$ ; $30 = 1 \times 30 = 2 \times 15 = 3 \times 10 = 5 \times 6$.
:::

::: resultat
Diviseurs de $18$ : $1$ ; $2$ ; $3$ ; $6$ ; $9$ ; $18$. Diviseurs de $30$ : $1$ ; $2$ ; $3$ ; $5$ ; $6$ ; $10$ ; $15$ ; $30$.
:::

::: attention Erreur fréquente
Oublier une paire, comme $5 \times 6$ pour $30$.
:::

## Question 3 : Les nombres de sachets possibles

::: methode
On garde les diviseurs **communs** à $18$ et $30$.
:::

::: etape
Dans les deux listes : $1$, $2$, $3$ et $6$.
:::

[IMAGE:tr2727_q3]

::: resultat
On peut préparer $1$, $2$, $3$ ou $6$ sachets.
:::

::: attention Erreur fréquente
Garder un diviseur d'un seul des deux nombres, comme $9$ ou $5$.
:::

## Question 4 : Le plus grand nombre de sachets

::: methode
Le plus grand diviseur commun donne le plus de sachets.
:::

::: etape
$18 \div 6 = 3$ sucettes et $30 \div 6 = 5$ caramels.
:::

[IMAGE_2]

::: resultat
Au maximum $6$ sachets, contenant chacun $3$ sucettes et $5$ caramels.
:::

::: attention Erreur fréquente
Répondre $3$ ou $5$ : c'est le contenu d'un sachet, pas le nombre de sachets.
:::

## Question 5 : Pourquoi pas $8$ sachets ?

::: methode
Il faut partager **chaque** sorte de bonbon.
:::

::: etape
$18 = 8 \times 2 + 2$ et $30 = 8 \times 3 + 6$ : il resterait des bonbons.
:::

::: resultat
Avec $8$ sachets de $6$ bonbons, certains auraient plus de sucettes que d'autres : les sachets ne seraient pas identiques.
:::

::: attention Erreur fréquente
Raisonner sur le total $48$ : le nombre de sachets doit diviser $18$ **et** $30$.
:::

::: retenir
Des lots identiques sans reste : le nombre de lots est un **diviseur commun** des quantités.
:::
"""

ETAPES[2745] = r"""
## Question 1 : Les horaires de départ

::: methode
On ajoute $8$ min pour A et $12$ min pour B, à partir de leur premier départ.
:::

::: etape
Minutes après 9 h : A : $10$, $18$, $26$, $34$, $42$, $50$ ; B : $14$, $26$, $38$, $50$.
:::

::: resultat
A : 9 h 10, 9 h 18, 9 h 26, 9 h 34, 9 h 42, 9 h 50. B : 9 h 14, 9 h 26, 9 h 38, 9 h 50.
:::

::: attention Erreur fréquente
Partir de 9 h 00 : A part à 9 h 10 et B à 9 h 14.
:::

## Question 2 : Le premier départ commun

::: methode
On cherche le premier horaire présent dans les deux listes.
:::

::: etape
9 h 26 est dans les deux listes.
:::

[IMAGE:tr2745_q2]

::: resultat
Les deux navettes partent ensemble pour la première fois à 9 h 26.
:::

::: attention Erreur fréquente
Répondre 9 h 50 : c'est le deuxième départ commun.
:::

## Question 3 : Les départs communs suivants

::: methode
Les départs communs reviennent après un multiple commun de $8$ et de $12$.
:::

::: etape
Multiples de $8$ : $8$, $16$, $24$… ; de $12$ : $12$, $24$… Le premier commun est $24$.
:::

[IMAGE_1]

::: resultat
Elles repartent ensemble toutes les $24$ minutes : à 9 h 50, puis à 10 h 14.
:::

::: attention Erreur fréquente
Additionner $8 + 12 = 20$ : $20$ n'est multiple ni de $8$ ni de $12$.
:::

## Question 4 : Les départs de la navette A

::: methode
On compte les intervalles de $8$ min, puis on ajoute le premier départ.
:::

::: etape
De 9 h 10 à 10 h 14 : $64$ min, soit $8$ intervalles de $8$ min.
:::

[IMAGE:tr2745_q4]

::: resultat
La navette A effectue $9$ départs de 9 h 10 à 10 h 14 inclus.
:::

::: attention Erreur fréquente
Répondre $8$ : on oublie le départ de 9 h 10.
:::

::: retenir
Des rendez-vous qui se répètent : on cherche les **multiples communs** des deux durées.
:::
"""

ETAPES[2744] = r"""
## Question 1 : Diviser $213$ par $9$

::: methode
Dans $21$, combien de fois $9$ ? Puis on abaisse le $3$.
:::

::: etape
$21 = 9 \times 2 + 3$ ; on abaisse le $3$ : $33 = 9 \times 3 + 6$.
:::

[IMAGE_1]

::: resultat
$213 = 9 \times 23 + 6$, avec $6 < 9$.
:::

::: attention Erreur fréquente
Oublier d'abaisser le $3$ et répondre $2$.
:::

## Question 2 : Le nombre de minibus

::: methode
Le reste n'est pas nul : il faut un minibus de plus.
:::

::: etape
$23 + 1 = 24$ minibus ; le dernier emmène $6$ personnes : $9 - 6 = 3$ places libres.
:::

[IMAGE:tr2744_q2]

::: resultat
Il faut réserver $24$ minibus ; $3$ places resteront libres.
:::

::: attention Erreur fréquente
Répondre $23$ : $6$ personnes resteraient sans place.
:::

## Question 3 : $9$ lots ?

::: methode
$9$ lots demandent que $9$ divise $84$ **et** $126$.
:::

::: etape
$8 + 4 = 12$ n'est pas un multiple de $9$ : $9$ ne divise pas $84$.
:::

::: resultat
Non, l'élève a tort : on ne peut pas partager les $84$ stylos en $9$ parts égales.
:::

::: attention Erreur fréquente
Ne tester que $126$ ($1 + 2 + 6 = 9$) : $9$ doit diviser les deux nombres.
:::

## Question 4 : Les nombres de lots possibles

::: methode
Les nombres de lots possibles sont les diviseurs communs à $84$ et $126$.
:::

::: etape
$84 = 1 \times 84 = 2 \times 42 = 3 \times 28 = 4 \times 21 = 6 \times 14 = 7 \times 12$ ; $126 = 1 \times 126 = 2 \times 63 = 3 \times 42 = 6 \times 21 = 7 \times 18 = 9 \times 14$.
:::

[IMAGE:tr2744_q4]

::: resultat
Les diviseurs communs à $84$ et $126$ sont $1$ ; $2$ ; $3$ ; $6$ ; $7$ ; $14$ ; $21$ ; $42$ : ce sont les nombres de lots possibles.
:::

::: attention Erreur fréquente
Garder $4$ ou $9$ : chacun ne divise qu'un des deux nombres.
:::

## Question 5 : Au plus $20$ lots

::: methode
On prend le plus grand diviseur commun qui ne dépasse pas $20$.
:::

::: etape
$21$ et $42$ dépassent $20$ : on garde $14$ ; $84 \div 14 = 6$ et $126 \div 14 = 9$.
:::

::: resultat
On prépare $14$ lots, contenant chacun $6$ stylos et $9$ cahiers.
:::

::: attention Erreur fréquente
Choisir $20$ : $20$ ne divise ni $84$ ni $126$.
:::

## Question 6 : Le ticket gagnant

::: methode
Le nombre s'écrit $14\square$ : critère de $9$, puis critère de $4$.
:::

::: etape
$1 + 4 + \square$ multiple de $9$ donne $\square = 4$ ; et $44 = 4 \times 11$.
:::

::: resultat
Le numéro gagnant est $144$ ($144 = 4 \times 36 = 9 \times 16$).
:::

::: attention Erreur fréquente
Oublier de vérifier la divisibilité par $4$.
:::

## Question 7 : Le nombre premier entre $90$ et $100$

::: methode
On élimine les pairs, puis les multiples de $3$, $5$ et $7$.
:::

::: etape
$91 = 7 \times 13$, $93 = 3 \times 31$, $95 = 5 \times 19$, $99 = 9 \times 11$ : il reste $97$.
:::

[IMAGE:tr2744_q7]

::: resultat
Le numéro est $97$, seul nombre premier entre $90$ et $100$.
:::

::: attention Erreur fréquente
Croire $91$ premier : $91 = 7 \times 13$.
:::

::: retenir
Partage sans reste : diviseurs communs. Groupes complets : le quotient. Tout ranger : quotient $+ 1$.
:::
"""

ALT = {
    "tr2731_q4": "Huit jetons : six forment encore un paquet de 6, il en reste 2 ; le reste 8 dépasse le diviseur 6.",
    "tr2731_q5": "Droite graduée de 250 à 262 : 252 et 258 sont des multiples de 6 ; 254 et 260 ont le même reste 2.",
    "tr2726_q1": "Rectangle de 6 sur 7 carreaux : 42 = 6 × 7, 42 multiple de 6 et de 7, 6 et 7 diviseurs de 42.",
    "tr2726_q2": "Droite graduée : les multiples de 8 entre 50 et 100 sont 56, 64, 72, 80, 88 et 96.",
    "tr2726_q3": "Division posée de 100 par 7 : quotient 14, reste 2.",
    "tr2730_q1": "Tableau oui / non de la divisibilité de 360, 1 245, 2 718 et 5 116 par 2, 3, 4, 5, 9 et 10.",
    "tr2730_q2": "Les chiffres de 2 718 : il finit par 8, il est pair ; 18 n'est pas divisible par 4.",
    "tr2730_q3": "Les chiffres de 180 : somme 9, divisible par 9 ; il finit par 0, divisible par 2 et par 5.",
    "en2738": "Un rectangle de 9 cm sur 4 cm et le même rectangle tourné, de 4 cm sur 9 cm : 36 carreaux de 1 cm².",
    "tr2738_q3": "Diagramme des périmètres : 74, 40, 30, 26 et 24 cm ; le carré de 6 cm a le plus petit.",
    "tr2738_q4": "Une bande de 37 carreaux : le seul rectangle d'aire 37 cm² est 1 × 37.",
    "en2737": "Trois nombres avec un chiffre caché : 4□2, 57□ et 2□5.",
    "tr2737_q1": "Les nombres 402, 432, 462 et 492, de sommes de chiffres 6, 9, 12 et 15 ; 432 est aussi divisible par 9.",
    "tr2737_q2": "Les fins 70 à 79 : seules 72 et 76 sont divisibles par 4 ; 576 (somme 18) est aussi divisible par 3.",
    "tr2728_q3": "Tableau : 51 = 3 × 17, 57 = 3 × 19, 91 = 7 × 13 ne sont pas premiers ; 97 est premier.",
    "tr2728_q4": "Les nombres impairs de 1 à 21 : 9, 15 et 21 ne sont pas premiers.",
    "tr2729_q3": "Sept boîtes de 6 : six pleines et une septième avec 2 œufs et 4 places vides.",
    "tr2729_q4": "Division posée de 245 par 12 : quotient 20, reste 5.",
    "tr2729_q5": "Vingt boîtes partagées : 6 boîtes pour chacune des 3 épiceries, 2 boîtes restent à la ferme.",
    "tr2727_q1": "Dix-huit sucettes en 4 sachets de 4 : il en reste 2, quatre sachets identiques sont impossibles.",
    "tr2727_q3": "Diviseurs de 18 et de 30 ; les diviseurs communs 1, 2, 3 et 6 sont en vert.",
    "tr2744_q4": "Diviseurs de 84 et de 126 ; les diviseurs communs 1, 2, 3, 6, 7, 14, 21 et 42 sont en vert.",
    "tr2745_q2": "Horaires des navettes A et B : départs communs à 9 h 26 et 9 h 50.",
    "tr2745_q4": "Neuf départs de la navette A entre 9 h 10 et 10 h 14 : 8 intervalles de 8 minutes.",
    "en2745": "Navette A : départ 9 h 10 puis toutes les 8 min ; navette B : départ 9 h 14 puis toutes les 12 min.",
    "tr2744_q2": "Vingt-quatre minibus : 23 pleins (207 personnes) et un 24e avec 6 personnes et 3 places libres.",
    "en2744": "Un minibus de 9 places pour 213 personnes ; 84 stylos et 126 cahiers à répartir en lots identiques.",
    "tr2744_q7": "Les nombres de 91 à 99 : seul 97 est premier, les autres ont un diviseur.",
    "cours_encadrer": "Droite graduée : 7 × 22 = 154 ≤ 158 < 161 = 7 × 23, reste 4.",
    "cours_multiples9": "Les multiples de 9 sur une droite : 0, 9, 18, 27, 36, 45…",
    "cours_criteres_tableau": "Tableau des critères : 2, 5, 10 le chiffre des unités ; 4 les deux derniers chiffres ; 3, 9 la somme des chiffres.",
    "cours_premiers30": "Les nombres de 1 à 30 : en vert, les dix nombres premiers 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.",
    "cours_guirlandes": "Allumages toutes les 4 s et toutes les 6 s : ensemble à 12 s puis à 24 s.",
    "paquets_cours": "Vingt-trois jetons : 4 paquets de 5 et un reste de 3 ; 23 = 5 × 4 + 3.",
    "division_cours": "Division posée de 158 par 7 avec ses termes : dividende, diviseur, quotient 22, reste 4.",
    "diviseurs_24": "Les rectangles de 24 carreaux : 24 × 1, 12 × 2, 8 × 3, 6 × 4 ; les diviseurs de 24.",
    "crible_50": "Crible d'Ératosthène de 1 à 50 : les 15 nombres premiers sur fond bleu.",
    "lots_cours": "Six lots identiques de 2 billes et 3 cubes, faits avec 12 billes et 18 cubes.",
    "cours_criteres": "Le nombre 1 548 : unités 8, deux derniers chiffres 48, somme des chiffres 18.",
}
