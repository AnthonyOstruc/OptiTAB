# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Orthogonalité et distances dans l'espace » (notion 92).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Tétraèdre OABC, A(3;0;0), B(0;6;0), C(0;0;3) ; plan (ABC) : 2x + y + 2z - 6 = 0 ; projeté H(4/3;2/3;4/3).
Vérifications : verif_quiz.py. Figure du contexte : sans H (pas de réponse).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : distance d'un point à un plan",
    "intro": "Une épreuve type bac en 8 questions : vecteur normal, équation de plan, projeté orthogonal, distance, volume et aire.",
    "duree": 25,
    "parties": [
        "Orthogonalité",
        "Équation cartésienne d'un plan",
        "Projeté orthogonal et distance",
        "Méthodes du bac",
    ],
    "contexte": r"""Dans un repère orthonormé $(O\,;\vec{\imath}, \vec{\jmath}, \vec{k})$, on considère les points

$$A(3\,;0\,;0), \quad B(0\,;6\,;0), \quad C(0\,;0\,;3)$$

et le vecteur $\vec{n}\,(2\,;1\,;2)$. On cherche la distance de l'origine $O$ au plan $(ABC)$, puis le volume du tétraèdre $OABC$ et l'aire du triangle $ABC$.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Produit scalaire",
            "partie": "Orthogonalité",
            "enonce": r"Calculer $\vec{n} \cdot \overrightarrow{AB}$.",
            "nature": "nombre",
            "reponses": ["0"],
            "placeholder": "un nombre",
            "acceptees": ["0", "-6+6"],
            "refusees": ["12", "-12", "6", "3"],
            "explication": r"""$\overrightarrow{AB}\,(-3\,;6\,;0)$, donc $\vec{n} \cdot \overrightarrow{AB} = 2 \times (-3) + 1 \times 6 + 2 \times 0 = -6 + 6$.

::: resultat
$\vec{n} \cdot \overrightarrow{AB} = 0$ ; de même $\vec{n} \cdot \overrightarrow{AC} = -6 + 0 + 6 = 0$ avec $\overrightarrow{AC}\,(-3\,;0\,;3)$ : $\vec{n}$ est normal au plan $(ABC)$.
:::

::: attention Erreur fréquente
Calculer $\overrightarrow{AB}$ à l'envers ($A - B$) : c'est « arrivée moins départ », $B - A$.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Équation du plan",
            "partie": "Équation cartésienne d'un plan",
            "enonce": r"Une équation du plan $(ABC)$ est :",
            "choix": [
                r"$2x + y + 2z - 6 = 0$",
                r"$2x + y + 2z = 0$",
                r"$x + 2y + z - 3 = 0$",
                r"$3x + 6y + 3z - 6 = 0$",
            ],
            "bonne": 0,
            "explication": r"""$\vec{n}\,(2\,;1\,;2)$ est normal : équation $2x + y + 2z + d = 0$. Avec $A(3\,;0\,;0)$ : $6 + d = 0$, donc $d = -6$.

Contrôle : $B$ donne $6 - 6 = 0$ et $C$ donne $6 - 6 = 0$.

::: resultat
$(ABC) : 2x + y + 2z - 6 = 0$
:::

::: attention Erreur fréquente
Oublier $d$ (le plan $2x + y + 2z = 0$ passe par $O$, pas par $A$) ou ne vérifier qu'un seul point : $x + 2y + z - 3 = 0$ contient $A$ mais pas $B$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Point du plan",
            "partie": "Équation cartésienne d'un plan",
            "enonce": r"Le point $E(1\,;2\,;1)$ appartient au plan $(ABC)$.",
            "reponse": True,
            "explication": r"""$2 \times 1 + 2 + 2 \times 1 - 6 = 0$ : les coordonnées de $E$ vérifient l'équation.

