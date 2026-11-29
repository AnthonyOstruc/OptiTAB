---
{
  "slug": "tables-de-verite",
  "titre": "Tables de vérité : ET, OU, NON, implication et équivalence",
  "titreCourt": "Tables de vérité",
  "titreSeo": "Tables de vérité : ET, OU, NON et implication",
  "description": "Consultez les tables de vérité de ET, OU, NON, XOR, NAND, NOR, implication et équivalence. Méthode claire, exemples corrigés et erreurs à éviter.",
  "chapo": "Une table de vérité donne la valeur vraie ou fausse d’une proposition pour tous les cas possibles. Retrouvez les tables de NON, ET, OU, OU exclusif, implication, équivalence, NAND et NOR, avec des exemples corrigés.",
  "resume": "ET, OU, NON, implication, équivalence et XOR",
  "vignette": "implication",
  "theme": "Notations",
  "niveaux": [
    "Lycée",
    "Supérieur"
  ],
  "ordre": 13.5,
  "publie": "2026-11-29",
  "modifie": "2026-11-29",
  "motsCles": [
    "table de vérité",
    "tables de vérité logique",
    "table de vérité et ou non",
    "table de vérité implication",
    "table de vérité équivalence",
    "table de vérité xor",
    "table de vérité nand nor",
    "logique propositionnelle",
    "table logique"
  ],
  "figures": [
    {
      "nom": "implication",
      "alt": "Table de vérité de l’implication P implique Q : elle est fausse lorsque P est vraie et Q est fausse, et vraie dans les trois autres cas."
    }
  ],
  "liees": [
    "tables/symboles-mathematiques",
    "formulaires/probabilites"
  ],
  "chapitresLies": [
    "3e/raisonner-et-demontrer",
    "terminale/combinatoire-et-denombrement"
  ],
  "faq": [
    [
      "Qu’est-ce qu’une table de vérité ?",
      "C’est un tableau qui donne la valeur vraie ou fausse d’une expression logique pour chaque combinaison possible. Avec deux propositions P et Q, on étudie quatre cas ; avec trois, huit cas."
    ],
    [
      "Quand une implication est-elle fausse ?",
      "L’implication P implique Q est fausse uniquement si P est vraie et Q est fausse. Dans les trois autres cas, elle est vraie au sens de la logique classique."
    ],
    [
      "Quelle est la différence entre OU et OU exclusif ?",
      "Le OU mathématique est inclusif : il est vrai si au moins une des deux propositions est vraie, y compris si les deux le sont. Le OU exclusif est vrai si une seule est vraie."
    ],
    [
      "Combien de lignes faut-il pour trois propositions ?",
      "Il faut huit lignes, car chacune des trois propositions peut être vraie ou fausse : 2 × 2 × 2 = 8. Pour quatre propositions, il faut 16 lignes."
    ],
    [
      "Quelle est la différence entre implication et équivalence ?",
      "P implique Q est fausse lorsque P est vraie et Q est fausse. P équivaut à Q est vraie lorsque P et Q ont la même valeur de vérité, qu’elles soient toutes deux vraies ou toutes deux fausses."
    ],
    [
      "Comment vérifier une équivalence logique ?",
      "On calcule les deux expressions sur chaque ligne d’une table de vérité. Si leurs résultats coïncident sur toutes les lignes, elles sont logiquement équivalentes ; sinon, une ligne différente suffit à les distinguer."
    ]
  ]
}
---
<!-- optitab:1 -->
::: conseil Par où commencer ?
Au lycée, commence par les valeurs V et F, puis lis les tables de NON, ET, OU et implication. Dans le supérieur ou en informatique, retrouve aussi XOR, NAND, NOR et les équivalences logiques.
:::

## I. Lire une table de vérité {Lycée}

Une **proposition** est un énoncé auquel on peut attribuer une valeur de vérité : **V** pour vrai ou **F** pour faux. En informatique, on utilise souvent **1** pour vrai et **0** pour faux. Par exemple, « 2 est pair » est vraie ; « 3 est pair » est fausse.

Une table de vérité énumère tous les cas possibles puis indique le résultat de l’expression dans chaque cas. Pour deux propositions $P$ et $Q$, il y a quatre combinaisons ; pour trois, il y en a huit. Pour $n$ propositions, il y en a $2^n$.

::: attention Une valeur de vérité, pas une probabilité
V et F indiquent si une proposition est vraie ou fausse dans un cas donné. Une table de vérité ne donne pas la probabilité de ce cas.
:::

## II. Table de vérité de NON {Lycée}

La négation $\neg P$, lue « non P », inverse la valeur de vérité de $P$.

| $P$ | $\neg P$ |
|---|---|
| V | F |
| F | V |

::: exemple Négation
Si $P$ est « 7 est pair », $P$ est fausse et « 7 n’est pas pair » est vraie.
:::

## III. Tables de vérité des connecteurs {Lycée}

Chaque tableau présente les quatre mêmes cas. Dans chaque ligne, lis les valeurs de $P$ et de $Q$, puis le résultat du connecteur.

### ET

$P \land Q$ est vrai uniquement lorsque les deux propositions sont vraies.

| $P$ | $Q$ | $P \land Q$ |
|---|---|---|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

### OU inclusif

$P \lor Q$ est vrai lorsqu’au moins une proposition est vraie, y compris les deux.

| $P$ | $Q$ | $P \lor Q$ |
|---|---|---|
| V | V | V |
| V | F | V |
| F | V | V |
| F | F | F |

### OU exclusif

