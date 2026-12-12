---
{
  "slug": "loi-binomiale-terminale",
  "titre": "Exercices corrigés sur la loi binomiale : Terminale spécialité maths",
  "titreCourt": "Loi binomiale (Terminale)",
  "titreSeo": "Exercices corrigés loi binomiale Terminale : schéma de Bernoulli",
  "description": "4 exercices corrigés sur la loi binomiale en Terminale : schéma de Bernoulli, calcul de P(X = k), espérance, probabilités cumulées et sujet type bac.",
  "chapo": "Arbre de trois épreuves, schéma de Bernoulli et formule de P(X = k), espérance et écart type, probabilités cumulées et seuil, puis un sujet type bac qui mêle arbre pondéré et loi binomiale : 4 exercices corrigés pas à pas avec des schémas.",
  "resume": "4 exercices : arbre, calculs de probabilités, probabilités cumulées, type bac",
  "vignette": "carte-exercices-loi-binomiale-terminale",
  "theme": "Terminale · Loi binomiale",
  "section": "terminale",
  "niveaux": [
    "Lycée"
  ],
  "ordre": 6,
  "publie": "2026-12-09",
  "modifie": "2026-12-09",
  "motsCles": [
    "exercices corrigés loi binomiale terminale",
    "loi binomiale exercice corrigé",
    "schéma de Bernoulli exercice corrigé",
    "calcul de P(X = k) loi binomiale",
    "coefficient binomial exercice",
    "espérance et variance d’une loi binomiale",
    "probabilité d’au moins un succès",
    "probabilités cumulées loi binomiale",
    "plus petit entier k tel que P(X ⩽ k) ⩾ 0,95",
    "loi binomiale à la calculatrice binomFdp binomFRép",
    "arbre pondéré et loi binomiale",
    "exercice type bac loi binomiale"
  ],
  "figures": [
    {
      "nom": "trois-lancers-francs-reussis-avec-la-probabilite-0-7",
      "alt": "Trois cadres « lancer 1 », « lancer 2 » et « lancer 3 » reliés par des flèches, chacun avec un panier de basket et la mention « réussi : 0,7 » ; les trois lancers sont indépendants et X est le nombre de paniers réussis"
    },
    {
      "nom": "arbre-des-trois-lancers-chemin-reussi-reussi-rate",
      "alt": "Arbre pondéré des trois lancers : à chaque nœud, une branche S de probabilité 0,7 et une branche S̄ de probabilité 0,3, soit 2³ = 8 chemins ; le chemin S, S, S̄ est tracé en rouge et sa probabilité vaut 0,7 × 0,7 × 0,3 = 0,147"
    },
    {
      "nom": "trois-chemins-avec-exactement-deux-paniers",
      "alt": "Le même arbre avec, en rouge, les trois chemins qui comportent exactement deux réussites (S S S̄, S S̄ S et S̄ S S), chacun de probabilité 0,147 : 3 × 0,147 = 0,441"
    },
    {
      "nom": "loi-du-nombre-de-paniers-sur-trois-lancers",
      "alt": "Diagramme en barres de la loi de X, qui suit la loi binomiale B(3 ; 0,7) : P(X = 0) = 0,027, P(X = 1) = 0,189, P(X = 2) = 0,441 et P(X = 3) = 0,343, dont la somme vaut 1"
    },
    {
      "nom": "esperance-2-1-et-probabilite-d-au-moins-deux-paniers",
      "alt": "Le même diagramme en barres avec les barres de 2 et de 3 en vert, P(X ⩾ 2) = 0,441 + 0,343 = 0,784, et un triangle rouge sous l’axe à l’abscisse E(X) = 2,1"
    },
    {
      "nom": "qcm-de-8-questions-a-4-reponses-au-hasard",
      "alt": "Grille d’un QCM de 8 questions avec 4 cases A, B, C et D par question ; pour chaque question, une seule réponse est juste et l’élève coche au hasard, indépendamment d’une question à l’autre"
    },
    {
      "nom": "schema-de-bernoulli-8-questions-independantes",
      "alt": "Huit cercles numérotés de 1 à 8, un par question, chacun avec deux branches : S, bonne réponse de probabilité p = 0,25, et S̄, mauvaise réponse de probabilité 0,75 ; une accolade rouge les regroupe : X compte les succès et suit la loi binomiale B(8 ; 0,25)"
    },
    {
      "nom": "loi-binomiale-b-8-0-25-probabilite-de-2-bonnes-reponses",
      "alt": "Diagramme en barres de la loi binomiale B(8 ; 0,25) pour k de 0 à 8, avec la barre de 2, la plus haute, en rouge : P(X = 2) = 28 × 0,25² × 0,75⁶ ≈ 0,311"
    },
    {
      "nom": "au-moins-une-bonne-reponse-par-l-evenement-contraire",
      "alt": "Diagramme en barres de la loi B(8 ; 0,25) : la barre de 0 en orange, P(X = 0) = 0,75⁸ ≈ 0,100, et les barres de 1 à 8 en vert sous une accolade « X ⩾ 1 » : P(X ⩾ 1) = 1 − P(X = 0) ≈ 0,900"
    },
    {
      "nom": "esperance-2-et-ecart-type-du-nombre-de-bonnes-reponses",
      "alt": "Diagramme en barres de la loi B(8 ; 0,25) avec un triangle rouge sous l’axe en E(X) = 8 × 0,25 = 2 et une double flèche verte de E(X) − σ à E(X) + σ, où σ(X) = √1,5 ≈ 1,22"
    },
    {
      "nom": "lot-de-40-composants-3-pour-cent-de-defectueux",
      "alt": "Quarante composants électroniques dessinés en 5 rangées de 8 : chacun est défectueux avec la probabilité 0,03, indépendamment des autres"
    },
    {
      "nom": "probabilites-de-0-et-de-1-composant-defectueux",
      "alt": "Diagramme en barres de la loi binomiale B(40 ; 0,03) pour k de 0 à 8, les probabilités suivantes étant presque nulles : les barres de 0 et de 1 en rouge, P(X = 0) = 0,97⁴⁰ ≈ 0,296 et P(X = 1) = 40 × 0,03 × 0,97³⁹ ≈ 0,366"
    },
    {
      "nom": "au-plus-un-ou-au-moins-deux-composants-defectueux",
      "alt": "Le même diagramme avec les barres de 0 et de 1 en vert, P(X ⩽ 1) ≈ 0,662, et les barres de 2 à 8 en orange, P(X ⩾ 2) = 1 − P(X ⩽ 1) ≈ 0,338"
    },
    {
      "nom": "probabilites-cumulees-seuil-0-95-atteint-pour-k-egal-3",
      "alt": "Diagramme en barres des probabilités cumulées P(X ⩽ k) pour k de 0 à 6 et droite rouge en pointillés à 0,95 : P(X ⩽ 2) ≈ 0,882 reste en dessous, la barre verte P(X ⩽ 3) ≈ 0,969 la dépasse ; le plus petit k est 3"
    },
    {
      "nom": "au-moins-5-defectueux-probabilite-inferieure-a-1-pour-cent",
      "alt": "En haut, toute la loi B(40 ; 0,03) ; en bas, un zoom sur k de 4 à 8 avec une échelle agrandie : les barres de 5 et plus, en rouge, sont minuscules, P(X ⩾ 5) = 1 − P(X ⩽ 4) ≈ 0,007, moins de 1 %"
    },
    {
      "nom": "graines-de-tomates-de-l-annee-et-de-plus-de-six-ans",
      "alt": "Bande des graines de tomates de la boîte partagée en deux : graines de l’année, 25 %, en vert, et graines de plus de six ans, 75 % ; probabilité de germer : 0,76 pour une graine de l’année, 0,28 pour une graine de plus de six ans"
    },
    {
      "nom": "arbre-pondere-age-de-la-graine-et-germination",
      "alt": "Arbre pondéré : R, graine de l’année (0,25), puis G, elle germe (0,76), ou Ḡ (0,24) ; R̄ (0,75) puis G (0,28) ou Ḡ (0,72) ; les chemins rouges mènent à G, avec P(R ∩ G) = 0,19 et P(R̄ ∩ G) = 0,21, donc P(G) = 0,19 + 0,21 = 0,4"
    },
    {
      "nom": "probabilite-conditionnelle-de-r-sachant-g",
      "alt": "Bande des graines qui germent, de probabilité 0,4, partagée en R ∩ G (0,19) en vert et R̄ ∩ G (0,21) : P_G(R) = 0,19 / 0,4 = 0,475"
    },
    {
      "nom": "loi-binomiale-b-15-0-4-probabilite-de-6-et-esperance",
      "alt": "Diagramme en barres de la loi binomiale B(15 ; 0,4) du nombre de graines qui germent sur 15, pour k de 0 à 15, avec la barre de 6, la plus haute, en rouge : P(X = 6) ≈ 0,207, et un triangle rouge sous l’axe en E(X) = 6"
    },
    {
      "nom": "seuil-0-6-puissance-n-inferieur-a-0-001-a-partir-de-14",
      "alt": "Diagramme en barres de 0,6ⁿ pour n de 10 à 16 et droite rouge en pointillés à 0,001 : 0,6¹³ ≈ 0,0013 est au-dessus, 0,6¹⁴ ≈ 0,0008 en dessous, en vert ; 0,6ⁿ ⩽ 0,001 à partir de n = 14"
    },
    {
      "nom": "carte-exercices-loi-binomiale-terminale",
      "alt": "Carte de la page : Loi binomiale, exercices corrigés de Terminale, avec quatre thèmes (arbre et schéma de Bernoulli, calculs et espérance, probabilités cumulées, sujet type bac) et le diagramme en barres d’une loi binomiale",
      "carte": true
    }
  ],
  "liees": [
    "formulaires/lois-de-probabilite",
    "formulaires/probabilites",
    "formulaires/combinatoire",
    "exercices-corriges/probabilites-conditionnelles-premiere",
    "exercices-corriges/denombrement-terminale"
  ],
  "chapitresLies": [
    "terminale/schema-de-bernoulli-et-loi-binomiale"
  ],
  "faq": [
    [
      "Comment reconnaître une loi binomiale ?",
      "On répète n fois, de façon identique et indépendante, une épreuve à deux issues : le succès, de probabilité p, et l’échec. Le nombre X de succès suit alors la loi binomiale B(n ; p). Exemple : on lance 6 fois une pièce équilibrée ; le nombre de « pile » obtenus suit la loi B(6 ; 0,5)."
    ],
    [
      "Quelle est la formule de la loi binomiale ?",
      "Si X suit la loi B(n ; p), pour tout entier k compris entre 0 et n, P(X = k) = (k parmi n) × pᵏ × (1 − p)ⁿ⁻ᵏ, où (k parmi n) est le nombre de chemins de l’arbre qui comportent k succès. Exemple : pour B(6 ; 0,5), P(X = 2) = 15 × 0,5² × 0,5⁴ = 15/64 ≈ 0,234."
    ],
    [
      "Comment calculer l’espérance et la variance d’une loi binomiale ?",
      "Si X suit la loi B(n ; p), alors E(X) = np, V(X) = np(1 − p) et σ(X) = √V(X). Exemple : pour B(50 ; 0,2), E(X) = 50 × 0,2 = 10, V(X) = 10 × 0,8 = 8 et σ(X) = √8 ≈ 2,83."
    ],
    [
      "Comment calculer la probabilité d’au moins un succès ?",
      "On passe par l’événement contraire « aucun succès » : P(X ⩾ 1) = 1 − P(X = 0) = 1 − (1 − p)ⁿ. Exemple : en lançant 4 fois un dé équilibré, la probabilité d’obtenir au moins un six est 1 − (5/6)⁴ ≈ 0,518."
    ],
    [
      "Comment trouver le nombre de répétitions nécessaire ?",
      "On écrit la condition, puis on la résout avec le logarithme népérien, en changeant le sens de l’inégalité quand on divise par un logarithme négatif. Exemple : pour obtenir au moins un six avec une probabilité d’au moins 0,9, il faut 1 − (5/6)ⁿ ⩾ 0,9, soit (5/6)ⁿ ⩽ 0,1, soit n ⩾ ln 0,1 / ln(5/6) ≈ 12,6 : il faut lancer le dé au moins 13 fois."
    ],
    [
      "Comment calculer une loi binomiale à la calculatrice ?",
      "Sur TI, binomFdp(n, p, k) donne P(X = k) et binomFRép(n, p, k) donne P(X ⩽ k) ; sur Casio, ce sont BinomialPD et BinomialCD ; sur NumWorks, l’application Probabilités propose la loi binomiale. Exemple : pour B(6 ; 0,5), binomFRép(6, 0.5, 1) donne P(X ⩽ 1) = 7/64 ≈ 0,109."
    ]
  ]
}
---
<!-- optitab:1 -->

