# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Probabilités conditionnelles » (notion 179) : achats sur un site.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Ordinateur 60 % (achat 5 %), téléphone 40 % (achat 3 %) ; P(A) = 0,042 ; 10 visiteurs indépendants.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les achats d'un site marchand",
    "intro": "Une épreuve type bac en 8 questions : arbre pondéré, probabilités totales, indépendance, inversion du conditionnement et épreuves répétées.",
    "duree": 25,
    "parties": [
        "Probabilité conditionnelle et arbres",
        "Probabilités totales et inversion",
        "Indépendance de deux événements",
        "Succession d'épreuves indépendantes",
    ],
    "contexte": r"""Sur un site marchand, $60\,\%$ des visiteurs arrivent depuis un ordinateur ($O$), les autres depuis un téléphone ($T$). Parmi les visiteurs sur ordinateur, $5\,\%$ achètent ; parmi ceux sur téléphone, $3\,\%$ achètent.

On choisit un visiteur au hasard et on note $A$ l'événement « le visiteur achète » (arbre ci-dessous).""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Probabilité d'un chemin",
            "partie": "Probabilité conditionnelle et arbres",
            "enonce": r"Calculer $P(O \cap A)$.",
            "nature": "nombre",
            "reponses": ["0.03"],
            "placeholder": "un nombre",
            "acceptees": ["0,03", "0.03", "0,6*0,05"],
            "refusees": ["0,05", "0,65", "0,6", "0,3"],
            "explication": r"""Produit le long du chemin : $P(O \cap A) = P(O) \times P_O(A) = 0{,}6 \times 0{,}05$.

::: resultat
$P(O \cap A) = 0{,}03$
:::

::: attention Erreur fréquente
Répondre $0{,}05$ : c'est $P_O(A)$, la probabilité d'achat **parmi** les visiteurs sur ordinateur.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Probabilités totales",
            "partie": "Probabilités totales et inversion",
            "enonce": r"La probabilité $P(A)$ qu'un visiteur achète est :",
            "choix": [r"$0{,}042$", r"$0{,}04$", r"$0{,}08$", r"$0{,}03$"],
            "bonne": 0,
            "explication": r"""$$P(A) = P(O \cap A) + P(T \cap A) = 0{,}6 \times 0{,}05 + 0{,}4 \times 0{,}03 = 0{,}03 + 0{,}012$$

::: resultat
$P(A) = 0{,}042$
:::

::: attention Erreur fréquente
Faire la moyenne $\frac{5 + 3}{2} = 4\,\%$ : les deux groupes n'ont pas la même taille.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Indépendance",
            "partie": "Indépendance de deux événements",
            "enonce": r"Les événements $O$ et $A$ sont indépendants.",
            "reponse": False,
            "explication": r"""$P(O) \times P(A) = 0{,}6 \times 0{,}042 = 0{,}0252$, alors que $P(O \cap A) = 0{,}03$.

(Autrement dit, $P_O(A) = 0{,}05 \neq P(A) = 0{,}042$ : l'appareil utilisé change la probabilité d'achat.)

::: resultat
Faux : $O$ et $A$ ne sont pas indépendants.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Inverser le conditionnement",
            "partie": "Probabilités totales et inversion",
            "enonce": r"Un visiteur a acheté. Quelle est la probabilité qu'il soit venu depuis un téléphone ? (valeur exacte)",
            "nature": "nombre",
            "reponses": ["2/7"],
            "placeholder": "une fraction",
            "acceptees": ["2/7", "0,012/0,042", "12/42"],
            "refusees": ["0,03", "0,4", "5/7", "0,012"],
            "explication": r"""$$P_A(T) = \frac{P(T \cap A)}{P(A)} = \frac{0{,}012}{0{,}042} = \frac{12}{42}$$

::: resultat
$P_A(T) = \dfrac{2}{7} \approx 0{,}286$
:::

::: attention Erreur fréquente
Répondre $P_T(A) = 0{,}03$ : on cherche l'appareil **sachant** l'achat, pas l'achat sachant l'appareil.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Part des acheteurs sur ordinateur",
            "partie": "Probabilités totales et inversion",
            "enonce": r"Parmi les acheteurs, la proportion de ceux venus depuis un ordinateur est :",
            "choix": [r"$\dfrac{5}{7}$", r"$0{,}6$", r"$0{,}05$", r"$\dfrac{2}{7}$"],
            "bonne": 0,
            "explication": r"""$P_A(O) = \dfrac{0{,}03}{0{,}042} = \dfrac{5}{7}$, ou $P_A(O) = 1 - P_A(T) = 1 - \dfrac{2}{7}$.

