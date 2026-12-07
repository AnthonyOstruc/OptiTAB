# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Additionner et soustraire des relatifs » (5e, notion 264).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
L'ascenseur de l'hôtel de Yanis : niveaux de −5 à 9 ; terrasse 9, chambre de Yanis 6, accueil 0, piscine −3,
parking −5. Trajet positif = montée, négatif = descente.
(−3) + (+9) = 6 ; 6 + (−11) = −5 ; trajet de −3 à 9 : 9 − (−3) = 12 ; (−5) − (−3) = −2 ;
0 + 6 − 11 + 14 − 7 = 2 ; écritures égales à 6 − 11 + 14 − 7 ; 9 − 13 + 4 = 0, variation 0 − 9 = −9 ;
écart 6 − (−3) = 9 niveaux, 9 × 16 = 144 marches.
Quatre parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Additionner deux nombres relatifs",
    "Soustraire un nombre relatif",
    "Calculer une somme algébrique",
    "Variation et écart",
]
_ADD, _SOUS, _SOMME, _VAR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’ascenseur de l’hôtel de Yanis",
    "intro": "Une épreuve en 8 questions : additions et soustractions de relatifs, terme manquant, somme algébrique, variation et écart.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Yanis passe ses vacances dans un hôtel dont les niveaux sont numérotés de $-5$ à $9$ ; l’accueil est au niveau $0$, au ras de la rue (figure). Un trajet de l’ascenseur est écrit avec un nombre relatif : positif quand l’ascenseur monte, négatif quand il descend.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Monter depuis la piscine",
            "partie": _ADD,
            "enonce": r"Yanis est à la piscine (niveau $-3$). L’ascenseur fait le trajet $+9$. À quel niveau arrive-t-il ?",
            "choix": [r"Au niveau $6$", r"Au niveau $12$", r"Au niveau $-12$", r"Au niveau $-6$"],
            "bonne": 0,
            "explication": r"""1. **Le calcul** : on part de $-3$ et on monte de $9$ niveaux : $(-3) + (+9)$ (figure).
2. **Les signes contraires** : on soustrait les distances à zéro, $9 - 3 = 6$ ; $+9$ est le plus éloigné de zéro, le résultat est positif.
3. **L’arrivée** : $(-3) + (+9) = 6$ : l’ascenseur s’arrête au niveau $6$, celui de la chambre de Yanis.

::: resultat
Au niveau $6$ (la chambre de Yanis).
:::

::: attention Erreur fréquente
Additionner les distances à zéro ($3 + 9 = 12$) : les signes sont contraires, on les soustrait.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Descendre au parking",
            "partie": _ADD,
            "enonce": r"Depuis la chambre de Yanis (niveau $6$), l’ascenseur fait le trajet $-11$ : il arrive au parking (niveau $-5$).",
            "reponse": True,
            "explication": r"""1. **Le calcul** : on part de $6$ et on descend de $11$ niveaux : $6 + (-11)$ (figure).
2. **Les signes contraires** : $11 - 6 = 5$ ; $-11$ est le plus éloigné de zéro, le résultat est négatif.
3. **L’arrivée** : $6 + (-11) = -5$, le niveau du parking : l’affirmation est vraie.

::: resultat
Vrai : $6 + (-11) = -5$.
:::

::: attention Erreur fréquente
Calculer $6 + 11 = 17$ : le trajet $-11$ fait descendre, il faut reculer de $11$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le trajet vers la terrasse",
            "partie": _SOUS,
            "enonce": r"Quel trajet (un nombre relatif) l’ascenseur doit-il faire pour aller de la piscine (niveau $-3$) à la terrasse (niveau $9$) ?",
            "nature": "nombre",
            "reponses": ["12"],
            "placeholder": "trajet",
            "acceptees": ["12", "+12"],
            "refusees": ["6", "-12", "-6"],
            "explication": r"""1. **Le terme manquant** : on cherche le trajet $t$ tel que $(-3) + t = 9$ (figure).
2. **La soustraction** : $t = 9 - (-3) = 9 + 3 = 12$.
3. **La vérification** : $(-3) + 12 = 9$ : l’ascenseur monte de $12$ niveaux.

::: resultat
$+12$ : l’ascenseur monte de $12$ niveaux.
:::

::: attention Erreur fréquente
Calculer $9 - 3 = 6$ : on soustrait $-3$, ce qui revient à ajouter $3$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "De la piscine au parking",
            "partie": _SOUS,
            "enonce": r"Pour le trajet de la piscine (niveau $-3$) au parking (niveau $-5$), Yanis calcule $(-5) - (-3)$ et trouve $-8$.",
            "reponse": False,
            "explication": r"""1. **Ajouter l’opposé** : l’opposé de $-3$ est $3$, donc $(-5) - (-3) = -5 + 3$ (figure).
