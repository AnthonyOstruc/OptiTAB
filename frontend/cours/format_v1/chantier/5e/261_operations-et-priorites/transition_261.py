# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 261 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) : méthode, étape, schéma, résultat, erreur fréquente à chaque question.
SAUVEGARDE = "avant_transition_20261130"

REMPLACE = [
    (2706, "\n\n4. Calculer $2{,}35 \\div 0{,}25$.", "\n\n[IMAGE:en2706]\n\n4. Calculer $2{,}35 \\div 0{,}25$."),
]
ENONCE = {2723: "en2723", 2707: "en2707"}

ETAPES = {}

ETAPES[2709] = r"""
## Question 1 : $A = 15 + 5 \times 4$

::: methode
La multiplication passe avant l'addition.
:::

::: etape
$A = 15 + 20 = 35$
:::

[IMAGE:tr2709_q1]

::: resultat
$A = 35$
:::

::: attention Erreur fréquente
Calculer $15 + 5 = 20$, puis $20 \times 4 = 80$.
:::

## Question 2 : $B = 40 - 12 \div 4 \times 2$

::: methode
D'abord $\div$ et $\times$, de gauche à droite ; la soustraction en dernier.
:::

::: etape
$12 \div 4 = 3$, puis $3 \times 2 = 6$ ; $B = 40 - 6 = 34$.
:::

[IMAGE:tr2709_q2]

::: resultat
$B = 34$
:::

::: attention Erreur fréquente
Commencer par $40 - 12$ : la soustraction passe en dernier.
:::

## Question 3 : $C = 30 \div 5 \times 3$

::: methode
$\div$ et $\times$ ont la même priorité : de gauche à droite.
:::

::: etape
$C = 6 \times 3 = 18$
:::

[IMAGE:tr2709_q3]

::: resultat
$C = 18$
:::

::: attention Erreur fréquente
Calculer $5 \times 3$ d'abord : c'est l'erreur de Léa (question 6).
:::

## Question 4 : $D = 50 - 20 - 8 + 3$

::: methode
Que des $+$ et des $-$ : de gauche à droite.
:::

::: etape
$D = 30 - 8 + 3 = 22 + 3 = 25$
:::

[IMAGE:tr2709_q4]

::: resultat
$D = 25$
:::

::: attention Erreur fréquente
Calculer $8 + 3 = 11$ d'abord : on trouverait $19$.
:::

## Question 5 : L'arbre de calcul de $E$

::: methode
On complète l'arbre du bas vers le haut.
:::

::: etape
$7 \times 8 = 56$ et $6 \times 9 = 54$ ; puis $56 - 54 = 2$ et $2 + 4 = 6$.
:::

[IMAGE_2]

::: resultat
$E = 6$. L'opération du sommet est une addition : $E$ est une **somme**.
:::

::: attention Erreur fréquente
Calculer $54 + 4$ avant la soustraction : à priorité égale, on va de gauche à droite.
:::

## Question 6 : L'erreur de Léa

::: methode
On cherche le calcul qui donne $2$.
:::

::: etape
Léa a fait $5 \times 3 = 15$, puis $30 \div 15 = 2$ : elle a calculé $30 \div (5 \times 3)$.
:::

[IMAGE:tr2709_q6]

::: resultat
Léa a fait la multiplication avant la division. De gauche à droite : $C = 18$.
:::

::: attention Erreur fréquente
Croire que $\times$ passe avant $\div$ : elles ont la même priorité.
:::

::: retenir
À priorité égale ($\times$ et $\div$, ou $+$ et $-$), on calcule **de gauche à droite**.
:::
"""

