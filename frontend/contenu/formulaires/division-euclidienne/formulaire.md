---
{
  "slug": "division-euclidienne",
  "titre": "Division euclidienne : formule, quotient et reste",
  "titreCourt": "Division euclidienne",
  "titreSeo": "Division euclidienne : formule, calculateur et exemples",
  "description": "Division euclidienne : formule a = bq + r, quotient et reste, calculateur en ligne, exemples concrets corrigés, nombres négatifs et erreurs à éviter.",
  "chapo": "La division euclidienne d’un entier a par un entier b strictement positif donne un unique quotient entier q et un reste r : a = b × q + r, avec 0 ≤ r < b. Retrouvez la formule, un calculateur et des exemples expliqués pour comprendre le résultat et l’utiliser dans un problème.",
  "resume": "Quotient, reste, exemples concrets et calculateur",
  "vignette": "vocabulaire",
  "theme": "Arithmétique",
  "niveaux": ["Primaire", "Collège", "Lycée"],
  "ordre": 3.8,
  "publie": "2026-12-06",
  "modifie": "2026-12-06",
  "outil": "division-euclidienne",
  "motsCles": ["division euclidienne", "formule division euclidienne", "quotient et reste", "calculateur division euclidienne", "division euclidienne exemple", "division euclidienne nombre négatif", "reste inférieur au diviseur"],
  "liees": ["operations/division-posee", "formulaires/pgcd-ppcm", "tables/nombres-premiers", "methodes/calculer-une-duree", "exercices-corriges/problemes-cm2"],
  "figures": [
    {"nom": "vocabulaire", "alt": "Division euclidienne de 47 par 6 : dividende 47, diviseur 6, quotient 7 et reste 5, avec 47 = 6 × 7 + 5 et 0 ≤ 5 < 6."},
    {"nom": "boites_biscuits", "alt": "47 biscuits répartis dans 7 boîtes contenant chacune 6 biscuits, avec 5 biscuits restants : 47 = 6 × 7 + 5."},
    {"nom": "bus", "alt": "125 personnes réparties dans trois bus de 49 places : deux bus avec 49 personnes et un troisième avec 27 personnes, car 125 = 49 × 2 + 27."}
  ],
  "chapitresLies": ["cm1/diviser-partages-et-restes", "cm2/diviser-et-interpreter-le-quotient", "6e/diviser-et-interpreter-un-partage", "terminale/arithmetique"],
  "faq": [
    ["Quelle est la formule de la division euclidienne ?", "La formule est dividende = diviseur × quotient + reste. Le quotient et le reste sont entiers, le diviseur est strictement positif et le reste vérifie 0 ≤ reste < diviseur. Par exemple : 47 = 6 × 7 + 5, avec 0 ≤ 5 < 6."],
    ["Comment trouver le quotient et le reste ?", "Cherchez le plus grand multiple du diviseur qui ne dépasse pas le dividende, puis soustrayez-le. Pour 47 divisé par 6, ce multiple est 42 = 6 × 7 : le quotient est 7 et le reste vaut 47 − 42 = 5. On vérifie ensuite que 5 est inférieur à 6."],
    ["Le reste peut-il être égal au diviseur ?", "Non : il doit être strictement inférieur au diviseur. L’égalité 47 = 6 × 6 + 11 est vraie mais ne donne pas la division euclidienne de 47 par 6, car 11 est supérieur à 6. Il faut prendre le quotient 7 et le reste 5."],
    ["Que signifie un reste égal à zéro ?", "Le dividende est divisible par le diviseur : la division tombe juste. Ainsi, 48 = 6 × 8 + 0 ; le quotient est 8 et le reste est 0. Le nombre 48 est donc un multiple de 6."],
    ["Comment faire une division euclidienne avec un nombre négatif ?", "Avec un diviseur positif, on garde un reste positif ou nul, strictement inférieur au diviseur. Par exemple, −47 = 6 × (−8) + 1 : le quotient est −8 et le reste 1. L’écriture −47 = 6 × (−7) − 5 ne convient pas, car son reste est négatif."],
    ["Quelle différence entre division euclidienne et division décimale ?", "La division euclidienne donne un quotient entier et un reste : pour 47 par 6, on trouve 7 et 5. La division décimale cherche la valeur de 47 ÷ 6, qui vaut 7,8333… Ici, la valeur exacte est 7 + 5/6 ; elle n’est pas égale au quotient entier 7."]
  ]
}
---
<!-- optitab:1 -->

::: conseil Par où commencer ?
Au **primaire**, commencez par le vocabulaire et les boîtes de biscuits. Au **collège**, apprenez les deux vérifications et l’interprétation du reste. Au **lycée**, la dernière partie traite aussi les entiers négatifs, comme en maths expertes.
:::

[OUTIL]

## I. Définition et formule de la division euclidienne {Collège}