2. **Les signes contraires** : $5 - 3 = 2$ ; $-5$ est le plus éloigné de zéro : $-5 + 3 = -2$.
3. **La conclusion** : le trajet est $-2$, l’ascenseur descend de $2$ niveaux ; $-8$ est faux : l’affirmation est fausse.

::: resultat
Faux : $(-5) - (-3) = -2$.
:::

::: attention Erreur fréquente
Garder $-3$ derrière le signe moins et calculer $-5 - 3 = -8$ : soustraire $-3$, c’est ajouter $3$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les trajets du matin",
            "partie": _SOMME,
            "enonce": r"Un matin, l’ascenseur part de l’accueil (niveau $0$) et fait, dans l’ordre, les trajets $+6$ ; $-11$ ; $+14$ ; $-7$. À quel niveau finit-il ?",
            "choix": [r"Au niveau $2$", r"Au niveau $-2$", r"Au niveau $38$", r"Au niveau $24$"],
            "bonne": 0,
            "explication": r"""1. **La somme algébrique** : le niveau final est $0 + 6 - 11 + 14 - 7$ (figure).
2. **Regrouper chaque terme avec son signe** : positifs $6 + 14 = 20$ ; négatifs $-11 - 7 = -18$.
3. **Le résultat** : $20 + (-18) = 2$ : l’ascenseur finit au niveau $2$.

::: resultat
Au niveau $2$.
:::

::: attention Erreur fréquente
Additionner les trajets sans leur signe ($6 + 11 + 14 + 7 = 38$) : chaque terme garde son signe.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des écritures égales",
            "partie": _SOMME,
            "enonce": r"Cocher toutes les écritures égales à $6 - 11 + 14 - 7$.",
            "choix": [
                r"$(6 + 14) + (-11 - 7)$",
                r"$(+6) + (-11) + (+14) + (-7)$",
                r"$6 - (11 + 14) - 7$",
                r"$20 - 18$",
                r"$6 - 11 + 14 + 7$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Regrouper sans changer les signes** : $(6 + 14) + (-11 - 7) = 20 + (-18) = 2$, comme $20 - 18 = 2$ (figure).
2. **L’écriture avec parenthèses** : $(+6) + (-11) + (+14) + (-7)$ a pour écriture simplifiée $6 - 11 + 14 - 7$ : elle est égale.
3. **Les écritures fausses** : $6 - (11 + 14) - 7 = 6 - 25 - 7 = -26$ et $6 - 11 + 14 + 7 = 16$ : le signe de $14$ ou de $7$ a changé.

::: resultat
Vraies : $(6 + 14) + (-11 - 7)$ ; $(+6) + (-11) + (+14) + (-7)$ ; $20 - 18$.
:::

::: attention Erreur fréquente
Ajouter des parenthèses à sa guise : dans $6 - (11 + 14)$, on retire $14$ au lieu de l’ajouter.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La variation du soir",
            "partie": _VAR,
            "enonce": r"Le soir, l’ascenseur part de la terrasse (niveau $9$), descend de $13$ niveaux, puis remonte de $4$ niveaux. Quelle est la variation de niveau entre le départ et l’arrivée ?",
            "nature": "nombre",
            "reponses": ["-9"],
            "placeholder": "variation",
            "acceptees": ["-9"],
            "refusees": ["9", "0", "17"],
            "explication": r"""1. **Le niveau d’arrivée** : $9 - 13 + 4 = -4 + 4 = 0$ : l’ascenseur finit à l’accueil (figure).
2. **La variation** : valeur finale moins valeur initiale : $0 - 9 = -9$.
3. **Le contrôle** : les deux trajets mis bout à bout donnent $-13 + 4 = -9$ : une descente de $9$ niveaux.

::: resultat
$-9$ : une baisse de $9$ niveaux.
:::

::: attention Erreur fréquente
Répondre $0$ : c’est le niveau atteint, pas la variation ; une variation se calcule par « finale moins initiale ».
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les marches de l’escalier",
            "partie": _VAR,
            "enonce": r"Yanis remonte à pied de la piscine (niveau $-3$) à sa chambre (niveau $6$). Entre deux niveaux voisins, l’escalier compte $16$ marches. Combien de marches monte-t-il ?",
            "choix": [r"$144$ marches", r"$48$ marches", r"$96$ marches", r"$160$ marches"],
            "bonne": 0,
            "explication": r"""1. **L’écart** : le plus grand moins le plus petit : $6 - (-3) = 6 + 3 = 9$ niveaux (figure).
2. **Les marches** : $9$ fois $16$ marches : $9 \times 16 = 144$.
3. **La conclusion** : Yanis monte $144$ marches.

::: resultat
$144$ marches.
:::

::: attention Erreur fréquente
Calculer $6 - 3 = 3$ niveaux, soit $48$ marches : on soustrait $-3$, donc on ajoute $3$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