::: resultat
Vrai : $E \in (ABC)$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Projeté orthogonal",
            "partie": "Projeté orthogonal et distance",
            "enonce": r"Remettre dans l'ordre la recherche du projeté orthogonal $H$ de $O$ sur le plan $(ABC)$.",
            "etapes": [
                r"$\overrightarrow{OH} = t\,\vec{n}$, donc $H(2t\,;t\,;2t)$.",
                r"$H \in (ABC)$ : $4t + t + 4t - 6 = 0$, soit $9t = 6$.",
                r"$t = \dfrac{2}{3}$.",
                r"$H\left(\dfrac{4}{3}\,;\dfrac{2}{3}\,;\dfrac{4}{3}\right)$.",
            ],
            "explication": r"""$H$ est sur la droite passant par $O$ dirigée par $\vec{n}$ (normale au plan) **et** dans le plan : on paramètre, puis on reporte dans l'équation.

::: resultat
$H\left(\dfrac{4}{3}\,;\dfrac{2}{3}\,;\dfrac{4}{3}\right)$
:::

::: attention Erreur fréquente
Écrire $H(2\,;1\,;2)$ : c'est le point $O + \vec{n}$, qui n'est pas dans le plan ($4 + 1 + 4 - 6 = 3 \neq 0$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Distance",
            "partie": "Projeté orthogonal et distance",
            "enonce": r"En déduire la distance du point $O$ au plan $(ABC)$.",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un nombre",
            "acceptees": ["2", "2,0", "6/3"],
            "refusees": ["3", "6", "2/3", "4"],
            "explication": r"""$OH = |t| \times \|\vec{n}\| = \dfrac{2}{3} \times \sqrt{4 + 1 + 4} = \dfrac{2}{3} \times 3$.

::: resultat
La distance de $O$ au plan $(ABC)$ vaut $OH = 2$.
:::

::: attention Erreur fréquente
Répondre $t = \frac{2}{3}$ : il faut multiplier par la norme de $\vec{n}$, qui vaut $3$.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Volume",
            "partie": "Méthodes du bac",
            "enonce": r"Calculer le volume du tétraèdre $OABC$ (base $OAB$).",
            "nature": "nombre",
            "reponses": ["9"],
            "placeholder": "un nombre",
            "acceptees": ["9", "9,0", "27/3"],
            "refusees": ["27", "54", "18", "3"],
            "explication": r"""$OAB$ est rectangle en $O$ : aire $\dfrac{3 \times 6}{2} = 9$. La hauteur issue de $C$ est $OC = 3$.

$$V = \frac{1}{3} \times 9 \times 3$$

::: resultat
$V = 9$ unités de volume.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Aire du triangle ABC",
            "partie": "Méthodes du bac",
            "enonce": r"En prenant $ABC$ comme base, en déduire l'aire du triangle $ABC$.",
            "nature": "nombre",
            "reponses": ["27/2"],
            "placeholder": "valeur exacte",
            "acceptees": ["27/2", "13,5", "13.5", "3*9/2"],
            "refusees": ["9", "27", "18", "9/2"],
            "explication": r"""Avec la base $ABC$, la hauteur est $OH = 2$ : $V = \dfrac{1}{3} \times \mathcal{A}_{ABC} \times 2$.

$$\mathcal{A}_{ABC} = \frac{3V}{OH} = \frac{3 \times 9}{2}$$

::: resultat
$\mathcal{A}_{ABC} = \dfrac{27}{2} = 13{,}5$ unités d'aire.
:::

::: attention Erreur fréquente
Oublier le facteur $3$ du volume : $\mathcal{A} = \dfrac{3V}{h}$, et non $\dfrac{V}{h}$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Projeté orthogonal et distance",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"La droite $(OH)$ est orthogonale à la droite $(AB)$.",
                r"$H$ est le point du plan $(ABC)$ le plus proche de $O$.",
                r"La distance de $O$ au plan $(ABC)$ est $OA = 3$.",
                r"Le triangle $ABC$ est rectangle en $A$.",
            ],
            "bonnes": [0, 1],
            "explication": r"""- $(OH)$ est orthogonale au plan $(ABC)$, donc à toutes ses droites, dont $(AB)$.
- Pour tout point $Q$ du plan : $OQ^{2} = OH^{2} + HQ^{2} \ge OH^{2}$.
- $OA = 3 \gt OH = 2$ : $A$ n'est pas le point le plus proche.
- $\overrightarrow{AB} \cdot \overrightarrow{AC} = 9 + 0 + 0 = 9 \neq 0$ : pas d'angle droit en $A$.

::: resultat
Vraies : $(OH) \perp (AB)$ et $H$ est le point du plan le plus proche de $O$.
:::

::: attention Erreur fréquente
Prendre la distance à un point quelconque du plan : la distance au plan est la plus petite, atteinte au projeté orthogonal.
:::""",
        },
    ],
}
