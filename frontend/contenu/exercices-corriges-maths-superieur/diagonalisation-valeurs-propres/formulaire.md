---
{
  "slug": "diagonalisation-valeurs-propres",
  "titre": "Exercices corrigés de diagonalisation : valeurs propres et vecteurs propres",
  "titreCourt": "Diagonalisation : valeurs et vecteurs propres",
  "titreSeo": "Exercices corrigés diagonalisation : valeurs et vecteurs propres",
  "description": "4 exercices corrigés de diagonalisation pour la prépa et la licence : valeurs et vecteurs propres, matrices 2 × 2 et 3 × 3, puissances, système différentiel.",
  "chapo": "Polynôme caractéristique, sous-espaces propres, matrice de passage, puissances d’une matrice, matrices non diagonalisables, théorème spectral et système différentiel : 4 exercices de diagonalisation corrigés pas à pas, avec des schémas, pour la prépa et la licence.",
  "resume": "4 exercices : matrice 2 × 2, matrice 3 × 3, diagonalisable ou non, système différentiel",
  "vignette": "carte-exercices-diagonalisation-valeurs-propres",
  "theme": "Diagonalisation : valeurs et vecteurs propres",
  "section": "algebre",
  "niveaux": [
    "Supérieur"
  ],
  "cursus": [
    "BCPST",
    "MP",
    "MPI",
    "PC",
    "PSI",
    "L2"
  ],
  "ordre": 3,
  "publie": "2026-12-14",
  "modifie": "2026-12-14",
  "motsCles": [
    "exercices corrigés diagonalisation",
    "diagonaliser une matrice exercice corrigé",
    "valeurs propres et vecteurs propres exercices corrigés",
    "diagonalisation d’une matrice 3x3",
    "polynôme caractéristique d’une matrice",
    "sous-espace propre et dimension",
    "matrice non diagonalisable exemple",
    "calculer A puissance n avec la diagonalisation",
    "polynôme annulateur et inverse d’une matrice",
    "théorème spectral matrice symétrique réelle",
    "système différentiel linéaire et diagonalisation",
    "réduction des endomorphismes exercices corrigés"
  ],
  "figures": [
    {
      "nom": "matrice-2x2-image-du-carre-unite-par-a",
      "alt": "Repère quadrillé : le carré unité gris, construit sur e₁ = (1, 0) et e₂ = (0, 1), et son image par la matrice A de lignes (4, 1) et (2, 3), le parallélogramme bleu construit sur Ae₁ = (4, 2) et Ae₂ = (1, 3), de quatrième sommet (5, 5)"
    },
    {
      "nom": "polynome-caracteristique-racines-2-et-5-valeurs-propres",
      "alt": "Courbe du polynôme caractéristique χ_A(λ) = λ² − 7λ + 10 = (λ − 2)(λ − 5) : une parabole qui coupe l’axe des abscisses en λ = 2 et λ = 5, points rouges, qui sont les valeurs propres de A ; son minimum, −2,25, est atteint en λ = 3,5"
    },
    {
      "nom": "vecteurs-propres-droites-propres-av-egal-5v-et-2v",
      "alt": "Les deux droites propres de A en pointillés : E₅, la droite y = x, en bleu, et E₂, la droite y = −2x, en orange. Le vecteur v₁ = (1, 1) a pour image Av₁ = (5, 5) = 5v₁, flèche bleu clair sur la même droite ; le vecteur v₂ = (1, −2) a pour image Av₂ = (2, −4) = 2v₂, flèche orange clair"
    },
    {
      "nom": "changement-de-base-a-egal-p-d-p-moins-1",
      "alt": "Schéma du changement de base : en haut, X a pour image AX dans la base canonique (e₁, e₂) ; à gauche, P⁻¹ donne les coordonnées X′ = P⁻¹X dans la base propre (v₁, v₂) ; en bas, D = diag(5, 2) envoie X′ sur DX′ ; à droite, P ramène DX′ en AX. D’où A = PDP⁻¹, avec P de lignes (1, 1) et (1, −2)"
    },
    {
      "nom": "puissances-de-a-direction-de-a-puissance-n-e1",
      "alt": "Le rapport y_n/x_n des coordonnées de Aⁿe₁ pour n de 0 à 6 : 0, 1/2, 7/9 ≈ 0,78, puis 0,91, 0,96, 0,98 et 0,99 ; il tend vers 1, droite rouge en pointillés : Aⁿe₁ se rapproche de la droite propre E₅, d’équation y = x"
    },
    {
      "nom": "matrice-3x3-symetrique-a-diagonaliser",
      "alt": "La matrice A d’ordre 3, de coefficients diagonaux égaux à 2, en bleu, et de coefficients hors de la diagonale égaux à 1, et son produit par le vecteur (x, y, z) : (2x + y + z, x + 2y + z, x + y + 2z)"
    },
    {
      "nom": "sous-espace-propre-plan-x-plus-y-plus-z-egal-0",
      "alt": "Vue en perspective du plan propre E₁, d’équation x + y + z = 0, en vert, avec les vecteurs v₁ = (1, −1, 0) et v₂ = (0, 1, −1) issus de l’origine O, qui l’engendrent"
    },
    {
      "nom": "droite-propre-orthogonale-au-plan-propre",
      "alt": "Le plan E₁ en vert et la droite propre E₄, engendrée par v₃ = (1, 1, 1), en bleu, perpendiculaire au plan, avec un angle droit marqué entre v₃ et v₁ ; la partie de E₄ située sous le plan et cachée par lui est en pointillés"
    },
    {
      "nom": "base-de-vecteurs-propres-matrice-diagonale-1-1-4",
      "alt": "Dans la base (v₁, v₂, v₃) : Av₁ = v₁ et Av₂ = v₂, les vecteurs du plan E₁ ne bougent pas ; Av₃ = 4v₃, la flèche bleu clair est quatre fois plus longue que v₃ sur la droite E₄. D’où D = diag(1, 1, 4)"
    },
    {
      "nom": "inverse-par-polynome-annulateur-a-fois-5i-moins-a",
      "alt": "Produit de la matrice A par la matrice 5I₃ − A, de coefficients 3 sur la diagonale et −1 ailleurs : le résultat est 4I₃, avec des 4 sur la diagonale et des 0 ailleurs ; donc A⁻¹ = (5I₃ − A)/4"
    },
    {
      "nom": "trois-matrices-2x2-image-du-carre-unite",
      "alt": "Les matrices M₁ de lignes (3, 1) et (−1, 1), M₂ de lignes (0, −1) et (1, 0), et M₃ de lignes (1, 2) et (2, 1), avec l’image du carré unité gris par chacune : le parallélogramme de sommets (0, 0), (3, −1), (4, 0) et (1, 1) pour M₁, le carré de sommets (0, 0), (0, 1), (−1, 1) et (−1, 0) pour M₂, le parallélogramme de sommets (0, 0), (1, 2), (3, 3) et (2, 1) pour M₃"
    },
    {
      "nom": "matrice-non-diagonalisable-une-seule-droite-propre",
      "alt": "Pour M₁, seule la droite E₂ d’équation y = −x, en orange, est conservée : w = (1, −1) a pour image M₁w = (2, −2) = 2w ; le vecteur e₁ = (1, 0) a pour image M₁e₁ = (3, −1), qui n’est pas sur la même droite"
    },
    {
      "nom": "rotation-d-un-quart-de-tour-aucune-valeur-propre-reelle",
      "alt": "M₂ est la rotation d’un quart de tour : u = (2, 1), puis M₂u = (−1, 2), M₂²u = −u = (−2, −1) et M₂³u = (1, −2), quatre vecteurs à angle droit sur le cercle de rayon √5 ; aucun vecteur non nul ne reste sur sa droite"
    },
    {
      "nom": "matrice-symetrique-cercle-image-ellipse-axes-propres",
      "alt": "Le cercle unité gris et son image par M₃, une ellipse bleue dont les axes sont les droites propres E₃ (y = x) et E₋₁ (y = −x), perpendiculaires : w₁ = (1, 1)/√2 a pour image 3w₁, demi-grand axe 3, et w₂ = (1, −1)/√2 a pour image −w₂, demi-petit axe 1"
    },
    {
      "nom": "deux-compartiments-systeme-differentiel-lineaire",
      "alt": "Deux compartiments contenant x(t) et y(t) milligrammes : le compartiment 1 envoie x mg par heure vers le compartiment 2, qui en renvoie y mg par heure vers le 1 ; chacun élimine aussi, flèches grises vers le bas, x et y mg par heure"
    },
    {
      "nom": "champ-de-vecteurs-ax-et-droites-propres",
      "alt": "Le champ de vecteurs X ↦ AX : en chaque point, une petite flèche indique la direction de X′ ; sur la droite propre E₋₁ (y = x, en bleu) et sur E₋₃ (y = −x, en orange), les flèches pointent vers l’origine le long de la droite"
    },
    {
      "nom": "portrait-de-phase-trajectoires-tangentes-a-y-egal-x",
      "alt": "Huit trajectoires de solutions, parties de points du cercle de rayon 3 : toutes arrivent à l’origine tangentes à la droite bleue E₋₁ (y = x) ; une solution partie de la droite orange E₋₃ (y = −x) reste sur elle"
    },
    {
      "nom": "solutions-x-t-et-y-t-maximum-de-y",
      "alt": "Courbes de x(t) = 2e^(−t) + e^(−3t), en bleu, qui part de 3 mg, et de y(t) = 2e^(−t) − e^(−3t), en orange, qui part de 1 mg, monte jusqu’à son maximum d’environ 1,09 mg en t ≈ 0,20 h, point rouge, puis décroît ; les deux tendent vers 0"
    },
    {
      "nom": "trajectoire-depuis-3-1-vers-l-origine",
      "alt": "Trajectoire de la solution partie de (3, 1), avec les instants t = 0 ; 0,5 ; 1 et 2 en rouge : elle arrive à l’origine tangente à la droite E₋₁ d’équation y = x, car x − y = 2e^(−3t) tend vers 0 plus vite que x + y = 4e^(−t)"
    },
    {
      "nom": "carte-exercices-diagonalisation-valeurs-propres",
      "alt": "Aperçu : exercices corrigés de diagonalisation du supérieur, avec quatre thèmes (matrice 2 × 2 et puissances, matrice 3 × 3, diagonalisable ou non, sujet type concours) et deux vecteurs propres avec leurs images, sur deux droites propres en pointillés",
      "carte": true
    }
  ],
  "liees": [
    "formulaires/matrices-determinants",
    "formulaires/nombres-complexes",
    "formulaires/equations-differentielles",
    "formulaires/suites"
  ],
  "faq": [
    [
      "Comment diagonaliser une matrice ?",
      "On calcule le polynôme caractéristique et ses racines, les valeurs propres ; pour chacune, on cherche le sous-espace propre en résolvant (A − λI)X = 0. Si les dimensions des sous-espaces propres ont pour somme la taille de la matrice, elle est diagonalisable : P a pour colonnes les vecteurs propres, D les valeurs propres dans le même ordre. Exemple : la matrice de lignes (2, 0) et (1, 3) est triangulaire ; ses valeurs propres sont ses coefficients diagonaux 2 et 3, distincts, donc elle est diagonalisable, avec les vecteurs propres (1, −1) pour 2 et (0, 1) pour 3."
    ],
    [
      "Qu’est-ce qu’une valeur propre et un vecteur propre ?",
      "Un vecteur propre de A est un vecteur X non nul que A envoie sur un multiple de lui-même : AX = λX ; le nombre λ est la valeur propre associée. Géométriquement, A garde la droite de X et la dilate du facteur λ. Exemple : pour la matrice de lignes (6, −2) et (1, 3), le vecteur (2, 1) a pour image (6 × 2 − 2 × 1, 1 × 2 + 3 × 1) = (10, 5) = 5 × (2, 1) : c’est un vecteur propre, de valeur propre 5."
    ],
    [
      "Quand une matrice est-elle diagonalisable ?",
      "Une matrice carrée de taille n est diagonalisable si et seulement si la somme des dimensions de ses sous-espaces propres vaut n. Il suffit qu’elle ait n valeurs propres distinctes, ou qu’elle soit symétrique réelle. Contre-exemple : la matrice de lignes (1, 1) et (0, 1) n’a que la valeur propre 1, double, et son sous-espace propre est la droite engendrée par (1, 0), de dimension 1 et non 2 : elle n’est pas diagonalisable."
    ],
    [
      "Comment calculer la puissance n-ième d’une matrice diagonalisable ?",
      "Si A = PDP⁻¹ avec D diagonale, alors Aⁿ = PDⁿP⁻¹, car les produits P⁻¹P se simplifient, et Dⁿ s’obtient en élevant chaque coefficient diagonal à la puissance n. Exemple : si D = diag(2, 3), alors D⁴ = diag(16, 81). Il reste deux produits de matrices à faire, P × Dⁿ puis le résultat × P⁻¹."
    ],
    [
      "Comment trouver les valeurs propres d’une matrice 2 × 2 ?",
      "Pour une matrice 2 × 2, le polynôme caractéristique s’écrit λ² − tr(A) λ + det(A), où la trace est la somme des coefficients diagonaux. Les valeurs propres sont ses racines. Exemple : si la trace vaut 6 et le déterminant 8, on résout λ² − 6λ + 8 = (λ − 2)(λ − 4) = 0, et les valeurs propres sont 2 et 4 : leur somme est bien 6 et leur produit 8."
    ],
    [
      "Une matrice symétrique réelle est-elle toujours diagonalisable ?",
      "Oui : c’est le théorème spectral. Une matrice symétrique à coefficients réels est diagonalisable dans une base orthonormée de vecteurs propres, avec une matrice de passage orthogonale, dont l’inverse est la transposée. Exemple : la matrice de lignes (4, −2) et (−2, 1) a pour valeurs propres 0 et 5, de vecteurs propres (1, 2) et (2, −1), orthogonaux puisque 1 × 2 + 2 × (−1) = 0."
    ]
  ]
}
---
<!-- optitab:1 -->

