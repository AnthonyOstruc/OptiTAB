# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Logique et raisonnement » (notion 570).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Cartes de 1 à 36 ; A = multiples de 4 (9 cartes), B = multiples de 6 (6 cartes) ; A ∩ B = {12 ; 24 ; 36} ;
Card(A ∪ B) = 12 ; ni l'un ni l'autre : 24/36 = 2/3 ; A ⊄ B (4) ; Card(A × B) = 54 ; négation de « toutes les cartes
de B sont paires » ; multiple de 12 ⇒ multiple de 4 ; absurde : n et n + 2 pas tous deux multiples de 4.
Vérifications : verif_quiz.py.
"""

_E = "Ensembles"
_Q = "Quantificateurs"
_I = "Implication, réciproque, contraposée"
_R = "Raisonner"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les cartes de 1 à 36",
    "intro": "Une épreuve en 8 questions : intersection, cardinal, complémentaire et probabilité, inclusion, produit cartésien, négation, implication et raisonnement par l'absurde.",
    "duree": 30,
    "parties": [_E, _Q, _I, _R],
    "contexte": r"""Un jeu contient $36$ cartes numérotées de $1$ à $36$ (figure) ; on note $E = \{1\,;2\,;\ldots\,;36\}$.

On appelle $A$ l'ensemble des numéros qui sont des multiples de $4$, et $B$ l'ensemble des numéros qui sont des multiples de $6$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Intersection",
            "partie": _E,
            "enonce": r"L'ensemble $A \cap B$ est :",
            "choix": [
                r"$\{12\,;24\,;36\}$",
                r"$\{24\}$",
                r"$\{4\,;6\,;8\,;12\,;16\,;18\,;20\,;24\,;28\,;30\,;32\,;36\}$",
                r"$\varnothing$",
            ],
            "bonne": 0,
            "explication": r"""1. **En extension** : $A = \{4\,;8\,;12\,;16\,;20\,;24\,;28\,;32\,;36\}$ ($9$ cartes) et $B = \{6\,;12\,;18\,;24\,;30\,;36\}$ ($6$ cartes).
2. **Partie commune** : les numéros multiples de $4$ **et** de $6$ sont $12$, $24$ et $36$ (cases vertes de la figure) : ce sont les multiples de $12$.
3. **Les autres réponses** : la longue liste est $A \cup B$ ; $\{24\}$ ne garde que le produit $4 \times 6$ ; $\varnothing$ oublie que $12$ est dans les deux ensembles.

::: resultat
$A \cap B = \{12\,;24\,;36\}$.
:::

::: attention Erreur fréquente
Croire qu'un nombre multiple de $4$ et de $6$ est forcément un multiple de $4 \times 6 = 24$ : $12$ convient déjà ; les multiples communs sont les multiples de $12$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Cardinal d'une réunion",
            "partie": _E,
            "enonce": r"Combien de cartes portent un numéro multiple de $4$ ou multiple de $6$ ? Autrement dit, calculer $\mathrm{Card}(A \cup B)$.",
            "nature": "nombre",
            "reponses": ["12"],
            "placeholder": "un nombre entier",
            "acceptees": ["12", "9+6-3"],
            "refusees": ["15", "3", "24", "9"],
            "explication": r"""1. **Cardinaux** : $\mathrm{Card}(A) = 9$, $\mathrm{Card}(B) = 6$ et $\mathrm{Card}(A \cap B) = 3$ (question 1).
2. **Formule** : $\mathrm{Card}(A \cup B) = 9 + 6 - 3 = 12$.
3. **Contrôle par zones** (figure) : $6$ cartes seulement dans $A$, $3$ dans les deux, $3$ seulement dans $B$ : $6 + 3 + 3 = 12$.

::: resultat
$\mathrm{Card}(A \cup B) = 12$ : $12$ cartes portent un multiple de $4$ ou de $6$.
:::