ETAPES[2710] = r"""
## Question 1 : $A = 3 \times (8 + 2)$ et $B = 3 \times 8 + 2$

::: methode
Les parenthèses d'abord ; sans parenthèses, $\times$ avant $+$.
:::

::: etape
$A = 3 \times 10 = 30$ et $B = 24 + 2 = 26$.
:::

[IMAGE:tr2710_q1]

::: resultat
$A = 30$ et $B = 26$ : avec les mêmes nombres, les parenthèses changent le résultat.
:::

::: attention Erreur fréquente
Écrire $3 \times (8 + 2) = 24 + 2$ : le $3$ multiplie **toute** la parenthèse.
:::

## Question 2 : $C = (25 - 5) \div (6 - 2)$

::: methode
On calcule chaque parenthèse, puis on divise.
:::

::: etape
$C = 20 \div 4 = 5$
:::

[IMAGE:tr2710_q2]

::: resultat
$C = 5$
:::

::: attention Erreur fréquente
Calculer $5 \div 6$ au milieu : chaque parenthèse se calcule d'abord.
:::

## Question 3 : $D = 2 \times \left[15 - (4 + 3)\right]$

::: methode
La parenthèse la plus intérieure, puis le crochet.
:::

::: etape
$D = 2 \times \left[15 - 7\right] = 2 \times 8 = 16$
:::

[IMAGE:tr2710_q3]

::: resultat
$D = 16$
:::

::: attention Erreur fréquente
Commencer par $2 \times 15$ : le crochet passe avant la multiplication.
:::

## Question 4 : $E = \left[(9 - 3) \times 4 + 6\right] \div 5$

::: methode
Dans le crochet : la parenthèse, puis $\times$, puis $+$ ; ensuite $\div 5$.
:::

::: etape
$E = \left[24 + 6\right] \div 5 = 30 \div 5 = 6$
:::

[IMAGE:tr2710_q4]

::: resultat
$E = 6$
:::

::: attention Erreur fréquente
Calculer $4 + 6$ dans le crochet : la multiplication $6 \times 4$ passe avant.
:::

## Question 5 : De l'arbre à l'expression

::: methode
On lit l'arbre du bas vers le haut ; une opération faite **avant** une opération prioritaire va entre parenthèses.
:::

::: etape
$2 \times 3$, puis $20 - 2 \times 3$, puis on divise **toute** la différence par $7$ : $14 \div 7 = 2$.
:::

[IMAGE_2]

::: resultat
$(20 - 2 \times 3) \div 7 = 2$
:::

::: attention Erreur fréquente
Oublier les parenthèses : $20 - 2 \times 3 \div 7$ ne divise que le produit.
:::

## Question 6 : Placer des parenthèses

::: methode
Sans parenthèses, $4 + 30 - 2 = 32$ : on choisit l'opération à faire en premier.
:::

::: etape
a) $10 \times 5 - 2 = 48$ ; b) $10 \times 3 = 30$.
:::

[IMAGE:tr2710_q6a]

[IMAGE:tr2710_q6b]

::: resultat
a) $(4 + 6) \times 5 - 2 = 48$ ; b) $(4 + 6) \times (5 - 2) = 30$.
:::

::: attention Erreur fréquente
Placer des parenthèses sans recalculer : on vérifie toujours le résultat.
:::

::: retenir
Les parenthèses imposent l'ordre des calculs ; avec plusieurs niveaux, des crochets, et on commence par l'intérieur.
:::
"""

ETAPES[2716] = r"""
## Question 1 : Le bon mot

::: methode
Addition : termes, somme. Soustraction : termes, différence. Multiplication : facteurs, produit. Division : quotient.
:::

::: etape
$45 - 18 = 27$ et $36 \div 4 = 9$.
:::

::: resultat
a) termes, somme ; b) facteurs, produit ; c) différence ; d) quotient.
:::

::: attention Erreur fréquente
Dire « termes » dans une multiplication : ce sont des **facteurs**.
:::

## Question 2 : La nature d'une expression

::: methode
La nature est donnée par la **dernière** opération effectuée.
:::

::: etape
$F = 5 + 18$ ; $G = 8 \times 6$ ; $H = 40 - 5$ ; $K = 20 \div 4$.
:::

[IMAGE:tr2716_q2a]

[IMAGE:tr2716_q2b]

::: resultat
$F = 23$ (somme) ; $G = 48$ (produit) ; $H = 35$ (différence) ; $K = 5$ (quotient).
:::

::: attention Erreur fréquente
Prendre l'opération écrite en premier : $F$ n'est pas un produit.
:::

## Question 3 : De la phrase au calcul

::: methode
Le premier mot donne la dernière opération ; un morceau à calculer d'abord va entre parenthèses.
:::

::: etape
c) $100 - 9 = 91$ ; d) $36 \div 4 = 9$.
:::

[IMAGE:tr2716_q3]

::: resultat
a) $6 \times (4 + 5) = 54$ ; b) $6 + 4 \times 5 = 26$ ; c) $100 - 36 \div 4 = 91$ ; d) $(50 - 14) \div 4 = 9$.
:::

::: attention Erreur fréquente
Écrire $6 \times 4 + 5$ pour a) : sans parenthèses, on ne multiplie que $4$.
:::

## Question 4 : Du calcul à la phrase

::: methode
La dernière opération donne le premier mot ; on nomme ensuite ses deux morceaux.
:::

::: etape
$L$ finit par une multiplication, $M$ par une addition.
:::

[IMAGE:tr2716_q4]

::: resultat
$L$ est le produit de $3$ par la différence de $12$ et de $7$ ($L = 15$). $M$ est la somme du quotient de $20$ par $4$ et de $6$ ($M = 11$).
:::

::: attention Erreur fréquente
Dire « la différence de $3$ fois $12$ et de $7$ » : ce serait $3 \times 12 - 7$.
:::

## Question 5 : L'affirmation de Tom

::: methode
On cherche la dernière opération de $8 + 2 \times 5$.
:::

::: etape
$2 \times 5 = 10$, puis $8 + 10 = 18$ : c'est une **somme**. La phrase de Tom donne $(8 + 2) \times 5 = 50$.
:::

[IMAGE_1]

::: resultat
Tom a tort : $8 + 2 \times 5$ est la somme de $8$ et du produit de $2$ par $5$ ; elle vaut $18$, et non $50$.
:::

::: attention Erreur fréquente
Lire l'expression dans l'ordre de l'écriture, sans tenir compte des priorités.
:::

::: retenir
Une expression porte le nom de sa **dernière** opération : somme, différence, produit ou quotient.
:::
"""