::: conseil Comment travailler avec ces exercices
- Les exercices vont du plus simple au **type concours** : une matrice $2 \times 2$ et ses puissances, une matrice $3 \times 3$, trois matrices diagonalisables ou non, puis un système différentiel.
- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape du calcul, le résultat et l’erreur fréquente à éviter.
- **Vérifiez** toujours vos vecteurs propres en calculant leur image : c’est rapide et cela évite de bâtir toute la suite sur une erreur.
:::

| Exercice | Thème | Niveau |
|---|---|---|
| 1 | Diagonaliser une matrice 2 × 2, calculer ses puissances | Facile |
| 2 | Diagonaliser une matrice 3 × 3 symétrique | Moyen |
| 3 | Diagonalisable ou non : trois cas à connaître | Moyen |
| 4 | Système différentiel linéaire à deux compartiments | Type concours |

::: rappel Les définitions et les théorèmes utilisés
- **Valeur propre, vecteur propre** : $\lambda$ est valeur propre de $A \in \mathcal{M}_n(\mathbb{K})$ s’il existe une colonne $X \neq 0$ telle que $AX = \lambda X$ ; $X$ est alors un vecteur propre associé à $\lambda$.
- **Sous-espace propre** : $E_\lambda = \ker(A - \lambda I_n)$, formé du vecteur nul et des vecteurs propres associés à $\lambda$.
- **Polynôme caractéristique** : $\chi_A(\lambda) = \det(\lambda I_n - A)$, dont les racines sont les valeurs propres. Pour une matrice $2 \times 2$ :
$$\chi_A(\lambda) = \lambda^2 - \mathrm{tr}(A)\,\lambda + \det(A)$$
- **Diagonalisable** : $A = PDP^{-1}$ avec $D$ diagonale et $P$ inversible, si et seulement si la somme des dimensions des sous-espaces propres vaut $n$. Il suffit que $A$ ait $n$ valeurs propres distinctes.
- **Trace et déterminant** : dans $\mathbb{C}$, la trace est la somme des valeurs propres et le déterminant leur produit, comptées avec leur multiplicité.
- **Théorème spectral** : une matrice symétrique réelle est diagonalisable dans une base orthonormée, $A = PDP^{\top}$ avec $P^{\top}P = I_n$ ; ses sous-espaces propres sont orthogonaux.
:::

