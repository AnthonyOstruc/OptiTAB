# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Primitives » (notion 88) : coût total et coût marginal.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Modèle : Cm(q) = 3q² − 12q + 15, coût fixe C(0) = 10, q ∈ [0 ; 6]. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : coût marginal et coût total",
    "intro": "Une épreuve type bac en 8 questions : primitive vérifiant une condition, variations, convexité et bénéfice.",
    "duree": 25,
    "parties": [
        "Primitives d'une fonction",
        "Primitives usuelles",
        "Lecture graphique et applications",
    ],
    "contexte": r"""Une entreprise fabrique $q$ centaines d'objets par jour, avec $q \in [0\,;6]$. Son **coût marginal**, en milliers d'euros, est

$$C_m(q) = 3q^{2} - 12q + 15.$$

Le **coût total** $C(q)$, en milliers d'euros, est la primitive de $C_m$ sur $[0\,;6]$ qui vérifie $C(0) = 10$ : c'est le coût fixe, payé même sans rien produire.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Valeur du coût marginal",
            "partie": "Lecture graphique et applications",
            "enonce": r"Calculer $C_m(2)$.",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un nombre",
            "acceptees": ["3", "3,0", "12-24+15"],
            "refusees": ["15", "-9", "27", "0"],
            "explication": r"""$C_m(2) = 3 \times 4 - 12 \times 2 + 15 = 12 - 24 + 15$.

::: resultat
$C_m(2) = 3$ : à $200$ objets par jour, une centaine de plus coûte environ $3\,000$ €.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Primitives du coût marginal",
            "partie": "Primitives usuelles",
            "enonce": r"Les primitives de $C_m$ sur $[0\,;6]$ sont les fonctions :",
            "choix": [
                r"$q \mapsto q^{3} - 6q^{2} + 15q + K$, $K \in \mathbb{R}$",
                r"$q \mapsto 6q - 12 + K$, $K \in \mathbb{R}$",
                r"$q \mapsto 3q^{3} - 12q^{2} + 15q + K$, $K \in \mathbb{R}$",
                r"$q \mapsto q^{3} - 6q^{2} + 15q$ seulement",
            ],
            "bonne": 0,
            "explication": r"""Par linéarité : $3 \times \dfrac{q^{3}}{3} - 12 \times \dfrac{q^{2}}{2} + 15q = q^{3} - 6q^{2} + 15q$, puis on ajoute une constante quelconque.

::: resultat
Les primitives de $C_m$ sont $q \mapsto q^{3} - 6q^{2} + 15q + K$, avec $K$ réel.
:::

::: attention Erreur fréquente
Oublier la constante $K$ : il y a une **infinité** de primitives, c'est la condition $C(0) = 10$ qui en choisit une.
:::""",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Fixer la constante",
            "partie": "Primitives d'une fonction",
            "enonce": r"Remettre dans l'ordre la détermination du coût total $C$.",
            "etapes": [
                r"$C$ est une primitive de $C_m$ : $C(q) = q^{3} - 6q^{2} + 15q + K$.",
                r"La condition $C(0) = 10$ s'écrit $0 - 0 + 0 + K = 10$, donc $K = 10$.",
                r"$C(q) = q^{3} - 6q^{2} + 15q + 10$.",
                r"Contrôle : $C'(q) = 3q^{2} - 12q + 15 = C_m(q)$",
            ],
            "explication": r"""Méthode : écrire **toutes** les primitives, traduire la condition pour trouver la constante, conclure, puis vérifier en dérivant.

::: resultat
$C(q) = q^{3} - 6q^{2} + 15q + 10$
:::

::: attention Erreur fréquente
Écrire $C(q) = q^{3} - 6q^{2} + 15q$ : on obtient $C(0) = 0$, alors que le coût fixe vaut $10$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Coût total",
            "partie": "Primitives d'une fonction",
            "enonce": r"Calculer $C(3)$, le coût total de $300$ objets (en milliers d'euros).",
            "nature": "nombre",
            "reponses": ["28"],
            "placeholder": "un nombre",
            "acceptees": ["28", "28,0", "27-54+45+10"],
            "refusees": ["18", "38", "6", "3"],
            "explication": r"""$C(3) = 27 - 6 \times 9 + 15 \times 3 + 10 = 27 - 54 + 45 + 10$.