ETAPES[2717] = r"""
## Question 1 : Regrouper les nombres

::: methode
On change l'ordre pour regrouper les nombres qui donnent un résultat rond.
:::

::: etape
a) $100 \times 17$ ; b) $(37 + 63) + (48 + 52) = 100 + 100$ ; c) $10 \times 13$.
:::

::: resultat
a) $1\,700$ ; b) $200$ ; c) $130$.
:::

::: attention Erreur fréquente
Regrouper ainsi dans une soustraction : $10 - 3 - 2$ n'est pas $10 - (3 - 2)$.
:::

## Question 2 : L'aire du rectangle

::: methode
L'aire du grand rectangle, puis celle des deux parties.
:::

::: etape
$8 \times 105$, ou $8 \times 100 + 8 \times 5 = 800 + 40$.
:::

[IMAGE_2]

::: resultat
$8 \times 105 = 8 \times 100 + 8 \times 5 = 840$.
:::

::: attention Erreur fréquente
Oublier de multiplier le $5$ : $8 \times 100 + 5 = 805$ est faux.
:::

## Question 3 : La distributivité

::: methode
$k \times (a + b) = k \times a + k \times b$, et de même avec $-$.
:::

::: etape
a) $2\,300 + 23$ ; b) $3\,400 - 34$ ; c) $15 \times (10 + 2) = 150 + 30$.
:::

[IMAGE:tr2717_q3]

::: resultat
a) $2\,323$ ; b) $3\,366$ ; c) $180$.
:::

::: attention Erreur fréquente
Écrire $23 \times 101 = 2\,300 + 1$ : on ajoute $23 \times 1$.
:::

## Question 4 : Le facteur commun

::: methode
Dans l'autre sens : $k \times a + k \times b = k \times (a + b)$.
:::

::: etape
a) $37 \times (8 + 2) = 37 \times 10$ ; b) $4{,}7 \times (13 - 3) = 4{,}7 \times 10$.
:::

[IMAGE:tr2717_q4]

::: resultat
a) $370$ ; b) $47$.
:::

::: attention Erreur fréquente
Écrire $37 \times 8 + 2$ : le $37$ multiplie toute la somme $8 + 2$.
:::

## Question 5 : Multiplier par $0{,}5$ et par $0{,}25$

::: methode
$\times 0{,}5$, c'est $\div 2$ ; $\times 0{,}25$, c'est $\div 4$.
:::

::: etape
$18 \div 2 = 9$ et $46 \div 4 = 11{,}5$ ; contrôle : $11{,}5 \times 4 = 46$.
:::

::: resultat
$18 \times 0{,}5 = 9$ et $46 \times 0{,}25 = 11{,}5$.
:::

::: attention Erreur fréquente
Croire qu'une multiplication agrandit toujours : par $0{,}5$, on obtient moins.
:::

## Question 6 : L'erreur d'Inès

::: methode
Le facteur multiplie **chaque** terme de $(100 - 1)$.
:::

::: etape
$46 \times (100 - 1) = 4\,600 - 46$ : Inès a retiré $1$ au lieu de $46$.
:::

[IMAGE_3]

::: resultat
$46 \times 99 = 4\,554$ (et non $4\,599$).
:::

::: attention Erreur fréquente
Écrire $46 \times 100 - 1$ sans parenthèses : on ne retire que $1$.
:::

::: retenir
La distributivité rend un calcul rond : $k \times 101 = k \times 100 + k$ et $k \times 99 = k \times 100 - k$.
:::
"""