::: conseil Comment travailler avec ces exercices
- Les exercices vont du plus simple au **type bac** : un arbre de trois épreuves, la formule de la loi binomiale, les probabilités cumulées, puis un sujet complet qui mêle arbre pondéré, probabilité conditionnelle et loi binomiale.
- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape du calcul, le résultat et l’erreur fréquente à éviter.
- Avant tout calcul, **justifiez la loi** : une épreuve à deux issues, répétée $n$ fois de façon indépendante, avec la même probabilité de succès $p$. Puis traduisez la question en $P(X = k)$, $P(X \leqslant k)$ ou $P(X \geqslant k)$.
:::

| Exercice | Thème | Niveau |
|---|---|---|
| 1 | De l’arbre à la loi binomiale | Facile |
| 2 | Calculer avec la formule de la loi binomiale | Moyen |
| 3 | Probabilités cumulées et prise de décision | Moyen |
| 4 | Arbre pondéré puis loi binomiale | Type bac |

::: rappel Les résultats du cours utilisés
- **Épreuve de Bernoulli** : une expérience à deux issues, le succès, de probabilité $p$, et l’échec, de probabilité $1 - p$.
- **Schéma de Bernoulli** : on répète $n$ fois la même épreuve de Bernoulli, de façon indépendante. Le nombre $X$ de succès suit alors la **loi binomiale** $\mathcal{B}(n\,;p)$.
- **Coefficient binomial** : $\dbinom{n}{k}$, lu « $k$ parmi $n$ », est le nombre de chemins de l’arbre qui comportent exactement $k$ succès ; il se calcule à la calculatrice.
- **Formule** : pour tout entier $k$ compris entre $0$ et $n$, $P(X = k) = \dbinom{n}{k}\,p^k\,(1 - p)^{n - k}$.
- **Espérance, variance, écart type** : $E(X) = np$, $V(X) = np(1 - p)$ et $\sigma(X) = \sqrt{V(X)}$. Pour des réels $a$ et $b$, $E(aX + b) = aE(X) + b$.
- **Au moins un succès** : par l’événement contraire, $P(X \geqslant 1) = 1 - P(X = 0) = 1 - (1 - p)^n$.
- **Calculatrice** : sur TI, `binomFdp(n, p, k)` donne $P(X = k)$ et `binomFRép(n, p, k)` donne $P(X \leqslant k)$ ; sur Casio, ce sont `BinomialPD` et `BinomialCD`.
:::