::: formule Les deux conditions à connaître
Pour un entier $a$ et un entier $b > 0$, il existe un **unique** couple d’entiers $q$ et $r$ tel que :
$$a = b \times q + r$$
$$0 \leqslant r < b$$
Le nombre $q$ est le **quotient entier** et $r$ est le **reste**.
:::

Dans les premiers exemples, les nombres sont positifs ou nuls. Le cas d’un dividende négatif est traité à la fin de la page.

| Lettre | Grandeur | Unité |
|---|---|---|
| $a$ | Dividende : nombre à diviser | Sans unité dans l’égalité abstraite |
| $b$ | Diviseur : nombre par lequel on divise | Sans unité dans l’égalité abstraite |
| $q$ | Quotient entier | Sans unité dans l’égalité abstraite |
| $r$ | Reste | Sans unité dans l’égalité abstraite |

Dans un problème, les nombres représentent des biscuits, des boîtes, des minutes… Il faut préciser ces unités dans la réponse.

[IMAGE_1]

::: exemple Diviser 47 par 6
$6 \times 7 = 42$ et $6 \times 8 = 48 > 47$.
$$47 = 6 \times 7 + 5$$
Le quotient est **7** et le reste est **5**. Les deux conditions sont vérifiées : l’égalité est vraie et $0 \leqslant 5 < 6$.
:::

::: attention Une égalité vraie ne suffit pas
$47 = 6 \times 6 + 11$ est vrai, mais le reste $11$ est trop grand. On peut encore former un groupe de $6$ : le quotient doit augmenter et le reste diminuer.
:::

## II. Trouver le quotient et vérifier le reste {Collège}

::: methode Une méthode en trois étapes
1. Chercher le plus grand multiple de $b$ inférieur ou égal à $a$ : c’est $b \times q$.
2. Calculer le reste en soustrayant ce multiple au dividende : $r = a - b \times q$.
3. Vérifier **l’égalité** et **les bornes du reste** : $0 \leqslant r < b$.
:::

::: exemple Un diviseur à deux chiffres : 847 par 23
On calcule $23 \times 36 = 828$ et $23 \times 37 = 851$ : le premier multiple ne dépasse pas $847$, le suivant le dépasse.
$$\begin{aligned}
r &= 847 - 828 \\
  &= 19
\end{aligned}$$
Donc $847 = 23 \times 36 + 19$, avec $0 \leqslant 19 < 23$. **Quotient : 36 ; reste : 19.**
:::

Pour apprendre la technique de la potence, avec les soustractions et les chiffres à abaisser, consultez la méthode de la [division posée](/ressources-gratuites/operations/division-posee/). La division euclidienne décrit le résultat ; la division posée est une façon de le calculer.

::: attention La calculatrice ne donne pas toujours le quotient entier
Une valeur à virgule ne se lit pas comme un quotient et un reste. Pour $47 \div 6$, le quotient entier est $7$ ; le reste se calcule par $47 - 6 \times 7 = 5$.
:::

## III. Exemple concret : remplir des boîtes {Primaire}

On dispose de **47 biscuits**. Chaque boîte peut contenir **6 biscuits**. Combien de boîtes peut-on remplir entièrement et combien de biscuits restent-ils ?

[IMAGE_2]

::: exemple Résolution du problème
**Méthode :** diviser le nombre de biscuits par la capacité d’une boîte.

**Calcul :** $47 = 6 \times 7 + 5$ et $5 < 6$.

**Résultat :** on remplit **7 boîtes de 6 biscuits** ; il reste **5 biscuits**.

**Si l’on veut tout ranger :** il faut **8 boîtes**, dont la dernière ne contient que 5 biscuits.
:::

::: attention Lire ce que demande la question
Le quotient $7$ donne le nombre de boîtes **pleines**. Le nombre de boîtes nécessaires pour **tout ranger** est $8$, car le reste n’est pas nul. Si le reste était nul, aucune boîte supplémentaire ne serait nécessaire.
:::

## IV. Exemple concret : prévoir assez de bus {Collège}

Pour une sortie, **125 personnes** doivent voyager dans des bus de **49 places disponibles chacun**. On suppose que toutes les personnes à transporter sont comptées et que toutes ces places peuvent être occupées.

[IMAGE_3]

::: exemple Du calcul à la décision
$$125 = 49 \times 2 + 27$$
Deux bus transportent $2 \times 49 = 98$ personnes. Il reste $27$ personnes : **il faut donc 3 bus**.

Vérification : deux bus n’offrent pas assez de places ; trois bus en offrent $147$, soit $22$ places libres après l’installation des $125$ personnes.
:::

Le calcul donne un quotient de $2$ et un reste de $27$. La réponse au problème est **3 bus**, car on doit transporter tout le monde : la division ne dispense pas d’interpréter le résultat.

## V. Cas particuliers et divisibilité {Collège}