ETAPES[2706] = r"""
## Question 1 : Pourquoi $8{,}4 \div 0{,}7 = 84 \div 7$ ?

::: methode
Un quotient ne change pas si l'on multiplie les deux nombres par un même nombre non nul.
:::

::: etape
Par $10$ : $84$ et $7$. Et $84 \div 7 = 12$, car $7 \times 12 = 84$.
:::

::: resultat
$8{,}4 \div 0{,}7 = 84 \div 7 = 12$
:::

::: attention Erreur fréquente
Multiplier seulement le diviseur : $8{,}4 \div 7 = 1{,}2$ n'est pas le bon quotient.
:::

## Question 2 : Poser $9{,}12 \div 2{,}4$

::: methode
On rend le diviseur entier, puis on pose ; la virgule s'écrit au quotient quand on abaisse le premier chiffre après la virgule.
:::

::: etape
$91{,}2 \div 24$ ; contrôle : $3{,}8 \times 2{,}4 = 9{,}12$.
:::

[IMAGE_1]

::: resultat
$9{,}12 \div 2{,}4 = 3{,}8$
:::

::: attention Erreur fréquente
Oublier la virgule au quotient : on écrirait $38$.
:::

## Question 3 : $5{,}4 \div 0{,}45$

::: methode
Deux chiffres après la virgule : on multiplie les deux nombres par $100$.
:::

::: etape
$540 \div 45 = 12$, car $45 \times 12 = 540$.
:::

::: resultat
$5{,}4 \div 0{,}45 = 12$
:::

::: attention Erreur fréquente
Écrire $5{,}4 \times 100 = 54$ : c'est $540$.
:::

## Question 4 : $2{,}35 \div 0{,}25$

::: methode
On multiplie les deux nombres par $100$, puis on pose la division.
:::

::: etape
$235 \div 25$ : $9 \times 25 = 225$, reste $10$ ; on abaisse un $0$ : $100 \div 25 = 4$.
:::

[IMAGE:tr2706_q4]

::: resultat
$2{,}35 \div 0{,}25 = 9{,}4$
:::

::: attention Erreur fréquente
S'arrêter au reste $10$ : on continue après la virgule.
:::

## Question 5 : Les bouteilles pleines

::: methode
$9{,}4$ n'est pas entier : seules $9$ bouteilles sont pleines.
:::

::: etape
$9 \times 0{,}25 = 2{,}25$ L, et $2{,}35 - 2{,}25 = 0{,}1$ L.
:::

[IMAGE_2]

::: resultat
On remplit entièrement $9$ bouteilles ; il reste $0{,}1$ L de jus.
:::

::: attention Erreur fréquente
Croire qu'il reste $0{,}4$ L : c'est $0{,}4$ bouteille, soit $0{,}1$ L.
:::

## Question 6 : Emporter tout le jus

::: methode
Le reste demande une bouteille de plus.
:::

::: etape
$9$ bouteilles pleines et $1$ pour les $0{,}1$ L.
:::

::: resultat
Il faut $10$ bouteilles.
:::

::: attention Erreur fréquente
Répondre $9$ : le reste de jus doit aussi être emporté.
:::

::: retenir
On interprète le quotient : $9{,}4$ donne $9$ bouteilles **pleines**, mais $10$ bouteilles **nécessaires**.
:::
"""

ETAPES[2714] = r"""
## Question 1 : Choisir grâce à un ordre de grandeur

::: methode
On remplace chaque nombre par un nombre rond proche, en respectant les priorités.
:::

::: etape
a) $50 \times 3 = 150$ ; b) $800 \div 4 = 200$ ; c) $20 + 1 \times 100 = 120$.
:::

::: resultat
a) $154{,}07$ ; b) $210$ ; c) $119{,}76$.
:::

::: attention Erreur fréquente
Choisir $2\,119{,}56$ en c) : c'est $(19{,}8 + 0{,}98) \times 102$, sans les priorités.
:::

## Question 2 : Les achats de Nora

::: methode
On estime avec des nombres ronds, puis on calcule exactement.
:::

::: etape
$3 \times 5 + 2 \times 12 = 39$ ; exact : $14{,}85 + 24{,}2 = 39{,}05$.
:::

::: resultat
Nora dépense $39{,}05$ €, ce qui est cohérent avec l'estimation de $39$ €.
:::

::: attention Erreur fréquente
Additionner $4{,}95 + 12{,}10$ : on oublie les quantités $3$ et $2$.
:::

## Question 3 : La saisie de Hugo

::: methode
La calculatrice respecte les priorités : elle divise avant d'additionner.
:::

::: etape
Elle a calculé $36 + 6 + 2 = 44$ ; il faut $60 \div 6 = 10$.
:::

[IMAGE_2]

::: resultat
Il faut taper $(36 + 24) \div (4 + 2)$ ; le résultat est $10$.
:::

::: attention Erreur fréquente
Ne mettre que la première parenthèse : $(36 + 24) \div 4 + 2 = 17$.
:::

## Question 4 : Un trait de fraction

::: methode
Le trait de fraction regroupe le haut et le bas : chacun va entre parenthèses.
:::

::: etape
$12{,}6 + 5{,}4 = 18$ et $3 \times 1{,}5 = 4{,}5$ ; $18 \div 4{,}5 = 4$.
:::

[IMAGE:tr2714_q4]

::: resultat
On tape $(12{,}6 + 5{,}4) \div (3 \times 1{,}5)$ et on obtient $4$.
:::

::: attention Erreur fréquente
Oublier les parenthèses du bas : on divise par $3$, puis on multiplie par $1{,}5$.
:::

## Question 5 : Le calcul de Maëlle

::: methode
On compare le résultat à un ordre de grandeur.
:::

::: etape
$8 \times 5 = 40$ : $395{,}2$ est $10$ fois trop grand. $76 \times 52 = 3\,952$, avec $2$ chiffres après la virgule.
:::

[IMAGE:tr2714_q5]

::: resultat
$7{,}6 \times 5{,}2 = 39{,}52$, proche de l'estimation $40$.
:::

::: attention Erreur fréquente
Mal compter les chiffres après la virgule : il y en a $1 + 1 = 2$.
:::

::: retenir
On compare toujours un résultat, même de la calculatrice, à un ordre de grandeur.
:::
"""