Les déterminants et les inverses de matrices $2 \times 2$ sont rappelés dans le [formulaire des matrices et déterminants](/ressources-gratuites/formulaires/matrices-determinants/), les racines complexes de l’exercice 3 dans le [formulaire des nombres complexes](/ressources-gratuites/formulaires/nombres-complexes/), et les solutions de $z' = \lambda z$, utilisées dans l’exercice 4, dans le [formulaire des équations différentielles](/ressources-gratuites/formulaires/equations-differentielles/).

## Exercice 1 : Diagonaliser une matrice 2 × 2 et calculer ses puissances {Supérieur}

*Polynôme caractéristique, sous-espaces propres, matrice de passage, puissances · Facile · 25 minutes*

On considère la matrice
$$A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$$
Elle transforme les vecteurs de la base canonique $(e_1, e_2)$ de $\mathbb{R}^2$ en $Ae_1 = (4, 2)$ et $Ae_2 = (1, 3)$.

[IMAGE_1]

1. Calculer le polynôme caractéristique $\chi_A(\lambda) = \det(\lambda I_2 - A)$ et en déduire les valeurs propres de $A$.
2. Déterminer les sous-espaces propres de $A$.
3. Justifier que $A$ est diagonalisable, puis trouver une matrice inversible $P$ et une matrice diagonale $D$ telles que $A = PDP^{-1}$.
4. En déduire $A^n$ pour tout entier naturel $n$.

[CORRECTION]

#### Question 1 : Le polynôme caractéristique et les valeurs propres

::: methode
Pour une matrice $2 \times 2$, le polynôme caractéristique ne demande que la trace (la somme des coefficients diagonaux) et le déterminant : $\chi_A(\lambda) = \lambda^2 - \mathrm{tr}(A)\,\lambda + \det(A)$. Les valeurs propres sont ses racines.
:::

::: etape La trace et le déterminant
$\mathrm{tr}(A) = 4 + 3 = 7$ et $\det(A) = 4 \times 3 - 1 \times 2 = 10$.
:::

::: etape Le polynôme et ses racines
$$
\begin{aligned}
\chi_A(\lambda) &= \lambda^2 - 7\lambda + 10 \\
&= (\lambda - 2)(\lambda - 5)
\end{aligned}
$$
On contrôle : la somme des racines, $2 + 5 = 7$, est la trace, et leur produit, $2 \times 5 = 10$, est le déterminant.
:::

[IMAGE_2]

