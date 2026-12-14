---
{
  "slug": "topologie-boules-ouverts-fermes",
  "titre": "Exercices corrigés de topologie : boules ouvertes et fermées, ouverts et fermés",
  "titreCourt": "Topologie : boules, ouverts, fermés",
  "titreSeo": "Exercices corrigés topologie : boule ouverte, ouvert, fermé",
  "description": "4 exercices corrigés de topologie pour la prépa et la licence : normes, boules ouvertes et fermées, ouverts et fermés, adhérence et normes non équivalentes.",
  "chapo": "Normes du plan et leurs boules, parties ouvertes ou fermées, intérieur, adhérence et frontière, puis deux normes non équivalentes sur un espace de fonctions : 4 exercices de topologie corrigés pas à pas, avec des schémas, pour la prépa et la licence.",
  "resume": "4 exercices : normes et boules, ouverts et fermés, adhérence, normes non équivalentes",
  "vignette": "carte-exercices-topologie-boules-ouverts-fermes",
  "theme": "Topologie : boules, ouverts, fermés",
  "section": "analyse",
  "niveaux": [
    "Supérieur"
  ],
  "cursus": [
    "MP",
    "MPI",
    "PC",
    "PSI",
    "L2",
    "L3"
  ],
  "ordre": 1,
  "publie": "2026-12-14",
  "modifie": "2026-12-14",
  "motsCles": [
    "exercices corrigés topologie",
    "boule ouverte boule fermée exercice corrigé",
    "montrer qu’un ensemble est ouvert",
    "montrer qu’une partie est fermée",
    "ouvert et fermé exercice corrigé",
    "adhérence intérieur frontière exercice corrigé",
    "normes équivalentes exercice corrigé",
    "norme 1 norme 2 norme infinie boule unité",
    "caractérisation séquentielle des fermés",
    "image réciproque d’un ouvert par une application continue",
    "densité de Q dans R",
    "topologie des espaces vectoriels normés prépa"
  ],
  "figures": [
    {
      "nom": "points-a-et-b-et-normes-1-2-et-infinie-du-plan",
      "alt": "Repère quadrillé avec les points A(−1, 3) et B(2, −1), et les formules des trois normes d’un vecteur u = (x, y) : la norme 1, |x| + |y|, en orange ; la norme euclidienne, racine carrée de x² + y², en bleu ; la norme infinie, le plus grand des nombres |x| et |y|, en vert"
    },
    {
      "nom": "distance-de-a-a-b-pour-les-normes-1-2-et-infinie-7-5-et-4",
      "alt": "Les points A(−1, 3) et B(2, −1) dans un repère quadrillé : le chemin orange va de A à B en suivant le quadrillage, 3 vers la droite puis 4 vers le bas, donc d₁(A, B) = 3 + 4 = 7 ; le segment bleu [AB] mesure d₂(A, B) = 5 ; l’accolade verte marque le plus grand des deux déplacements, d∞(A, B) = max(3, 4) = 4"
    },
    {
      "nom": "boules-unites-des-normes-1-2-et-infinie-losange-disque-carre",
      "alt": "Les trois boules unités fermées du plan, centrées en 0 : le losange orange D₁(1), |x| + |y| ⩽ 1, de sommets (1, 0), (0, 1), (−1, 0) et (0, −1) ; le disque bleu D₂(1), x² + y² ⩽ 1 ; le carré vert D∞(1), |x| ⩽ 1 et |y| ⩽ 1, de sommets (1, 1), (−1, 1), (−1, −1) et (1, −1)"
    },
    {
      "nom": "inclusions-des-boules-unites-et-normes-equivalentes-du-plan",
      "alt": "Le losange orange D₁(1), le disque bleu D₂(1), le carré vert D∞(1) et le grand losange orange D₁(2) de sommets (2, 0), (0, 2), (−2, 0) et (0, −2), emboîtés : D₁(1) ⊂ D₂(1) ⊂ D∞(1) ⊂ D₁(2). Les trois boules unités se touchent en (1, 0), où les trois normes valent 1 ; le carré touche le grand losange en ses quatre sommets rouges, comme (1, 1), où ‖u‖₁ = 2 = 2‖u‖∞"
    },
    {
      "nom": "boule-ouverte-est-un-ouvert-rayon-2-moins-racine-de-2",
      "alt": "La boule ouverte B(0, 2) de la norme euclidienne, bord en pointillés bleus, et le point x = (1, 1), à la distance √2 du centre ; la petite boule orange B(x, ρ), de rayon ρ = 2 − √2 ≈ 0,59, est incluse dans la grande et touche son bord au point (√2, √2)"
    },
    {
      "nom": "trois-parties-du-plan-u-h-et-s-a-etudier",
      "alt": "Trois parties du plan dessinées avec leurs bords en gris : U, la zone comprise entre la parabole y = x² − 1 et la droite y = 1, définie par x² − 1 < y < 1 ; H, les deux branches de l’hyperbole xy = 1 ; S, le carré [0, 1[ × [0, 1[. La question posée : leurs bords leur appartiennent-ils ?"
    },
    {
      "nom": "partie-ouverte-entre-une-parabole-et-une-droite-non-fermee",
      "alt": "La partie U entre la parabole y = x² − 1 et la droite y = 1, avec ses bords en pointillés bleus, qui ne lui appartiennent pas : U est ouvert. Les points u_n = (0, 1 − 1/n) de U montent vers le point (0, 1), rond vide rouge, qui n’est pas dans U : U n’est pas fermé"
    },
    {
      "nom": "hyperbole-xy-egal-1-partie-fermee-non-ouverte-non-bornee",
      "alt": "Les deux branches de l’hyperbole H d’équation xy = 1 en trait plein bleu : H est fermé. La boule orange de centre (1, 1) contient un point rouge hors de H : H n’est pas ouvert. Les points (n, 1/n) de H, pour n = 2, 3 et 4, s’éloignent sans fin : H n’est pas borné"
    },
    {
      "nom": "carre-semi-ouvert-ni-ouvert-ni-ferme-suite-qui-sort",
      "alt": "Le carré S = [0, 1[ × [0, 1[ : bords gauche et bas en trait plein (dans S), bords droit et haut en pointillés (hors de S), coin (0, 0) plein et trois autres coins en ronds vides. La boule orange autour de (0, 1/2) déborde à gauche de S : S n’est pas ouvert. Les points s_n = (1 − 1/n, 1/2) de S tendent vers (1, 1/2), rond vide rouge hors de S : S n’est pas fermé"
    },
    {
      "nom": "intersection-de-boules-ouvertes-et-reunion-de-boules-fermees",
      "alt": "À gauche, les cercles en pointillés bleus des boules ouvertes B(0, 1 + 1/n), de rayons 2, 3/2, 4/3, 5/4 et 6/5, se resserrent sur le disque vert B_f(0, 1), bord en trait plein, qui est leur intersection. À droite, les cercles pleins des boules fermées B_f(0, 1 − 1/n), de rayons 1/2, 2/3, 3/4, 4/5 et 5/6, grandissent vers le disque vert B(0, 1), bord en pointillés, qui est leur réunion"
    },
    {
      "nom": "parties-a-et-b-de-la-droite-reelle-a-etudier",
      "alt": "Deux droites réelles : en haut, A = [0, 1[ ∪ {2}, un segment bleu de 0 (point plein) à 1 (rond vide) et le point isolé 2 ; en bas, l’ensemble B des points 1, 1/2, 1/3, 1/4 et suivants, tracés jusqu’à 1/10, qui se resserrent en allant vers la gauche"
    },
    {
      "nom": "interieur-adherence-et-frontiere-de-0-1-union-2",
      "alt": "Trois droites réelles pour A = [0, 1[ ∪ {2} : l’intérieur ]0, 1[ en vert, sans ses extrémités ; l’adhérence [0, 1] ∪ {2} en bleu ; la frontière {0, 1, 2}, trois points rouges"
    },
    {
      "nom": "adherence-de-l-ensemble-des-1-sur-n-point-limite-0",
      "alt": "Les points 1/n de B sur la droite réelle, qui s’accumulent près de 0, et le point 0 en rouge : la suite 1/n tend vers 0, donc 0 est adhérent à B sans appartenir à B, et B n’est pas fermé. Une accolade orange autour de 1/2 rappelle qu’aucun intervalle centré en 1/2 n’est inclus dans B"
    },
    {
      "nom": "densite-de-q-dans-r-approximations-decimales-de-racine-de-2",
      "alt": "Trois droites graduées, chacune une loupe ×10 de la précédente : √2, repère rouge, est entre 1 et 2, puis entre 1,4 et 1,5, puis entre 1,41 et 1,42 ; les rationnels orange q₁ = 1,4, q₂ = 1,41 et q₃ = 1,414 vérifient 0 ⩽ √2 − qₙ < 10⁻ⁿ et tendent vers √2"
    },
    {
      "nom": "adherence-de-la-boule-ouverte-et-interieur-de-la-boule-fermee",
      "alt": "Une boule de centre a et de rayon r, sa sphère S(a, r) en rouge et un point x de cette sphère : les points bleus x_n = a + (1 − 1/n)(x − a) sont dans la boule ouverte B(a, r) et tendent vers x ; les points orange y_n = a + (1 + 1/n)(x − a) sont hors de la boule fermée et tendent aussi vers x. Donc x est adhérent à B(a, r) mais n’est pas intérieur à B_f(a, r)"
    },
    {
      "nom": "norme-infinie-et-norme-1-d-une-fonction-continue",
      "alt": "Une fonction f sur [0, 1], la fonction affine 1 − 3t en pointillés gris, et sa valeur absolue |f| en bleu : la norme infinie est la plus grande valeur de |f|, marquée par la droite verte en pointillés, et la norme 1 est l’aire orange sous la courbe de |f|"
    },
    {
      "nom": "normes-de-sin-pi-t-norme-infinie-1-et-norme-1-2-sur-pi",
      "alt": "Courbe de sin(πt) sur [0, 1], de maximum 1 atteint en t = 1/2 (point rouge) : la norme infinie vaut 1, c’est la hauteur du rectangle vert en pointillés, d’aire 1 ; la norme 1 est l’aire orange sous la courbe, 2/π ≈ 0,64, plus petite"
    },
    {
      "nom": "fonctions-t-puissance-n-norme-1-egale-1-sur-n-plus-1",
      "alt": "Les courbes de t, t², t⁵ et t²⁰ sur [0, 1] (n = 1 en bleu, 2 en vert, 5 en orange et 20 en rouge) passent toutes par le point (1, 1) : leur norme infinie vaut 1, mais les aires sous les courbes valent 1/2, 1/3, 1/6 et 1/21, donc la norme 1 de tⁿ, 1/(n + 1), tend vers 0 ; l’aire sous t²⁰ est colorée en rouge"
    },
    {
      "nom": "boule-de-la-norme-infinie-autour-de-h-hors-de-f",
      "alt": "La courbe bleue de h(t) = 0,6 + t − t², avec h(0) = 0,6, entourée de la bande verte des fonctions à une distance de h inférieure à 0,6 pour la norme infinie ; une fonction orange g de cette bande vérifie g(0) > 0, car en t = 0 la bande est ]0, 1,2[ ; le point (0, 0), rond vide rouge, est exclu, donc aucune fonction de la bande n’est dans F"
    },
    {
      "nom": "fonctions-gn-dans-f-qui-tendent-vers-1-en-norme-1",
      "alt": "Les fonctions g_n(t) = min(nt, 1) pour n = 2, 4 et 10, en bleu : elles partent de (0, 0), montent jusqu’à (1/n, 1), puis valent 1 ; la fonction constante 1, en rouge clair, vaut 1 en 0. L’aire orange du triangle entre g₄ et 1 vaut 1/8 ; en général, la norme 1 de g_n − 1 vaut 1/(2n), qui tend vers 0"
    },
    {
      "nom": "carte-exercices-topologie-boules-ouverts-fermes",
      "alt": "Aperçu : exercices corrigés de topologie du supérieur, avec quatre thèmes (normes et boules, ouverts et fermés, intérieur et adhérence, sujet type concours) et les trois boules unités du plan, losange, disque et carré emboîtés",
      "carte": true
    }
  ],
  "liees": [
    "formulaires/suites",
    "formulaires/limites",
    "formulaires/methodes-d-integration",
    "formulaires/produit-scalaire"
  ],
  "faq": [
    [
      "Quelle est la différence entre une boule ouverte et une boule fermée ?",
      "La boule ouverte de centre a et de rayon r contient les points à une distance de a strictement inférieure à r ; la boule fermée contient aussi ceux qui sont exactement à la distance r, c’est-à-dire la sphère. Exemple dans le plan avec la norme euclidienne : le point (5, 12) est à la distance 13 de l’origine ; il appartient à la boule fermée de centre O et de rayon 13, mais pas à la boule ouverte."
    ],
    [
      "Comment montrer qu’un ensemble est ouvert ?",
      "Le plus rapide est de l’écrire comme l’image réciproque d’un intervalle ouvert par une fonction continue, ou comme une réunion d’ouverts, ou comme une intersection d’un nombre fini d’ouverts. Exemple : l’ensemble des points (x, y) du plan tels que x + 2y > 3 est l’image réciproque de ]3, +∞[ par la fonction continue (x, y) ↦ x + 2y ; c’est un ouvert. Sinon, on revient à la définition : autour de chaque point, il faut trouver une boule incluse dans l’ensemble."
    ],
    [
      "Comment montrer qu’une partie est fermée ?",
      "On montre que son complémentaire est ouvert, ou qu’elle est l’image réciproque d’un fermé par une fonction continue, ou on utilise les suites : la limite de toute suite convergente de points de la partie doit encore être dans la partie. Exemple : le cercle d’équation x² + y² = 9 est l’image réciproque de {9} par la fonction continue (x, y) ↦ x² + y², donc c’est un fermé."
    ],
    [
      "Une partie peut-elle être à la fois ouverte et fermée, ou ni l’un ni l’autre ?",
      "Dans un espace vectoriel normé, l’ensemble vide et l’espace tout entier sont à la fois ouverts et fermés, et ce sont les seuls. Mais beaucoup de parties ne sont ni ouvertes ni fermées : l’intervalle [2, 5[ de R contient 2 sans contenir d’intervalle centré en 2, et la suite 5 − 1/n de points de [2, 5[ converge vers 5, qui n’y est pas."
    ],
    [
      "Que sont l’intérieur, l’adhérence et la frontière d’une partie ?",
      "L’intérieur est le plus grand ouvert inclus dans la partie, l’adhérence le plus petit fermé qui la contient, et la frontière est l’adhérence privée de l’intérieur. Exemple dans R : pour l’intervalle ]−1, 3], l’intérieur est ]−1, 3[, l’adhérence est [−1, 3] et la frontière est formée des deux points −1 et 3."
    ],
    [
      "Que veut dire que deux normes sont équivalentes ?",
      "Deux normes N et N′ sont équivalentes s’il existe deux réels a > 0 et b > 0 tels que a N(x) ⩽ N′(x) ⩽ b N(x) pour tout x. Elles ont alors les mêmes ouverts, les mêmes fermés et les mêmes suites convergentes. En dimension finie, toutes les normes sont équivalentes : dans R³, par exemple, la norme infinie est inférieure ou égale à la norme euclidienne, elle-même inférieure ou égale à √3 fois la norme infinie ; pour (1, 1, 1), elles valent 1 et √3 ≈ 1,73."
    ]
  ]
}
---
<!-- optitab:1 -->