| Situation | Exemple | À retenir |
|---|---|---|
| Le dividende est plus petit que le diviseur | $4 = 9 \times 0 + 4$ | Quotient 0 ; reste 4 |
| Le dividende est nul | $0 = 7 \times 0 + 0$ | Quotient 0 ; reste 0 |
| La division tombe juste | $48 = 6 \times 8 + 0$ | 48 est divisible par 6 |
| Le diviseur vaut 1 | $23 = 1 \times 23 + 0$ | Le reste est toujours nul |

::: propriete Reconnaître une divisibilité
Un entier $a$ est divisible par un entier $b > 0$ **si et seulement si le reste de sa division euclidienne par $b$ est nul**.
:::

::: attention Le diviseur ne peut pas être zéro
Diviser par zéro n’est pas défini. Ici, on travaille avec un diviseur **strictement positif** ; les conditions sur le reste s’écrivent toujours $0 \leqslant r < b$.
:::

Pour aller plus loin, utilisez les [critères et la recherche des diviseurs](/ressources-gratuites/tables/nombres-premiers/) et le formulaire [PGCD et PPCM](/ressources-gratuites/formulaires/pgcd-ppcm/). L’algorithme d’Euclide enchaîne plusieurs divisions euclidiennes pour calculer un PGCD. La même division existe pour les polynômes, au lycée et dans le supérieur : voir la [division euclidienne de polynômes](/ressources-gratuites/formulaires/division-euclidienne-polynomes/).

## VI. Division euclidienne, fraction et durée {Collège}

::: formule Retrouver la valeur exacte du quotient
Avec les mêmes lettres que dans le premier tableau, et $b > 0$ :
$$\frac{a}{b} = q + \frac{r}{b}$$
:::

::: exemple Fraction et valeur décimale
$$\frac{47}{6} = 7 + \frac{5}{6}$$
La valeur décimale est $7{,}8333\ldots$ ; le quotient euclidien reste **7** et le reste **5**. Le reste n’est pas une suite de chiffres à écrire après une virgule.
:::

::: exemple Convertir 137 minutes en heures et minutes
$137 = 60 \times 2 + 17$. Puisqu’une heure contient $60$ minutes, **137 minutes correspondent à 2 h 17 min**.

Vérification : $2 \times 60 + 17 = 137$. Les $17$ minutes restantes sont bien inférieures à une heure.
:::

Retrouvez d’autres exemples et un outil dans la méthode [calculer une durée en heures et minutes](/ressources-gratuites/methodes/calculer-une-duree/).

::: attention Ne pas confondre deux écritures d’une durée
**2 h 17 min n’est pas égal à 2,17 h.** Pour passer en heures décimales, il faut diviser les $17$ minutes par $60$, puis ajouter $2$.
:::

## VII. Avec un dividende négatif {Lycée}

*Programme de Terminale, option mathématiques expertes.*

La définition reste valable pour un entier relatif $a$ et un entier strictement positif $b$. Le quotient peut être négatif, mais **le reste reste positif ou nul**.

::: exemple Diviser −47 par 6
On encadre $-47$ par deux multiples consécutifs de $6$ :
$$-48 \leqslant -47 < -42$$
Comme $-48 = 6 \times (-8)$, on obtient :
$$-47 = 6 \times (-8) + 1$$
Le quotient est **−8** et le reste **1**, avec $0 \leqslant 1 < 6$.
:::

::: attention Un reste négatif ne convient pas
$-47 = 6 \times (-7) - 5$ est une égalité vraie, mais ce n’est pas une division euclidienne avec le diviseur $6$ : le reste $-5$ est négatif. On doit prendre le multiple précédent, $-48$.
:::

## VIII. S’entraîner et retenir l’essentiel {Collège}

Cherchez d’abord le quotient et le reste, puis vérifiez les réponses :

| Division | Quotient | Reste |
|---|---|---|
| 94 par 7 | $13$ | $3$ |
| 120 par 8 | $15$ | $0$ |
| 5 par 12 | $0$ | $5$ |

Les vérifications sont $94 = 7 \times 13 + 3$, $120 = 8 \times 15 + 0$ et $5 = 12 \times 0 + 5$. Dans chaque cas, le reste est positif ou nul et strictement inférieur au diviseur.

::: retenir La vérification complète
1. Le dividende, le diviseur, le quotient et le reste sont des **entiers** ; ici, le diviseur est **positif**.
2. **Dividende = diviseur × quotient + reste.**
3. **0 ≤ reste < diviseur.**
4. Dans un problème, on précise ce que représentent le quotient et le reste avant de conclure.
:::

Le contenu suit notamment les repères du [programme de mathématiques du cycle 3 publié au Bulletin officiel du 17 avril 2025](https://www.education.gouv.fr/sites/default/files/boenjs_16_def.pdf). Le prolongement aux entiers relatifs relève du programme de maths expertes présenté dans les [programmes officiels du lycée sur Éduscol](https://eduscol.education.gouv.fr/5817/programmes-et-ressources-en-mathematiques-voie-gt). Les problèmes de biscuits et de bus sont des exemples pédagogiques créés pour cette fiche.
