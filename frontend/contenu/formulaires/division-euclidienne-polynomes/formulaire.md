---
{
  "slug": "division-euclidienne-polynomes",
  "titre": "Division euclidienne de polynômes : méthode et exemples",
  "titreCourt": "Division de polynômes",
  "titreSeo": "Division euclidienne de polynômes : méthode, exemple, calculateur",
  "description": "Division euclidienne de polynômes réels et complexes : théorème A = BQ + R, division posée pas à pas, schéma de Horner, reste par X − a et calculateur.",
  "chapo": "Diviser un polynôme A par un polynôme B non nul, c’est trouver l’unique couple (Q, R) tel que A = BQ + R, avec un reste R de degré strictement inférieur à celui de B. On pose la division comme pour les nombres entiers ; la méthode est la même avec des coefficients réels ou complexes, et le reste de la division par X − a vaut A(a).",
  "resume": "Théorème, division posée, Horner, cas complexe",
  "vignette": "division_posee",
  "theme": "Algèbre",
  "niveaux": ["Lycée", "Supérieur"],
  "ordre": 26.5,
  "publie": "2026-12-07",
  "modifie": "2026-12-07",
  "outil": "division-polynomes",
  "motsCles": ["division euclidienne polynôme", "division euclidienne de polynômes", "division polynomiale", "division de polynômes exemple", "poser une division de polynômes", "division euclidienne polynôme complexe", "division euclidienne dans C[X]", "reste de la division euclidienne", "reste de la division par X − a", "schéma de Horner", "calculateur division de polynômes", "quotient et reste d’un polynôme"],
  "liees": ["formulaires/division-euclidienne", "formulaires/nombres-complexes", "formulaires/second-degre", "formulaires/factorisation"],
  "figures": [
    {"nom": "vocabulaire", "alt": "Division euclidienne de polynômes : A = B × Q + R, avec A le dividende, B le diviseur non nul, Q le quotient et R le reste, et la condition deg R < deg B."},
    {"nom": "division_posee", "alt": "Division posée de 2X⁴ + 3X³ − X² + 4X − 5 par X² + X − 2 en trois étapes : quotient 2X² + X + 2 et reste 4X − 1."},
    {"nom": "horner", "alt": "Schéma de Horner pour diviser z³ − 3z² + 4z − 2 par z − 1 : coefficients 1, −3, 4, −2 ; dernière ligne 1, −2, 2 et reste 0, donc Q(z) = z² − 2z + 2."},
    {"nom": "racines_plan_complexe", "alt": "Les trois racines de z³ − 3z² + 4z − 2 dans le plan complexe : z1 = 1 sur l’axe des réels, z2 = 1 + i et z3 = 1 − i symétriques par rapport à cet axe."},
    {"nom": "division_posee_complexe", "alt": "Division posée à coefficients complexes de X³ + 2iX² − X + 3 par X² + iX + 1 : quotient X + i et reste −X + 3 − i."},
    {"nom": "reste_graphique", "alt": "Courbe de y = x⁴ et droite y = 15x − 14, qui se coupent aux points (1 ; 1) et (2 ; 16) : 15X − 14 est le reste de X⁴ divisé par (X − 1)(X − 2)."}
  ],
  "chapitresLies": ["terminale/nombres-complexes", "premiere/equations-fonctions-polynomes-du-second-degre"],
  "faq": [
    ["Comment faire une division euclidienne de polynômes ?", "On divise le terme de plus haut degré de A par celui de B, on écrit le résultat au quotient, puis on retranche ce terme multiplié par B. On recommence avec le nouveau reste tant que son degré est supérieur ou égal à celui de B. Par exemple, 2X⁴ + 3X³ − X² + 4X − 5 divisé par X² + X − 2 donne le quotient 2X² + X + 2 et le reste 4X − 1."],
    ["Quel est le reste de la division d’un polynôme par X − a ?", "C’est le nombre A(a), obtenu en remplaçant X par a. Ainsi, X − a divise A exactement quand a est une racine de A. Par exemple, le reste de X³ − 3X² + 4X − 2 par X − 1 vaut 1 − 3 + 4 − 2 = 0 : ce polynôme est divisible par X − 1."],
    ["Quel est le degré du reste dans une division de polynômes ?", "Il est strictement inférieur au degré du diviseur. En divisant par X² + X − 2, de degré 2, le reste s’écrit aX + b, comme 4X − 1 ; en divisant par X − a, de degré 1, le reste est un nombre. Un reste nul signifie que B divise A."],
    ["La division euclidienne marche-t-elle avec des coefficients complexes ?", "Oui : on applique le même algorithme en calculant dans les nombres complexes. Par exemple, X³ + 2iX² − X + 3 divisé par X² + iX + 1 donne le quotient X + i et le reste −X + 3 − i. Si A et B sont à coefficients réels, le quotient et le reste sont les mêmes dans ℝ[X] et dans ℂ[X]."],
    ["Comment trouver le reste sans poser la division ?", "On écrit A = BQ + R avec un reste inconnu de degré plus petit que celui de B, puis on remplace X par les racines de B, ce qui fait disparaître BQ. Pour Xⁿ divisé par (X − 1)(X − 2), le reste aX + b vérifie a + b = 1 et 2a + b = 2ⁿ, donc il vaut (2ⁿ − 1)X + 2 − 2ⁿ ; pour n = 4, on obtient 15X − 14."],
    ["À quoi sert la division euclidienne des polynômes ?", "Elle sert à factoriser un polynôme dont on connaît une racine, à résoudre des équations de degré 3 ou plus, à calculer un PGCD de polynômes par l’algorithme d’Euclide et à décomposer des fractions rationnelles. Par exemple, z³ − 3z² + 4z − 2 = (z − 1)(z² − 2z + 2), dont les racines sont 1, 1 + i et 1 − i."]
  ]
}
---
<!-- optitab:1 -->

