# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Calcul matriciel et systèmes linéaires » (MPSI, 466).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La matrice A = I₃ + N, avec N = 3E₁,₂ + 3E₂,₃ : décomposition sur les matrices élémentaires, transposée, N² et
N³, puissances par le binôme, opérations élémentaires, système NX = B, inverse I₃ − N + N², et A écrite comme
produit de deux transvections (dans le bon ordre).
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Matrices et combinaisons linéaires",
    "Le produit matriciel",
    "Transposée",
    "L’anneau $\\mathcal{M}_n(\\mathbb{K})$",
    "Opérations élémentaires et produits matriciels",
    "Systèmes linéaires",
    "Calculer l’inverse d’une matrice",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : puissances et inverse d'une matrice triangulaire",
    "intro": "Une épreuve en 8 questions : matrices élémentaires, transposée, produit, puissances par le binôme, opérations élémentaires, un système linéaire et l'inverse d'une matrice.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""On considère la matrice $A = \begin{pmatrix} 1 & 3 & 0 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{pmatrix} \in \mathcal{M}_3(\mathbb{R})$ et l'on pose $N = A - I_3$.
Le but de l'épreuve est de calculer les puissances de $A$ et son inverse, et de relier $A$ aux opérations élémentaires.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Écrire N avec les matrices élémentaires",
            "partie": _I,
            "enonce": r"Comment s'écrit la matrice $N$ ?",
            "choix": [r"$3E_{1,2} + 3E_{2,3}$", r"$3E_{2,1} + 3E_{3,2}$", r"$E_{1,2} + E_{2,3}$", r"$3E_{1,1} + 3E_{2,2}$"],
            "bonne": 0,
            "explication": r"""1. **Calculer $N$** : $N = A - I_3 = \begin{pmatrix} 0 & 3 & 0 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{pmatrix}$ : on retire les $1$ de la diagonale.
2. **Repérer les positions** : les coefficients non nuls sont en position $(1, 2)$ et $(2, 3)$, et valent tous deux $3$ (figure).
3. **Décomposer** : $N = \sum n_{i,j}E_{i,j} = 3E_{1,2} + 3E_{2,3}$.

::: resultat
$N = 3E_{1,2} + 3E_{2,3}$.
:::

::: attention Erreur fréquente
Lire la colonne avant la ligne : le coefficient situé ligne $1$, colonne $2$ correspond à $E_{1,2}$, et non à $E_{2,1}$ ; le premier indice désigne toujours la **ligne**.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Transposée de A",
            "partie": _III,
            "enonce": r"$A^\top$ est triangulaire inférieure, et $A + A^\top$ est symétrique.",
            "reponse": True,
            "explication": r"""1. **Transposer** : $A^\top = \begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 0 & 3 & 1 \end{pmatrix}$ : les coefficients situés au-dessus de la diagonale passent en dessous, donc $A^\top$ est triangulaire inférieure (figure).
2. **Symétrie** : $\left(A + A^\top\right)^\top = A^\top + \left(A^\top\right)^\top = A^\top + A$ : la somme est symétrique.
3. **Contrôle** : $A + A^\top = \begin{pmatrix} 2 & 3 & 0 \\ 3 & 2 & 3 \\ 0 & 3 & 2 \end{pmatrix}$ est bien égale à sa transposée.

::: resultat
Vrai : $A^\top$ est triangulaire inférieure et $A + A^\top$ est symétrique.
:::