::: attention Erreur fréquente
Ajouter $9 + 6 = 15$ : les cartes $12$, $24$ et $36$ sont alors comptées deux fois.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Complémentaire et probabilité",
            "partie": _E,
            "enonce": r"On tire une carte au hasard parmi les $36$. Quelle est la probabilité que son numéro ne soit **ni** un multiple de $4$, **ni** un multiple de $6$ ? Donner une fraction irréductible.",
            "nature": "nombre",
            "reponses": ["2/3"],
            "placeholder": "une fraction",
            "acceptees": ["2/3", "24/36", "1-12/36"],
            "refusees": ["1/3", "12/36", "3/4", "1/12"],
            "explication": r"""1. **L'événement** : « ni multiple de $4$, ni multiple de $6$ » est le complémentaire de $A \cup B$ dans $E$.
2. **Cardinal** : $\mathrm{Card}(\overline{A \cup B}) = 36 - 12 = 24$ (cases vertes de la figure).
3. **Équiprobabilité** : $P = \dfrac{24}{36} = \dfrac{2}{3}$.

::: resultat
La probabilité vaut $\dfrac{24}{36} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{12}{36} = \dfrac{1}{3}$ : c'est la probabilité de $A \cup B$, et non celle de son complémentaire.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Inclusion",
            "partie": _E,
            "enonce": r"La proposition « $A \subset B$ » est vraie.",
            "reponse": False,
            "explication": r"""1. **Sens de l'inclusion** : $A \subset B$ signifie que **tout** élément de $A$ est un élément de $B$, c'est-à-dire que tout multiple de $4$ de $E$ est un multiple de $6$.
2. **Contre-exemple** : $4 \in A$, mais $4$ n'est pas un multiple de $6$, donc $4 \notin B$ (figure). Un seul contre-exemple suffit.
3. **Remarque** : $B \subset A$ est faux aussi ($6 \in B$, $6 \notin A$) ; seule la partie commune $\{12\,;24\,;36\}$ est incluse dans les deux.

::: resultat
Faux : $4 \in A$ mais $4 \notin B$, donc $A$ n'est pas inclus dans $B$.
:::

::: attention Erreur fréquente
Conclure « vrai » parce que $12$, $24$ et $36$ sont dans les deux ensembles : quelques exemples ne prouvent jamais un « tout élément de $A$ ».
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Produit cartésien",
            "partie": _E,
            "enonce": r"On forme des couples $(a\,;b)$ avec $a \in A$ et $b \in B$, par exemple $(8\,;30)$. Combien d'éléments l'ensemble $A \times B$ contient-il ?",
            "nature": "nombre",
            "reponses": ["54"],
            "placeholder": "un nombre entier",
            "acceptees": ["54", "9*6"],
            "refusees": ["15", "12", "36", "51"],
            "explication": r"""1. **Propriété** : $\mathrm{Card}(A \times B) = \mathrm{Card}(A) \times \mathrm{Card}(B)$.
2. **Calcul** : $9 \times 6 = 54$ : chacun des $9$ premiers termes se combine avec chacun des $6$ seconds termes (tableau de $9$ lignes et $6$ colonnes de la figure).
3. **Les couples comme $(12\,;12)$** comptent : $12 \in A$ et $12 \in B$, donc $(12\,;12) \in A \times B$.

::: resultat
$\mathrm{Card}(A \times B) = 9 \times 6 = 54$.
:::

::: attention Erreur fréquente
Ajouter les cardinaux ($9 + 6 = 15$) ou compter $A \cup B$ ($12$) : un couple a deux places, on multiplie les nombres de choix.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Négation de « tous »",
            "partie": _Q,
            "enonce": r"Quelle est la négation de « toutes les cartes de $B$ portent un numéro pair » ?",
            "choix": [
                r"Au moins une carte de $B$ porte un numéro impair",
                r"Aucune carte de $B$ ne porte un numéro pair",
                r"Toutes les cartes de $B$ portent un numéro impair",
                r"Au moins une carte de $B$ porte un numéro pair",
            ],
            "bonne": 0,
            "explication": r"""1. **Règle** : la négation de « pour tout élément, $P$ » est « il existe au moins un élément pour lequel non $P$ ».