::: resultat
$\chi_A(\lambda) = (\lambda - 2)(\lambda - 5)$ : les valeurs propres de $A$ sont $2$ et $5$.
:::

::: attention Erreur fréquente
Se tromper de signe devant la trace : $\lambda^2 + 7\lambda + 10$ aurait pour racines $-2$ et $-5$, qui ne sont pas des valeurs propres. En effet, $A + 2I_2$ est inversible, puisque son déterminant vaut $6 \times 5 - 1 \times 2 = 28$.
:::

#### Question 2 : Les sous-espaces propres

::: methode
Le sous-espace propre $E_\lambda = \ker(A - \lambda I_2)$ s’obtient en résolvant $(A - \lambda I_2)X = 0$. Comme $\lambda$ est valeur propre, ce système a des solutions non nulles : ses deux équations sont proportionnelles, et une seule suffit.
:::

::: etape Pour la valeur propre 5
$$A - 5I_2 = \begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}$$
Le système se réduit à $-x + y = 0$, soit $y = x$. Donc $E_5 = \mathrm{Vect}(v_1)$ avec $v_1 = (1, 1)$.
:::

::: etape Pour la valeur propre 2
$$A - 2I_2 = \begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}$$
Le système se réduit à $2x + y = 0$, soit $y = -2x$. Donc $E_2 = \mathrm{Vect}(v_2)$ avec $v_2 = (1, -2)$.
:::

::: etape La vérification
$Av_1 = (4 + 1, 2 + 3) = (5, 5) = 5v_1$ et $Av_2 = (4 - 2, 2 - 6) = (2, -4) = 2v_2$.
:::

[IMAGE_3]

::: resultat
$E_5$ est la droite $y = x$, engendrée par $v_1 = (1, 1)$, et $E_2$ est la droite $y = -2x$, engendrée par $v_2 = (1, -2)$. Sur chacune de ces droites, $A$ agit comme une homothétie : de rapport $5$ sur $E_5$, de rapport $2$ sur $E_2$.
:::

::: attention Erreur fréquente
Prendre le vecteur nul comme vecteur propre, ou réduire $E_5$ au seul vecteur $v_1$. Un vecteur propre est non nul par définition, et le sous-espace propre est toute la droite : par exemple, $A(3, 3) = (15, 15)$, donc $(3, 3)$ est aussi un vecteur propre associé à $5$.
:::

#### Question 3 : La matrice de passage et la matrice diagonale

::: methode
Une matrice de taille $n$ qui a $n$ valeurs propres distinctes est diagonalisable. On place les vecteurs propres en colonnes dans $P$, et les valeurs propres, **dans le même ordre**, sur la diagonale de $D$.
:::

::: etape A est diagonalisable
$A$ est de taille $2$ et a deux valeurs propres distinctes, $5$ et $2$ : elle est diagonalisable, et $(v_1, v_2)$ est une base de $\mathbb{R}^2$ formée de vecteurs propres.
:::

::: etape Les matrices P et D
$$
\begin{aligned}
P &= \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix} \\
D &= \begin{pmatrix} 5 & 0 \\ 0 & 2 \end{pmatrix}
\end{aligned}
$$
$\det(P) = 1 \times (-2) - 1 \times 1 = -3$, qui n’est pas nul : $P$ est inversible, et la formule de l’inverse d’une matrice $2 \times 2$ donne
$$P^{-1} = \frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$$
:::

::: etape La vérification, sans inverser
Il suffit de vérifier $AP = PD$ : les colonnes de $AP$ sont $Av_1 = 5v_1$ et $Av_2 = 2v_2$, et ce sont aussi celles de $PD$.
$$AP = \begin{pmatrix} 5 & 2 \\ 5 & -4 \end{pmatrix} = PD$$
:::

[IMAGE_4]

::: resultat
$A = PDP^{-1}$ avec les matrices $P$ et $D$ ci-dessus : dans la base $(v_1, v_2)$, l’endomorphisme de $\mathbb{R}^2$ représenté par $A$ a pour matrice $D = \mathrm{diag}(5, 2)$.
:::

::: attention Erreur fréquente
Ranger les valeurs propres dans un autre ordre que les colonnes de $P$. Avec $D' = \mathrm{diag}(2, 5)$ et la même matrice $P$, on obtient $PD'P^{-1} \neq A$ : la première colonne de $PD'$ vaut $2v_1 = (2, 2)$, alors que $Av_1 = (5, 5)$.
:::

#### Question 4 : Les puissances de A

::: methode
Si $A = PDP^{-1}$, alors $A^n = PD^nP^{-1}$ : dans le produit de $n$ facteurs $PDP^{-1}$, chaque $P^{-1}P$ se simplifie. La puissance d’une matrice diagonale se calcule coefficient par coefficient.
:::

::: etape La puissance de D
$$D^n = \begin{pmatrix} 5^n & 0 \\ 0 & 2^n \end{pmatrix}$$
:::

::: etape Le produit des trois matrices
$$
\begin{aligned}
PD^n &= \begin{pmatrix} 5^n & 2^n \\ 5^n & -2^{n+1} \end{pmatrix} \\
A^n &= \frac{1}{3}\,PD^n\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}
\end{aligned}
$$
On fait le dernier produit ligne par colonne. Contrôle : pour $n = 1$, la formule obtenue donne $\frac{1}{3}\begin{pmatrix} 12 & 3 \\ 6 & 9 \end{pmatrix} = A$, et pour $n = 2$, elle donne bien le produit $A \times A$.
:::

::: etape Le comportement pour n grand
La première colonne de $A^n$ est $A^ne_1 = (x_n, y_n)$, et
$$\frac{y_n}{x_n} = \frac{2 \cdot 5^n - 2^{n+1}}{2 \cdot 5^n + 2^n}$$
Le terme $5^n$ l’emporte sur $2^n$, donc ce rapport tend vers $1$ : $A^ne_1$ se rapproche de la droite propre $E_5$, celle de la plus grande valeur propre.
:::

[IMAGE_5]

::: resultat
Pour tout $n \in \mathbb{N}$ :
$$A^n = \frac{1}{3}\begin{pmatrix} 2 \cdot 5^n + 2^n & 5^n - 2^n \\ 2 \cdot 5^n - 2^{n+1} & 5^n + 2^{n+1} \end{pmatrix}$$
:::