Toutes les formules sont rassemblées dans le [formulaire des lois de probabilité](/ressources-gratuites/formulaires/lois-de-probabilite/), celui des [probabilités](/ressources-gratuites/formulaires/probabilites/) et celui de la [combinatoire](/ressources-gratuites/formulaires/combinatoire/), qui explique le calcul des coefficients binomiaux. Pour revoir les arbres pondérés et les probabilités conditionnelles, voir les [exercices corrigés de Première sur les probabilités conditionnelles](/ressources-gratuites/exercices-corriges/probabilites-conditionnelles-premiere/). Pour compter les issues avec les k-uplets, les permutations et les combinaisons, voir les [exercices corrigés de dénombrement](/ressources-gratuites/exercices-corriges/denombrement-terminale/).

## Exercice 1 : De l’arbre à la loi binomiale {Lycée}

*Arbre de trois épreuves, comptage des chemins, loi et espérance · Facile · 20 minutes*

Une joueuse de basket tire trois lancers francs. À chaque lancer, elle marque le panier avec la probabilité $0{,}7$, et les trois lancers sont indépendants. On note $S$ l’événement « le panier est réussi » et $X$ le nombre de paniers réussis sur les trois lancers.

[IMAGE_1]

1. Représenter la situation par un arbre pondéré, puis calculer la probabilité que la joueuse réussisse les deux premiers lancers et rate le troisième.
2. Combien de chemins de l’arbre comportent exactement deux réussites ? En déduire $P(X = 2)$.
3. Justifier que $X$ suit une loi binomiale dont on précisera les paramètres, puis donner la loi de $X$ dans un tableau.
4. Calculer l’espérance $E(X)$ et l’interpréter, puis calculer la probabilité que la joueuse marque au moins deux paniers.

[CORRECTION]

