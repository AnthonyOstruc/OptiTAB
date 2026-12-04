# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Groupe symétrique et déterminants » (MPSI, 471).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une famille de matrices A_m d'ordre 3 (det A_m = m − 9), la matrice A = A₁₁ (det A = 2), ses colonnes C₁, C₂, C₃,
la permutation σ = (1 3) ∘ (2 3) et les matrices M_τ aux colonnes permutées : composée de transpositions, parité,
inversibilité, propriétés du déterminant, forme alternée, comatrice et inverse, déterminant d'ordre 4, signature.
Données différentes du cours et des exercices. Tous les calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Le groupe symétrique",
    "Transpositions et signature",
    "Formes $n$-linéaires alternées, déterminant d’une famille de vecteurs",
    "Déterminant d’un endomorphisme, d’une matrice carrée",
    "Calcul des déterminants",
    "La comatrice",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

_AM = r"\begin{pmatrix} 1 & 2 & 1 \\ 3 & m & 0 \\ 1 & 1 & 2 \end{pmatrix}"
_COM = r"\begin{pmatrix} 22 & -6 & -8 \\ -3 & 1 & 1 \\ -11 & 3 & 5 \end{pmatrix}"


def _p3(l):
    return r"$\begin{pmatrix} 1 & 2 & 3 \\ " + " & ".join(str(v) for v in l) + r" \end{pmatrix}$"


EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une matrice et ses colonnes permutées",
    "intro": "Une épreuve en 8 questions : composée de transpositions, parité, inversibilité selon un paramètre, propriétés du déterminant, colonnes permutées, comatrice et inverse, déterminant d'ordre 4, signature et déterminant.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Pour $m \in \mathbb{R}$, on pose
$$A_m = """ + _AM + r"""$$
On note $A = A_{11}$ la matrice obtenue pour $m = 11$, $C_1$, $C_2$, $C_3$ ses colonnes et $\mathcal{B}$ la base canonique de $\mathcal{M}_{3,1}(\mathbb{R})$. On considère la permutation $\sigma = (1\ 3) \circ (2\ 3)$ de $S_3$ et, pour $\tau \in S_3$, la matrice $M_\tau$ dont les colonnes sont, dans l'ordre, $C_{\tau(1)}$, $C_{\tau(2)}$, $C_{\tau(3)}$.
L'épreuve relie le groupe symétrique au déterminant : permutation et signature, inversibilité de $A_m$, propriétés du déterminant, colonnes permutées, comatrice et inverse de $A$, déterminant d'ordre $4$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Composée de deux transpositions",
            "partie": _I,
            "enonce": r"Quelle est la permutation $\sigma = (1\ 3) \circ (2\ 3)$, écrite sur deux lignes ?",
            "choix": [_p3([3, 1, 2]), _p3([2, 3, 1]), _p3([3, 2, 1]), _p3([1, 3, 2])],
            "bonne": 0,
            "explication": r"""1. **Ordre de lecture** : $\sigma = (1\ 3) \circ (2\ 3)$ applique d'abord $(2\ 3)$, puis $(1\ 3)$ : on lit de droite à gauche.
2. **Image de chaque entier** : $1 \mapsto 1 \mapsto 3$ ; $2 \mapsto 3 \mapsto 1$ ; $3 \mapsto 2 \mapsto 2$ (figure).
3. **Lecture** : $\sigma(1) = 3$, $\sigma(2) = 1$, $\sigma(3) = 2$ ; c'est le cycle $(1\ 3\ 2)$, de longueur $3$.

::: resultat
$\sigma = \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \end{pmatrix} = (1\ 3\ 2)$.
:::

::: attention Erreur fréquente
Appliquer d'abord $(1\ 3)$ : on obtient $(2\ 3) \circ (1\ 3) = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \end{pmatrix}$, qui est l'inverse de $\sigma$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Parité d'une permutation",
            "partie": _II,
            "enonce": r"La permutation $\sigma$ est paire.",
            "reponse": True,
            "explication": r"""1. **Signature d'un produit** : $\varepsilon$ est un morphisme de groupes, donc $\varepsilon(\sigma) = \varepsilon\big((1\ 3)\big)\,\varepsilon\big((2\ 3)\big)$.
2. **Transpositions** : chacune a pour signature $-1$, d'où $\varepsilon(\sigma) = (-1)^2 = 1$.
3. **Contrôle par le cycle** : $\sigma = (1\ 3\ 2)$ est un cycle de longueur $3$, de signature $(-1)^{3-1} = 1$ (figure).

::: resultat
Vrai : $\varepsilon(\sigma) = 1$, la permutation $\sigma$ est paire.
:::