::: attention Erreur fréquente
Élever chaque coefficient de $A$ à la puissance $n$ : pour $n = 2$, on trouverait $\begin{pmatrix} 16 & 1 \\ 4 & 9 \end{pmatrix}$ au lieu de $A^2 = \begin{pmatrix} 18 & 7 \\ 14 & 11 \end{pmatrix}$. Seule une matrice **diagonale** s’élève à la puissance coefficient par coefficient.
:::

[FIN_CORRECTION]

## Exercice 2 : Diagonaliser une matrice 3 × 3 symétrique {Supérieur}

*Rang, dimension d’un sous-espace propre, trace, polynôme annulateur · Moyen · 30 minutes*

On considère la matrice symétrique
$$A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$$

[IMAGE_6]

1. Montrer que $1$ est valeur propre de $A$, et donner la dimension et une base du sous-espace propre $E_1$.
2. Sans calculer le polynôme caractéristique, trouver la dernière valeur propre de $A$ et le sous-espace propre associé.
3. Justifier que $A$ est diagonalisable, et donner une matrice inversible $P$ et une matrice diagonale $D$ telles que $A = PDP^{-1}$.
4. À l’aide des valeurs propres, trouver un polynôme de degré $2$ qui annule $A$. En déduire que $A$ est inversible et calculer $A^{-1}$.

[CORRECTION]

#### Question 1 : La valeur propre 1 et son plan propre

::: methode
$\lambda$ est valeur propre si et seulement si $A - \lambda I_3$ n’est pas inversible, c’est-à-dire si son rang est inférieur à $3$. Le théorème du rang donne alors la dimension du sous-espace propre :
$$\dim E_\lambda = 3 - \mathrm{rg}(A - \lambda I_3)$$
:::

::: etape Le rang de A − I₃
$$A - I_3 = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$$
Ses trois lignes sont égales et non nulles : son rang vaut $1$. Elle n’est donc pas inversible, et $1$ est valeur propre de $A$.
:::

::: etape Le sous-espace propre
$E_1 = \ker(A - I_3)$ est l’ensemble des $(x, y, z)$ tels que $x + y + z = 0$ : c’est un plan, de dimension $3 - 1 = 2$. Il contient $v_1 = (1, -1, 0)$ et $v_2 = (0, 1, -1)$, qui ne sont pas colinéaires : ils en forment une base.
:::

[IMAGE_7]

::: resultat
$1$ est valeur propre de $A$, et $E_1$ est le plan d’équation $x + y + z = 0$, de dimension $2$, de base $(v_1, v_2)$.
:::

::: attention Erreur fréquente
Ne donner qu’un seul vecteur propre, $v_1$ par exemple : on n’aurait qu’une droite, et il manquerait un vecteur pour former une base de vecteurs propres. Le rang tranche : $\mathrm{rg}(A - I_3) = 1$, donc $\dim E_1 = 3 - 1 = 2$, et il faut **deux** vecteurs indépendants.
:::

#### Question 2 : La dernière valeur propre par la trace

::: methode
La trace d’une matrice est la somme de ses valeurs propres, comptées avec leur multiplicité. Quand on les connaît toutes sauf une, la trace donne la dernière sans aucun calcul de déterminant.
:::

::: etape La multiplicité de 1
Comme $\dim E_1 = 2$, la valeur propre $1$ est au moins double. Elle n’est pas triple : sinon la trace vaudrait $1 + 1 + 1 = 3$.
:::

::: etape La trace
$\mathrm{tr}(A) = 2 + 2 + 2 = 6$. La dernière valeur propre $\lambda$ vérifie donc $1 + 1 + \lambda = 6$, soit $\lambda = 4$.
:::

::: etape Le sous-espace propre de 4
Chaque ligne de $A$ a pour somme $4$, donc $A(1, 1, 1) = (4, 4, 4)$ : $v_3 = (1, 1, 1)$ est un vecteur propre associé à $4$. Cette valeur propre est simple, donc $E_4 = \mathrm{Vect}(v_3)$ est une droite. Elle est orthogonale au plan $E_1$, comme l’annonce le théorème spectral : $v_3$ est un vecteur normal du plan $x + y + z = 0$.
:::

[IMAGE_8]

::: resultat
La dernière valeur propre est $4$, et $E_4$ est la droite engendrée par $v_3 = (1, 1, 1)$, orthogonale au plan $E_1$.
:::

::: attention Erreur fréquente
Oublier la multiplicité dans la trace : en écrivant $1 + \lambda = 6$, on trouverait $\lambda = 5$, qui n’est pas une valeur propre. En effet, $A - 5I_3$ est inversible : son déterminant vaut $-16$.
:::

#### Question 3 : La diagonalisation

::: methode
Une matrice est diagonalisable si la somme des dimensions de ses sous-espaces propres est égale à sa taille. On forme alors $P$ avec une base de chaque sous-espace propre, et $D$ avec les valeurs propres dans le même ordre.
:::

::: etape Les dimensions
$\dim E_1 + \dim E_4 = 2 + 1 = 3$ : la famille $(v_1, v_2, v_3)$ est une base de $\mathbb{R}^3$ formée de vecteurs propres, et $A$ est diagonalisable. On pouvait aussi l’affirmer d’emblée : $A$ est symétrique réelle.
:::

::: etape Les matrices P et D
$$
\begin{aligned}
P &= \begin{pmatrix} 1 & 0 & 1 \\ -1 & 1 & 1 \\ 0 & -1 & 1 \end{pmatrix} \\
D &= \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{pmatrix}
\end{aligned}
$$
Le déterminant de $P$, développé selon la première ligne, vaut $1 \times 2 - 0 + 1 \times 1 = 3$ : il n’est pas nul, ce qui confirme que $P$ est inversible.
:::

::: etape La vérification
Les colonnes de $AP$ sont $Av_1 = v_1$, $Av_2 = v_2$ et $Av_3 = 4v_3$, celles de $PD$ aussi. Par exemple :
$$
\begin{aligned}
Av_1 &= (2 - 1, 1 - 2, 1 - 1) \\
&= (1, -1, 0)
\end{aligned}
$$
:::

[IMAGE_9]

::: resultat
$A = PDP^{-1}$ avec $D = \mathrm{diag}(1, 1, 4)$ et $P$ de colonnes $v_1$, $v_2$ et $v_3$ : $A$ laisse fixe chaque vecteur du plan $E_1$ et multiplie par $4$ les vecteurs de la droite $E_4$.
:::