ETAPES[2705] = r"""
## Question 1 : Le nombre de carnets

::: methode
Les carnets d'un atelier, fois le nombre d'ateliers.
:::

::: etape
$4 \times (3 + 2) = 4 \times 5 = 20$
:::

::: resultat
Il faut $20$ carnets en tout.
:::

::: attention Erreur fréquente
Calculer $4 \times 3 + 2 = 14$ : les carnets verts sont aussi dans chaque atelier.
:::

## Question 2 : Le matériel d'un atelier

::: methode
Les $5$ carnets, plus la boîte de feutres.
:::

::: etape
$(3 + 2) \times 2{,}5 + 4{,}6 = 12{,}5 + 4{,}6 = 17{,}1$
:::

::: resultat
Le matériel d'un atelier coûte $17{,}10$ €.
:::

::: attention Erreur fréquente
Écrire $(3 + 2) \times (2{,}5 + 4{,}6)$ : on paierait des feutres pour chaque carnet.
:::

## Question 3 : Une seule expression

::: methode
Ce qui se répète va dans un crochet multiplié par $4$ ; la livraison s'ajoute une fois.
:::

::: etape
$4 \times \left[(3 + 2) \times 2{,}5 + 4{,}6\right] + 6 = 68{,}4 + 6 = 74{,}4$
:::

[IMAGE_2]

::: resultat
La commande coûte $74{,}40$ €.
:::

::: attention Erreur fréquente
Mettre la livraison dans le crochet : on la paierait $4$ fois.
:::

## Question 4 : Un ordre de grandeur

::: methode
On arrondit chaque partie à un nombre simple.
:::

::: etape
Carnets $20 \times 2{,}5 = 50$ ; feutres $4 \times 5 = 20$ ; livraison $6$.
:::

::: resultat
Environ $50 + 20 + 6 = 76$ € : le résultat $74{,}40$ € est cohérent.
:::

::: attention Erreur fréquente
Oublier la livraison dans l'estimation.
:::

## Question 5 : Le calcul de l'élève

::: methode
On calcule sa proposition, puis on compare.
:::

::: etape
$50 + 4{,}6 + 6 = 60{,}6$ ; écart : $74{,}4 - 60{,}6 = 13{,}8 = 3 \times 4{,}6$.
:::

::: resultat
L'élève a compté une seule boîte de feutres ; il sous-estime la dépense de $13{,}80$ €.
:::

::: attention Erreur fréquente
Tout ce qui est fourni **à chaque atelier** se multiplie par $4$ ; seule la livraison compte une fois.
:::

## Question 6 : Un cinquième atelier ?

::: methode
On ajoute un atelier, sans nouvelle livraison, puis on compare au budget.
:::

::: etape
$74{,}4 + 17{,}1 = 91{,}5$ et $91{,}5 - 80 = 11{,}5$.
:::

[IMAGE:tr2705_q6]

::: resultat
Non : un cinquième atelier porterait la dépense à $91{,}50$ €, soit $11{,}50$ € de plus que le budget.
:::

::: attention Erreur fréquente
Recompter la livraison : elle est déjà payée.
:::

::: retenir
Ce qui se répète se multiplie ; ce qui ne compte qu'une fois s'ajoute une fois.
:::
"""

