# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Développer, réduire et démontrer » (5e, notion 269).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le tatami du club de judo : un rectangle de 6 m de large, formé d'une zone de combat de x m et d'une zone
d'échauffement de 4 m. Aire 6(x + 4) (un produit), = 6x + 24 (et non 6x + 4) ; 90 m² pour x = 11 ; périmètre
réduit 2x + 20 ; 6(x + 4) = 10x fausse pour x = 5, vraie pour x = 6 mais pas toujours (contre-exemple x = 1) ;
preuves et contre-exemples ; zone de combat allongée de 3 m : + 18 m² quelle que soit x.
Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Somme ou produit ?",
    "La distributivité simple",
    "Réduire une expression",
    "Tester une égalité",
    "Démontrer ou prouver qu'une affirmation est fausse",
]
_NAT, _DIST, _RED, _TEST, _DEM = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le tatami du club de judo",
    "intro": "Une épreuve en 8 questions : nature d’une expression, développer, calculer, réduire, tester une égalité, démontrer ou trouver un contre-exemple.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le club de judo installe un tatami rectangulaire de $6$ m de large. Il est formé d’une zone de combat de $x$ m de long et d’une zone d’échauffement de $4$ m de long (figure). Son aire, en m², est $6(x + 4)$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La nature de l’aire",
            "partie": _NAT,
            "enonce": r"Quelle est la nature de l’expression $6(x + 4)$ ?",
            "choix": [r"Un produit de deux facteurs", r"Une somme de deux termes", r"Une différence", r"Un quotient"],
            "bonne": 0,
            "explication": r"""1. **L’ordre des calculs** : on calcule d’abord la parenthèse $x + 4$ (figure).
2. **La dernière opération** : on multiplie ensuite $6$ par le résultat : la dernière opération est $\times$.
3. **Conclure** : $6(x + 4)$ est le produit des deux facteurs $6$ et $(x + 4)$.

::: resultat
Un produit de deux facteurs : $6$ et $(x + 4)$.
:::

::: attention Erreur fréquente
Voir le signe $+$ et conclure à une somme : ce $+$ est dans la parenthèse, il est calculé avant la multiplication.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Développer l’aire",
            "partie": _DIST,
            "enonce": r"Pour écrire l’aire sans parenthèses, le moniteur développe : $6(x + 4) = 6x + 4$.",
            "reponse": False,
            "explication": r"""1. **La distributivité** : le facteur $6$ multiplie chacun des deux termes de la parenthèse (figure).
2. **Développer** : $6(x + 4) = 6 \times x + 6 \times 4 = 6x + 24$.
3. **Conclure** : le moniteur a oublié de multiplier $4$ par $6$ : l’affirmation est fausse. Pour $x = 1$, on obtient $6 \times 5 = 30$ alors que $6 \times 1 + 4 = 10$.

::: resultat
Faux : $6(x + 4) = 6x + 24$.
:::

::: attention Erreur fréquente
Ne multiplier que le premier terme : la zone d’échauffement, $6 \times 4 = 24$ m², fait aussi partie de l’aire.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’aire pour 11 m",
            "partie": _DIST,
            "enonce": r"La zone de combat mesure $11$ m de long. Calculer l’aire du tatami.",
            "nature": "nombre",
            "reponses": ["90"],
            "placeholder": "aire en m²",
            "unite": "m²",
            "acceptees": ["90"],
            "refusees": ["70", "21", "42"],
            "explication": r"""1. **Avec le produit** : $6 \times (11 + 4) = 6 \times 15 = 90$ (figure).
2. **Avec la forme développée** : $6 \times 11 + 24 = 66 + 24 = 90$.
3. **Le contrôle** : les deux écritures de l’aire donnent le même nombre, comme il se doit : $90$ m².

::: resultat
$90$ m²
:::

::: attention Erreur fréquente
Calculer $6 \times 11 + 4 = 70$ : la zone d’échauffement mesure $6 \times 4 = 24$ m², pas $4$ m².
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le périmètre réduit",
            "partie": _RED,
            "enonce": r"Le périmètre du tatami, en m, est $(x + 4) + 6 + (x + 4) + 6$. Remettre dans l’ordre les étapes pour le réduire.",
            "etapes": [
                r"Enlever les parenthèses : $x + 4 + 6 + x + 4 + 6.$",
                r"Regrouper les termes en $x$ et les nombres : $x + x + 4 + 6 + 4 + 6.$",
                r"Réduire les termes en $x$ : $2x + 4 + 6 + 4 + 6.$",
                r"Additionner les nombres : $2x + 20.$",
            ],
            "explication": r"""1. **Le tour** : deux longueurs de $x + 4$ et deux largeurs de $6$ (figure).
2. **Regrouper** : d’un côté les termes en $x$, $x + x = 2x$ ; de l’autre les nombres, $4 + 6 + 4 + 6 = 20$.
3. **Réduire** : le périmètre vaut $2x + 20$ ; on s’arrête là, car un terme en $x$ et un nombre ne se regroupent pas.

::: resultat
$P = 2x + 20$
:::