::: attention Erreur fréquente
Mettre dans $P$ deux vecteurs colinéaires du plan $E_1$, par exemple $v_1$ et $-2v_1 = (-2, 2, 0)$ : $P$ n’est alors pas inversible, car son déterminant est nul. Il faut une **base** de chaque sous-espace propre.
:::

#### Question 4 : Un polynôme annulateur et l’inverse de A

::: methode
Si $A = PDP^{-1}$ a pour seules valeurs propres $\lambda_1$ et $\lambda_2$, le polynôme $(X - \lambda_1)(X - \lambda_2)$ annule $A$. Un polynôme annulateur dont le coefficient constant n’est pas nul donne $A^{-1}$ comme un polynôme en $A$.
:::

::: etape Le polynôme annulateur
Avec $A = PDP^{-1}$, on a
$$
\begin{aligned}
&(A - I_3)(A - 4I_3) \\
&= P(D - I_3)(D - 4I_3)P^{-1}
\end{aligned}
$$
Or $D - I_3 = \mathrm{diag}(0, 0, 3)$ et $D - 4I_3 = \mathrm{diag}(-3, -3, 0)$, dont le produit est nul. En développant :
$$A^2 - 5A + 4I_3 = 0$$
:::

::: etape La vérification directe
$$A^2 = \begin{pmatrix} 6 & 5 & 5 \\ 5 & 6 & 5 \\ 5 & 5 & 6 \end{pmatrix} = 5A - 4I_3$$
:::

::: etape L’inverse
On écrit $A(5I_3 - A) = 5A - A^2 = 4I_3$, donc $A$ est inversible, d’inverse $\frac{1}{4}(5I_3 - A)$ :
$$A^{-1} = \frac{1}{4}\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix}$$
:::

[IMAGE_10]

::: resultat
$A^2 - 5A + 4I_3 = 0$, donc $A$ est inversible et $A^{-1} = \frac{1}{4}(5I_3 - A)$. Les valeurs propres de $A^{-1}$ sont les inverses de celles de $A$ : $1$ et $\frac{1}{4}$.
:::

::: attention Erreur fréquente
Conclure de $(A - I_3)(A - 4I_3) = 0$ que $A = I_3$ ou $A = 4I_3$, comme avec des nombres : un produit de deux matrices non nulles peut être nul. Ici, aucune des deux n’est nulle, et pourtant le coefficient en haut à gauche de leur produit vaut $1 \times (-2) + 1 \times 1 + 1 \times 1 = 0$, comme tous les autres.
:::

[FIN_CORRECTION]

[ABONNEMENT]

## Exercice 3 : Diagonalisable ou non, trois cas à connaître {Supérieur}

*Valeur propre double, rotation sans valeur propre réelle, théorème spectral · Moyen · 25 minutes*

On considère les trois matrices :
- $M_1 = \begin{pmatrix} 3 & 1 \\ -1 & 1 \end{pmatrix}$ ;
- $M_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ;
- $M_3 = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$.

Le schéma montre l’image du carré unité par chacune d’elles.

[IMAGE_11]

1. Montrer que $M_1$ n’a qu’une valeur propre et qu’elle n’est pas diagonalisable.
2. Montrer que $M_2$ n’est pas diagonalisable dans $\mathcal{M}_2(\mathbb{R})$, mais qu’elle l’est dans $\mathcal{M}_2(\mathbb{C})$.
3. Diagonaliser $M_3$ dans une base orthonormée.

[CORRECTION]

#### Question 1 : Une valeur propre double et une seule droite propre

::: methode
On calcule le polynôme caractéristique. Si la seule valeur propre est double, la matrice n’est diagonalisable que si le sous-espace propre est de dimension $2$, c’est-à-dire le plan tout entier.
:::

::: etape Le polynôme caractéristique
$\mathrm{tr}(M_1) = 4$ et $\det(M_1) = 3 + 1 = 4$, donc
$$\chi_{M_1}(\lambda) = \lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$$
La seule valeur propre est $2$, double.
:::

::: etape Le sous-espace propre
$$M_1 - 2I_2 = \begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$$
Cette matrice est de rang $1$ : $E_2$ est la droite $x + y = 0$, engendrée par $w = (1, -1)$, de dimension $1$, et non $2$.
:::

::: etape Un argument rapide
Si $M_1$ était diagonalisable, sa matrice diagonale serait $2I_2$, et l’on aurait $M_1 = P(2I_2)P^{-1} = 2I_2$, ce qui est faux.
:::

[IMAGE_12]

::: resultat
$M_1$ a pour seule valeur propre $2$, et son sous-espace propre $E_2$ est une droite : $M_1$ n’est pas diagonalisable. Elle est seulement trigonalisable.
:::

::: attention Erreur fréquente
Croire qu’une matrice est diagonalisable dès que son polynôme caractéristique a toutes ses racines réelles : $(\lambda - 2)^2$ en a deux, et $M_1$ ne l’est pas. Le vecteur $e_1$ n’est pas propre : $M_1e_1 = (3, -1)$ n’est pas colinéaire à $e_1 = (1, 0)$.
:::

#### Question 2 : Une rotation, sans valeur propre réelle

::: methode
Sur $\mathbb{R}$, une matrice sans valeur propre réelle n’est pas diagonalisable. Sur $\mathbb{C}$, une matrice de taille $n$ qui a $n$ valeurs propres complexes distinctes est diagonalisable.
:::

::: etape Aucune valeur propre réelle
$\chi_{M_2}(\lambda) = \lambda^2 + 1$ n’a pas de racine réelle. Géométriquement, $M_2$ est la rotation d’un quart de tour : aucun vecteur non nul n’est envoyé sur un multiple de lui-même.
:::

::: etape Dans les complexes
$\lambda^2 + 1 = (\lambda - i)(\lambda + i)$ : $M_2$ a deux valeurs propres complexes distinctes, $i$ et $-i$, donc elle est diagonalisable dans $\mathcal{M}_2(\mathbb{C})$. On trouve les vecteurs propres et on vérifie :
$$
\begin{aligned}
M_2(1, -i) &= (i, 1) = i(1, -i) \\
M_2(1, i) &= (-i, 1) = -i(1, i)
\end{aligned}
$$
:::

[IMAGE_13]