::: resultat
$C(3) = 28$ : $300$ objets coûtent $28\,000$ €.
:::

::: attention Erreur fréquente
Oublier le coût fixe (on trouve $18$) ou calculer $C_m(3) = 6$ au lieu de $C(3)$.
:::""",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations du coût total",
            "partie": "Lecture graphique et applications",
            "enonce": r"Le coût total $C$ est croissant sur $[0\,;6]$.",
            "reponse": True,
            "explication": r"""$C' = C_m$. Le discriminant de $3q^{2} - 12q + 15$ vaut $144 - 180 = -36 \lt 0$ : $C_m$ ne s'annule pas et garde le signe de $3$, donc $C_m(q) \gt 0$.

::: resultat
Vrai : $C_m \gt 0$, donc $C$ est croissant sur $[0\,;6]$ (produire plus coûte toujours plus).
:::

::: attention Erreur fréquente
Étudier les variations de $C_m$ au lieu de son **signe** : c'est le signe de $C' = C_m$ qui donne le sens de variation de $C$.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Coût marginal minimal",
            "partie": "Lecture graphique et applications",
            "enonce": r"Pour quelle production le coût marginal est-il **minimal** ?",
            "choix": [r"$q = 2$", r"$q = 0$", r"$q = 3$", r"$q = 6$"],
            "bonne": 0,
            "explication": r"""$C_m$ est un polynôme du second degré de coefficient $3 \gt 0$ : son minimum est atteint en $q = -\dfrac{-12}{2 \times 3} = 2$ (ou : $C_m'(q) = 6q - 12$ s'annule en $2$).

::: resultat
Le coût marginal est minimal pour $q = 2$, soit $200$ objets par jour ; il vaut alors $C_m(2) = 3$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Bénéfice",
            "partie": "Lecture graphique et applications",
            "enonce": r"Chaque centaine d'objets est vendue $25$ milliers d'euros. Le bénéfice est $B(q) = 25q - C(q)$. Calculer $B(5)$.",
            "nature": "nombre",
            "reponses": ["65"],
            "placeholder": "un nombre",
            "acceptees": ["65", "65,0", "125-60"],
            "refusees": ["60", "125", "75", "-65"],
            "explication": r"""$C(5) = 125 - 150 + 75 + 10 = 60$, donc

$$B(5) = 25 \times 5 - 60 = 125 - 60$$

::: resultat
$B(5) = 65$ : $500$ objets par jour rapportent $65\,000$ € de bénéfice.
:::

::: attention Erreur fréquente
Retrancher $C_m(5)$ au lieu de $C(5)$ : le bénéfice compare la recette au coût **total**.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Convexité du coût total",
            "partie": "Lecture graphique et applications",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$C$ est convexe sur $[2\,;6]$.",
                r"La courbe de $C$ a un point d'inflexion d'abscisse $2$.",
                r"$C(6) = 100$.",
                r"$C(q) = C_m(q) + 10$ pour tout $q$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""$C'' = C_m'$, avec $C_m'(q) = 6q - 12$ : négatif sur $[0\,;2]$, positif sur $[2\,;6]$.

- $C$ est convexe sur $[2\,;6]$ ($C'' \ge 0$) et concave sur $[0\,;2]$.
- $C''$ change de signe en $2$ : point d'inflexion, de coordonnées $(2\,;24)$.
- $C(6) = 216 - 216 + 90 + 10 = 100$.
- $C$ est une **primitive** de $C_m$, pas $C_m + 10$.

::: resultat
Vraies : $C$ convexe sur $[2\,;6]$, inflexion d'abscisse $2$, $C(6) = 100$.
:::

::: attention Erreur fréquente
Confondre la fonction et sa primitive : on ajoute la constante à la **primitive** de $C_m$, pas à $C_m$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
