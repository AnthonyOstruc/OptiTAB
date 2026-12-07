# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Repérage et grandeurs en fonction d'une autre » (5e, notion 272).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La fusée à eau du club sciences : altitude h = 20t − 5t² (graphique du contexte : 15 m à 1 s et à 3 s, maximum
20 m à 2 s, retour au sol à 4 s) ; masse M = 120 + 10v (35 cL → 470 g) ; porte-clés à 3 € pièce (on ne relie pas
les points) ; bénéfice =3*A2-20 au tableur (B5 → 55) ; recette proportionnelle, bénéfice non ; l'altitude n'est pas
proportionnelle au temps. Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Une grandeur en fonction d'une autre",
    "Lire un graphique",
    "Construire un graphique à partir d'un tableau",
    "Utiliser un tableur",
    "Graphique et proportionnalité",
]
_FONC, _LIRE, _CONS, _TAB, _PROP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la fusée à eau du club sciences",
    "intro": "Une épreuve en 8 questions : calculer avec une formule, lire un graphique, construire, utiliser un tableur et reconnaître la proportionnalité.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le club sciences du collège lance une fusée à eau. Le graphique donne l’altitude de la fusée, en mètres, en fonction du temps écoulé depuis le lancement, en secondes (figure). Pour financer son matériel, le club vend aussi des porte-clés en forme de fusée.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La masse de la fusée",
            "partie": _FONC,
            "enonce": r"La fusée vide a une masse de $120$ g et chaque centilitre d’eau versé ajoute $10$ g : avec $v$ centilitres d’eau, sa masse $M$, en grammes, est $M = 120 + 10v$. Quelle est sa masse avec $35$ cL d’eau ?",
            "choix": [r"$470$ g", r"$4\,550$ g", r"$165$ g", r"$155$ g"],
            "bonne": 0,
            "explication": r"""1. **Remplacer la lettre** : pour $v = 35$, $M = 120 + 10 \times 35$ (figure).
2. **La multiplication d’abord** : $10 \times 35 = 350$, puis $120 + 350 = 470$.
3. **Contrôler avec un tableau** : sans eau, la fusée pèse $120$ g ; avec $10$ cL, $120 + 100 = 220$ g ; avec $35$ cL, $470$ g.

::: resultat
$470$ g
:::

::: attention Erreur fréquente
Calculer de gauche à droite : $(120 + 10) \times 35 = 4\,550$ g ; dans $120 + 10v$, la multiplication passe avant l’addition.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Au bout d’une seconde",
            "partie": _LIRE,
            "enonce": r"Jade lit sur le graphique qu’au bout de $1$ s, la fusée est à $15$ m d’altitude.",
            "reponse": True,
            "explication": r"""1. **Les graduations** : sur l’axe horizontal, une graduation vaut $0{,}5$ s ; sur l’axe vertical, $5$ m (figure).
2. **Lire une valeur** : on part de $1$ s sur l’axe horizontal, on monte jusqu’à la courbe, puis on va horizontalement jusqu’à l’axe vertical.
3. **Conclure** : on arrive à $15$ m : Jade a raison.

::: resultat
Vrai : au bout de $1$ s, la fusée est à $15$ m.
:::

::: attention Erreur fréquente
Inverser les axes : le temps, grandeur de départ, se lit sur l’axe horizontal ; l’altitude se lit sur l’axe vertical.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’altitude maximale",
            "partie": _LIRE,
            "enonce": r"Quelle est l’altitude maximale atteinte par la fusée ?",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "altitude en m",
            "unite": "m",
            "acceptees": ["20"],
            "refusees": ["2", "4", "15"],
            "explication": r"""1. **Le maximum** : c’est la plus grande valeur atteinte ; on la lit au point le plus haut de la courbe (figure).
2. **Lire ce point** : il est atteint au bout de $2$ s ; en allant horizontalement vers l’axe vertical, on lit $20$ m.
3. **Décrire** : de $0$ à $2$ s, l’altitude augmente jusqu’à $20$ m ; de $2$ à $4$ s, elle diminue jusqu’à $0$ m : la fusée retombe au sol.

::: resultat
$20$ m
:::

::: attention Erreur fréquente
Répondre $2$ : c’est l’instant où le maximum est atteint, lu sur l’axe horizontal ; le maximum est une altitude, lue sur l’axe vertical.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "À 15 m d’altitude",
            "partie": _LIRE,
            "enonce": r"À quels instants la fusée est-elle à $15$ m d’altitude ?",
            "choix": [r"À $1$ s et à $3$ s", r"À $1$ s seulement", r"À $3$ s seulement", r"À $2$ s"],
            "bonne": 0,
            "explication": r"""1. **Partir de l’axe vertical** : on repère $15$ m et on trace la droite horizontale qui passe par cette valeur (figure).
2. **Les points rencontrés** : elle coupe la courbe deux fois, pendant la montée et pendant la descente.
3. **Descendre vers l’axe horizontal** : on lit $1$ s et $3$ s.

::: resultat
À $1$ s et à $3$ s.
:::