::: conseil Comment travailler avec ces exercices
- Les exercices vont du plus simple au **type concours** : normes et boules du plan, parties ouvertes ou fermées, intérieur et adhérence, puis deux normes sur un espace de fonctions.
- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape du raisonnement, le résultat et l’erreur fréquente à éviter.
- Faites toujours un **dessin** : il suggère la réponse, que la démonstration justifie ensuite avec les définitions.
:::

| Exercice | Thème | Niveau |
|---|---|---|
| 1 | Normes du plan, boules ouvertes et fermées | Facile |
| 2 | Montrer qu’une partie est ouverte ou fermée | Moyen |
| 3 | Intérieur, adhérence et frontière | Moyen |
| 4 | Deux normes non équivalentes sur un espace de fonctions | Type concours |

::: rappel Les définitions et les théorèmes utilisés
- **Norme** sur un espace vectoriel $E$ : une application $N : E \to [0, +\infty[$ telle que $N(x) = 0$ seulement pour $x = 0$, $N(\lambda x) = |\lambda|\,N(x)$ et $N(x + y) \leqslant N(x) + N(y)$ (inégalité triangulaire).
- **Boules** : la boule ouverte $B(a, r) = \{x \in E : \|x - a\| < r\}$ et la boule fermée $B_f(a, r) = \{x \in E : \|x - a\| \leqslant r\}$.
- **Ouvert** : $U$ est ouvert si, pour tout $x \in U$, il existe $\rho > 0$ tel que $B(x, \rho) \subset U$. **Fermé** : $F$ est fermé si son complémentaire est ouvert ; de façon équivalente, la limite de toute suite convergente de points de $F$ est dans $F$ (caractérisation séquentielle).
- **Opérations** : une réunion quelconque d’ouverts et une intersection finie d’ouverts sont des ouverts ; une intersection quelconque de fermés et une réunion finie de fermés sont des fermés.
- **Image réciproque** : si $f : E \to \mathbb{R}$ est continue, $f^{-1}(I)$ est ouvert pour tout intervalle ouvert $I$, et fermé pour tout fermé $I$ de $\mathbb{R}$ (un intervalle fermé, un singleton).
- **Intérieur, adhérence, frontière** : $x$ est intérieur à $A$ si une boule de centre $x$ est incluse dans $A$ ; $x$ est adhérent à $A$ si toute boule de centre $x$ rencontre $A$, autrement dit si $x$ est la limite d’une suite de points de $A$. On note $\mathring{A}$ l’intérieur, $\overline{A}$ l’adhérence et $\mathrm{Fr}(A) = \overline{A} \setminus \mathring{A}$ la frontière.
- **Normes équivalentes** : $N$ et $N'$ sont équivalentes s’il existe $a > 0$ et $b > 0$ tels que $a N \leqslant N' \leqslant b N$ ; elles ont alors les mêmes ouverts et les mêmes fermés. En dimension finie, toutes les normes sont équivalentes.
:::

Les limites de suites utilisées dans les démonstrations sont rappelées dans le [formulaire des suites](/ressources-gratuites/formulaires/suites/), les intégrales de l’exercice 4 dans le [formulaire des méthodes d’intégration](/ressources-gratuites/formulaires/methodes-d-integration/), et la norme euclidienne est celle du [produit scalaire](/ressources-gratuites/formulaires/produit-scalaire/).

## Exercice 1 : Normes du plan, boules ouvertes et boules fermées {Supérieur}

*Normes 1, euclidienne et infinie, boules unités, inégalités entre normes · Facile · 25 minutes*

Pour $u = (x, y) \in \mathbb{R}^2$, on pose :
- $\|u\|_1 = |x| + |y|$ (norme 1) ;
- $\|u\|_2 = \sqrt{x^2 + y^2}$ (norme euclidienne) ;
- $\|u\|_\infty = \max\left(|x|, |y|\right)$ (norme infinie).

On admet que ce sont trois normes sur $\mathbb{R}^2$. Pour $k \in \{1, 2, \infty\}$ et $r > 0$, on note $D_k(r) = \left\{u \in \mathbb{R}^2 : \|u\|_k \leqslant r\right\}$ la boule fermée de centre $0$ et de rayon $r$ pour la norme $\|\cdot\|_k$. Enfin, $A = (-1, 3)$ et $B = (2, -1)$.

[IMAGE_1]

1. Calculer la distance de $A$ à $B$ pour chacune des trois normes, c’est-à-dire $\|B - A\|_1$, $\|B - A\|_2$ et $\|B - A\|_\infty$.
2. Dessiner les trois boules unités $D_1(1)$, $D_2(1)$ et $D_\infty(1)$.
3. Montrer que, pour tout $u \in \mathbb{R}^2$, $\|u\|_\infty \leqslant \|u\|_2 \leqslant \|u\|_1 \leqslant 2\|u\|_\infty$. En déduire des inclusions entre les boules $D_1(1)$, $D_2(1)$, $D_\infty(1)$ et $D_1(2)$, et que les trois normes sont équivalentes.
4. Soit $\|\cdot\|$ une norme quelconque sur un espace vectoriel $E$. Montrer que la boule ouverte $B(a, r)$ est un ouvert et que la boule fermée $B_f(a, r)$ est un fermé. On commencera par trouver, pour la norme euclidienne de $\mathbb{R}^2$, un réel $\rho > 0$ tel que $B\left((1, 1), \rho\right) \subset B\left((0, 0), 2\right)$.

[CORRECTION]

#### Question 1 : La distance de A à B pour trois normes

::: methode
La distance associée à une norme est $d(A, B) = \|B - A\|$ : on calcule d’abord le vecteur $B - A$, puis on applique chaque formule, sans oublier les valeurs absolues.
:::

::: etape Le vecteur de A à B
$B - A = \left(2 - (-1), -1 - 3\right) = (3, -4)$.
:::

::: etape Les trois normes de ce vecteur
$$
\begin{aligned}
\|B - A\|_1 &= |3| + |-4| = 7 \\
\|B - A\|_2 &= \sqrt{3^2 + (-4)^2} \\
&= \sqrt{25} = 5 \\
\|B - A\|_\infty &= \max(3, 4) = 4
\end{aligned}
$$
La norme 1 mesure le chemin qui suit le quadrillage (3 vers la droite, puis 4 vers le bas), la norme euclidienne la longueur du segment $[AB]$ (théorème de Pythagore), la norme infinie le plus grand des deux déplacements.
:::

[IMAGE_2]

::: resultat
$d_1(A, B) = 7$, $d_2(A, B) = 5$ et $d_\infty(A, B) = 4$ : la distance dépend de la norme choisie, et l’on a bien $4 \leqslant 5 \leqslant 7$.
:::

::: attention Erreur fréquente
Oublier les valeurs absolues dans la norme 1 : $3 + (-4) = -1$ ne peut pas être une distance, car une norme est toujours positive. Il faut écrire $|3| + |-4| = 3 + 4 = 7$.
:::

#### Question 2 : Les boules unités des trois normes

::: methode
Pour dessiner $\{u : \|u\| \leqslant 1\}$, on étudie d’abord le quart de plan $x \geqslant 0$, $y \geqslant 0$, où les valeurs absolues disparaissent, puis on complète par symétrie : aucune des trois normes ne change quand on remplace $x$ par $-x$ ou $y$ par $-y$.
:::

::: etape La norme 1 donne un losange
Pour $x \geqslant 0$ et $y \geqslant 0$, $\|u\|_1 \leqslant 1$ s’écrit $x + y \leqslant 1$ : c’est le triangle situé sous la droite d’équation $x + y = 1$. Par symétrie, $D_1(1)$ est le losange (un carré posé sur une pointe) de sommets $(1, 0)$, $(0, 1)$, $(-1, 0)$ et $(0, -1)$.
:::

::: etape La norme euclidienne donne un disque
$\|u\|_2 \leqslant 1$ s’écrit $x^2 + y^2 \leqslant 1$ : $D_2(1)$ est le disque de centre $0$ et de rayon $1$, bord compris.
:::

::: etape La norme infinie donne un carré
$\|u\|_\infty \leqslant 1$ signifie $|x| \leqslant 1$ et $|y| \leqslant 1$ : $D_\infty(1)$ est le carré $[-1, 1] \times [-1, 1]$, de sommets $(1, 1)$, $(-1, 1)$, $(-1, -1)$ et $(1, -1)$.
:::

[IMAGE_3]

::: resultat
$D_1(1)$ est le losange de sommets $(\pm 1, 0)$ et $(0, \pm 1)$, $D_2(1)$ le disque unité et $D_\infty(1)$ le carré $[-1, 1] \times [-1, 1]$. Une boule n’est ronde que pour la norme euclidienne.
:::

::: attention Erreur fréquente
Échanger le losange et le carré. Un test suffit : le point $(1, 1)$ vérifie $\|(1, 1)\|_\infty = 1$, il est donc sur le bord de $D_\infty(1)$, qui est le carré ; mais $\|(1, 1)\|_1 = 2 > 1$, il n’est pas dans $D_1(1)$.
:::

#### Question 3 : Comparer les normes et emboîter les boules

::: methode
On compare les carrés, car tous les nombres sont positifs, ou on majore chaque terme par le plus grand. Une inégalité $N \leqslant N'$ entre deux normes donne l’inclusion des boules **dans l’autre sens** : si $N'(u) \leqslant 1$, alors $N(u) \leqslant 1$.
:::

::: etape Les trois inégalités
Soit $u = (x, y)$. D’une part :
$$
\begin{aligned}
\|u\|_\infty^2 &= \max\left(x^2, y^2\right) \\
&\leqslant x^2 + y^2 = \|u\|_2^2
\end{aligned}
$$
donc $\|u\|_\infty \leqslant \|u\|_2$. D’autre part :
$$
\begin{aligned}
\|u\|_1^2 &= x^2 + y^2 + 2|x|\,|y| \\
&\geqslant x^2 + y^2 = \|u\|_2^2
\end{aligned}
$$
donc $\|u\|_2 \leqslant \|u\|_1$. Enfin, $|x| \leqslant \|u\|_\infty$ et $|y| \leqslant \|u\|_\infty$, donc $\|u\|_1 = |x| + |y| \leqslant 2\|u\|_\infty$.
:::

::: etape Les inclusions des boules
Si $\|u\|_1 \leqslant 1$, alors $\|u\|_2 \leqslant \|u\|_1 \leqslant 1$ : $D_1(1) \subset D_2(1)$. De même, $D_2(1) \subset D_\infty(1)$. Enfin, si $\|u\|_\infty \leqslant 1$, alors $\|u\|_1 \leqslant 2$ : le carré $D_\infty(1)$ est inclus dans $D_1(2)$, le losange de sommets $(\pm 2, 0)$ et $(0, \pm 2)$.
:::

::: etape Les constantes sont les meilleures possibles
Pour $u = (1, 0)$, les trois normes valent $1$ : les deux premières inégalités sont des égalités. Pour $u = (1, 1)$, $\|u\|_1 = 2 = 2\|u\|_\infty$ : la constante $2$ ne peut pas être diminuée. Sur le dessin, le carré touche le grand losange en ses quatre sommets.
:::

[IMAGE_4]

::: resultat
$\|u\|_\infty \leqslant \|u\|_2 \leqslant \|u\|_1 \leqslant 2\|u\|_\infty$, donc $D_1(1) \subset D_2(1) \subset D_\infty(1) \subset D_1(2)$. Chaque norme est encadrée par des multiples des deux autres : les trois normes sont équivalentes, comme toutes les normes d’un espace de dimension finie.
:::

::: attention Erreur fréquente
Retourner les inclusions : la norme la plus grande a la boule la plus petite. Le point $u = \left(\tfrac{3}{5}, \tfrac{3}{5}\right)$ le montre : $\|u\|_2 = \tfrac{3\sqrt{2}}{5} \approx 0{,}85 \leqslant 1$, donc $u \in D_2(1)$, mais $\|u\|_1 = \tfrac{6}{5} > 1$, donc $u \notin D_1(1)$.
:::

#### Question 4 : Une boule ouverte est un ouvert, une boule fermée est un fermé

::: methode
Pour montrer qu’une partie $U$ est ouverte, on prend un point $x$ quelconque de $U$ et on **construit** un rayon $\rho > 0$ tel que $B(x, \rho) \subset U$ ; l’outil est l’inégalité triangulaire. Pour un fermé, on montre que le complémentaire est ouvert.
:::

::: etape Un exemple avec la norme euclidienne
Le point $x = (1, 1)$ vérifie $\|x\|_2 = \sqrt{2} < 2$. Posons $\rho = 2 - \sqrt{2} > 0$. Si $\|y - x\|_2 < \rho$, alors :
$$
\begin{aligned}
\|y\|_2 &\leqslant \|y - x\|_2 + \|x\|_2 \\
&< \left(2 - \sqrt{2}\right) + \sqrt{2} = 2
\end{aligned}
$$
donc $B(x, \rho) \subset B(0, 2)$.
:::

::: etape La boule ouverte dans le cas général
Soit $x \in B(a, r)$ et $\rho = r - \|x - a\| > 0$. Pour $y \in B(x, \rho)$ :
$$
\begin{aligned}
\|y - a\| &\leqslant \|y - x\| + \|x - a\| \\
&< \rho + \|x - a\| = r
\end{aligned}
$$
donc $y \in B(a, r)$. Ainsi $B(x, \rho) \subset B(a, r)$ : la boule ouverte est un ouvert.
:::

::: etape La boule fermée
Soit $x$ dans le complémentaire de $B_f(a, r)$, c’est-à-dire $\|x - a\| > r$, et $\rho = \|x - a\| - r > 0$. Pour $y \in B(x, \rho)$, l’inégalité triangulaire donne :
$$
\begin{aligned}
\|y - a\| &\geqslant \|x - a\| - \|y - x\| \\
&> \|x - a\| - \rho = r
\end{aligned}
$$
donc $y \notin B_f(a, r)$. Le complémentaire de $B_f(a, r)$ est ouvert : $B_f(a, r)$ est un fermé.
:::

[IMAGE_5]

::: resultat
Avec $\rho = 2 - \sqrt{2} \approx 0{,}59$, on a $B\left((1, 1), \rho\right) \subset B\left((0, 0), 2\right)$. En général, pour $x \in B(a, r)$, le rayon $\rho = r - \|x - a\|$ convient : pour n’importe quelle norme, toute boule ouverte est un ouvert, et toute boule fermée est un fermé.
:::

::: attention Erreur fréquente
Prendre le même rayon que la grande boule. Avec $\rho = 2$, la boule $B\left((1, 1), 2\right)$ contient le point $(2, 2)$, car $\|(2, 2) - (1, 1)\|_2 = \sqrt{2} < 2$ ; pourtant $\|(2, 2)\|_2 = 2\sqrt{2} \approx 2{,}83 > 2$ : ce point sort de $B\left((0, 0), 2\right)$.
:::

[FIN_CORRECTION]

## Exercice 2 : Montrer qu’une partie du plan est ouverte ou fermée {Supérieur}

*Image réciproque par une fonction continue, suites, réunions et intersections · Moyen · 30 minutes*

On munit $\mathbb{R}^2$ de la norme euclidienne ; en dimension finie, le choix de la norme ne change ni les ouverts ni les fermés. On considère les parties suivantes :
- $U = \left\{(x, y) \in \mathbb{R}^2 : x^2 - 1 < y < 1\right\}$ ;
- $H = \left\{(x, y) \in \mathbb{R}^2 : xy = 1\right\}$ ;
- $S = \left[0, 1\right[ \times \left[0, 1\right[$.

[IMAGE_6]

1. Montrer que $U$ est un ouvert de $\mathbb{R}^2$. Est-il fermé ?
2. Montrer que $H$ est un fermé de $\mathbb{R}^2$. Est-il ouvert ? Est-il borné ?
3. Montrer que $S$ n’est ni ouvert ni fermé.
4. Pour $n \in \mathbb{N}^*$, on note $B_n = B\left(0, 1 + \tfrac{1}{n}\right)$ la boule ouverte de centre $0$ et de rayon $1 + \tfrac{1}{n}$. Déterminer l’intersection des $B_n$ pour $n \geqslant 1$ : est-ce un ouvert ? Déterminer de même la réunion des boules fermées $B_f\left(0, 1 - \tfrac{1}{n}\right)$ pour $n \geqslant 2$ : est-ce un fermé ?

[CORRECTION]

#### Question 1 : Une partie définie par des inégalités strictes

::: methode
Si $f : \mathbb{R}^2 \to \mathbb{R}$ est continue, l’image réciproque $f^{-1}\left(\left]0, +\infty\right[\right)$ est un ouvert, et une intersection **finie** d’ouverts est un ouvert. Pour montrer qu’une partie n’est pas fermée, on exhibe une suite de points de la partie qui converge vers un point qui n’y est pas.
:::

::: etape U est une intersection de deux ouverts
Les fonctions $f(x, y) = y - x^2 + 1$ et $g(x, y) = 1 - y$ sont polynomiales, donc continues sur $\mathbb{R}^2$, et :
$$
U = f^{-1}\left(\left]0, +\infty\right[\right) \cap g^{-1}\left(\left]0, +\infty\right[\right)
$$
C’est l’intersection de deux ouverts : $U$ est ouvert.
:::

::: etape U n’est pas fermé
Pour $n \geqslant 2$, le point $u_n = \left(0, 1 - \tfrac{1}{n}\right)$ vérifie $0^2 - 1 < 1 - \tfrac{1}{n} < 1$, donc $u_n \in U$. La suite $(u_n)$ converge vers $(0, 1)$, qui n’est pas dans $U$, car $y = 1$ n’est pas strictement inférieur à $1$.
:::

[IMAGE_7]

::: resultat
$U$ est un ouvert de $\mathbb{R}^2$, mais il n’est pas fermé : la suite $\left(0, 1 - \tfrac{1}{n}\right)$ de points de $U$ converge vers $(0, 1) \notin U$.
:::

::: attention Erreur fréquente
Croire qu’une partie qui n’est pas fermée est forcément ouverte : ce ne sont pas des contraires. La partie $\left\{(x, y) : x^2 - 1 \leqslant y < 1\right\}$ contient le point $(0, -1)$ de la parabole sans contenir aucune boule centrée en ce point, et la suite $u_n$ en sort à la limite : elle n’est ni ouverte ni fermée.
:::

#### Question 2 : L’hyperbole d’équation xy = 1

::: methode
Si $f : \mathbb{R}^2 \to \mathbb{R}$ est continue, l’image réciproque d’un fermé, par exemple d’un singleton $\{c\}$, est un fermé. On peut aussi utiliser la caractérisation par les suites : la limite de toute suite convergente de points de la partie doit rester dans la partie.
:::

::: etape H est fermé
La fonction $p(x, y) = xy$ est continue et $H = p^{-1}\left(\{1\}\right)$, image réciproque du fermé $\{1\}$ : $H$ est fermé. Avec les suites : si des points $(x_n, y_n)$ de $H$ convergent vers $(x, y)$, alors $x_n y_n = 1$ pour tout $n$, et par passage à la limite $xy = 1$, donc $(x, y) \in H$.
:::

::: etape H n’est pas ouvert
Le point $(1, 1)$ est dans $H$, mais pour tout $\rho > 0$, la boule $B\left((1, 1), \rho\right)$ contient le point $\left(1 + \tfrac{\rho}{2}, 1\right)$, qui n’est pas dans $H$ car $\left(1 + \tfrac{\rho}{2}\right) \times 1 \neq 1$. Aucune boule centrée en $(1, 1)$ n’est incluse dans $H$.
:::

::: etape H n’est pas borné
Pour $n \geqslant 1$, le point $\left(n, \tfrac{1}{n}\right)$ est dans $H$ et sa norme est supérieure ou égale à $n$ : $H$ n’est contenu dans aucune boule.
:::

[IMAGE_8]

::: resultat
$H$ est un fermé de $\mathbb{R}^2$, qui n’est ni ouvert ni borné.
:::

::: attention Erreur fréquente
Confondre image réciproque et image directe : l’image d’un fermé par une fonction continue n’est pas toujours fermée. La projection $(x, y) \mapsto x$ envoie $H$ sur $\mathbb{R}^*$, qui n’est pas fermé, car la suite $\left(\tfrac{1}{n}\right)$ de points de $\mathbb{R}^*$ converge vers $0 \notin \mathbb{R}^*$.
:::

#### Question 3 : Une partie ni ouverte ni fermée

::: methode
Pour montrer qu’une partie n’est **pas ouverte**, on trouve un point de la partie autour duquel aucune boule n’est incluse dans la partie. Pour montrer qu’elle n’est **pas fermée**, on trouve une suite de points de la partie qui converge hors de la partie.
:::

::: etape S n’est pas ouvert
Le point $\left(0, \tfrac{1}{2}\right)$ est dans $S$. Pour tout $\rho > 0$, le point $\left(-\tfrac{\rho}{2}, \tfrac{1}{2}\right)$ est dans la boule $B\left(\left(0, \tfrac{1}{2}\right), \rho\right)$, mais pas dans $S$, car son abscisse est négative.
:::

::: etape S n’est pas fermé
Pour $n \geqslant 2$, $s_n = \left(1 - \tfrac{1}{n}, \tfrac{1}{2}\right)$ est dans $S$, et $s_n$ converge vers $\left(1, \tfrac{1}{2}\right)$, qui n’est pas dans $S$ car $1 \notin \left[0, 1\right[$.
:::

[IMAGE_9]

::: resultat
$S = \left[0, 1\right[ \times \left[0, 1\right[$ n’est pas ouvert, à cause du point $\left(0, \tfrac{1}{2}\right)$, ni fermé, car la suite $(s_n)$ en sort à la limite.
:::

::: attention Erreur fréquente
Conclure trop vite pour un produit d’intervalles. Le produit de deux intervalles ouverts est bien un ouvert du plan, par exemple $\left]0, 1\right[ \times \left]0, 1\right[$, et le produit de deux intervalles fermés est un fermé ; mais $\left[0, 1\right[$ n’est ni l’un ni l’autre dans $\mathbb{R}$, et $S$ non plus dans $\mathbb{R}^2$.
:::

#### Question 4 : Une intersection d’ouverts et une réunion de fermés

::: methode
Une intersection d’un nombre **fini** d’ouverts est un ouvert, mais une intersection infinie peut ne pas l’être. On détermine l’ensemble par double inclusion, en traduisant chaque appartenance par une inégalité sur la norme.
:::

::: etape L’intersection des boules ouvertes
Un point $x$ est dans tous les $B_n$ si et seulement si $\|x\| < 1 + \tfrac{1}{n}$ pour tout $n \geqslant 1$. Si $\|x\| \leqslant 1$, c’est vrai. Si $\|x\| > 1$, on choisit $n$ tel que $\tfrac{1}{n} < \|x\| - 1$, et alors $x \notin B_n$. L’intersection des $B_n$ est donc la boule fermée $B_f(0, 1)$.
:::

::: etape Cette intersection n’est pas un ouvert
Le point $e = (1, 0)$ est dans $B_f(0, 1)$, mais les points $\left(1 + \tfrac{1}{k}, 0\right)$, hors de $B_f(0, 1)$, tendent vers $e$ : aucune boule centrée en $e$ n’est incluse dans $B_f(0, 1)$.
:::

::: etape La réunion des boules fermées
Un point $x$ est dans la réunion s’il existe $n \geqslant 2$ tel que $\|x\| \leqslant 1 - \tfrac{1}{n}$, ce qui entraîne $\|x\| < 1$. Réciproquement, si $\|x\| < 1$, on choisit $n \geqslant 2$ tel que $\tfrac{1}{n} \leqslant 1 - \|x\|$. La réunion est la boule ouverte $B(0, 1)$, qui n’est pas fermée : les points $\left(1 - \tfrac{1}{k}, 0\right)$ de $B(0, 1)$ tendent vers $(1, 0) \notin B(0, 1)$.
:::

[IMAGE_10]

::: resultat
L’intersection des boules ouvertes $B\left(0, 1 + \tfrac{1}{n}\right)$ est $B_f(0, 1)$, qui n’est pas ouvert, et la réunion des boules fermées $B_f\left(0, 1 - \tfrac{1}{n}\right)$ est $B(0, 1)$, qui n’est pas fermé.
:::

::: attention Erreur fréquente
Appliquer aux intersections infinies la règle des intersections finies. Le phénomène existe déjà dans $\mathbb{R}$ : les intervalles ouverts $\left]-\tfrac{1}{n}, \tfrac{1}{n}\right[$ ont pour intersection le singleton $\{0\}$, qui n’est pas ouvert, puisqu’aucun intervalle $\left]-\rho, \rho\right[$ avec $\rho > 0$ n’est inclus dans $\{0\}$.
:::

[FIN_CORRECTION]

[ABONNEMENT]

## Exercice 3 : Intérieur, adhérence et frontière d’une partie {Supérieur}

*Points intérieurs, points adhérents, densité, caractérisation par les suites · Moyen · 30 minutes*

Dans un espace vectoriel normé $E$, on note $\mathring{A}$ l’intérieur d’une partie $A$, $\overline{A}$ son adhérence et $\mathrm{Fr}(A) = \overline{A} \setminus \mathring{A}$ sa frontière. Dans les questions 1 à 3, $E = \mathbb{R}$, muni de la valeur absolue.

[IMAGE_11]

1. Déterminer l’intérieur, l’adhérence et la frontière de $A = \left[0, 1\right[ \cup \{2\}$.
2. Mêmes questions pour $B = \left\{\tfrac{1}{n} : n \in \mathbb{N}^*\right\}$. La partie $B$ est-elle fermée ?
3. Montrer que $\mathbb{Q}$ est dense dans $\mathbb{R}$, c’est-à-dire que $\overline{\mathbb{Q}} = \mathbb{R}$, à l’aide des approximations décimales. Déterminer aussi l’intérieur et la frontière de $\mathbb{Q}$.
4. On revient à un espace vectoriel normé $E$ quelconque. Montrer que l’adhérence de la boule ouverte $B(a, r)$ est la boule fermée $B_f(a, r)$ et que l’intérieur de $B_f(a, r)$ est $B(a, r)$. En déduire la frontière de ces deux boules.

[CORRECTION]

#### Question 1 : Un intervalle et un point isolé

::: methode
Un point $x$ est **intérieur** à $A$ s’il existe $\rho > 0$ tel que l’intervalle $\left]x - \rho, x + \rho\right[$ soit inclus dans $A$ ; il est **adhérent** à $A$ si tout intervalle $\left]x - \rho, x + \rho\right[$ rencontre $A$, autrement dit s’il est la limite d’une suite de points de $A$.
:::

::: etape L’intérieur
Si $0 < x < 1$, l’intervalle $\left]x - \rho, x + \rho\right[$ avec $\rho = \min(x, 1 - x)$ est inclus dans $\left[0, 1\right[$. En revanche, $0$ n’est pas intérieur, car les points $-\tfrac{1}{n}$ ne sont pas dans $A$, et $2$ non plus : tout intervalle $\left]2 - \rho, 2 + \rho\right[$ contient le point $2 + \tfrac{\rho}{2}$, qui n’est pas dans $A$. Donc $\mathring{A} = \left]0, 1\right[$.
:::

::: etape L’adhérence
Tout point de $A$ est adhérent à $A$, et le point $1$ aussi : les points $1 - \tfrac{1}{n}$ de $A$ tendent vers $1$. Inversement, $[0, 1] \cup \{2\}$ est un fermé, réunion de deux fermés, qui contient $A$ : il contient donc $\overline{A}$. Ainsi $\overline{A} = [0, 1] \cup \{2\}$.
:::

::: etape La frontière
$$
\begin{aligned}
\mathrm{Fr}(A) &= \left([0, 1] \cup \{2\}\right) \setminus \left]0, 1\right[ \\
&= \{0, 1, 2\}
\end{aligned}
$$
:::

[IMAGE_12]

::: resultat
$\mathring{A} = \left]0, 1\right[$, $\overline{A} = [0, 1] \cup \{2\}$ et $\mathrm{Fr}(A) = \{0, 1, 2\}$.
:::

::: attention Erreur fréquente
Croire qu’un point isolé est intérieur parce qu’il appartient à $A$. Le point $2$ est dans $A$, mais aucun intervalle centré en $2$ n’est inclus dans $A$ : le réel $2{,}001$, par exemple, n’est pas dans $A$. Le point $2$ est adhérent sans être intérieur : il fait partie de la frontière.
:::

#### Question 2 : L’ensemble des inverses des entiers

::: methode
Les points adhérents à $B$ sont les limites des suites de points de $B$. Pour l’intérieur, on cherche, près de chaque point de $B$, des réels qui ne sont pas dans $B$.
:::

::: etape L’intérieur est vide
Pour $x = \tfrac{1}{n}$ et $\rho > 0$, l’intervalle $\left]x - \rho, x\right[$ contient des réels strictement compris entre $\tfrac{1}{n + 1}$ et $\tfrac{1}{n}$, qui ne sont pas dans $B$ : $x$ n’est pas intérieur. Donc $\mathring{B} = \emptyset$.
:::

::: etape L’adhérence
La suite $\left(\tfrac{1}{n}\right)$ de points de $B$ converge vers $0$, donc $0 \in \overline{B}$. Aucun autre point n’est adhérent, car $B \cup \{0\}$ est fermé : son complémentaire
$$
\begin{aligned}
&\left]-\infty, 0\right[ \cup \left]1, +\infty\right[ \\
&\cup \bigcup_{n \geqslant 1} \left]\tfrac{1}{n + 1}, \tfrac{1}{n}\right[
\end{aligned}
$$
est une réunion d’intervalles ouverts. Donc $\overline{B} = B \cup \{0\}$.
:::

::: etape La frontière et la réponse à la question
$\mathrm{Fr}(B) = \overline{B} \setminus \emptyset = B \cup \{0\}$. Comme $0 \in \overline{B}$ mais $0 \notin B$, on a $\overline{B} \neq B$ : la partie $B$ n’est pas fermée.
:::

[IMAGE_13]

::: resultat
$\mathring{B} = \emptyset$ et $\overline{B} = \mathrm{Fr}(B) = B \cup \{0\}$ : $B$ n’est pas fermé, mais $B \cup \{0\}$ l’est.
:::

::: attention Erreur fréquente
Oublier le point limite $0$, qui n’est pas dans $B$. Les points de $B$ s’accumulent près de $0$ : pour tout $\rho > 0$, il suffit de prendre $n > \tfrac{1}{\rho}$ pour que $\tfrac{1}{n} \in \left]-\rho, \rho\right[$. Avec $\rho = 0{,}001$, le point $\tfrac{1}{1001}$ convient.
:::

#### Question 3 : Les rationnels sont denses dans les réels

::: methode
Pour montrer que $\overline{\mathbb{Q}} = \mathbb{R}$, on approche chaque réel $x$ par une suite de rationnels : ses **approximations décimales** $q_n = \dfrac{\lfloor 10^n x \rfloor}{10^n}$, où $\lfloor \cdot \rfloor$ désigne la partie entière.
:::

::: etape Une suite de rationnels qui tend vers x
Par définition de la partie entière, $\lfloor 10^n x \rfloor \leqslant 10^n x < \lfloor 10^n x \rfloor + 1$. En divisant par $10^n$ :
$$
0 \leqslant x - q_n < \dfrac{1}{10^n}
$$
Chaque $q_n$ est rationnel et $q_n$ tend vers $x$ : $x \in \overline{\mathbb{Q}}$. Par exemple, pour $x = \sqrt{2}$, on trouve $q_1 = 1{,}4$, $q_2 = 1{,}41$ et $q_3 = 1{,}414$.
:::

::: etape L’intérieur de Q est vide
Soit $q \in \mathbb{Q}$ et $\rho > 0$. On choisit $n$ tel que $\tfrac{\sqrt{2}}{n} < \rho$ : le réel $q + \tfrac{\sqrt{2}}{n}$ est dans $\left]q - \rho, q + \rho\right[$, et il est irrationnel, sinon $\sqrt{2} = n\left(q + \tfrac{\sqrt{2}}{n}\right) - nq$ serait rationnel. Aucun intervalle centré en $q$ n’est inclus dans $\mathbb{Q}$.
:::

::: etape La frontière
$\mathrm{Fr}(\mathbb{Q}) = \overline{\mathbb{Q}} \setminus \mathring{\mathbb{Q}} = \mathbb{R} \setminus \emptyset = \mathbb{R}$.
:::

[IMAGE_14]

::: resultat
$\overline{\mathbb{Q}} = \mathbb{R}$ : $\mathbb{Q}$ est dense dans $\mathbb{R}$. De plus, $\mathring{\mathbb{Q}} = \emptyset$ et $\mathrm{Fr}(\mathbb{Q}) = \mathbb{R}$.
:::

::: attention Erreur fréquente
Croire qu’une partie dense a un intérieur non vide, ou que deux parties disjointes ne peuvent pas être denses toutes les deux. L’ensemble $\mathbb{R} \setminus \mathbb{Q}$ des irrationnels est dense lui aussi : pour tout rationnel $q$, les irrationnels $q + \tfrac{\sqrt{2}}{n}$ tendent vers $q$, et pour $n = 100$, l’écart n’est que $\tfrac{\sqrt{2}}{100} \approx 0{,}014$.
:::

#### Question 4 : L’adhérence et l’intérieur d’une boule

::: methode
On procède par double inclusion. Pour montrer qu’un point $x$ de la sphère $\|x - a\| = r$ est adhérent à $B(a, r)$, on l’approche par des points de la boule situés sur le segment $[a, x]$ ; pour montrer qu’il n’est pas intérieur à $B_f(a, r)$, on l’approche par des points situés au-delà de $x$, hors de cette boule.
:::

::: etape L’adhérence de la boule ouverte
$B_f(a, r)$ est un fermé (exercice 1, question 4) qui contient $B(a, r)$, donc $\overline{B(a, r)} \subset B_f(a, r)$. Réciproquement, soit $x$ tel que $\|x - a\| = r$, et $x_n = a + \left(1 - \tfrac{1}{n}\right)(x - a)$. Alors $\|x_n - a\| = \left(1 - \tfrac{1}{n}\right)r < r$, donc $x_n \in B(a, r)$, et $\|x_n - x\| = \tfrac{r}{n}$ tend vers $0$ : $x \in \overline{B(a, r)}$.
:::

::: etape L’intérieur de la boule fermée
$B(a, r)$ est un ouvert inclus dans $B_f(a, r)$, donc dans son intérieur. Réciproquement, si $\|x - a\| = r$, les points $y_n = a + \left(1 + \tfrac{1}{n}\right)(x - a)$ vérifient $\|y_n - a\| = \left(1 + \tfrac{1}{n}\right)r > r$ et $\|y_n - x\| = \tfrac{r}{n}$ : toute boule centrée en $x$ contient des points hors de $B_f(a, r)$, et $x$ n’est pas intérieur.
:::

::: etape La frontière des deux boules
La boule ouverte est un ouvert, donc son intérieur est $B(a, r)$ ; la boule fermée est un fermé, donc son adhérence est $B_f(a, r)$. Les deux boules ont la même adhérence $B_f(a, r)$ et le même intérieur $B(a, r)$, donc la même frontière : la sphère $S(a, r) = \{x \in E : \|x - a\| = r\}$.
:::

[IMAGE_15]

::: resultat
Dans un espace vectoriel normé, $\overline{B(a, r)} = B_f(a, r)$, l’intérieur de $B_f(a, r)$ est $B(a, r)$, et les deux boules ont pour frontière la sphère $S(a, r)$.
:::

::: attention Erreur fréquente
Croire que ce résultat vaut pour toute distance : il utilise la structure vectorielle, c’est-à-dire le segment $[a, x]$. Pour la distance discrète sur $\mathbb{R}$, définie par $d(x, y) = 1$ si $x \neq y$, la boule ouverte $B(0, 1)$ est réduite à $\{0\}$, qui est fermée, alors que la boule fermée $B_f(0, 1)$ est $\mathbb{R}$ tout entier : par exemple, $d(0, 5) = 1 \leqslant 1$.
:::

[FIN_CORRECTION]

## Exercice 4 : Deux normes non équivalentes sur un espace de fonctions {Supérieur}

*Norme infinie, norme 1, suites de fonctions, parties fermées · Type concours · 45 minutes*

On note $E = \mathcal{C}([0, 1], \mathbb{R})$ l’espace vectoriel des fonctions continues de $[0, 1]$ dans $\mathbb{R}$, muni des deux normes suivantes :
- $\|f\|_\infty = \max\limits_{t \in [0, 1]} |f(t)|$, qui existe car $|f|$ est continue sur le segment $[0, 1]$ ;
- $\|f\|_1 = \displaystyle\int_0^1 |f(t)|\,\mathrm{d}t$.

On admet que ce sont deux normes sur $E$, et l’on note $B_\infty(f, r)$ et $B_1(f, r)$ leurs boules ouvertes. On note enfin $F = \{f \in E : f(0) = 0\}$.

[IMAGE_16]

1. Montrer que $\|f\|_1 \leqslant \|f\|_\infty$ pour tout $f \in E$. Calculer les deux normes de la fonction $t \mapsto \sin(\pi t)$. En déduire que tout ouvert pour $\|\cdot\|_1$ est un ouvert pour $\|\cdot\|_\infty$.
2. Pour $n \in \mathbb{N}^*$, on pose $f_n(t) = t^n$. Calculer $\|f_n\|_\infty$ et $\|f_n\|_1$. En déduire que les deux normes ne sont pas équivalentes, puis que la boule $B_\infty(0, 1)$ n’est pas un ouvert pour $\|\cdot\|_1$.
3. Montrer que $F$ est un fermé de $(E, \|\cdot\|_\infty)$.
4. Pour $n \in \mathbb{N}^*$, on pose $g_n(t) = \min(nt, 1)$. Montrer que $g_n \in F$ et calculer $\|g_n - 1\|_1$, où $1$ désigne la fonction constante égale à $1$. En déduire que $F$ n’est pas un fermé de $(E, \|\cdot\|_1)$.

[CORRECTION]

#### Question 1 : La norme 1 est plus petite que la norme infinie

::: methode
On majore $|f(t)|$ par son maximum, puis on intègre l’inégalité sur $[0, 1]$, qui est de longueur $1$. Une inégalité entre normes donne une inclusion de boules, donc une comparaison des ouverts.
:::

::: etape L’inégalité
Pour tout $t \in [0, 1]$, $|f(t)| \leqslant \|f\|_\infty$. Par croissance de l’intégrale :
$$
\begin{aligned}
\|f\|_1 &= \int_0^1 |f(t)|\,\mathrm{d}t \\
&\leqslant \int_0^1 \|f\|_\infty\,\mathrm{d}t = \|f\|_\infty
\end{aligned}
$$
:::

::: etape L’exemple de la fonction sin(πt)
Sur $[0, 1]$, $\sin(\pi t) \geqslant 0$, et son maximum vaut $1$, atteint en $t = \tfrac{1}{2}$ : $\|f\|_\infty = 1$. Et :
$$
\begin{aligned}
\|f\|_1 &= \int_0^1 \sin(\pi t)\,\mathrm{d}t \\
&= \left[-\dfrac{\cos(\pi t)}{\pi}\right]_0^1 = \dfrac{2}{\pi}
\end{aligned}
$$
:::

::: etape La comparaison des ouverts
Soit $U$ un ouvert pour $\|\cdot\|_1$ et $f \in U$ : il existe $r > 0$ tel que $B_1(f, r) \subset U$. Si $\|g - f\|_\infty < r$, alors $\|g - f\|_1 \leqslant \|g - f\|_\infty < r$ : la boule $B_\infty(f, r)$ est incluse dans $B_1(f, r)$, donc dans $U$. Ainsi, $U$ est ouvert pour $\|\cdot\|_\infty$.
:::

[IMAGE_17]

::: resultat
$\|f\|_1 \leqslant \|f\|_\infty$ ; pour $f(t) = \sin(\pi t)$, $\|f\|_\infty = 1$ et $\|f\|_1 = \dfrac{2}{\pi} \approx 0{,}64$. Comme $B_\infty(f, r) \subset B_1(f, r)$, tout ouvert pour $\|\cdot\|_1$ est ouvert pour $\|\cdot\|_\infty$.
:::

::: attention Erreur fréquente
Écrire l’inclusion des boules dans le mauvais sens : c’est la norme la plus petite qui a les plus grandes boules. La fonction $t \mapsto \sin(\pi t)$ est dans $B_1(0, 1)$, car $\tfrac{2}{\pi} < 1$, mais pas dans $B_\infty(0, 1)$, car sa norme infinie vaut $1$.
:::

#### Question 2 : Les fonctions puissances et la non-équivalence des normes

::: methode
Deux normes $N$ et $N'$ sont équivalentes s’il existe $C > 0$ tel que $N' \leqslant C N$, et une inégalité dans l’autre sens. Pour montrer qu’elles ne le sont pas, on cherche une suite $(f_n)$ telle que le quotient $\dfrac{N'(f_n)}{N(f_n)}$ tende vers $+\infty$.
:::

::: etape Les deux normes de f_n
Sur $[0, 1]$, $t \mapsto t^n$ est positive et croissante, de maximum $1^n = 1$ : $\|f_n\|_\infty = 1$. Et :
$$
\begin{aligned}
\|f_n\|_1 &= \int_0^1 t^n\,\mathrm{d}t \\
&= \left[\dfrac{t^{n + 1}}{n + 1}\right]_0^1 = \dfrac{1}{n + 1}
\end{aligned}
$$
:::

::: etape Les normes ne sont pas équivalentes
S’il existait $C > 0$ tel que $\|f\|_\infty \leqslant C\|f\|_1$ pour tout $f \in E$, on aurait, pour $f = f_n$, $1 \leqslant \dfrac{C}{n + 1}$, c’est-à-dire $n + 1 \leqslant C$ pour tout $n$ : c’est impossible. Le quotient $\dfrac{\|f_n\|_\infty}{\|f_n\|_1} = n + 1$ n’est pas borné.
:::

::: etape La boule unité de la norme infinie
La fonction nulle est dans $B_\infty(0, 1)$. Pour tout $r > 0$, on choisit $n$ tel que $\tfrac{1}{n + 1} < r$ : $f_n \in B_1(0, r)$, mais $\|f_n\|_\infty = 1$, donc $f_n \notin B_\infty(0, 1)$. Aucune boule de la norme 1 centrée en $0$ n’est incluse dans $B_\infty(0, 1)$ : cette partie n’est pas ouverte pour $\|\cdot\|_1$.
:::

[IMAGE_18]

::: resultat
$\|f_n\|_\infty = 1$ et $\|f_n\|_1 = \dfrac{1}{n + 1}$, qui tend vers $0$ : la suite $(f_n)$ tend vers $0$ pour la norme 1, mais pas pour la norme infinie. Les deux normes ne sont pas équivalentes, et $B_\infty(0, 1)$, ouverte pour $\|\cdot\|_\infty$, ne l’est pas pour $\|\cdot\|_1$.
:::

::: attention Erreur fréquente
Penser que, comme dans $\mathbb{R}^2$, toutes les normes sont équivalentes : ce théorème n’est vrai qu’en dimension finie, et $E$ est de dimension infinie, car les fonctions $t \mapsto t^n$ forment une famille libre. Ici, pour $n = 99$, $\|f_{99}\|_1 = 0{,}01$ alors que $\|f_{99}\|_\infty = 1$.
:::

#### Question 3 : F est fermé pour la norme infinie

::: methode
L’application $\varphi : f \mapsto f(0)$ est linéaire. Si elle est **lipschitzienne** pour la norme considérée, elle est continue, et $F = \varphi^{-1}\left(\{0\}\right)$, image réciproque d’un fermé de $\mathbb{R}$, est un fermé.
:::

::: etape L’application f ↦ f(0) est 1-lipschitzienne
Pour $f$ et $g$ dans $E$ :
$$
\begin{aligned}
|\varphi(f) - \varphi(g)| &= |f(0) - g(0)| \\
&\leqslant \max_{t \in [0, 1]} |f(t) - g(t)| \\
&= \|f - g\|_\infty
\end{aligned}
$$
:::

::: etape La conclusion
$\varphi$ est continue de $(E, \|\cdot\|_\infty)$ dans $\mathbb{R}$, et $F = \varphi^{-1}\left(\{0\}\right)$ : $F$ est un fermé.
:::

::: etape Le complémentaire, sur un dessin
Si $h(0) \neq 0$, toute fonction $g$ telle que $\|g - h\|_\infty < |h(0)|$ vérifie $|g(0) - h(0)| < |h(0)|$, donc $g(0) \neq 0$ : la boule $B_\infty\left(h, |h(0)|\right)$ ne rencontre pas $F$. Sur le schéma, $h(t) = 0{,}6 + t - t^2$, et toute fonction $g$ de la bande de demi-largeur $0{,}6$ autour de $h$ vérifie $g(0) > 0$.
:::

[IMAGE_19]

::: resultat
$|f(0) - g(0)| \leqslant \|f - g\|_\infty$ : l’application $f \mapsto f(0)$ est continue pour la norme infinie, et $F = \{f \in E : f(0) = 0\}$ est un fermé de $(E, \|\cdot\|_\infty)$.
:::

::: attention Erreur fréquente
Affirmer que $F$ est fermé parce que c’est un sous-espace vectoriel. En dimension infinie, un sous-espace vectoriel n’est pas toujours fermé : la question suivante le montre avec le même $F$ et la norme 1. Il faut un argument de continuité, ici $|f(0)| \leqslant \|f\|_\infty$, avec égalité pour $f(t) = 3t - 2$ : $|f(0)| = 2 = \|f\|_\infty$.
:::

#### Question 4 : F n’est pas fermé pour la norme 1

::: methode
Pour montrer qu’une partie n’est pas fermée, on construit une suite d’éléments de la partie qui converge, pour la norme considérée, vers un élément qui n’est pas dans la partie.
:::

::: etape Chaque fonction g_n est dans F
$g_n$ vaut $nt$ sur $\left[0, \tfrac{1}{n}\right]$ et $1$ sur $\left[\tfrac{1}{n}, 1\right]$, les deux expressions valant $1$ en $\tfrac{1}{n}$ : elle est continue. Et $g_n(0) = \min(0, 1) = 0$, donc $g_n \in F$.
:::

::: etape La distance de g_n à la fonction constante 1
La fonction $1 - g_n$ est positive, égale à $1 - nt$ sur $\left[0, \tfrac{1}{n}\right]$ et nulle ensuite :
$$
\begin{aligned}
\|g_n - 1\|_1 &= \int_0^{1/n} (1 - nt)\,\mathrm{d}t \\
&= \left[t - \dfrac{nt^2}{2}\right]_0^{1/n} = \dfrac{1}{2n}
\end{aligned}
$$
C’est l’aire du triangle de sommets $(0, 0)$, $(0, 1)$ et $\left(\tfrac{1}{n}, 1\right)$.
:::

::: etape La conclusion
$\|g_n - 1\|_1 = \dfrac{1}{2n}$ tend vers $0$ : la suite $(g_n)$ d’éléments de $F$ converge vers la fonction constante $1$ pour la norme 1. Or cette fonction vaut $1 \neq 0$ en $0$ : la limite n’est pas dans $F$, et $F$ n’est pas fermé pour $\|\cdot\|_1$. En particulier, $f \mapsto f(0)$ n’est pas continue pour la norme 1.
:::

[IMAGE_20]

::: resultat
$g_n \in F$ et $\|g_n - 1\|_1 = \dfrac{1}{2n}$ tend vers $0$, alors que la fonction constante $1$ n’est pas dans $F$ : $F$ est fermé pour $\|\cdot\|_\infty$, mais pas pour $\|\cdot\|_1$. En dimension infinie, être fermé dépend de la norme choisie.
:::

::: attention Erreur fréquente
Croire que $g_n$ converge aussi vers $1$ pour la norme infinie : $\|g_n - 1\|_\infty = |g_n(0) - 1| = 1$ pour tout $n$, il n’y a pas de convergence uniforme. Pour $n = 10$, l’écart en norme 1 n’est que $\tfrac{1}{20} = 0{,}05$, mais l’écart en $0$ reste égal à $1$.
:::

[FIN_CORRECTION]
