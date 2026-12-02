# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Nombres complexes : point de vue algébrique » (notion 102).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
P(z) = z³ − 4z² + 14z − 20 = (z − 2)(z² − 2z + 10), racines 2, 1 ± 3i ; A(2), B(1 + 3i), C(1 − 3i).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un polynôme de degré 3",
    "intro": "Une épreuve type bac en 8 questions : racine évidente, factorisation, discriminant négatif, quotient sous forme algébrique et interprétation géométrique.",
    "duree": 25,
    "parties": [
        "Conjugué et quotient",
        "Second degré à coefficients réels",
        "Factorisation et équations polynomiales",
    ],
    "contexte": r"""On considère le polynôme $P$ défini sur $\mathbb{C}$ par :

$$P(z) = z^3 - 4z^2 + 14z - 20$$

Dans le plan complexe, on appellera $A$, $B$, $C$ les points dont les affixes sont les solutions de $P(z) = 0$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Racine évidente",
            "partie": "Factorisation et équations polynomiales",
            "enonce": r"Parmi ces nombres, lequel est une racine de $P$ ?",
            "choix": [r"$2$", r"$1$", r"$-2$", r"$\mathrm{i}$"],
            "bonne": 0,
            "explication": r"""On teste les petits entiers : $P(2) = 8 - 16 + 28 - 20 = 0$.

(Pour les autres : $P(1) = -9$, $P(-2) = -72$ et $P(\mathrm{i}) = -16 + 13\mathrm{i}$.)

::: resultat
$2$ est une racine de $P$ : on peut factoriser $P(z)$ par $z - 2$.
:::

::: attention Erreur fréquente
Se tromper de signe sur $-4z^2$ : pour $z = 2$, il vaut $-16$.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Identification",
            "partie": "Factorisation et équations polynomiales",
            "enonce": r"$P(z) = (z - 2)(z^2 + \beta z + \gamma)$. Donner $\gamma$.",
            "nature": "nombre",
            "reponses": ["10"],
            "placeholder": "un nombre réel",
            "acceptees": ["10", "20/2"],
            "refusees": ["-10", "20", "14", "-2"],
            "explication": r"""En développant, le terme constant est $-2\gamma$ : $-2\gamma = -20$.

::: resultat
$\gamma = 10$.
:::

::: attention Erreur fréquente
Répondre $-10$ en oubliant le signe du facteur $-2$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Second coefficient",
            "partie": "Factorisation et équations polynomiales",
            "enonce": r"Dans cette factorisation, $\beta = -2$.",
            "reponse": True,
            "explication": r"""$(z - 2)(z^2 + \beta z + 10) = z^3 + (\beta - 2)z^2 + (10 - 2\beta)z - 20$.

On identifie : $\beta - 2 = -4$, donc $\beta = -2$ ; et $10 - 2\beta = 14$ confirme.

::: resultat
Vrai : $P(z) = (z - 2)(z^2 - 2z + 10)$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Résoudre le trinôme",
            "partie": "Second degré à coefficients réels",
            "enonce": r"Remettre dans l'ordre la résolution de $z^2 - 2z + 10 = 0$.",
            "etapes": [
                r"$\Delta = (-2)^2 - 4 \times 10 = -36$.",
                r"$\Delta < 0$ : $\sqrt{-\Delta} = 6$.",
                r"$z = \dfrac{2 \pm 6\mathrm{i}}{2}$.",
                r"$z = 1 + 3\mathrm{i}$ ou $z = 1 - 3\mathrm{i}$.",
            ],
            "explication": r"""Les solutions d'un trinôme réel de discriminant négatif sont $\dfrac{-b \pm \mathrm{i}\sqrt{-\Delta}}{2a}$, conjuguées.

::: resultat
$P(z) = 0 \iff z \in \{2\,;1 + 3\mathrm{i}\,;1 - 3\mathrm{i}\}$. On note $A(2)$, $B(1 + 3\mathrm{i})$, $C(1 - 3\mathrm{i})$.
:::

::: attention Erreur fréquente
Diviser seulement $6\mathrm{i}$ par $2$ et oublier de diviser $2$ : $z = \frac{2 \pm 6\mathrm{i}}{2} = 1 \pm 3\mathrm{i}$.
:::""",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Racines de P",
            "partie": "Factorisation et équations polynomiales",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Les deux racines non réelles de $P$ sont conjuguées.",
                r"$P$ a trois racines réelles.",
                r"Le produit des deux racines non réelles vaut $10$.",
                r"$1 + 3\mathrm{i}$ est racine de $z^2 - 2z + 10$ mais pas de $P$.",
                r"$P(z) = (z - 2)(z - 1 - 3\mathrm{i})(z - 1 + 3\mathrm{i})$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- $P$ est à coefficients réels : ses racines non réelles vont par paires conjuguées.
