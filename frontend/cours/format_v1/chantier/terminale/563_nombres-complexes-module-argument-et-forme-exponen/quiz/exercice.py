# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Module, argument et forme exponentielle » (notion 563).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
(E) : z³ = 8i ; solutions 2e^(iπ/6) = √3 + i, 2e^(5iπ/6) = −√3 + i, 2e^(−iπ/2) = −2i ; triangle équilatéral.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'équation z³ = 8i",
    "intro": "Une épreuve type bac en 8 questions : forme exponentielle, module, résolution de z³ = 8i, formes algébriques et triangle équilatéral.",
    "duree": 25,
    "parties": [
        "Module",
        "Argument et forme trigonométrique",
        "Forme exponentielle et calculs",
        "Racines n-ièmes de l'unité",
    ],
    "contexte": r"""On cherche les nombres complexes $z$ solutions de l'équation

$$(E) : \quad z^3 = 8\mathrm{i}$$

puis on étudie leurs images dans le plan complexe.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Forme exponentielle de 8i",
            "partie": "Forme exponentielle et calculs",
            "enonce": r"La forme exponentielle de $8\mathrm{i}$ est :",
            "choix": [r"$8\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$", r"$8\,\mathrm{e}^{\mathrm{i}\pi}$",
                      r"$8\mathrm{i}\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$", r"$\mathrm{e}^{\mathrm{i}\frac{8\pi}{2}}$"],
            "bonne": 0,
            "explication": r"""$8\mathrm{i}$ est un imaginaire pur de partie imaginaire positive : module $8$, argument $\frac{\pi}{2}$.

::: resultat
$8\mathrm{i} = 8\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$.
:::

::: attention Erreur fréquente
Garder $\mathrm{i}$ dans le module : le module est un réel positif.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Module des solutions",
            "partie": "Module",
            "enonce": r"Si $z$ est solution de $(E)$, que vaut $|z|$ ?",
            "nature": "nombre",
            "reponses": ["2"],
            "placeholder": "un réel",
            "acceptees": ["2", "8^(1/3)"],
            "refusees": ["8", "4", "512", "1"],
            "explication": r"""$|z^3| = |z|^3$ et $|8\mathrm{i}| = 8$, donc $|z|^3 = 8$ ; comme $|z| \geqslant 0$, $|z| = 2$.

::: resultat
$|z| = 2$ : toutes les solutions sont sur le cercle de centre $O$ et de rayon $2$.
:::

::: attention Erreur fréquente
Répondre $8$ en oubliant la puissance $3$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Vérifier une solution",
            "partie": "Forme exponentielle et calculs",
            "enonce": r"$z_0 = 2\,\mathrm{e}^{\mathrm{i}\frac{\pi}{6}}$ est une solution de $(E)$.",
            "reponse": True,
            "explication": r"""$z_0^3 = 2^3\,\mathrm{e}^{\mathrm{i}\frac{3\pi}{6}} = 8\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}} = 8\mathrm{i}$.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Toutes les solutions",
            "partie": "Racines n-ièmes de l'unité",
            "enonce": r"Remettre dans l'ordre la recherche de toutes les solutions de $(E)$.",
            "etapes": [
                r"On écrit $z = 2\,\mathrm{e}^{\mathrm{i}\theta}$, puisque $|z| = 2$",
                r"$(E)$ devient $8\,\mathrm{e}^{3\mathrm{i}\theta} = 8\,\mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$",
                r"Donc $3\theta = \frac{\pi}{2} + 2k\pi$, avec $k$ entier",
                r"$\theta = \frac{\pi}{6} + \frac{2k\pi}{3}$ : $k = 0, 1, 2$ donnent $\frac{\pi}{6}$, $\frac{5\pi}{6}$ et $\frac{3\pi}{2}$",
            ],
            "explication": r"""Même méthode que pour les racines de l'unité : égalité des modules, puis des arguments à $2\pi$ près. Au-delà de $k = 2$, on retrouve les mêmes nombres.

::: resultat
Trois solutions : $z_0 = 2\,\mathrm{e}^{\mathrm{i}\frac{\pi}{6}}$, $z_1 = 2\,\mathrm{e}^{\mathrm{i}\frac{5\pi}{6}}$, $z_2 = 2\,\mathrm{e}^{\mathrm{i}\frac{3\pi}{2}}$.
:::

::: attention Erreur fréquente
Diviser par $3$ sans le $2k\pi$ : on ne trouve qu'une solution sur les trois.
:::""",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Formes algébriques",
            "partie": "Argument et forme trigonométrique",
            "enonce": r"Associer chaque nombre à sa forme algébrique.",
            "gauche": [r"$z_0 = 2\,\mathrm{e}^{\mathrm{i}\frac{\pi}{6}}$", r"$z_1 = 2\,\mathrm{e}^{\mathrm{i}\frac{5\pi}{6}}$",
                       r"$z_2 = 2\,\mathrm{e}^{\mathrm{i}\frac{3\pi}{2}}$", r"$z_0 \times z_1$"],
            "droite": [r"$\sqrt{3} + \mathrm{i}$", r"$-\sqrt{3} + \mathrm{i}$", r"$-2\mathrm{i}$", r"$-4$"],
            "explication": r"""- $2\left(\frac{\sqrt{3}}{2} + \frac{1}{2}\mathrm{i}\right) = \sqrt{3} + \mathrm{i}$ ;
- $2\left(-\frac{\sqrt{3}}{2} + \frac{1}{2}\mathrm{i}\right) = -\sqrt{3} + \mathrm{i}$ ;
- $2(\cos\frac{3\pi}{2} + \mathrm{i}\sin\frac{3\pi}{2}) = -2\mathrm{i}$ ;
- $z_0 z_1 = 4\,\mathrm{e}^{\mathrm{i}\pi} = -4$ (les arguments s'ajoutent : $\frac{\pi}{6} + \frac{5\pi}{6} = \pi$).

::: resultat
$\sqrt{3} + \mathrm{i}$ ; $-\sqrt{3} + \mathrm{i}$ ; $-2\mathrm{i}$ ; $-4$.
:::

::: attention Erreur fréquente
Pour le produit, multiplier les arguments au lieu de les additionner.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Côté du triangle",
            "partie": "Module",
            "enonce": r"Les images $A$, $B$, $C$ de $z_0$, $z_1$, $z_2$ forment un triangle. Donner la longueur $AB$ (valeur exacte).",
            "nature": "nombre",
            "reponses": ["2√3"],
            "placeholder": "valeur exacte",
            "acceptees": ["2√3", "√12", "2sqrt(3)"],
            "refusees": ["2", "√3", "4", "3"],
            "explication": r"""$AB = |z_1 - z_0| = |-2\sqrt{3}| = 2\sqrt{3}$.