#### Question 1 : Construire l’arbre et suivre un chemin

::: methode
Chaque lancer est une épreuve à deux issues : $S$ (réussi) et $\overline{S}$ (raté). L’arbre a trois niveaux, un par lancer. Comme les lancers sont indépendants, la probabilité d’un chemin est le **produit** des probabilités de ses branches.
:::

::: etape Construire l’arbre
À chaque nœud partent deux branches : $S$, de probabilité $0{,}7$, et $\overline{S}$, de probabilité $1 - 0{,}7 = 0{,}3$. Avec trois lancers, l’arbre a $2^3 = 8$ chemins.
:::

::: etape Le chemin réussi, réussi, raté
On suit le chemin $S\,S\,\overline{S}$ et l’on multiplie les probabilités de ses trois branches :
$$
P(S\,S\,\overline{S}) = 0{,}7 \times 0{,}7 \times 0{,}3 = 0{,}147
$$
:::

[IMAGE_2]

::: resultat
La probabilité que la joueuse réussisse les deux premiers lancers et rate le troisième est $0{,}147$.
:::

::: attention Erreur fréquente
Additionner les probabilités le long du chemin : $0{,}7 + 0{,}7 + 0{,}3 = 1{,}7$, un nombre plus grand que $1$, ce qui est impossible pour une probabilité. Le long d’un chemin, on **multiplie**.
:::

#### Question 2 : Compter les chemins à deux réussites

::: methode
L’événement $X = 2$ regroupe tous les chemins qui comportent exactement deux $S$. Chacun contient deux fois $0{,}7$ et une fois $0{,}3$ : ils ont tous la même probabilité. On compte ces chemins, puis on multiplie.
:::

::: etape Lister les chemins
Le lancer raté peut être le troisième, le deuxième ou le premier : $S\,S\,\overline{S}$, $S\,\overline{S}\,S$ et $\overline{S}\,S\,S$. Il y a donc $3$ chemins, et c’est le coefficient binomial $\dbinom{3}{2} = 3$.
:::

::: etape Calculer la probabilité
Chaque chemin a pour probabilité $0{,}7^2 \times 0{,}3 = 0{,}147$, donc :
$$
P(X = 2) = 3 \times 0{,}147 = 0{,}441
$$
:::

[IMAGE_3]

::: resultat
$3$ chemins comportent exactement deux réussites, et $P(X = 2) = 0{,}441$.
:::

::: attention Erreur fréquente
Ne compter que le chemin de la question 1 et répondre $0{,}147$. Les chemins $S\,\overline{S}\,S$ et $\overline{S}\,S\,S$ donnent aussi deux paniers : la probabilité est trois fois plus grande, $3 \times 0{,}147 = 0{,}441$.
:::

#### Question 3 : Reconnaître la loi binomiale

::: methode
Si l’on répète $n$ fois, de façon indépendante, la même épreuve à deux issues dont le succès a la probabilité $p$, le nombre de succès suit la loi $\mathcal{B}(n\,;p)$, et $P(X = k) = \dbinom{n}{k}\,p^k\,(1 - p)^{n - k}$.
:::

::: etape Les paramètres
Les trois lancers sont trois répétitions indépendantes de la même épreuve, dont le succès $S$ a la probabilité $0{,}7$. Le nombre de succès $X$ suit donc la loi $\mathcal{B}(3\,;0{,}7)$, et ses valeurs possibles sont $0$, $1$, $2$ et $3$.
:::

::: etape Les quatre probabilités
Avec $\dbinom{3}{0} = 1$, $\dbinom{3}{1} = 3$, $\dbinom{3}{2} = 3$ et $\dbinom{3}{3} = 1$ :
$$
\begin{aligned}
P(X = 0) &= 0{,}3^3 = 0{,}027 \\
P(X = 1) &= 3 \times 0{,}7 \times 0{,}3^2 = 0{,}189 \\
P(X = 2) &= 3 \times 0{,}7^2 \times 0{,}3 = 0{,}441 \\
P(X = 3) &= 0{,}7^3 = 0{,}343
\end{aligned}
$$
:::

::: etape Vérifier
La somme des probabilités vaut bien $1$ : $0{,}027 + 0{,}189 + 0{,}441 + 0{,}343 = 1$.
:::

| $k$ | $P(X = k)$ |
|---|---|
| $0$ | $0{,}027$ |
| $1$ | $0{,}189$ |
| $2$ | $0{,}441$ |
| $3$ | $0{,}343$ |

[IMAGE_4]

::: resultat
$X$ suit la loi binomiale $\mathcal{B}(3\,;0{,}7)$ : $P(X = 0) = 0{,}027$, $P(X = 1) = 0{,}189$, $P(X = 2) = 0{,}441$ et $P(X = 3) = 0{,}343$.
:::

::: attention Erreur fréquente
Oublier le coefficient binomial, c’est-à-dire ne compter qu’un chemin : on trouverait $0{,}7 \times 0{,}3^2 = 0{,}063$ pour une seule réussite, et la somme $0{,}027 + 0{,}063 + 0{,}147 + 0{,}343 = 0{,}58$ ne vaudrait plus $1$, ce qui signale l’erreur.
:::

#### Question 4 : Espérance et « au moins deux »

::: methode
Pour une loi binomiale $\mathcal{B}(n\,;p)$, l’espérance vaut $E(X) = np$. L’événement « au moins deux paniers » s’écrit $X \geqslant 2$, c’est-à-dire $X = 2$ ou $X = 3$ : on additionne ces deux probabilités.
:::

::: etape L’espérance
$E(X) = 3 \times 0{,}7 = 2{,}1$. On le retrouve avec le tableau :
$$
\begin{aligned}
&0 \times 0{,}027 + 1 \times 0{,}189 \\
&\quad {} + 2 \times 0{,}441 + 3 \times 0{,}343 \\
&= 2{,}1
\end{aligned}
$$
:::