::: resultat
$M_2$ n’est pas diagonalisable dans $\mathcal{M}_2(\mathbb{R})$, mais elle l’est dans $\mathcal{M}_2(\mathbb{C})$ : $M_2 = P\,\mathrm{diag}(i, -i)\,P^{-1}$, où $P$ a pour colonnes $(1, -i)$ et $(1, i)$.
:::

::: attention Erreur fréquente
Prendre $(1, i)$ comme vecteur propre associé à $i$. Le calcul le dément : $M_2(1, i) = (-i, 1)$, qui vaut $-i(1, i)$ et non $i(1, i) = (i, -1)$. Il faut toujours vérifier un vecteur propre complexe.
:::

#### Question 3 : Une matrice symétrique, dans une base orthonormée

::: methode
Une matrice symétrique réelle est diagonalisable dans une base orthonormée (théorème spectral). On normalise des vecteurs propres orthogonaux pour que $P$ soit orthogonale, et alors $P^{-1} = P^{\top}$.
:::

::: etape Les valeurs propres
$\mathrm{tr}(M_3) = 2$ et $\det(M_3) = 1 - 4 = -3$, donc
$$
\begin{aligned}
\chi_{M_3}(\lambda) &= \lambda^2 - 2\lambda - 3 \\
&= (\lambda - 3)(\lambda + 1)
\end{aligned}
$$
Les valeurs propres sont $3$ et $-1$.
:::

::: etape Les vecteurs propres normés
$M_3 - 3I_2$ a pour lignes $(-2, 2)$ et $(2, -2)$, d’où $y = x$ ; $M_3 + I_2$ a pour lignes $(2, 2)$ et $(2, 2)$, d’où $y = -x$. On normalise :
$$
\begin{aligned}
w_1 &= \tfrac{1}{\sqrt{2}}(1, 1) \\
w_2 &= \tfrac{1}{\sqrt{2}}(1, -1)
\end{aligned}
$$
Ces deux vecteurs sont orthogonaux et de norme $1$.
:::

::: etape La matrice orthogonale
$$P = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$
Elle vérifie $P^{\top}P = I_2$, donc $P^{-1} = P^{\top}$.
:::

[IMAGE_14]

::: resultat
$M_3 = PDP^{\top}$ avec $D = \mathrm{diag}(3, -1)$ et la matrice orthogonale $P$ ci-dessus. Géométriquement, $M_3$ multiplie par $3$ selon $w_1$ et retourne $w_2$ : le cercle unité devient une ellipse dont les axes sont les droites propres $E_3$ et $E_{-1}$.
:::

::: attention Erreur fréquente
Oublier de normaliser les vecteurs propres : avec la matrice $Q$ de colonnes $(1, 1)$ et $(1, -1)$, on a $Q^{\top}Q = 2I_2$, donc $Q^{-1} = \frac{1}{2}Q^{\top}$, et non $Q^{\top}$.
:::

[FIN_CORRECTION]

## Exercice 4 : Système différentiel linéaire à deux compartiments {Supérieur}

*Système X′ = AX, découplage par diagonalisation, comportement en temps long · Type concours · 45 minutes*

Un médicament se répartit entre deux compartiments de l’organisme (modèle simplifié). On note $x(t)$ et $y(t)$ les quantités présentes, en milligrammes, à l’instant $t$, en heures. Le compartiment 1 envoie $x(t)$ milligrammes par heure vers le compartiment 2 et en élimine autant ; de même, le compartiment 2 envoie $y(t)$ milligrammes par heure vers le compartiment 1 et en élimine autant. On admet que
$$
\begin{aligned}
x'(t) &= -2x(t) + y(t) \\
y'(t) &= x(t) - 2y(t)
\end{aligned}
$$
avec $x(0) = 3$ et $y(0) = 1$. On pose $X(t) = \begin{pmatrix} x(t) \\ y(t) \end{pmatrix}$, de sorte que $X' = AX$, avec
$$A = \begin{pmatrix} -2 & 1 \\ 1 & -2 \end{pmatrix}$$

[IMAGE_15]

1. Diagonaliser $A$.
2. On pose $Y = P^{-1}X$. Montrer que $Y' = DY$, et en déduire toutes les solutions du système.
3. Donner $x(t)$ et $y(t)$. Montrer que $y$ commence par augmenter, et calculer l’instant et la valeur de son maximum.
4. Étudier le comportement de $X(t)$ quand $t$ tend vers $+\infty$ : que deviennent $x + y$ et $x - y$ ? À partir de quel instant $x$ et $y$ diffèrent-ils de moins de $1\,\%$ de leur somme ?

[CORRECTION]

#### Question 1 : La diagonalisation de A

::: methode
On diagonalise $A$ comme toute matrice $2 \times 2$ : trace, déterminant, racines du polynôme caractéristique, puis noyaux. $A$ est symétrique réelle, donc ses vecteurs propres seront orthogonaux.
:::

::: etape Les valeurs propres
$\mathrm{tr}(A) = -4$ et $\det(A) = 4 - 1 = 3$, donc
$$
\begin{aligned}
\chi_A(\lambda) &= \lambda^2 + 4\lambda + 3 \\
&= (\lambda + 1)(\lambda + 3)
\end{aligned}
$$
Les valeurs propres sont $-1$ et $-3$.
:::

::: etape Les vecteurs propres
$A + I_2$ a pour lignes $(-1, 1)$ et $(1, -1)$, d’où $y = x$ : $E_{-1}$ est engendré par $(1, 1)$. $A + 3I_2$ a pour lignes $(1, 1)$ et $(1, 1)$, d’où $y = -x$ : $E_{-3}$ est engendré par $(1, -1)$.
:::

::: etape Les matrices
$$
\begin{aligned}
P &= \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \\
D &= \begin{pmatrix} -1 & 0 \\ 0 & -3 \end{pmatrix} \\
P^{-1} &= \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
\end{aligned}
$$
:::

[IMAGE_16]

::: resultat
$A = PDP^{-1}$ avec $D = \mathrm{diag}(-1, -3)$. Le champ de vecteurs $X \mapsto AX$ est dirigé vers l’origine le long des deux droites propres, $y = x$ et $y = -x$.
:::