2. **Ici** : « au moins une carte de $B$ porte un numéro impair ».
3. **Laquelle est vraie ?** Un multiple de $6$ s'écrit $6k = 2 \times 3k$ : il est pair. Les six cartes de $B$ sont paires (figure) : la proposition de départ est vraie, sa négation est fausse.

::: resultat
« Au moins une carte de $B$ porte un numéro impair » (fausse ici, car la proposition de départ est vraie).
:::

::: attention Erreur fréquente
Nier « toutes » par « aucune » : la négation de « tous » est « au moins un… ne… pas ».
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Implication et conditions",
            "partie": _I,
            "enonce": r"On considère l'implication : « si le numéro d'une carte est un multiple de $12$, alors c'est un multiple de $4$ ». Cocher les affirmations justes.",
            "choix": [
                "L'implication est vraie",
                "Sa réciproque est vraie",
                r"Sa contraposée est : « si le numéro n'est pas un multiple de $4$, alors ce n'est pas un multiple de $12$ »",
                r"« Être un multiple de $4$ » est une condition suffisante pour « être un multiple de $12$ »",
                r"Dans ce jeu, « être un multiple de $12$ » équivaut à « appartenir à $A \cap B$ »",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **L'implication** : un multiple de $12$ s'écrit $12k = 4 \times 3k$ : c'est un multiple de $4$. Elle est vraie.
2. **La réciproque** (« multiple de $4$ $\Rightarrow$ multiple de $12$ ») est fausse : $8$ est un multiple de $4$ qui n'est pas un multiple de $12$ (figure).
3. **La contraposée** échange et nie les deux propositions : c'est la phrase proposée ; elle est vraie.
4. **Conditions** : « être un multiple de $4$ » est **nécessaire** pour « être un multiple de $12$ », mais pas suffisant ($8$) : faux.
5. **Équivalence** : les multiples de $12$ du jeu sont $12$, $24$ et $36$, exactement $A \cap B$ (question 1) : juste.

::: resultat
Justes : l'implication ; la contraposée proposée ; « multiple de $12$ » équivaut à « appartenir à $A \cap B$ ».
:::

::: attention Erreur fréquente
Échanger « nécessaire » et « suffisant » : dans « multiple de $12$ $\Rightarrow$ multiple de $4$ », la condition suffisante est « multiple de $12$ », à gauche de la flèche.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Raisonnement par l'absurde",
            "partie": _R,
            "enonce": r"On veut montrer par l'absurde que deux cartes dont les numéros diffèrent de $2$ (les numéros $n$ et $n + 2$) ne peuvent pas être toutes les deux dans $A$. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"Supposer le contraire : $n = 4k$ et $n + 2 = 4j$, avec $k$ et $j$ entiers",
                r"Soustraire les deux égalités : $2 = 4j - 4k = 4(j - k)$",
                r"En déduire $j - k = \dfrac{1}{2}$, qui n'est pas un entier",
                r"Conclure : la supposition mène à une contradiction, donc $n$ et $n + 2$ ne sont pas tous deux dans $A$",
            ],
            "explication": r"""1. **Supposer le contraire** de ce que l'on veut montrer : $n$ et $n + 2$ sont tous deux des multiples de $4$ : $n = 4k$ et $n + 2 = 4j$.
2. **Soustraire** : $(n + 2) - n = 4j - 4k$, soit $2 = 4(j - k)$.
3. **Contradiction** : $j - k = \dfrac{2}{4} = \dfrac{1}{2}$, alors que la différence de deux entiers est un entier.
4. **Conclure** : la supposition est fausse. Sur la droite des nombres (figure), deux multiples de $4$ consécutifs sont espacés de $4$ : un écart de $2$ est impossible.

::: resultat
Supposer $n = 4k$ et $n + 2 = 4j$ → $2 = 4(j - k)$ → $j - k = \dfrac{1}{2}$, absurde → conclusion.
:::

::: attention Erreur fréquente
Vérifier sur quelques cartes ($8$ et $10$, $20$ et $22$…) et s'arrêter là : des exemples ne démontrent rien, il faut un raisonnement valable pour tout $n$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