::: etape Interpréter
Si la joueuse répète un très grand nombre de séries de trois lancers francs, elle marque en moyenne $2{,}1$ paniers par série.
:::

::: etape Au moins deux paniers
Les événements $X = 2$ et $X = 3$ sont incompatibles :
$$
P(X \geqslant 2) = 0{,}441 + 0{,}343 = 0{,}784
$$
:::

[IMAGE_5]

::: resultat
$E(X) = 2{,}1$ : en moyenne, $2{,}1$ paniers par série de trois lancers. La probabilité de marquer au moins deux paniers est $P(X \geqslant 2) = 0{,}784$.
:::

::: attention Erreur fréquente
Confondre « au moins deux » et « plus de deux ». « Plus de deux » ne garde que $X = 3$, de probabilité $0{,}343$ seulement, alors que « au moins deux » compte aussi $X = 2$ : $0{,}441 + 0{,}343 = 0{,}784$.
:::

[FIN_CORRECTION]

## Exercice 2 : Calculer avec la formule de la loi binomiale {Lycée}

*Justifier la loi, formule de P(X = k), événement contraire, espérance, variance et écart type · Moyen · 25 minutes*

Un QCM comporte $8$ questions. Pour chacune, $4$ réponses sont proposées et une seule est juste. Un élève qui n’a pas révisé coche une réponse au hasard à chaque question, indépendamment d’une question à l’autre. On note $X$ le nombre de bonnes réponses. Les résultats sont arrondis à $10^{-3}$.

[IMAGE_6]

1. Justifier que $X$ suit une loi binomiale dont on précisera les paramètres.
2. Calculer la probabilité que l’élève obtienne exactement $2$ bonnes réponses.
3. Calculer la probabilité que l’élève obtienne au moins une bonne réponse, puis celle qu’il obtienne au moins $4$ bonnes réponses.
4. Calculer l’espérance, la variance et l’écart type de $X$. Chaque bonne réponse rapporte $1$ point et chaque mauvaise réponse enlève $0{,}5$ point ; on note $N$ la note obtenue. Exprimer $N$ en fonction de $X$, puis calculer $E(N)$.

[CORRECTION]

#### Question 1 : Justifier la loi binomiale

::: methode
Pour justifier une loi binomiale, on vérifie trois points : une épreuve à **deux issues**, la **même** épreuve répétée $n$ fois, et des répétitions **indépendantes**. $X$ doit compter les succès.
:::

::: etape Une épreuve de Bernoulli
Répondre à une question est une épreuve à deux issues : le succès $S$, « la réponse cochée est juste », et l’échec. L’élève choisit au hasard une réponse parmi $4$, dont une seule est juste : $p = \dfrac{1}{4} = 0{,}25$.
:::

::: etape Un schéma de Bernoulli
Cette épreuve est répétée $8$ fois, une fois par question, de façon indépendante d’une question à l’autre, et $X$ compte les succès.
:::

[IMAGE_7]

::: resultat
$X$ suit la loi binomiale $\mathcal{B}(8\,;0{,}25)$.
:::

::: attention Erreur fréquente
Prendre $p = \dfrac{1}{8} = 0{,}125$, en confondant le nombre de questions avec le nombre de réponses proposées. Le succès porte sur **une** question, où une réponse sur $4$ est juste ; $8$ est le nombre de répétitions.
:::

#### Question 2 : Exactement deux bonnes réponses

::: methode
On applique la formule $P(X = k) = \dbinom{n}{k}\,p^k\,(1 - p)^{n - k}$ avec $n = 8$, $p = 0{,}25$ et $k = 2$. Le coefficient $\dbinom{8}{2}$ compte les façons de choisir les $2$ questions réussies parmi les $8$.
:::

::: etape Le coefficient binomial
$\dbinom{8}{2} = \dfrac{8 \times 7}{2} = 28$ : il y a $28$ façons de placer les deux bonnes réponses.
:::

::: etape Appliquer la formule
Les $6$ autres questions sont ratées, chacune avec la probabilité $1 - 0{,}25 = 0{,}75$ :
$$
\begin{aligned}
P(X = 2) &= \dbinom{8}{2} \times 0{,}25^2 \times 0{,}75^6 \\
&= 28 \times 0{,}25^2 \times 0{,}75^6 \\
&\approx 0{,}311
\end{aligned}
$$
:::

[IMAGE_8]

::: resultat
La probabilité d’obtenir exactement $2$ bonnes réponses est $P(X = 2) \approx 0{,}311$.
:::

::: attention Erreur fréquente
Oublier le coefficient $28$ : $0{,}25^2 \times 0{,}75^6 \approx 0{,}011$ n’est que la probabilité d’un seul chemin, par exemple « les deux premières questions justes et les six autres fausses ».
:::

#### Question 3 : Au moins une, puis au moins quatre bonnes réponses

::: methode
« Au moins une » est le contraire de « aucune » : $P(X \geqslant 1) = 1 - P(X = 0)$. Pour « au moins quatre », on passe aussi par le contraire, $P(X \geqslant 4) = 1 - P(X \leqslant 3)$, et l’on calcule $P(X \leqslant 3)$ à la calculatrice.
:::

::: etape Au moins une bonne réponse
Aucune bonne réponse, c’est $8$ échecs : $P(X = 0) = 0{,}75^8 \approx 0{,}100$. Donc :
$$
P(X \geqslant 1) = 1 - 0{,}75^8 \approx 0{,}900
$$
:::