::: conseil Par où commencer ?
En **Terminale, option maths expertes**, lisez les parties III et IV : factoriser un polynôme dont on connaît une racine, puis résoudre une équation de degré 3 dans $\mathbb{C}$. En **prépa scientifique ou à l’université**, toute la page est utile : le théorème, la division posée, les coefficients complexes et le calcul d’un reste sans poser la division. Le calculateur ci-dessous détaille chaque étape.
:::

[OUTIL]

## I. Théorème de la division euclidienne des polynômes {Supérieur}

On note $\mathbb{K}$ l’ensemble $\mathbb{R}$ ou l’ensemble $\mathbb{C}$, et $\mathbb{K}[X]$ l’ensemble des polynômes à coefficients dans $\mathbb{K}$.

::: formule Théorème de la division euclidienne
Soient $A$ et $B$ deux polynômes de $\mathbb{K}[X]$, avec $B \neq 0$. Il existe un **unique** couple $(Q, R)$ de polynômes de $\mathbb{K}[X]$ tel que :
$$A = BQ + R$$
$$\deg R < \deg B$$
Le polynôme $Q$ est le **quotient** et $R$ est le **reste** de la division euclidienne de $A$ par $B$.
:::

| Lettre | Nom | Ce qu’il faut savoir |
|---|---|---|
| $A$ | Dividende | Le polynôme à diviser |
| $B$ | Diviseur | Jamais le polynôme nul |
| $Q$ | Quotient | Degré $\deg A - \deg B$ si $\deg A \geqslant \deg B$ |
| $R$ | Reste | Degré strictement inférieur à $\deg B$ |

Par convention, le polynôme nul a pour degré $-\infty$ : la condition $\deg R < \deg B$ couvre aussi le cas $R = 0$.

[IMAGE_1]

::: exemple Lire une division déjà faite
Avec $A = 2X^4 + 3X^3 - X^2 + 4X - 5$ et $B = X^2 + X - 2$, la division donne :
$$Q = 2X^2 + X + 2$$
$$R = 4X - 1$$
On a bien $A = BQ + R$, et $\deg R = 1 < 2 = \deg B$. Le calcul complet est détaillé dans la partie II.
:::

::: attention Une égalité vraie ne suffit pas
L’égalité $A = B(2X^2 + X + 1) + X^2 + 5X - 3$ est vraie, mais $X^2 + 5X - 3$ a le même degré que $B$ : ce n’est pas le reste. On peut encore diviser par $B$ une fois, ce qui augmente le quotient de $1$ et donne le reste $4X - 1$.
:::