- Faux : une seule racine réelle, $2$.
- $(1 + 3\mathrm{i})(1 - 3\mathrm{i}) = 1 + 9 = 10$ (c'est $\frac{c}{a}$ du trinôme).
- Faux : toute racine du facteur $z^2 - 2z + 10$ annule le produit $P(z)$.
- Le trinôme se factorise par ses racines : $z^2 - 2z + 10 = (z - z_B)(z - z_C)$.

::: resultat
Vraies : les racines conjuguées, le produit $10$, et la factorisation complète.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Quotient",
            "partie": "Conjugué et quotient",
            "enonce": r"On pose $q = \dfrac{z_B - z_A}{z_C - z_A}$. Donner la partie réelle de $q$.",
            "nature": "nombre",
            "reponses": ["-4/5"],
            "placeholder": "un nombre réel",
            "acceptees": ["-0,8", "-4/5", "-8/10"],
            "refusees": ["0,8", "-0,6", "1", "-1"],
            "explication": r"""$z_B - z_A = -1 + 3\mathrm{i}$ et $z_C - z_A = -1 - 3\mathrm{i}$. On multiplie par le conjugué du dénominateur :

$$
\begin{aligned}
q &= \frac{(-1 + 3\mathrm{i})(-1 + 3\mathrm{i})}{(-1)^2 + 3^2} \\
&= \frac{1 - 6\mathrm{i} - 9}{10} = -\frac{4}{5} - \frac{3}{5}\mathrm{i}
\end{aligned}
$$

::: resultat
$\mathrm{Re}(q) = -\dfrac{4}{5} = -0{,}8$.
:::

::: attention Erreur fréquente
Multiplier par $-1 - 3\mathrm{i}$ (le dénominateur lui-même) au lieu de son conjugué $-1 + 3\mathrm{i}$.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Triangle isocèle",
            "partie": "Conjugué et quotient",
            "enonce": r"Le nombre $q\,\overline{q}$ vaut :",
            "choix": [r"$1$", r"$-1$", r"$\dfrac{7}{25}$", r"$10$"],
            "bonne": 0,
            "explication": r"""$q\,\overline{q} = \left(-\frac{4}{5}\right)^2 + \left(-\frac{3}{5}\right)^2 = \frac{16 + 9}{25} = 1$.

Interprétation : pour $w = a + \mathrm{i}b$, $w\,\overline{w} = a^2 + b^2$. Avec $w = z_B - z_A = -1 + 3\mathrm{i}$, c'est $AB^2 = 10$ ; de même $AC^2 = 10$. Donc $q\,\overline{q} = \frac{AB^2}{AC^2} = 1$.

::: resultat
$q\,\overline{q} = 1$ : $AB = AC = \sqrt{10}$, le triangle $ABC$ est isocèle en $A$.
:::

::: attention Erreur fréquente
Calculer $\left(-\frac{4}{5}\right)^2 - \left(\frac{3}{5}\right)^2 = \frac{7}{25}$ : $q\,\overline{q}$ est une **somme** de carrés.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Forme canonique",
            "partie": "Second degré à coefficients réels",
            "enonce": r"Autre méthode : on écrit $z^2 - 2z + 10 = (z - 1)^2 + k$. Donner le réel $k$.",
            "nature": "nombre",
            "reponses": ["9"],
            "placeholder": "un nombre réel",
            "acceptees": ["9", "10-1"],
            "refusees": ["10", "-9", "11", "3"],
            "explication": r"""$(z - 1)^2 = z^2 - 2z + 1$, donc $z^2 - 2z + 10 = (z - 1)^2 + 9$.

Alors $z^2 - 2z + 10 = 0 \iff (z - 1)^2 = -9 = (3\mathrm{i})^2 \iff z - 1 = 3\mathrm{i}$ ou $z - 1 = -3\mathrm{i}$.

::: resultat
$k = 9$ : on retrouve $z = 1 \pm 3\mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire $k = 10$ en oubliant le $1$ qui apparaît en développant $(z - 1)^2$.
:::""",
        },
    ],
}