::: etape Au moins quatre bonnes réponses
La calculatrice donne $P(X \leqslant 3) \approx 0{,}886$ (sur TI : `binomFRép(8, 0.25, 3)`). Donc $P(X \geqslant 4) = 1 - P(X \leqslant 3) \approx 0{,}114$.
:::

[IMAGE_9]

::: resultat
$P(X \geqslant 1) \approx 0{,}900$ et $P(X \geqslant 4) \approx 0{,}114$ : en répondant au hasard, l’élève a environ une chance sur neuf d’avoir au moins la moitié des bonnes réponses.
:::

::: attention Erreur fréquente
Écrire $1 - P(X \leqslant 4)$ pour « au moins quatre » : $1 - P(X \leqslant 4) \approx 0{,}027$ est la probabilité d’**au moins cinq** bonnes réponses. Le contraire de $X \geqslant 4$ est $X \leqslant 3$.
:::

#### Question 4 : Espérance, écart type et note moyenne

::: methode
Pour $\mathcal{B}(n\,;p)$ : $E(X) = np$, $V(X) = np(1 - p)$ et $\sigma(X) = \sqrt{V(X)}$. Pour la note, on compte les mauvaises réponses, $8 - X$, puis on utilise la linéarité de l’espérance : $E(aX + b) = aE(X) + b$.
:::

::: etape Espérance, variance, écart type
$E(X) = 8 \times 0{,}25 = 2$, $V(X) = 8 \times 0{,}25 \times 0{,}75 = 1{,}5$ et $\sigma(X) = \sqrt{1{,}5} \approx 1{,}22$.
:::

::: etape Exprimer la note
Avec $X$ bonnes réponses, il y a $8 - X$ mauvaises réponses, qui enlèvent chacune $0{,}5$ point :
$$
\begin{aligned}
N &= X - 0{,}5\,(8 - X) \\
&= 1{,}5X - 4
\end{aligned}
$$
:::

::: etape L’espérance de la note
Par linéarité :
$$
\begin{aligned}
E(N) &= 1{,}5\,E(X) - 4 \\
&= 1{,}5 \times 2 - 4 = -1
\end{aligned}
$$
:::

[IMAGE_10]

::: resultat
$E(X) = 2$, $V(X) = 1{,}5$ et $\sigma(X) \approx 1{,}22$. La note vérifie $N = 1{,}5X - 4$ et $E(N) = -1$ : en moyenne, répondre au hasard fait **perdre** un point.
:::

::: attention Erreur fréquente
Retirer $0{,}5$ point par bonne réponse au lieu de le retirer par mauvaise réponse : on obtiendrait $X - 0{,}5X = 0{,}5X$, d’espérance $0{,}5 \times 2 = 1$, positive, alors que la note moyenne est $-1$.
:::

[FIN_CORRECTION]

[ABONNEMENT]

## Exercice 3 : Probabilités cumulées et prise de décision {Lycée}

*Calculs de P(X = k), au plus et au moins, plus petit k tel que P(X ⩽ k) ⩾ 0,95, décision · Moyen · 30 minutes*

Une usine fabrique des composants électroniques. Chaque composant est défectueux avec la probabilité $0{,}03$, indépendamment des autres. On prélève un lot de $40$ composants et l’on note $X$ le nombre de composants défectueux du lot ; on admet que $X$ suit la loi binomiale $\mathcal{B}(40\,;0{,}03)$. Les résultats sont arrondis à $10^{-3}$.

[IMAGE_11]

1. Calculer $P(X = 0)$ et $P(X = 1)$.
2. En déduire la probabilité que le lot contienne au plus un composant défectueux, puis celle qu’il en contienne au moins deux.
3. Le service de maintenance prévoit $k$ composants de rechange par lot. Déterminer le plus petit entier $k$ tel que $P(X \leqslant k) \geqslant 0{,}95$.
4. Calculer l’espérance $E(X)$. Un client reçoit un lot qui contient $5$ composants défectueux : calculer $P(X \geqslant 5)$. Le client a-t-il des raisons de douter de la probabilité $0{,}03$ annoncée par l’usine ?

[CORRECTION]

#### Question 1 : Aucun puis un seul composant défectueux

::: methode
On applique la formule avec $n = 40$ et $p = 0{,}03$. Pour $k = 0$, $\dbinom{40}{0} = 1$ ; pour $k = 1$, $\dbinom{40}{1} = 40$, le nombre de places possibles pour le composant défectueux.
:::

::: etape Aucun composant défectueux
Les $40$ composants sont tous bons, chacun avec la probabilité $0{,}97$ : $P(X = 0) = 0{,}97^{40} \approx 0{,}296$.
:::

::: etape Un seul composant défectueux
Un composant défectueux et $39$ bons, le défectueux pouvant occuper $40$ places :
$$
\begin{aligned}
P(X = 1) &= 40 \times 0{,}03 \times 0{,}97^{39} \\
&\approx 0{,}366
\end{aligned}
$$
:::

[IMAGE_12]

::: resultat
$P(X = 0) \approx 0{,}296$ et $P(X = 1) \approx 0{,}366$.
:::

::: attention Erreur fréquente
Écrire $0{,}03 \times 0{,}97^{39} \approx 0{,}009$ pour un seul défectueux : c’est la probabilité que ce soit **un composant précis**, par exemple le premier, qui soit défectueux. Il manque le coefficient $\dbinom{40}{1} = 40$.
:::

#### Question 2 : Au plus un, au moins deux

::: methode
« Au plus un » signifie $X \leqslant 1$, c’est-à-dire $X = 0$ ou $X = 1$, deux événements incompatibles : on additionne. « Au moins deux », $X \geqslant 2$, est l’événement contraire de $X \leqslant 1$.
:::

::: etape Au plus un défectueux
Les événements $X = 0$ et $X = 1$ sont incompatibles :
$$
\begin{aligned}
P(X \leqslant 1) &= P(X = 0) + P(X = 1) \\
&\approx 0{,}662
\end{aligned}
$$
:::