::: attention Erreur fréquente
Écrire $22x$ en ajoutant $2x$ et $20$ : un terme en $x$ et un nombre ne s’additionnent pas.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Tester pour x = 5",
            "partie": _TEST,
            "enonce": r"Sofia teste l’égalité $6(x + 4) = 10x$ pour $x = 5$ et affirme qu’elle est vraie pour cette valeur.",
            "reponse": False,
            "explication": r"""1. **Le membre de gauche** : $6 \times (5 + 4) = 6 \times 9 = 54$ (figure).
2. **Le membre de droite** : $10 \times 5 = 50$.
3. **Comparer** : $54 \neq 50$ : l’égalité est fausse pour $x = 5$ ; l’affirmation de Sofia est fausse.

::: resultat
Faux : pour $x = 5$, on trouve $54$ et $50$.
:::

::: attention Erreur fréquente
Remplacer $x$ dans un seul membre : on calcule séparément les deux membres avec la même valeur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un essai réussi",
            "partie": _DEM,
            "enonce": r"Le moniteur remarque que, pour $x = 6$, $6(x + 4)$ et $10x$ valent tous les deux $60$. Il affirme : « $6(x + 4) = 10x$ pour toutes les valeurs de $x$. » Que peut-on dire ?",
            "choix": [
                r"Il a tort : pour $x = 1$, on obtient $30$ d’un côté et $10$ de l’autre.",
                r"Il a raison, puisque l’égalité est vraie pour $x = 6$.",
                r"Il faudrait tester toutes les valeurs de $x$ pour le savoir.",
                r"On ne peut rien conclure à partir d’un seul calcul.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’essai du moniteur** : pour $x = 6$, on obtient $6 \times 10 = 60$ et $10 \times 6 = 60$ : l’égalité est vraie pour cette valeur (figure).
2. **Un contre-exemple** : pour $x = 1$, on obtient $6 \times 5 = 30$ et $10 \times 1 = 10$ ; $30 \neq 10$.
3. **Conclure** : un seul contre-exemple suffit : l’égalité n’est pas vraie pour toutes les valeurs, le moniteur a tort.

::: resultat
Il a tort : $x = 1$ est un contre-exemple ($30 \neq 10$).
:::

::: attention Erreur fréquente
Croire qu’un essai réussi prouve une égalité : des exemples ne démontrent rien, mais un seul contre-exemple prouve qu’elle est fausse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Vrai pour tout x ?",
            "partie": _DEM,
            "enonce": r"Cocher toutes les affirmations justes (pour les trois dernières, $x$ est un nombre entier).",
            "choix": [
                r"Pour tout nombre $x$, $2x + 20 = 22x$.",
                r"Pour tout nombre $x$, $6(x + 4) = 6x + 24$.",
                r"Le périmètre $2x + 20$ est toujours un nombre pair.",
                r"L’aire $6x + 24$ est toujours un multiple de $6$.",
                r"Le périmètre $2x + 20$ est toujours un multiple de $4$.",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **Les preuves** : en développant, $6(x + 4) = 6x + 24$ pour tout $x$ ; $2x + 20 = 2(x + 10)$ est le double d’un entier, donc pair ; $6x + 24 = 6(x + 4)$ est un multiple de $6$ (figure).
2. **Un contre-exemple pour $22x$** : pour $x = 2$, on obtient $2 \times 2 + 20 = 24$ alors que $22 \times 2 = 44$.
3. **Un contre-exemple pour le multiple de $4$** : pour $x = 1$, on obtient $2 \times 1 + 20 = 22$, et $22$ n’est pas un multiple de $4$.

::: resultat
Vraies : $6(x + 4) = 6x + 24$ ; le périmètre est pair ; l’aire est un multiple de $6$.
:::

::: attention Erreur fréquente
Conclure « toujours vrai » après un essai : pour $x = 2$, on trouve $2x + 20 = 24$, un multiple de $4$, mais pour $x = 1$ on trouve $22$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une zone de combat plus longue",
            "partie": _DEM,
            "enonce": r"Le club allonge la zone de combat de $3$ m, sans toucher à la zone d’échauffement. De combien de m² l’aire du tatami augmente-t-elle ?",
            "nature": "nombre",
            "reponses": ["18"],
            "placeholder": "augmentation en m²",
            "unite": "m²",
            "acceptees": ["18"],
            "refusees": ["3", "42", "9"],
            "explication": r"""1. **La nouvelle aire** : la zone de combat mesure $x + 3$ m, donc l’aire vaut $6(x + 3 + 4) = 6(x + 7) = 6x + 42$ (figure).
2. **La différence** : $6x + 42 - (6x + 24) = 6x - 6x + 42 - 24 = 18$.
3. **Conclure** : l’aire augmente de $18$ m² quelle que soit la longueur $x$ : c’est la bande ajoutée, $6 \times 3 = 18$ m².

::: resultat
$18$ m²
:::

::: attention Erreur fréquente
Répondre $3$ : on a allongé de $3$ m une bande de $6$ m de large ; l’aire ajoutée est $6 \times 3 = 18$ m².
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