## II. Poser la division : exemple complet dans ℝ[X] {Supérieur}

::: methode Poser une division de polynômes
1. Ordonner $A$ et $B$ suivant les puissances **décroissantes**, en laissant une colonne vide pour chaque puissance manquante.
2. Diviser le terme de plus haut degré de $A$ par celui de $B$ : c’est le premier terme du quotient.
3. Multiplier $B$ par ce terme, écrire l’**opposé** du produit sous $A$, puis additionner : on obtient un reste partiel de degré plus petit.
4. Recommencer avec ce reste partiel tant que son degré est supérieur ou égal à $\deg B$.
5. Vérifier en développant $BQ + R$.
:::

On divise $A = 2X^4 + 3X^3 - X^2 + 4X - 5$ par $B = X^2 + X - 2$. Sous chaque ligne, les termes en gris sont les opposés des produits par $B$ ; le quotient s’écrit en vert sous le diviseur.

[IMAGE_2]

::: exemple Les trois étapes de cette division
1. $2X^4 \div X^2 = 2X^2$. On retranche $2X^2 B = 2X^4 + 2X^3 - 4X^2$ : il reste $X^3 + 3X^2 + 4X - 5$.
2. $X^3 \div X^2 = X$. On retranche $XB = X^3 + X^2 - 2X$ : il reste $2X^2 + 6X - 5$.
3. $2X^2 \div X^2 = 2$. On retranche $2B = 2X^2 + 2X - 4$ : il reste $4X - 1$, de degré $1 < 2$. On s’arrête.

**Résultat :** le quotient est $Q = 2X^2 + X + 2$ et le reste est $R = 4X - 1$.
:::

::: exemple Vérifier le résultat de deux façons
**En développant :**
$$\begin{aligned}
BQ &= 2X^4 + 3X^3 - X^2 - 4 \\
BQ + R &= 2X^4 + 3X^3 - X^2 + 4X - 5
\end{aligned}$$
On retrouve $A$.

**Avec les racines de $B$ :** $B = (X - 1)(X + 2)$ s’annule en $1$ et en $-2$. On doit donc avoir $A(1) = R(1)$ et $A(-2) = R(-2)$. En effet, $A(1) = 3 = R(1)$ et $A(-2) = -9 = R(-2)$.
:::

::: attention Les deux erreurs les plus fréquentes
- **Oublier une puissance manquante.** Pour diviser $X^4 + 1$, écrivez $X^4 + 0X^3 + 0X^2 + 0X + 1$ : les colonnes restent alignées.
- **Se tromper de signe.** On retranche **tout** le produit, pas seulement son premier terme. Écrire l’opposé du produit, puis additionner, évite cette erreur.
:::

## III. Diviser par z − a : le reste vaut P(a) {Lycée}

*Programme de Terminale, option mathématiques expertes : factoriser un polynôme dont une racine est connue.*

::: formule Reste de la division par z − a
Pour tout polynôme $P$ de degré $n \geqslant 1$ et tout nombre $a$, réel ou complexe, il existe un polynôme $Q$ de degré $n - 1$ tel que :
$$P(z) = (z - a)\,Q(z) + P(a)$$
En particulier, $P(z)$ se factorise par $z - a$ **si et seulement si** $P(a) = 0$, c’est-à-dire si $a$ est une racine de $P$.
:::

Pourquoi ? Le reste de la division par $z - a$ est de degré strictement inférieur à $1$ : c’est un nombre $r$. En remplaçant $z$ par $a$ dans $P(z) = (z - a)Q(z) + r$, le premier terme s’annule et il reste $P(a) = r$.

::: methode Le schéma de Horner
Pour diviser par $z - a$ sans poser la division :
1. Écrire les coefficients de $P$, du plus haut degré jusqu’au terme constant, sans oublier les zéros ; écrire $a$ à gauche.
2. Abaisser le premier coefficient sur la dernière ligne.
3. Multiplier par $a$ le dernier nombre obtenu, écrire le produit sous le coefficient suivant et additionner. Recommencer jusqu’au bout.
4. La dernière ligne donne les coefficients de $Q$ ; le dernier nombre est le reste $P(a)$.
:::