::: etape Au moins deux défectueux
$P(X \geqslant 2) = 1 - P(X \leqslant 1) \approx 0{,}338$.
:::

[IMAGE_13]

::: resultat
La probabilité que le lot contienne au plus un composant défectueux est environ $0{,}662$, et celle qu’il en contienne au moins deux est environ $0{,}338$.
:::

::: attention Erreur fréquente
Écrire $P(X \geqslant 2) = 1 - P(X = 2)$ : on trouverait environ $1 - 0{,}221 = 0{,}779$. Le contraire de « au moins deux » est « au plus un », donc $X = 0$ **ou** $X = 1$.
:::

#### Question 3 : Le plus petit k tel que P(X ⩽ k) ⩾ 0,95

::: methode
Les probabilités cumulées $P(X \leqslant k)$ augmentent avec $k$. On les calcule à la calculatrice pour $k = 0, 1, 2, \ldots$ (sur TI : `binomFRép(40, 0.03, k)`) jusqu’à la première qui atteint $0{,}95$.
:::

::: etape Les probabilités cumulées
$P(X \leqslant 1) \approx 0{,}662$, puis $P(X \leqslant 2) \approx 0{,}882$ et $P(X \leqslant 3) \approx 0{,}969$.
:::

::: etape Conclure
$P(X \leqslant 2) \approx 0{,}882 < 0{,}95$ et $P(X \leqslant 3) \approx 0{,}969 \geqslant 0{,}95$ : le seuil est franchi pour la première fois en $k = 3$.
:::

[IMAGE_14]

::: resultat
Le plus petit entier est $k = 3$ : avec $3$ composants de rechange, le service couvre tous les défectueux du lot dans plus de $95\,\%$ des cas.
:::

::: attention Erreur fréquente
Chercher un $k$ tel que $P(X = k) \geqslant 0{,}95$ : aucun ne convient, car la plus grande de ces probabilités est $P(X = 1) \approx 0{,}366$, et $P(X = 3) \approx 0{,}086$ seulement. La question porte sur les probabilités **cumulées**.
:::

#### Question 4 : Cinq défectueux, est-ce normal ?

::: methode
On compare l’observation à ce que donne le modèle : si un résultat au moins aussi extrême que celui observé a une probabilité très faible, par exemple moins de $1\,\%$, on a des raisons de douter du modèle.
:::

::: etape L’espérance
$E(X) = 40 \times 0{,}03 = 1{,}2$ : en moyenne, un lot contient $1{,}2$ composant défectueux.
:::

::: etape Au moins cinq défectueux
La calculatrice donne $P(X \leqslant 4) \approx 0{,}993$, donc :
$$
P(X \geqslant 5) = 1 - P(X \leqslant 4) \approx 0{,}007
$$
:::

::: etape Conclure
$5$ défectueux, c’est plus de quatre fois l’espérance, et un tel résultat a moins de $1\,\%$ de chances de se produire si la probabilité vaut vraiment $0{,}03$.
:::

[IMAGE_15]

::: resultat
$E(X) = 1{,}2$ et $P(X \geqslant 5) \approx 0{,}007$ : le client a de bonnes raisons de douter de la probabilité $0{,}03$ annoncée.
:::

::: attention Erreur fréquente
Conclure que l’usine a **forcément** menti. Un événement de probabilité $0{,}007$ reste possible : sur $1\,000$ lots, il se produit environ $0{,}007 \times 1\,000 = 7$ fois. On a des raisons de douter, pas une certitude.
:::

[FIN_CORRECTION]

## Exercice 4 : Arbre pondéré puis loi binomiale {Lycée}

*Probabilités totales, probabilité conditionnelle, loi binomiale, seuil avec le logarithme · Type bac · 45 minutes*

Un jardinier a mélangé dans une boîte des graines de tomates de deux récoltes : $25\,\%$ des graines sont de l’année, les autres ont plus de six ans. Une graine de l’année germe avec la probabilité $0{,}76$ ; une graine de plus de six ans, avec la probabilité $0{,}28$ seulement. On prend une graine au hasard dans la boîte et l’on note $R$ l’événement « la graine est de l’année » et $G$ l’événement « la graine germe ».

[IMAGE_16]

Dans les questions 3 et 4, on sème plusieurs graines prises au hasard dans la boîte ; elle en contient assez pour assimiler ces choix à des tirages avec remise, et les graines germent indépendamment les unes des autres. Les résultats sont arrondis à $10^{-3}$.

1. Représenter la situation par un arbre pondéré, puis montrer que $P(G) = 0{,}4$.
2. Une graine a germé. Quelle est la probabilité qu’elle soit de l’année ?
3. On sème $15$ graines et l’on note $X$ le nombre de graines qui germent. Justifier que $X$ suit une loi binomiale, puis calculer $P(X = 6)$, $E(X)$ et $P(X \geqslant 4)$.
4. On sème maintenant $n$ graines. Déterminer le plus petit entier $n$ tel que la probabilité qu’au moins une graine germe soit supérieure ou égale à $0{,}999$.

[CORRECTION]

#### Question 1 : L’arbre et les probabilités totales

::: methode
Le premier niveau de l’arbre porte $R$ et $\overline{R}$, l’âge de la graine, le second $G$ et $\overline{G}$ avec les probabilités **conditionnelles** de l’énoncé. L’événement $G$ est atteint par deux chemins : on additionne leurs probabilités, c’est la formule des probabilités totales.
:::

::: etape Les branches
$P(R) = 0{,}25$ et $P(\overline{R}) = 0{,}75$ ; $P_R(G) = 0{,}76$ et $P_{\overline{R}}(G) = 0{,}28$, donc $P_R(\overline{G}) = 0{,}24$ et $P_{\overline{R}}(\overline{G}) = 0{,}72$.
:::