::: attention Erreur fréquente
Croire $A$ symétrique parce que ses deux lignes de $3$ « se ressemblent » : $a_{1,2} = 3$ mais $a_{2,1} = 0$ ; la symétrie demande $a_{i,j} = a_{j,i}$ pour tous $i$, $j$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le carré de N",
            "partie": _II,
            "enonce": r"Que vaut le coefficient d'indice $(1, 3)$ de $N^2$ ?",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9"],
            "refusees": ["0", "6", "3", "18"],
            "tolerance": 0,
            "placeholder": "coefficient",
            "explication": r"""1. **Développer sans permuter** : $N^2 = 9\left(E_{1,2} + E_{2,3}\right)^2 = 9\left(E_{1,2}E_{1,2} + E_{1,2}E_{2,3} + E_{2,3}E_{1,2} + E_{2,3}E_{2,3}\right)$.
2. **Appliquer $E_{i,j}E_{k,l} = \delta_{j,k}E_{i,l}$** : seul le produit $E_{1,2}E_{2,3} = E_{1,3}$ est non nul, les trois autres ont des indices intérieurs différents (figure).
3. **Conclure** : $N^2 = 9E_{1,3}$, de coefficient $9$ en position $(1, 3)$ ; de plus $N^3 = 9E_{1,3}\left(3E_{1,2} + 3E_{2,3}\right) = 0$.

::: resultat
$N^2 = 9E_{1,3}$ : son coefficient d'indice $(1, 3)$ vaut $9$.
:::

::: attention Erreur fréquente
Élever chaque coefficient au carré : $N^2$ n'est pas la matrice des $n_{i,j}^2$ ; elle n'a d'ailleurs plus aucun coefficient non nul en position $(1, 2)$ ou $(2, 3)$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les puissances de A",
            "partie": _IV,
            "enonce": r"Remettre dans l'ordre les étapes du calcul de $A^n$, pour $n \ge 2$.",
            "etapes": [
                r"$A = I_3 + N$, et $I_3$ commute avec $N.$",
                r"$N^2 = 9E_{1,3}$ et $N^k = 0$ pour tout $k \ge 3.$",
                r"Formule du binôme : $A^n = I_3 + nN + \binom{n}{2}N^2.$",
                r"Coefficient d'indice $(1, 3)$ : $\left[A^n\right]_{1,3} = 9\binom{n}{2}.$",
            ],
            "explication": r"""1. **Une écriture adaptée** : $A = I_3 + N$, et $I_3$ commute avec $N$ : la formule du binôme s'applique.
2. **Les puissances de $N$** : $N^2 = 9E_{1,3}$ et $N^k = 0$ pour $k \ge 3$ : la somme du binôme s'arrête après trois termes (figure).
3. **Le résultat** : $A^n = I_3 + nN + \binom{n}{2}N^2 = \begin{pmatrix} 1 & 3n & \frac{9n(n - 1)}{2} \\ 0 & 1 & 3n \\ 0 & 0 & 1 \end{pmatrix}$.

::: resultat
$A^n = I_3 + nN + \binom{n}{2}N^2$, d'où $\left[A^n\right]_{1,3} = 9\binom{n}{2}$.
:::

::: attention Erreur fréquente
Appliquer le binôme sans vérifier que les deux termes commutent : c'est évident ici, car $I_3$ commute avec toute matrice, mais pour une somme $M + P$ quelconque, la formule est fausse en général.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Opérations élémentaires et produits",
            "partie": _V,
            "enonce": r"Associer chaque opération élémentaire, effectuée sur $A$, au produit matriciel qui la réalise.",
            "gauche": [
                r"$L_1 \leftarrow L_1 - 3L_2$",
                r"$L_2 \leftarrow L_2 - 3L_3$",
                r"$C_3 \leftarrow C_3 - 3C_2$",
                r"$L_2 \leftrightarrow L_3$",
            ],
            "droite": [
                r"$T_{1,2}(-3)\,A$",
                r"$T_{2,3}(-3)\,A$",
                r"$A\,T_{2,3}(-3)$",
                r"$P_{2,3}\,A$",
            ],
            "explication": r"""1. **Le côté** : à gauche, les lignes ; à droite, les colonnes (figure).
2. **Les indices** : $T_{i,j}(\lambda)A$ effectue $L_i \leftarrow L_i + \lambda L_j$, et $A\,T_{i,j}(\lambda)$ effectue $C_j \leftarrow C_j + \lambda C_i$ : pour $C_3 \leftarrow C_3 - 3C_2$, il faut $i = 2$, $j = 3$ et $\lambda = -3$.
3. **L'échange, et un bilan** : $P_{2,3}A$ échange les lignes $2$ et $3$ ; on remarque que $T_{1,2}(-3)\,T_{2,3}(-3)\,A = I_3$ : ces deux opérations sur les lignes ramènent $A$ à l'identité.

::: resultat
$L_1 \leftarrow L_1 - 3L_2 \to T_{1,2}(-3)\,A$ ; $L_2 \leftarrow L_2 - 3L_3 \to T_{2,3}(-3)\,A$ ; $C_3 \leftarrow C_3 - 3C_2 \to A\,T_{2,3}(-3)$ ; $L_2 \leftrightarrow L_3 \to P_{2,3}\,A$.
:::

::: attention Erreur fréquente
Lire $A\,T_{2,3}(-3)$ comme une opération sur la colonne $2$ : à droite, c'est la colonne d'indice $j = 3$ qui est modifiée, en lui ajoutant $\lambda$ fois la colonne d'indice $i = 2$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un système de matrice N",
            "partie": _VI,
            "enonce": r"Pour quel réel $m$ le système $NX = \begin{pmatrix} 6 \\ 9 \\ m \end{pmatrix}$, d'inconnue $X \in \mathcal{M}_{3,1}(\mathbb{R})$, est-il compatible ?",
            "nature": "nombre",
            "reponses": ["0"],
            "acceptees": ["0"],
            "refusees": ["9", "6", "3", "1"],
            "tolerance": 0,
            "placeholder": "m",
            "explication": r"""1. **Écrire le système** : pour $X$ de composantes $x$, $y$, $z$, l'égalité $NX = B$ s'écrit $3y = 6$, $3z = 9$ et $0 = m$ (figure).