::: attention Erreur fréquente
S’arrêter au premier point rencontré : la fusée repasse à $15$ m en redescendant.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Relier ou non ?",
            "partie": _CONS,
            "enonce": r"Le club vend ses porte-clés $3$ € pièce. Pour le graphique de la recette en fonction du nombre de porte-clés vendus, il place les points $(10\ ;\ 30)$, $(20\ ;\ 60)$ et $(30\ ;\ 90)$. Noé affirme qu’il faut relier ces points.",
            "reponse": False,
            "explication": r"""1. **Les points** : $10$ porte-clés rapportent $10 \times 3 = 30$ €, $20$ rapportent $60$ € et $30$ rapportent $90$ € (figure).
2. **La question à se poser** : le nombre de porte-clés peut-il prendre toutes les valeurs entre deux points ?
3. **Conclure** : on vend un nombre entier de porte-clés ; $15{,}5$ porte-clés n’a pas de sens, donc on ne relie pas les points : Noé a tort.

::: resultat
Faux : on ne relie pas les points, car le nombre de porte-clés est entier.
:::

::: attention Erreur fréquente
Relier des points dès qu’ils sont alignés : on relie seulement si toutes les valeurs intermédiaires ont un sens, comme un temps ou une masse.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le bénéfice au tableur",
            "partie": _TAB,
            "enonce": r"Le matériel des porte-clés a coûté $20$ €. Dans un tableur, la colonne A donne le nombre de porte-clés vendus et la cellule B2 contient la formule `=3*A2-20`, qui calcule le bénéfice en euros (figure). Après recopie vers le bas, quel nombre affiche la cellule B5 ?",
            "figure": "x6_enonce",
            "nature": "nombre",
            "reponses": ["55"],
            "placeholder": "nombre affiché",
            "unite": "€",
            "acceptees": ["55"],
            "refusees": ["25", "40", "70", "-5"],
            "explication": r"""1. **La formule de B5** : après recopie, B5 contient `=3*A5-20` ; la cellule A5 contient $25$ (figure).
2. **Calculer** : $3 \times 25 - 20 = 75 - 20 = 55$.
3. **Interpréter** : $25$ porte-clés rapportent $75$ € ; une fois les $20$ € de matériel payés, il reste $55$ € de bénéfice.

::: resultat
$55$
:::

::: attention Erreur fréquente
Remplacer A5 par $5$, le numéro de la ligne : $3 \times 5 - 20 = -5$ n’a pas de sens ici ; la cellule A5 contient $25$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Recette et bénéfice",
            "partie": _PROP,
            "enonce": r"Le graphique donne la recette et le bénéfice du club en fonction du nombre de porte-clés vendus (figure). Cocher toutes les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [
                r"La recette est proportionnelle au nombre de porte-clés vendus.",
                r"Le bénéfice est proportionnel au nombre de porte-clés vendus, car ses points sont alignés.",
                r"Pour $20$ porte-clés vendus, le bénéfice est de $40$ €.",
                r"Pour $40$ porte-clés vendus, la recette est $2$ fois plus grande que pour $20$ porte-clés.",
                r"Pour $40$ porte-clés vendus, le bénéfice est $2$ fois plus grand que pour $20$ porte-clés.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **La recette** : $30$, $60$, $90$ et $120$ € pour $10$, $20$, $30$ et $40$ porte-clés ; ses points sont alignés avec l’origine : elle est proportionnelle, de coefficient $3$ (figure).
2. **Le bénéfice** : $10$, $40$, $70$ et $100$ € ; ses points sont alignés, mais la droite qui les porte ne passe pas par l’origine : pas de proportionnalité.
3. **Vérifier les rapports** : de $20$ à $40$ porte-clés, la recette passe de $60$ à $120$ €, le double ; le bénéfice passe de $40$ à $100$ €, et $100 \neq 2 \times 40$.

::: resultat
Vraies : la recette est proportionnelle au nombre de porte-clés ; pour $20$ porte-clés, le bénéfice est de $40$ € ; pour $40$ porte-clés, la recette est $2$ fois plus grande que pour $20$.
:::

::: attention Erreur fréquente
Conclure à la proportionnalité parce que les points du bénéfice sont alignés : la droite doit aussi passer par l’origine.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Proportionnelle au temps ?",
            "partie": _PROP,
            "enonce": r"L’altitude de la fusée est-elle proportionnelle au temps écoulé depuis le lancement ?",
            "choix": [
                r"Non : le graphique n’est pas une droite.",
                r"Oui : le graphique passe par l’origine.",
                r"Oui : au début, plus le temps passe, plus la fusée monte.",
                r"Non : le graphique ne passe pas par l’origine.",
            ],
            "bonne": 0,
            "explication": r"""1. **La règle** : il y a proportionnalité seulement si le graphique est une droite qui passe par l’origine (figure).
2. **Ici** : la courbe passe bien par l’origine, mais ce n’est pas une droite : elle monte puis redescend.
3. **Contrôler par le calcul** : au bout de $1$ s, la fusée est à $15$ m ; au bout de $2$ s, à $20$ m, et non $2 \times 15 = 30$ m.

::: resultat
Non : le graphique est une courbe, pas une droite.
:::

::: attention Erreur fréquente
Répondre « oui » parce que le graphique passe par l’origine : cette condition ne suffit pas, il faut aussi une droite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