::: etape Les probabilités totales
$$
\begin{aligned}
P(G) &= P(R \cap G) + P(\overline{R} \cap G) \\
&= 0{,}25 \times 0{,}76 + 0{,}75 \times 0{,}28 \\
&= 0{,}19 + 0{,}21 = 0{,}4
\end{aligned}
$$
:::

[IMAGE_17]

::: resultat
$P(G) = 0{,}4$ : $40\,\%$ des graines de la boîte germent.
:::

::: attention Erreur fréquente
Faire la moyenne des deux probabilités : $\dfrac{0{,}76 + 0{,}28}{2} = 0{,}52$. C’est faux, car les deux groupes n’ont pas la même taille : les graines de l’année ne forment que $25\,\%$ de la boîte, et chaque probabilité doit être pondérée par la part de son groupe.
:::

#### Question 2 : Une probabilité conditionnelle

::: methode
On cherche la probabilité de $R$ **sachant** $G$ : $P_G(R) = \dfrac{P(R \cap G)}{P(G)}$. Les deux nombres ont été calculés à la question 1.
:::

::: etape Le calcul
$$
P_G(R) = \dfrac{P(R \cap G)}{P(G)} = \dfrac{0{,}19}{0{,}4} = 0{,}475
$$
:::

[IMAGE_18]

::: resultat
$P_G(R) = 0{,}475$ : près de la moitié des graines qui germent sont de l’année, alors que les graines de l’année ne forment que $25\,\%$ de la boîte.
:::

::: attention Erreur fréquente
Confondre $P_G(R)$ et $P_R(G) = 0{,}76$, qui est donnée dans l’énoncé. Ici, on sait que la graine a germé : on divise par $P(G) = 0{,}4$, et $\dfrac{0{,}19}{0{,}4} = 0{,}475$.
:::

#### Question 3 : La loi binomiale de paramètres 15 et 0,4

::: methode
Les $15$ choix sont des tirages avec remise et les graines germent indépendamment : on répète $15$ fois, de façon indépendante, l’épreuve « la graine germe-t-elle ? », dont le succès a la probabilité $P(G) = 0{,}4$. On applique ensuite la formule de la loi binomiale et $E(X) = np$.
:::

::: etape La loi de X
$X$ compte les succès de $15$ épreuves de Bernoulli identiques et indépendantes, de succès $G$ : $X$ suit la loi $\mathcal{B}(15\,;0{,}4)$.
:::

::: etape Exactement six graines
$\dbinom{15}{6} = 5\,005$, donc :
$$
\begin{aligned}
P(X = 6) &= 5\,005 \times 0{,}4^6 \times 0{,}6^9 \\
&\approx 0{,}207
\end{aligned}
$$
:::

::: etape Espérance et au moins quatre
$E(X) = 15 \times 0{,}4 = 6$. La calculatrice donne $P(X \leqslant 3) \approx 0{,}091$, donc $P(X \geqslant 4) = 1 - P(X \leqslant 3) \approx 0{,}909$.
:::

[IMAGE_19]

::: resultat
$X$ suit la loi $\mathcal{B}(15\,;0{,}4)$, $P(X = 6) \approx 0{,}207$, $E(X) = 6$ et $P(X \geqslant 4) \approx 0{,}909$.
:::

::: attention Erreur fréquente
Prendre pour succès la probabilité qu’une graine soit de l’année, $0{,}25$ : on trouverait une espérance de $15 \times 0{,}25 = 3{,}75$ au lieu de $6$. Le succès est « la graine germe », de probabilité $P(G) = 0{,}4$.
:::

#### Question 4 : Combien de graines semer ?

::: methode
Pour $n$ graines semées, le nombre $Y$ de graines qui germent suit la loi $\mathcal{B}(n\,;0{,}4)$. On écrit la probabilité d’au moins un succès par l’événement contraire, puis on résout l’inéquation avec le logarithme népérien, qui est croissant.
:::

::: etape Traduire la condition
$P(Y = 0) = 0{,}6^n$, donc $P(Y \geqslant 1) = 1 - 0{,}6^n$. On cherche $n$ tel que $1 - 0{,}6^n \geqslant 0{,}999$.
:::

::: etape Résoudre avec le logarithme
On applique $\ln$, qui est croissant, puis on divise par $\ln 0{,}6 < 0$, ce qui change le sens de l’inégalité :
$$
\begin{aligned}
&1 - 0{,}6^n \geqslant 0{,}999 \\
\iff {} &0{,}6^n \leqslant 0{,}001 \\
\iff {} &n\ln 0{,}6 \leqslant \ln 0{,}001 \\
\iff {} &n \geqslant \dfrac{\ln 0{,}001}{\ln 0{,}6}
\end{aligned}
$$
avec $\dfrac{\ln 0{,}001}{\ln 0{,}6} \approx 13{,}52$.
:::

::: etape Vérifier
$0{,}6^{13} \approx 0{,}0013 > 0{,}001$ : $13$ graines ne suffisent pas. $0{,}6^{14} \approx 0{,}0008 \leqslant 0{,}001$ : $14$ graines suffisent.
:::

[IMAGE_20]

::: resultat
Il faut semer au moins $14$ graines : le plus petit entier cherché est $n = 14$.
:::

::: attention Erreur fréquente
Garder le sens de l’inégalité en divisant par $\ln 0{,}6$, qui est négatif : on écrirait $n \leqslant 13{,}52$, ce qui est absurde, puisque pour $n = 1$, $1 - 0{,}6 = 0{,}4 < 0{,}999$.
:::

[FIN_CORRECTION]