Exemple avec $P(z) = z^3 - 3z^2 + 4z - 2$ et $a = 1$. Chaque flèche verte signifie : multiplier par $1$, puis additionner au coefficient de la colonne.

[IMAGE_3]

::: exemple Factoriser un polynôme de degré 3 dont on connaît une racine
On remarque que $P(1) = 1 - 3 + 4 - 2 = 0$ : le nombre $1$ est une racine de $P$. Le schéma de Horner donne les coefficients $1$, $-2$ et $2$ du quotient, et un reste nul :
$$P(z) = (z - 1)(z^2 - 2z + 2)$$
Vérification en développant :
$$\begin{aligned}
&(z - 1)(z^2 - 2z + 2) \\
&= z^3 - 2z^2 + 2z - z^2 + 2z - 2 \\
&= z^3 - 3z^2 + 4z - 2
\end{aligned}$$
:::

::: attention Un reste non nul n’est pas une erreur
Si le dernier nombre du schéma n’est pas $0$, alors $a$ n’est pas une racine : on a seulement $P(z) = (z - a)Q(z) + P(a)$. Avant de factoriser, calculez toujours $P(a)$.
:::

## IV. Exemple concret dans ℂ : résoudre une équation de degré 3 {Lycée}

*Programme de Terminale, option mathématiques expertes.*

On veut résoudre dans $\mathbb{C}$ l’équation $z^3 - 3z^2 + 4z - 2 = 0$.

::: exemple Résolution complète
**Méthode :** chercher une racine évidente, factoriser par $z - a$, puis résoudre l’équation du second degré qui reste.

**Étape 1, racine évidente :** $P(1) = 0$, donc $P(z) = (z - 1)(z^2 - 2z + 2)$, comme dans la partie III.

**Étape 2, second degré :** pour $z^2 - 2z + 2 = 0$, le discriminant vaut $\Delta = (-2)^2 - 4 \times 1 \times 2 = -4$. Il est négatif : l’équation a deux solutions complexes conjuguées.
$$z = \frac{2 + 2\mathrm{i}}{2} = 1 + \mathrm{i} \quad \text{ou} \quad z = 1 - \mathrm{i}$$

**Résultat :** les solutions sont $1$, $1 + \mathrm{i}$ et $1 - \mathrm{i}$, et
$$P(z) = (z - 1)(z - 1 - \mathrm{i})(z - 1 + \mathrm{i})$$
:::

[IMAGE_4]

Les deux solutions non réelles sont conjuguées : leurs points sont symétriques par rapport à l’axe des réels. C’est le cas pour tout polynôme à coefficients réels. Retrouvez les formules du discriminant dans le formulaire [second degré](/ressources-gratuites/formulaires/second-degre/) et celles des complexes dans le formulaire [nombres complexes](/ressources-gratuites/formulaires/nombres-complexes/).

::: attention Dans ℝ, on s’arrête plus tôt
Avec des nombres réels, $z^2 - 2z + 2$ n’a pas de racine, car $\Delta < 0$. Dans $\mathbb{R}$, la factorisation la plus poussée est donc $(z - 1)(z^2 - 2z + 2)$. Dans $\mathbb{C}$, on va jusqu’à trois facteurs de degré $1$.
:::

## V. Division euclidienne à coefficients complexes {Supérieur}

Dans $\mathbb{C}[X]$, l’algorithme est le même : seuls les calculs sur les coefficients se font avec des nombres complexes. On divise $A = X^3 + 2\mathrm{i}X^2 - X + 3$ par $B = X^2 + \mathrm{i}X + 1$.

[IMAGE_5]

::: exemple Les deux étapes de cette division
1. $X^3 \div X^2 = X$. On retranche $XB = X^3 + \mathrm{i}X^2 + X$ : il reste $\mathrm{i}X^2 - 2X + 3$.
2. $\mathrm{i}X^2 \div X^2 = \mathrm{i}$. On retranche $\mathrm{i}B = \mathrm{i}X^2 - X + \mathrm{i}$, car $\mathrm{i} \times \mathrm{i}X = -X$ : il reste $-X + 3 - \mathrm{i}$.

**Résultat :** le quotient est $Q = X + \mathrm{i}$ et le reste est $R = -X + 3 - \mathrm{i}$, de degré $1 < 2$.
:::