ETAPES[2723] = r"""
## Question 1 : Pour $18$ personnes

::: methode
Prix $=$ forfait $+$ nombre de personnes $\times$ prix par personne.
:::

::: etape
A : $28 + 63 = 91$ ; B : $15 + 75{,}6 = 90{,}6$.
:::

::: resultat
Pour $18$ personnes, le tarif B est le moins cher, de $0{,}40$ €.
:::

::: attention Erreur fréquente
Calculer $(28 + 18) \times 3{,}5$ : le forfait ne se multiplie pas.
:::

## Question 2 : Pour $20$ personnes

::: methode
Même calcul avec $20$ personnes.
:::

::: etape
A : $28 + 70 = 98$ ; B : $15 + 84 = 99$.
:::

::: resultat
Pour $20$ personnes, c'est le tarif A le moins cher, de $1$ €.
:::

::: attention Erreur fréquente
Croire que le tarif le moins cher pour $18$ l'est toujours : on recalcule.
:::

## Question 3 : Le tableau

::: methode
Même calcul pour $17$ et $19$ personnes.
:::

::: etape
$17$ : $28 + 59{,}5$ et $15 + 71{,}4$ ; $19$ : $28 + 66{,}5$ et $15 + 79{,}8$.
:::

[IMAGE:tr2723_q3]

::: resultat
$17$ : $87{,}50$ et $86{,}40$ ; $18$ : $91$ et $90{,}60$ ; $19$ : $94{,}50$ et $94{,}80$ ; $20$ : $98$ et $99$.
:::

::: attention Erreur fréquente
Recopier sans comparer : le tarif le moins cher change entre $18$ et $19$.
:::

## Question 4 : À partir de combien de personnes ?

::: methode
On compare l'économie du forfait B ($13$ €) à son surcoût par personne ($0{,}70$ €).
:::

::: etape
$18 \times 0{,}7 = 12{,}6 < 13$ : B reste moins cher ; $19 \times 0{,}7 = 13{,}3 > 13$ : A devient moins cher.
:::

[IMAGE:tr2723_q4]

::: resultat
Le tarif A est le moins cher à partir de $19$ personnes (le tableau le confirme : $94{,}50 < 94{,}80$).
:::

::: attention Erreur fréquente
Répondre $18$ : pour $18$ personnes, B est encore moins cher.
:::

## Question 5 : Avec $95$ €

::: methode
On retire le forfait, puis on compte les personnes à $3{,}50$ €.
:::

::: etape
$95 - 28 = 67$ ; $19 \times 3{,}5 = 66{,}5 \leqslant 67$, mais $20 \times 3{,}5 = 70 > 67$.
:::

::: resultat
$19$ personnes au maximum peuvent partir (pour $94{,}50$ €) ; une vingtième ferait dépasser le budget.
:::

::: attention Erreur fréquente
Diviser $95$ par $3{,}5$ sans retirer le forfait : le prix n'est pas proportionnel.
:::

::: retenir
Avec un forfait, le prix n'est pas proportionnel au nombre de personnes : on compare au cas par cas.
:::
"""

ETAPES[2724] = r"""
## Question 1 : Le prix d'une boîte

::: methode
$1{,}75 = 1 + 0{,}75$ : on utilise la distributivité.
:::

::: etape
$6 \times 1{,}75 = 6 + 6 \times 0{,}75 = 6 + 4{,}5 = 10{,}5$
:::

::: resultat
Une boîte coûte $10{,}50$ €.
:::

::: attention Erreur fréquente
Écrire $6 \times 1 + 0{,}75 = 6{,}75$ : le $6$ multiplie aussi $0{,}75$.
:::

## Question 2 : Le montant à payer

::: methode
Le prix des cahiers se répète ; la remise et la livraison ne comptent qu'une fois.
:::

::: etape
$4 \times 6 \times 1{,}75 - 3 + 5 = 42 - 3 + 5 = 44$ ; estimation : $24 \times 2 - 3 + 5 = 50$.
:::

::: resultat
L'association doit payer $44$ €.
:::

::: attention Erreur fréquente
Calculer $3 + 5$ d'abord : $42 - 8 = 34$ est faux, on va de gauche à droite.
:::

## Question 3 : L'arbre de calcul

::: methode
On complète du bas vers le haut, dans l'ordre des calculs.
:::

::: etape
$4 \times 6 = 24$ ; $24 \times 1{,}75 = 42$ ; $42 - 3 = 39$ ; $39 + 5 = 44$.
:::

[IMAGE_2]

::: resultat
Cases de bas en haut : $24$ ; $42$ ; $39$ ; $44$.
:::

::: attention Erreur fréquente
Commencer par le sommet : on part toujours des nombres, en bas.
:::

## Question 4 : La facture du vendeur

::: methode
On refait son calcul, puis on regarde où est la remise.
:::

::: etape
$4 \times 7{,}5 + 5 = 35$ : la remise est retirée $4$ fois, $12$ € au lieu de $3$ €.
:::

[IMAGE:tr2724_q4]

::: resultat
La facture est fausse car la remise globale a été comptée $4$ fois. Elle est trop basse de $9$ €.
:::

::: attention Erreur fréquente
Mettre une remise globale dans une parenthèse multipliée par le nombre de boîtes.
:::

## Question 5 : Une cinquième boîte ?

::: methode
Même expression avec $5$ boîtes, puis on compare à $50$ €.
:::

::: etape
$5 \times 6 \times 1{,}75 - 3 + 5 = 52{,}5 - 3 + 5 = 54{,}5$
:::

::: resultat
$54{,}5 > 50$ : il manquerait $4{,}50$ €. L'association ne peut pas commander une cinquième boîte.
:::

::: attention Erreur fréquente
Retirer la remise ou ajouter la livraison une fois par boîte : elles ne comptent qu'une fois.
:::

## Question 6 : Le prix maximal d'un cahier

::: methode
On remonte les calculs : le prix des $30$ cahiers, puis d'un cahier.
:::

::: etape
Cahiers : au plus $50 - 5 + 3 = 48$ € ; $48 \div 30 = 1{,}6$.
:::

::: resultat
Un cahier devrait coûter au plus $1{,}60$ €.
:::

::: attention Erreur fréquente
Diviser $50$ par $30$ : on enlève d'abord la livraison et on rajoute la remise.
:::

::: retenir
Une remise ou des frais **globaux** se placent une seule fois, hors des parenthèses multipliées.
:::
"""