::: attention Erreur fréquente
Se tromper de signe devant la trace et écrire $\lambda^2 - 4\lambda + 3$ : on trouverait les valeurs propres $1$ et $3$, et des solutions qui explosent, ce qui est absurde ici. La quantité totale ne peut que diminuer : en ajoutant les deux équations, $x' + y' = -(x + y)$, donc $x + y$ est divisée par $e \approx 2{,}72$ chaque heure.
:::

#### Question 2 : Le système découplé et toutes les solutions

::: methode
On change de fonction inconnue en posant $X = PY$, avec $P$ constante, donc $X' = PY'$. Le système devient diagonal, c’est-à-dire découplé : deux équations indépendantes de la forme $z' = \lambda z$, dont les solutions sont $z(t) = z(0)\,e^{\lambda t}$.
:::

::: etape Le système diagonal
$PY' = X' = AX = APY$, donc $Y' = P^{-1}APY = DY$. Avec $Y = (y_1, y_2)$, cela s’écrit :
$$
\begin{aligned}
y_1' &= -y_1 \\
y_2' &= -3y_2
\end{aligned}
$$
:::

::: etape Les solutions
$y_1(t) = ae^{-t}$ et $y_2(t) = be^{-3t}$, avec $a$ et $b$ réels. Donc
$$
\begin{aligned}
X(t) &= PY(t) \\
&= ae^{-t}\begin{pmatrix} 1 \\ 1 \end{pmatrix} + be^{-3t}\begin{pmatrix} 1 \\ -1 \end{pmatrix}
\end{aligned}
$$
:::

[IMAGE_17]

::: resultat
Les solutions sont les fonctions $X(t) = ae^{-t}(1, 1) + be^{-3t}(1, -1)$, avec $a$ et $b$ réels. Toutes tendent vers $0$ : le schéma montre leurs trajectoires dans le plan $(x, y)$.
:::

::: attention Erreur fréquente
Prendre l’exponentielle de chaque coefficient de $tA$, comme si $A$ était diagonale. Pour $t = 1$, on trouverait $x(1) = 3e^{-2} + e^{1} \approx 3{,}12$, plus que $x(0) = 3$, alors que la quantité ne peut que diminuer : la bonne valeur, calculée à la question 3, est $0{,}79$.
:::

#### Question 3 : Les quantités et le maximum de y

::: methode
On fixe $a$ et $b$ grâce aux deux conditions initiales, puis on étudie le signe de la dérivée de $y$.
:::

::: etape Les constantes
$X(0) = (a + b, a - b) = (3, 1)$, donc $a + b = 3$ et $a - b = 1$, soit $a = 2$ et $b = 1$ :
$$
\begin{aligned}
x(t) &= 2e^{-t} + e^{-3t} \\
y(t) &= 2e^{-t} - e^{-3t}
\end{aligned}
$$
:::

::: etape La dérivée de y
$$
\begin{aligned}
y'(t) &= -2e^{-t} + 3e^{-3t} \\
&= e^{-3t}\left(3 - 2e^{2t}\right)
\end{aligned}
$$
$y'(0) = 1$ est positif : $y$ commence par augmenter. $y'(t)$ s’annule quand $e^{2t} = \frac{3}{2}$, soit en $t^* = \frac{1}{2}\ln\frac{3}{2} \approx 0{,}20\,\mathrm{h}$, puis devient négatif.
:::

::: etape La valeur du maximum
En $t^*$, $e^{-t^*} = \sqrt{\frac{2}{3}}$, donc
$$
\begin{aligned}
y(t^*) &= 2\sqrt{\tfrac{2}{3}} - \tfrac{2}{3}\sqrt{\tfrac{2}{3}} \\
&= \tfrac{4}{3}\sqrt{\tfrac{2}{3}} \approx 1{,}09\,\mathrm{mg}
\end{aligned}
$$
:::

[IMAGE_18]

::: resultat
$x(t) = 2e^{-t} + e^{-3t}$ et $y(t) = 2e^{-t} - e^{-3t}$. Le compartiment 2 se remplit d’abord : $y$ atteint son maximum, environ $1{,}09\,\mathrm{mg}$, au bout de $0{,}20\,\mathrm{h}$, soit environ $12$ minutes, puis diminue.
:::

::: attention Erreur fréquente
Échanger $a$ et $b$ : avec $a = 1$ et $b = 2$, on a bien $x(0) = 3$, mais $y(0) = 1 - 2 = -1$, une quantité négative. Il faut vérifier les deux conditions initiales, pas une seule.
:::

#### Question 4 : Le comportement en temps long

::: methode
On revient aux coordonnées dans la base propre : $x + y$ et $x - y$ sont proportionnelles à $y_1$ et à $y_2$, et chacune décroît à sa propre vitesse, en $e^{-t}$ ou en $e^{-3t}$.
:::

::: etape La somme et la différence
$x + y = 4e^{-t}$ et $x - y = 2e^{-3t}$ : les deux tendent vers $0$, donc $X(t)$ tend vers $0$. Mais la différence décroît beaucoup plus vite que la somme.
:::

::: etape La direction d’arrivée
$$\frac{x - y}{x + y} = \frac{e^{-2t}}{2}$$
Ce rapport tend vers $0$ : la trajectoire arrive à l’origine tangente à la droite propre $y = x$, celle de la valeur propre $-1$, la plus proche de $0$.
:::

::: etape Le seuil de 1 %
$\frac{e^{-2t}}{2} < 0{,}01$ équivaut à $e^{-2t} < 0{,}02$, soit $2t > \ln 50$, c’est-à-dire $t > \frac{\ln 50}{2} \approx 1{,}96\,\mathrm{h}$.
:::

[IMAGE_19]

::: resultat
$X(t)$ tend vers $0$ : tout le médicament finit éliminé. $x - y = 2e^{-3t}$ tend vers $0$ plus vite que $x + y = 4e^{-t}$, donc les deux compartiments s’équilibrent : à partir de $1{,}96\,\mathrm{h}$ environ, $x$ et $y$ diffèrent de moins de $1\,\%$ de leur somme.
:::

::: attention Erreur fréquente
Croire que la trajectoire arrive le long de la droite de la valeur propre la plus grande en valeur absolue, $-3$ : c’est l’inverse. Le terme en $e^{-3t}$ disparaît le premier ; à $t = 2$, il vaut $e^{-6} \approx 0{,}0025$, contre $2e^{-2} \approx 0{,}27$ pour le terme en $e^{-t}$.
:::

[FIN_CORRECTION]