2. **Compatibilité** : la dernière équation n'a de solution que si $m = 0$ ; les deux premières en ont toujours une.
3. **Les solutions pour $m = 0$** : $y = 2$, $z = 3$ et $x$ quelconque ; ce sont les colonnes de composantes $t$, $2$, $3$ : une solution particulière, plus les solutions de $NX = 0$, de composantes $t$, $0$, $0$.

::: resultat
$m = 0$ ; les solutions sont alors les colonnes de composantes $t$, $2$, $3$, avec $t \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Chercher une solution unique : $N$ n'est pas inversible (sa ligne $3$ est nulle), donc le système est soit incompatible, soit pourvu d'une infinité de solutions.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'inverse de A",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$A^{-1} = I_3 - N + N^2$.",
                r"$A^{-1} = I_3 - N$.",
                r"Le coefficient d'indice $(1, 3)$ de $A^{-1}$ vaut $9$.",
                r"La formule $A^n = I_3 + nN + \frac{n(n - 1)}{2}N^2$ reste vraie pour $n = -1$.",
                r"$A$ n'est pas inversible, car $N$ ne l'est pas.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Vérifier par le produit** : $(I_3 + N)\left(I_3 - N + N^2\right) = I_3 + N^3 = I_3$ ; pour une matrice carrée, un inverse d'un seul côté suffit : $A$ est inversible, d'inverse $I_3 - N + N^2$ (vrai). Que $N$ ne soit pas inversible ne dit donc rien de $A = I_3 + N$ (faux).
2. **Les coefficients** : $I_3 - N + N^2 = \begin{pmatrix} 1 & -3 & 9 \\ 0 & 1 & -3 \\ 0 & 0 & 1 \end{pmatrix}$, de coefficient $9$ en position $(1, 3)$ (vrai, figure) ; en revanche, $(I_3 + N)(I_3 - N) = I_3 - N^2 \ne I_3$ (faux).
3. **La formule pour $n = -1$** : $I_3 - N + \frac{(-1)(-2)}{2}N^2 = I_3 - N + N^2 = A^{-1}$ (vrai).

::: resultat
Justes : $A^{-1} = I_3 - N + N^2$ ; le coefficient d'indice $(1, 3)$ de $A^{-1}$ vaut $9$ ; la formule de $A^n$ vaut aussi pour $n = -1$.
:::

::: attention Erreur fréquente
Inverser « au premier ordre », $A^{-1} = I_3 - N$, comme si $\frac{1}{1 + x} = 1 - x$ : la somme géométrique $I_3 - N + N^2 - \dots$ s'arrête ici à $N^2$, car $N^3 = 0$, et non à $N$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "A comme produit de transvections",
            "partie": _V,
            "enonce": r"Laquelle de ces égalités est vraie ?",
            "choix": [
                r"$A = T_{2,3}(3)\,T_{1,2}(3)$",
                r"$A = T_{1,2}(3)\,T_{2,3}(3)$",
                r"$A = T_{1,2}(3) + T_{2,3}(3)$",
                r"$A = D_2(3)\,T_{1,2}(1)$",
            ],
            "bonne": 0,
            "explication": r"""1. **Développer un produit** : $T_{2,3}(3)\,T_{1,2}(3) = (I_3 + 3E_{2,3})(I_3 + 3E_{1,2}) = I_3 + 3E_{1,2} + 3E_{2,3} + 9E_{2,3}E_{1,2}$.
2. **Le terme croisé** : $E_{2,3}E_{1,2} = 0$, car $3 \ne 1$ : ce produit vaut $I_3 + N = A$ ; dans l'autre ordre, $E_{1,2}E_{2,3} = E_{1,3}$ ajoute $9E_{1,3}$ (figure).
3. **Les autres** : $T_{1,2}(3) + T_{2,3}(3) = 2I_3 + N \ne A$ ; $D_2(3)\,T_{1,2}(1)$ a un coefficient $3$ en position $(2, 2)$.

::: resultat
$A = T_{2,3}(3)\,T_{1,2}(3)$.
:::

::: attention Erreur fréquente
Supposer que l'ordre des transvections est indifférent : $T_{1,2}(3)\,T_{2,3}(3) = A + 9E_{1,3}$ ; les matrices d'opérations, comme les opérations elles-mêmes, ne commutent pas en général.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