ETAPES[2707] = r"""
## Question 1 : Le nombre de participants

::: methode
Les élèves des trois classes, puis les adultes.
:::

::: etape
$2 \times 26 + 24 = 76$ élèves ; $76 + 6 = 82$ personnes.
:::

::: resultat
$76$ élèves participent ; avec les adultes, cela fait $82$ personnes.
:::

::: attention Erreur fréquente
Compter $26 + 24 = 50$ : il y a **deux** classes de $26$.
:::

## Question 2 : Le prix des entrées

::: methode
Ordre de grandeur avec $80$ élèves, puis calcul exact par distributivité.
:::

::: etape
$80 \times 12{,}5 = 1\,000$ ; exact : $912 + 38 = 950$.
:::

::: resultat
Les entrées coûtent $950$ €, ce qui est cohérent avec l'ordre de grandeur.
:::

::: attention Erreur fréquente
Multiplier par $82$ : l'entrée est gratuite pour les adultes.
:::

## Question 3 : Le coût total

::: methode
Le car une fois ; les entrées pour $76$ élèves, les repas pour $82$ personnes.
:::

::: etape
Repas : $82 \times 6{,}5 = 533$ ; $420 + 950 + 533 = 1\,903$.
:::

::: resultat
La sortie coûte $1\,903$ €.
:::

::: attention Erreur fréquente
Multiplier le car par le nombre d'élèves : $420$ € est le prix pour tout le groupe.
:::

## Question 4 : Traduire un calcul

::: methode
On cherche la dernière opération.
:::

::: etape
Deux multiplications, puis une addition : une **somme** de deux produits, $950 + 533 = 1\,483$.
:::

::: resultat
C'est la somme du produit de $76$ par $12{,}5$ et du produit de $82$ par $6{,}5$ : le prix des entrées et des repas, sans le car ($1\,483$ €).
:::

::: attention Erreur fréquente
Dire « un produit » parce que l'expression commence par un produit.
:::

## Question 5 : La part de chaque élève

::: methode
On retire la part du foyer, puis on partage : la différence va entre parenthèses.
:::

::: etape
$(1\,903 - 725) \div 76 = 1\,178 \div 76 = 15{,}5$
:::

[IMAGE_1]

::: resultat
Chaque élève paie $15{,}50$ €.
:::

::: attention Erreur fréquente
Diviser $1\,903$ par $76$ sans retirer les $725$ € : environ $25$ €, trop cher.
:::

## Question 6 : La saisie de Zoé

::: methode
La calculatrice divise avant de soustraire.
:::

::: etape
Elle ne divise que $725$ par $76$ : elle affiche environ $1\,893$, absurde pour un élève.
:::

[IMAGE:tr2707_q6]

::: resultat
Il faut mettre entre parenthèses tout ce qui précède la division par $76$ ; on obtient bien $15{,}50$ € par élève.
:::

::: attention Erreur fréquente
Recopier le résultat sans réfléchir : la part d'un élève ne peut pas dépasser le coût total.
:::

::: retenir
Un ordre de grandeur repère tout de suite un résultat absurde.
:::
"""