De même, $AC = |z_2 - z_0| = |-\sqrt{3} - 3\mathrm{i}| = \sqrt{3 + 9} = 2\sqrt{3}$ et $BC = 2\sqrt{3}$.

::: resultat
$AB = 2\sqrt{3}$ : le triangle $ABC$ est équilatéral.
:::

::: attention Erreur fréquente
Calculer $|z_1| - |z_0| = 0$ : la distance est le module de la **différence**.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Somme des solutions",
            "partie": "Racines n-ièmes de l'unité",
            "enonce": r"La somme $z_0 + z_1 + z_2$ vaut :",
            "choix": [r"$0$", r"$2\mathrm{i}$", r"$6$", r"$-2\mathrm{i}$"],
            "bonne": 0,
            "explication": r"""$(\sqrt{3} + \mathrm{i}) + (-\sqrt{3} + \mathrm{i}) + (-2\mathrm{i}) = 0$.

Autre façon : $z_k = z_0 \times \omega^k$ avec $\omega = \mathrm{e}^{\mathrm{i}\frac{2\pi}{3}}$, et $1 + \omega + \omega^2 = 0$.

::: resultat
$z_0 + z_1 + z_2 = 0$ : $O$ est le centre de gravité du triangle.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan",
            "partie": "Forme exponentielle et calculs",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$ABC$ est un triangle équilatéral de centre $O$.",
                r"$z_1 = z_0 \times \mathrm{e}^{\mathrm{i}\frac{2\pi}{3}}$.",
                r"Les solutions de $(E)$ sont conjuguées deux à deux.",
                r"$z_0^6 = -64$.",
                r"L'argument principal de $z_2$ est $\dfrac{3\pi}{2}$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- Côtés égaux à $2\sqrt{3}$, et $O$ est à égale distance $2$ des sommets.
- $\frac{\pi}{6} + \frac{2\pi}{3} = \frac{5\pi}{6}$ : on passe d'une solution à la suivante par la rotation d'angle $\frac{2\pi}{3}$.
- Faux : $\overline{z_0} = \sqrt{3} - \mathrm{i}$ n'est pas solution ($8\mathrm{i}$ n'est pas réel, le résultat des racines conjuguées ne s'applique pas).
- $z_0^6 = (z_0^3)^2 = (8\mathrm{i})^2 = -64$.
- Faux : $\frac{3\pi}{2} \notin\, ]-\pi\,;\pi]$ ; l'argument principal est $-\frac{\pi}{2}$.

::: resultat
Vraies : le triangle équilatéral, la rotation de $\frac{2\pi}{3}$, et $z_0^6 = -64$.
:::""",
        },
    ],
}