$P \oplus Q$ est vrai lorsqu’une seule des deux propositions est vraie.

| $P$ | $Q$ | $P \oplus Q$ |
|---|---|---|
| V | V | F |
| V | F | V |
| F | V | V |
| F | F | F |

### Implication

$P \Rightarrow Q$ est faux uniquement lorsque P est vraie et Q est fausse.

[IMAGE_1]

| $P$ | $Q$ | $P \Rightarrow Q$ |
|---|---|---|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

### Équivalence

$P \Leftrightarrow Q$ est vrai lorsque P et Q ont la même valeur de vérité.

| $P$ | $Q$ | $P \Leftrightarrow Q$ |
|---|---|---|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | V |

### NON-ET (NAND)

$\neg(P \land Q)$ est faux uniquement lorsque P et Q sont toutes les deux vraies.

| $P$ | $Q$ | $\neg(P \land Q)$ |
|---|---|---|
| V | V | F |
| V | F | V |
| F | V | V |
| F | F | V |

### NON-OU (NOR)

$\neg(P \lor Q)$ est vrai uniquement lorsque P et Q sont toutes les deux fausses.

| $P$ | $Q$ | $\neg(P \lor Q)$ |
|---|---|---|
| V | V | F |
| V | F | F |
| F | V | F |
| F | F | V |

::: attention Le « ou » des mathématiques
Le OU est inclusif, sauf indication contraire : si $P$ et $Q$ sont toutes les deux vraies, $P \lor Q$ est vraie. À l’inverse, le OU exclusif $P \oplus Q$ est alors faux.
:::

::: exemple ET, OU et OU exclusif
Pour le nombre $6$, $P$ : « être pair » est vraie et $Q$ : « être supérieur à 3 » est vraie. $P \land Q$ et $P \lor Q$ sont vraies, mais $P \oplus Q$ est fausse car les deux conditions sont remplies.
:::

## IV. Comprendre l’implication et l’équivalence {Lycée}

L’implication $P \Rightarrow Q$ se lit « si P, alors Q ». La seule ligne qui la rend fausse est celle où $P$ est vraie et $Q$ fausse : la condition annoncée est remplie, mais la conclusion ne l’est pas. Lorsque $P$ est fausse, l’implication est vraie selon la définition de la logique classique ; cela ne prouve pas que $Q$ soit vraie.

::: exemple Une implication et sa réciproque
Pour un entier $n$, si $n$ est multiple de 4, alors $n$ est pair. La réciproque est fausse : $6$ est pair mais n’est pas multiple de 4. Une implication ne permet donc pas d’affirmer automatiquement sa réciproque.
:::

L’équivalence $P \Leftrightarrow Q$ signifie « P si et seulement si Q » : les deux propositions ont la même valeur de vérité. Elle signifie que les deux implications sont vraies : $P \Rightarrow Q$ **et** $Q \Rightarrow P$.

::: exemple Une équivalence
Pour un entier $n$, « $n$ est pair » équivaut à « $n$ est divisible par 2 ». Avec $n=6$, les deux propositions sont vraies ; avec $n=7$, elles sont toutes deux fausses. Dans les deux cas, l’équivalence est vraie.
:::

::: attention Réciproque et contraposée
La réciproque de $P \Rightarrow Q$ est $Q \Rightarrow P$ ; elle peut être fausse. Sa contraposée est $\neg Q \Rightarrow \neg P$ : elle a toujours la même valeur de vérité que l’implication initiale.
:::

## V. Construire une table de vérité {Lycée}

::: methode Étape par étape
1. Repérer les propositions distinctes et écrire une ligne par combinaison de V et F.
2. Calculer d’abord les expressions entre parenthèses et les négations.
3. Calculer ensuite les autres connecteurs, jusqu’à l’expression complète.
4. Pour comparer deux expressions, vérifier leurs résultats sur toutes les lignes.
:::

::: exemple Vérifier une loi de De Morgan
On compare « non (P et Q) » à « non P ou non Q ». Les deux colonnes ci-dessous coïncident sur les quatre lignes : les expressions sont équivalentes.
:::

| Cas $(P,Q)$ | $\neg(P \land Q)$ | $\neg P \lor \neg Q$ |
|---|---|---|

| (V, V) | F | F |
| (V, F) | V | V |
| (F, V) | V | V |
| (F, F) | V | V |

De même, la négation de « P ou Q » est « non P et non Q ». Attention aux parenthèses : nier l’ensemble de l’expression change le connecteur et nie chacune des deux propositions.

## VI. Exemple à trois propositions {Supérieur}

Pour $P$, $Q$ et $R$, on étudie $2^3 = 8$ cas. Voici la table de $P \land (Q \lor R)$ : la dernière colonne est vraie si $P$ est vraie et si au moins une des deux propositions $Q$ et $R$ est vraie.

| Cas $(P,Q,R)$ | $Q \lor R$ | $P \land (Q \lor R)$ |
|---|---|---|

| (V, V, V) | V | V |
| (V, V, F) | V | V |
| (V, F, V) | V | V |
| (V, F, F) | F | F |
| (F, V, V) | V | F |
| (F, V, F) | V | F |
| (F, F, V) | V | F |
| (F, F, F) | F | F |

::: retenir À retenir
- NON inverse V et F ; ET exige deux propositions vraies.
- OU est vrai si au moins une proposition est vraie ; XOR exige exactement une proposition vraie.
- L’implication est fausse seulement dans le cas V puis F ; l’équivalence est vraie quand les valeurs sont identiques.
- Pour démontrer une équivalence par une table, comparer toutes les lignes.
:::