ALT = {
    "tr2709_q1": "Arbre de calcul de 15 + 5 × 4 : 5 × 4 = 20, puis 15 + 20 = 35.",
    "tr2709_q2": "Arbre de calcul de 40 − 12 ÷ 4 × 2 : 12 ÷ 4 = 3, 3 × 2 = 6, puis 40 − 6 = 34.",
    "tr2709_q3": "Arbre de calcul de 30 ÷ 5 × 3 de gauche à droite : 30 ÷ 5 = 6, puis 6 × 3 = 18.",
    "tr2709_q4": "Arbre de calcul de 50 − 20 − 8 + 3 de gauche à droite : 30, puis 22, puis 25.",
    "tr2709_q6": "Deux arbres : 30 ÷ 5 × 3 = 18 (juste) et le calcul de Léa 30 ÷ (5 × 3) = 2 (faux).",
    "tr2710_q1": "Arbres de 3 × (8 + 2) = 30, un produit, et de 3 × 8 + 2 = 26, une somme.",
    "tr2710_q2": "Arbre de (25 − 5) ÷ (6 − 2) : 20 et 4, puis 20 ÷ 4 = 5.",
    "tr2710_q3": "Arbre de 2 × [15 − (4 + 3)] : 7, puis 8, puis 16.",
    "tr2710_q4": "Arbre de [(9 − 3) × 4 + 6] ÷ 5 : 6, 24, 30, puis 6.",
    "tr2710_q6a": "Arbre de (4 + 6) × 5 − 2 : 10, 50, puis 48.",
    "tr2710_q6b": "Arbre de (4 + 6) × (5 − 2) : 10 et 3, puis 30.",
    "tr2716_q2a": "Arbres de F = 5 + 3 × 6 = 23, une somme, et de G = (5 + 3) × 6 = 48, un produit.",
    "tr2716_q2b": "Arbres de H = 40 − 20 ÷ 4 = 35, une différence, et de K = (40 − 20) ÷ 4 = 5, un quotient.",
    "tr2716_q3": "Arbres de 6 × (4 + 5) = 54, un produit, et de 6 + 4 × 5 = 26, une somme.",
    "tr2716_q4": "Arbres de L = 3 × (12 − 7) = 15, un produit, et de M = 20 ÷ 4 + 6 = 11, une somme.",
    "tr2717_q3": "Rectangle 23 sur 100 + 1 : aires 2 300 et 23, aire totale 2 323.",
    "tr2717_q4": "Rectangle 37 sur 8 + 2 : aires 296 et 74, aire totale 370 = 37 × 10.",
    "en2706": "Un pichet de 2,35 L de jus que l'on verse dans des bouteilles de 0,25 L.",
    "tr2706_q4": "Division posée de 235,0 par 25 : quotient 9,4, reste 0.",
    "tr2714_q4": "Écrans de calculatrice : (12,6+5,4)÷(3×1,5) donne 4 ; sans parenthèses en bas, on obtient 9.",
    "tr2714_q5": "Droite graduée de 0 à 400 : 39,52 est proche de l'estimation 40, 395,2 est dix fois trop grand.",
    "tr2705_q6": "Barres : 4 ateliers, la livraison et un 5e atelier font 91,50 €, soit 11,50 € de plus que le budget de 80 €.",
    "en2723": "Tarif A : forfait de 28 € puis 3,50 € par personne ; tarif B : forfait de 15 € puis 4,20 € par personne.",
    "tr2723_q3": "Tableau des prix pour 17 à 20 personnes ; B moins cher jusqu'à 18, A moins cher à partir de 19.",
    "tr2723_q4": "Barres : 18 × 0,70 = 12,6 reste sous l'écart des forfaits de 13 €, 19 × 0,70 = 13,3 le dépasse.",
    "tr2724_q4": "Arbre du calcul du vendeur 4 × (6 × 1,75 − 3) + 5 = 35 : la remise est retirée quatre fois.",
    "en2707": "Les participants : deux classes de 26 élèves, une classe de 24 élèves et 6 adultes.",
    "tr2707_q6": "Écrans : la saisie de Zoé donne environ 1 893 ; avec les parenthèses, on obtient 15,5.",
    "cours_vocabulaire": "Tableau du vocabulaire : somme et termes, différence, produit et facteurs, quotient, dividende et diviseur.",
    "cours_nature": "Arbres de 9 + 5 × 3 = 24, une somme, et de (9 + 5) × 3 = 42, un produit.",
    "cours_gauche_droite": "Arbres de 24 ÷ 3 × 2 = 16, calculé de gauche à droite, et d'un autre calcul 24 ÷ (3 × 2) = 4.",
    "cours_crochets": "Arbre de 50 − [4 × (7 − 2) + 3] : 5, 20, 23, puis 27.",
    "cours_calculatrice": "Écran de calculatrice : (45+27)÷(3,5+2,5) donne 12.",
    "cours_aire": "Rectangle 7 sur 100 + 2 : aires 700 et 14, aire totale 714.",
    "priorites": "Les trois étapes des priorités : parenthèses et crochets (l'intérieur d'abord), puis × et ÷ de gauche à droite, puis + et − de gauche à droite.",
    "cours_arbre": "Arbre de calcul de 2 × (9 − 4) + 6 : 9 − 4 = 5, puis 2 × 5 = 10, puis 10 + 6 = 16 au sommet.",
    "cours_division": "Division posée de 75,6 par 6 : quotient 12,6, reste 0.",
    "cours_probleme": "Barres de la commande de cinéma : trois places à 9,50 €, quatre à 6 € et 2 € de frais ; total 54,50 €.",
    "cours_priorites_etapes": "Calcul de 18 − 6 ÷ 3 + 2 × 4 : d'abord 6 ÷ 3 = 2 et 2 × 4 = 8, puis 18 − 2 = 16, enfin 16 + 8 = 24.",
}