::: exemple Diviser par X − i avec le schéma de Horner
On divise $A = X^3 + (1 - 2\mathrm{i})X^2 + (3 - \mathrm{i})X + 2\mathrm{i}$ par $X - \mathrm{i}$. Les coefficients sont $1$, $1 - 2\mathrm{i}$, $3 - \mathrm{i}$ et $2\mathrm{i}$ ; ici $a = \mathrm{i}$.
1. On abaisse $1$.
2. $1 \times \mathrm{i} = \mathrm{i}$, puis $(1 - 2\mathrm{i}) + \mathrm{i} = 1 - \mathrm{i}$.
3. $(1 - \mathrm{i}) \times \mathrm{i} = 1 + \mathrm{i}$, puis $(3 - \mathrm{i}) + (1 + \mathrm{i}) = 4$.
4. $4 \times \mathrm{i} = 4\mathrm{i}$, puis $2\mathrm{i} + 4\mathrm{i} = 6\mathrm{i}$.

**Résultat :** $Q = X^2 + (1 - \mathrm{i})X + 4$ et le reste vaut $A(\mathrm{i}) = 6\mathrm{i}$.
:::

::: propriete Coefficients réels : le même résultat dans ℝ[X] et dans ℂ[X]
Si $A$ et $B$ sont à coefficients réels, l’algorithme ne fait que des calculs sur des réels. Par unicité de la division euclidienne, le quotient et le reste dans $\mathbb{C}[X]$ sont donc ceux obtenus dans $\mathbb{R}[X]$.
:::

::: attention Diviser par un coefficient complexe
Quand le coefficient dominant de $B$ n’est ni $1$ ni un réel, on divise en multipliant par le conjugué. Par exemple :
$$\frac{1}{1 + \mathrm{i}} = \frac{1 - \mathrm{i}}{(1 + \mathrm{i})(1 - \mathrm{i})} = \frac{1 - \mathrm{i}}{2}$$
:::

## VI. Trouver un reste sans poser la division {Supérieur}

::: methode Utiliser les racines du diviseur
1. Écrire $A = BQ + R$, avec $R$ inconnu de degré strictement inférieur à $\deg B$ : par exemple $R = aX + b$ si $\deg B = 2$.
2. Remplacer $X$ par chaque racine de $B$ : le terme $BQ$ disparaît.
3. Résoudre le système obtenu. Si une racine de $B$ est double, dériver aussi l’égalité.
:::

::: exemple Diviser une puissance de X par (X − 1)(X − 2)
Pour tout entier naturel $n$, on écrit $X^n = (X - 1)(X - 2)\,Q + aX + b$.
- En remplaçant $X$ par $1$ : $a + b = 1$.
- En remplaçant $X$ par $2$ : $2a + b = 2^n$.

Par différence, $a = 2^n - 1$, puis $b = 1 - a = 2 - 2^n$ :
$$R = (2^n - 1)X + 2 - 2^n$$
Pour $n = 4$, le reste de $X^4$ par $(X - 1)(X - 2)$ est $15X - 14$.
:::

[IMAGE_6]

Sur le graphique, la droite d’équation $y = 15x - 14$ coupe la courbe de $x \mapsto x^4$ aux points d’abscisses $1$ et $2$, les racines du diviseur. En effet, en ces deux nombres, $B$ s’annule et $A$ prend les mêmes valeurs que $R$ : $1$ en $x = 1$ et $16$ en $x = 2$.

::: exemple Racine double : diviser par (X − 1)²
On écrit $X^n = (X - 1)^2 Q + aX + b$, avec $n \geqslant 1$.
- En remplaçant $X$ par $1$ : $a + b = 1$.
- En dérivant : $nX^{n-1} = 2(X - 1)Q + (X - 1)^2 Q' + a$, puis, en $X = 1$ : $a = n$.

Le reste est donc $R = nX + 1 - n$. Pour $n = 4$, on trouve $4X - 3$ : c’est l’équation de la tangente à la courbe de $x \mapsto x^4$ au point d’abscisse $1$.
:::