::: resultat
$P_A(O) = \dfrac{5}{7} \approx 0{,}714$ : les acheteurs sont plus souvent sur ordinateur que l'ensemble des visiteurs ($60\,\%$).
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Au moins un achat",
            "partie": "Succession d'épreuves indépendantes",
            "enonce": r"$10$ visiteurs arrivent, indépendamment les uns des autres. Calculer la probabilité qu'au moins l'un d'eux achète (arrondie au millième).",
            "nature": "nombre",
            "reponses": ["0.349"],
            "placeholder": "un nombre",
            "tolerance": 0.0006,
            "acceptees": ["0,349", "0.349", "1-0,958^10"],
            "refusees": ["0,42", "0,651", "0,042", "0,958"],
            "explication": r"""L'événement contraire est « aucun achat ». Chaque visiteur n'achète pas avec la probabilité $1 - 0{,}042 = 0{,}958$, et les visites sont indépendantes :

$$P = 1 - 0{,}958^{10} \approx 1 - 0{,}651$$

::: resultat
La probabilité d'au moins un achat est environ $0{,}349$.
:::

::: attention Erreur fréquente
Calculer $10 \times 0{,}042 = 0{,}42$ : on n'additionne pas des événements qui peuvent se produire ensemble.
:::""",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Rédiger avec une loi binomiale",
            "partie": "Succession d'épreuves indépendantes",
            "enonce": r"Remettre dans l'ordre une rédaction du calcul précédent.",
            "etapes": [
                r"Chaque visiteur achète avec la probabilité $0{,}042$, indépendamment des autres.",
                r"Le nombre $X$ d'acheteurs parmi les $10$ visiteurs suit donc la loi $\mathcal{B}(10\,;0{,}042)$.",
                r"$P(X = 0) = 0{,}958^{10}$.",
                r"$P(X \ge 1) = 1 - P(X = 0) \approx 0{,}349$.",
            ],
            "explication": r"""Justification du schéma de Bernoulli (épreuves identiques et indépendantes, deux issues), loi binomiale, puis passage à l'événement contraire.

::: resultat
Indépendance → loi binomiale → aucun achat → au moins un achat.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Probabilités totales et inversion",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$P_A(O) + P_A(T) = 1$.",
                r"$P(A)$ est la moyenne de $5\,\%$ et de $3\,\%$.",
                r"Un acheteur a plus de chances d'être venu depuis un ordinateur que depuis un téléphone.",
                r"$P_O(A) = P_A(O)$.",
            ],
            "bonnes": [0, 2],
            "explication": r"""- $O$ et $T$ forment une partition : sachant $A$, ils sont contraires.
- $P(A) = 4{,}2\,\%$, et non $4\,\%$ : moyenne **pondérée** par $0{,}6$ et $0{,}4$.
- $P_A(O) = \frac{5}{7} \gt P_A(T) = \frac{2}{7}$.
- $P_O(A) = 0{,}05$ alors que $P_A(O) = \frac{5}{7}$.

::: resultat
Vraies : $P_A(O) + P_A(T) = 1$, et un acheteur vient plutôt d'un ordinateur.
:::

::: attention Erreur fréquente
Échanger les deux conditionnements : $P_O(A)$ et $P_A(O)$ répondent à deux questions différentes.
:::""",
        },
    ],
}