::: attention Erreur fréquente
Confondre la longueur du cycle et sa parité : un cycle de longueur $3$, nombre impair, est une permutation **paire**, car sa signature vaut $(-1)^{3-1}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Inversibilité selon un paramètre",
            "partie": _V,
            "enonce": r"Pour quelle valeur de $m$ la matrice $A_m$ n'est-elle pas inversible ?",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9"],
            "refusees": ["-9", "6", "3"],
            "tolerance": 0,
            "placeholder": "valeur de m",
            "explication": r"""1. **Critère** : $A_m$ est inversible si et seulement si $\det A_m \ne 0$.
2. **Développement selon la colonne $3$**, qui contient un zéro : les places $(1, 3)$ et $(3, 3)$ portent le signe $+$, donc $\det A_m = 1 \times \begin{vmatrix} 3 & m \\ 1 & 1 \end{vmatrix} + 2 \times \begin{vmatrix} 1 & 2 \\ 3 & m \end{vmatrix} = (3 - m) + 2(m - 6) = m - 9$ (figure).
3. **Conclure** : $\det A_m = 0$ si et seulement si $m = 9$.

::: resultat
$A_m$ n'est pas inversible pour $m = 9$, et seulement pour cette valeur.
:::

::: attention Erreur fréquente
Développer selon la ligne $2$ sans les signes $(-1)^{i+j}$ : on trouve $9 + m$, et la valeur fausse $m = -9$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Propriétés du déterminant",
            "partie": _IV,
            "enonce": r"On admet que $\det A = 2$. Associer chaque déterminant à sa valeur.",
            "gauche": [r"$\det(2A)$", r"$\det\bigl(A^{-1}\bigr)$", r"$\det\bigl(A^\top A\bigr)$", r"$\det(-A)$"],
            "droite": [r"$16$", r"$\dfrac{1}{2}$", r"$4$", r"$-2$"],
            "explication": r"""1. **Le point de départ** : $A$ est d'ordre $n = 3$ et $\det A = 2$.
2. **Les règles** : $\det(\lambda A) = \lambda^3 \det A$ ; $\det(AB) = \det A \det B$ ; $\det\bigl(A^\top\bigr) = \det A$ ; $\det\bigl(A^{-1}\bigr) = \frac{1}{\det A}$ (figure).
3. **Les calculs** : $\det(2A) = 8 \times 2 = 16$ ; $\det\bigl(A^{-1}\bigr) = \frac{1}{2}$ ; $\det\bigl(A^\top A\bigr) = 2 \times 2 = 4$ ; $\det(-A) = (-1)^3 \times 2 = -2$.

::: resultat
$\det(2A) \to 16$ ; $\det\bigl(A^{-1}\bigr) \to \frac{1}{2}$ ; $\det\bigl(A^\top A\bigr) \to 4$ ; $\det(-A) \to -2$.
:::

::: attention Erreur fréquente
Écrire $\det(2A) = 2\det A = 4$ : chacune des $3$ colonnes est multipliée par $2$, d'où le facteur $2^3 = 8$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Colonnes permutées",
            "partie": _III,
            "enonce": r"Que vaut $\operatorname{det}_{\mathcal{B}}(C_3, C_1, C_2)$ ?",
            "choix": [r"$2$", r"$-2$", r"$0$", r"$\dfrac{1}{2}$"],
            "bonne": 0,
            "explication": r"""1. **Lien avec $\sigma$** : $(C_3, C_1, C_2) = \big(C_{\sigma(1)}, C_{\sigma(2)}, C_{\sigma(3)}\big)$, avec $\sigma = (1\ 3\ 2)$.
2. **Forme alternée** : $\operatorname{det}_{\mathcal{B}}$ est trilinéaire alternée, donc $\operatorname{det}_{\mathcal{B}}\bigl(C_{\sigma(1)}, C_{\sigma(2)}, C_{\sigma(3)}\bigr) = \varepsilon(\sigma)\operatorname{det}_{\mathcal{B}}(C_1, C_2, C_3)$ ; deux échanges de colonnes suffisent (figure).
3. **Conclure** : $\varepsilon(\sigma) = 1$ et $\operatorname{det}_{\mathcal{B}}(C_1, C_2, C_3) = \det A = 2$.

::: resultat
$\operatorname{det}_{\mathcal{B}}(C_3, C_1, C_2) = 2$.
:::

::: attention Erreur fréquente
Changer le signe dès que l'ordre des colonnes change : une permutation circulaire de trois colonnes demande deux échanges, et le signe change deux fois.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comatrice et inverse",
            "partie": _VI,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$A^{-1} = \dfrac{1}{2}\operatorname{Com}(A)$.",
                r"Le cofacteur d'indice $(1, 1)$ de $A$ vaut $22$.",
                r"Le coefficient d'indice $(1, 2)$ de $A^{-1}$ vaut $-\dfrac{3}{2}$.",
                r"$A\operatorname{Com}(A)^\top = 2I_3$.",
                r"$A^{-1}$ est à coefficients entiers.",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **Les cofacteurs** : $(-1)^{i+j}\Delta_{i,j}$ ; par exemple $\Delta_{1,1} = \begin{vmatrix} 11 & 0 \\ 1 & 2 \end{vmatrix} = 22$ et $(-1)^{2+1}\Delta_{2,1} = -\begin{vmatrix} 2 & 1 \\ 1 & 2 \end{vmatrix} = -3$ ; en tout, $\operatorname{Com}(A) = """ + _COM + r"""$ (figure).
2. **La formule** : $A\operatorname{Com}(A)^\top = \det(A)\,I_3 = 2I_3$, donc $A^{-1} = \frac{1}{2}\operatorname{Com}(A)^\top$ : c'est la **transposée** de la comatrice qui intervient.
3. **Le coefficient $(1, 2)$** : $\big[A^{-1}\big]_{1,2} = \frac{1}{2}\big[\operatorname{Com}(A)\big]_{2,1} = -\frac{3}{2}$, qui n'est pas entier.

::: resultat
Justes : le cofacteur d'indice $(1, 1)$ vaut $22$ ; $\big[A^{-1}\big]_{1,2} = -\frac{3}{2}$ ; $A\operatorname{Com}(A)^\top = 2I_3$.
:::

::: attention Erreur fréquente
Oublier la transposition : $\frac{1}{2}\operatorname{Com}(A)$ n'est pas l'inverse de $A$ ; son coefficient d'indice $(1, 2)$ vaut $-3$, et non $-\frac{3}{2}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Déterminant d'ordre 4",
            "partie": _V,
            "enonce": r"Calculer $\Delta = \begin{vmatrix} 2 & 4 & 2 & 0 \\ 3 & 11 & 0 & 0 \\ 1 & 1 & 2 & 0 \\ 7 & -2 & 5 & -1 \end{vmatrix}$.",
            "nature": "nombre",
            "reponses": ["-4"],
            "acceptees": ["-4", "−4"],
            "refusees": ["4", "-16", "-8"],
            "tolerance": 0,
            "placeholder": "valeur de Δ",
            "explication": r"""1. **La colonne $4$** : son seul coefficient non nul est $a_{4,4} = -1$ ; on développe selon cette colonne : $\Delta = (-1)^{4+4} \times (-1) \times \Delta_{4,4} = -\Delta_{4,4}$.