::: exemple Diviser une grande puissance de X par X² + 1
Les racines de $X^2 + 1$ sont $\mathrm{i}$ et $-\mathrm{i}$. On écrit $X^{103} = (X^2 + 1)Q + aX + b$. Comme $103 = 4 \times 25 + 3$, on a $\mathrm{i}^{103} = \mathrm{i}^3 = -\mathrm{i}$ et $(-\mathrm{i})^{103} = \mathrm{i}$.
- En remplaçant $X$ par $\mathrm{i}$ : $a\mathrm{i} + b = -\mathrm{i}$.
- En remplaçant $X$ par $-\mathrm{i}$ : $-a\mathrm{i} + b = \mathrm{i}$.

En additionnant, $b = 0$ ; puis $a = -1$. **Le reste de $X^{103}$ par $X^2 + 1$ est $-X$.**
:::

## VII. Cas particuliers et divisibilité {Supérieur}

| Situation | Exemple | Quotient et reste |
|---|---|---|
| $\deg A < \deg B$ | $X + 3$ par $X^2 + 1$ | $Q = 0$ et $R = A$ |
| $B$ constant | $2X^2 + 4$ par $2$ | $Q = X^2 + 2$ et $R = 0$ |
| Division exacte | $X^2 - 1$ par $X + 1$ | $Q = X - 1$ et $R = 0$ |
| Diviseur $X - a$ | $X^2 + 1$ par $X - 2$ | $Q = X + 2$ et $R = 5$ |

::: propriete Divisibilité et racines
- $B$ divise $A$ **si et seulement si** le reste de la division euclidienne de $A$ par $B$ est nul.
- $X - a$ divise $A$ si et seulement si $A(a) = 0$.
- $(X - a)^2$ divise $A$ si et seulement si $A(a) = 0$ et $A'(a) = 0$ : $a$ est alors une racine au moins double.
:::

::: attention Le diviseur ne peut pas être nul
On ne divise jamais par le polynôme nul. En revanche, un diviseur constant non nul est permis : le reste est alors toujours nul.
:::

Comme pour les entiers, l’algorithme d’Euclide enchaîne des divisions euclidiennes de polynômes pour obtenir leur PGCD. Pour les nombres entiers, voyez le formulaire de la [division euclidienne](/ressources-gratuites/formulaires/division-euclidienne/) et celui du [PGCD et du PPCM](/ressources-gratuites/formulaires/pgcd-ppcm/).

## VIII. S’entraîner et retenir l’essentiel {Supérieur}

Posez ces trois divisions, puis vérifiez avec les réponses ou avec le calculateur en haut de la page.
1. Diviser $X^3 + 2X^2 - X + 1$ par $X - 1$.
2. Diviser $X^4 + 1$ par $X^2 + 1$.
3. Diviser $X^3$ par $X - \mathrm{i}$.

**Réponses :**
- Division 1 : $Q = X^2 + 3X + 2$ et $R = 3$. On vérifie que $A(1) = 1 + 2 - 1 + 1 = 3$.
- Division 2 : $Q = X^2 - 1$ et $R = 2$, car $(X^2 + 1)(X^2 - 1) = X^4 - 1$.
- Division 3 : $Q = X^2 + \mathrm{i}X - 1$ et $R = -\mathrm{i}$. On vérifie que $\mathrm{i}^3 = -\mathrm{i}$.

::: retenir La division euclidienne de polynômes en cinq points
1. $A = BQ + R$ **et** $\deg R < \deg B$ : il faut vérifier les deux conditions.
2. À chaque étape, on divise le terme de plus haut degré du reste partiel par celui de $B$.
3. Le reste de la division par $X - a$ est le nombre $A(a)$.
4. La méthode est la même dans $\mathbb{R}[X]$ et dans $\mathbb{C}[X]$.
5. Pour obtenir un reste sans poser la division, on remplace $X$ par les racines du diviseur.
:::

Le contenu suit le [programme de l’option mathématiques expertes de Terminale](https://eduscol.education.gouv.fr/5817/programmes-et-ressources-en-mathematiques-voie-gt) (factorisation d’un polynôme dont une racine est connue) et le programme de mathématiques des classes préparatoires MPSI et MP2I de 2021 (théorème et algorithme de la division euclidienne dans $\mathbb{K}[X]$, méthode de Horner, multiplicité d’une racine). Les exemples ont été créés pour cette fiche et recalculés par ordinateur.