2. **Le mineur** : $\Delta_{4,4} = \begin{vmatrix} 2 & 4 & 2 \\ 3 & 11 & 0 \\ 1 & 1 & 2 \end{vmatrix}$ a les lignes de $A$, la ligne $1$ étant doublée ; par linéarité par rapport à cette ligne, $\Delta_{4,4} = 2\det A = 4$ (figure).
3. **Conclure** : $\Delta = -4$.

::: resultat
$\Delta = -4$.
:::

::: attention Erreur fréquente
Multiplier par $2^3$ parce qu'un $2$ apparaît : une seule ligne est doublée, le facteur est $2$ ; avec $2^3$, on trouverait $-16$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Signature et déterminant",
            "partie": _II,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Pour tout $\tau \in S_3$, $\det M_\tau = \varepsilon(\tau)\det A$.",
                r"La somme des six déterminants $\det M_\tau$, pour $\tau \in S_3$, vaut $6\det A$.",
                r"Exactement trois des six matrices $M_\tau$ ont pour déterminant $2$.",
                r"Pour tous $\tau, \tau' \in S_3$, $\det M_{\tau\tau'} = \det M_\tau \times \det M_{\tau'}$.",
                r"Pour tout $\tau \in S_3$, $\det M_{\tau^{-1}} = \det M_\tau$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La règle** : $\det M_\tau = \operatorname{det}_{\mathcal{B}}\bigl(C_{\tau(1)}, C_{\tau(2)}, C_{\tau(3)}\bigr) = \varepsilon(\tau)\det A = 2\varepsilon(\tau)$.
2. **Les six valeurs** : $S_3$ contient trois permutations paires ($\mathrm{id}$ et les deux cycles de longueur $3$) et trois impaires (les transpositions) : trois déterminants valent $2$, trois valent $-2$, et leur somme est nulle (figure).
3. **Produit et inverse** : $\det M_{\tau\tau'} = 2\varepsilon(\tau)\varepsilon(\tau')$, alors que $\det M_\tau \det M_{\tau'} = 4\varepsilon(\tau)\varepsilon(\tau')$ ; et $\varepsilon\big(\tau^{-1}\big) = \varepsilon(\tau)$ donne $\det M_{\tau^{-1}} = \det M_\tau$.

::: resultat
Justes : $\det M_\tau = \varepsilon(\tau)\det A$ ; exactement trois des $M_\tau$ ont pour déterminant $2$ ; $\det M_{\tau^{-1}} = \det M_\tau$.
:::

::: attention Erreur fréquente
Croire que $\tau \mapsto \det M_\tau$ est multiplicative, comme $\varepsilon$ : elle vaut $\varepsilon(\tau)\det A$, et $\det A = 2 \ne 1$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
