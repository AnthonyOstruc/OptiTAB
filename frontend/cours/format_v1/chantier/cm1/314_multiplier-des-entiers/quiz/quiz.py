# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier des entiers » (CM1, notion 314).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (groupes égaux, tableau de numération, tableaux de calcul de tête, multiplications
posées avec retenues ou produits partiels, schéma « fois autant »).
Vérifications : verif_quiz.py (produits recalculés, retenues et produits partiels refaits, pièges recalculés,
parenthèses, compensation, multiples, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des groupes de même taille",
    "Calculer de tête",
    "Poser avec un chiffre",
    "Poser avec plusieurs chiffres",
    "Modéliser une situation",
    "Multiples et contrôle",
]

_CHAPITRE = {
    "notion": 314,
    "titre": "Multiplier des entiers",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : groupes égaux, de tête, retenues
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des rangées égales",
        "partie": _P[0],
        "enonce": r"Un jardinier plante $7$ rangées de $36$ salades. Combien de salades plante-t-il ?",
        "choix": [r"$252$", r"$43$", r"$216$", r"$2\,142$"],
        "bonne": 0,
        "explication": r"""1. **Des groupes égaux** : $7$ rangées de $36$ salades, ce sont $7$ groupes de $36$ (figure).
2. **Écrire un produit** : $36 + 36 + 36 + 36 + 36 + 36 + 36 = 7 \times 36$.
3. **Calculer** : $7 \times 30 = 210$ et $7 \times 6 = 42$, donc $7 \times 36 = 210 + 42 = 252$.

::: resultat
Le jardinier plante $252$ salades.
:::

::: attention Erreur fréquente
Additionner $7 + 36 = 43$ : on mélange le nombre de rangées et les salades d'une seule rangée.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier par 100",
        "partie": _P[1],
        "enonce": r"$305 \times 100 = 3\,050$.",
        "reponse": False,
        "explication": r"""1. **Avancer de deux rangs** : multiplier par $100$, c'est faire avancer chaque chiffre de deux rangs (figure).
2. **Suivre chaque chiffre** : le $3$ des centaines devient $3$ dizaines de mille ; le $5$ des unités devient $5$ centaines.
3. **Écrire le résultat** : les rangs des dizaines et des unités restent vides, on y écrit des zéros : $305 \times 100 = 30\,500$.

::: resultat
Faux : $305 \times 100 = 30\,500$.
:::

::: attention Erreur fréquente
Faire avancer les chiffres d'un seul rang : $3\,050$, c'est $305 \times 10$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Doubler, prendre la moitié",
        "partie": _P[1],
        "enonce": r"Associer chaque produit à sa valeur, calculée de tête.",
        "gauche": [r"$65 \times 4$", r"$86 \times 5$", r"$19 \times 8$", r"$6 \times 900$"],
        "droite": [r"$260$", r"$430$", r"$152$", r"$5\,400$"],
        "explication": r"""1. **Par $4$, deux doubles** : $65 \times 2 = 130$, puis $130 \times 2 = 260$ (figure).
2. **Par $8$, trois doubles** : $19 \times 2 = 38$, $38 \times 2 = 76$, puis $76 \times 2 = 152$.
3. **Par $5$, puis par des centaines** : $86 \times 10 = 860$ et $860 \div 2 = 430$ ; $6 \times 9 = 54$, donc $6 \times 900 = 5\,400$, soit $54$ centaines.

::: resultat
$65 \times 4 = 260$ ; $86 \times 5 = 430$ ; $19 \times 8 = 152$ ; $6 \times 900 = 5\,400$.
:::

::: attention Erreur fréquente
Par $5$, oublier de prendre la moitié : $860$, c'est $86 \times 10$, pas $86 \times 5$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les retenues",
        "partie": _P[2],
        "enonce": r"En posant $476 \times 7$, on trouve $3\,332$.",
        "reponse": True,
        "explication": r"""1. **Les unités** : $6 \times 7 = 42$ : on écrit $2$ et on retient $4$ (figure).
2. **Les dizaines, puis les centaines** : $7 \times 7 + 4 = 53$ : on écrit $3$ et on retient $5$ ; $4 \times 7 + 5 = 33$.
3. **Contrôler par une estimation** : $480 \times 7 = 3\,360$, proche de $3\,332$.

::: resultat
Vrai : $476 \times 7 = 3\,332$.
:::

::: attention Erreur fréquente
Oublier d'ajouter les retenues : on écrirait $2\,892$, loin de l'estimation.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Calculer malin",
        "partie": _P[1],
        "enonce": r"Quelles égalités sont justes ?",
        "choix": [r"$25 \times 12 = 300$", r"$7 \times (30 - 2) = 208$", r"$39 \times 5 = 195$", r"$14 \times 35 = 7 \times 70$",
                  r"$63 \times 10 = 6\,300$"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Décomposer** : $25 \times 12 = 25 \times 10 + 25 \times 2 = 250 + 50 = 300$ (figure).
2. **Par $5$ et en compensant** : $39 \times 10 = 390$ et $390 \div 2 = 195$ ; $14 \div 2 = 7$ et $35 \times 2 = 70$, donc $14 \times 35 = 7 \times 70 = 490$.
3. **Les deux autres** : la parenthèse d'abord, $7 \times (30 - 2) = 7 \times 28 = 196$ ; par $10$, un seul rang, $63 \times 10 = 630$.

::: resultat
Justes : $25 \times 12 = 300$ ; $39 \times 5 = 195$ ; $14 \times 35 = 7 \times 70$.
:::

::: attention Erreur fréquente
Ignorer la parenthèse : $7 \times 30 - 2 = 208$, alors que $7 \times (30 - 2)$ vaut $7 \times 28$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : poser, modéliser, multiples
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La valeur du chiffre des dizaines",
        "partie": _P[3],
        "enonce": r"Pour calculer $253 \times 34$, on additionne $253 \times 4$ et $253 \times 3$.",
        "reponse": False,
        "explication": r"""1. **Le chiffre des dizaines** : dans $34$, le $3$ vaut $3$ dizaines, c'est-à-dire $30$ (figure).
2. **Les produits partiels** : $253 \times 4 = 1\,012$ et $253 \times 30 = 7\,590$.
3. **Additionner** : $1\,012 + 7\,590 = 8\,602$.

::: resultat
Faux : on additionne $253 \times 4$ et $253 \times 30$ ; $253 \times 34 = 8\,602$.
:::

::: attention Erreur fréquente
Oublier le zéro de position : $253 \times 4 + 253 \times 3 = 1\,771$, bien trop petit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fois autant ou de plus",
        "partie": _P[4],
        "enonce": r"Un poney pèse $185$ kg. Un cheval pèse trois fois autant. Combien pèse le cheval ?",
        "choix": [r"$555$ kg", r"$188$ kg", r"$345$ kg", r"$740$ kg"],
        "bonne": 0,
        "explication": r"""1. **Trois fois autant** : le cheval pèse autant que trois poneys : trois groupes de $185$ kg (figure).
2. **Choisir l'opération** : on multiplie : $185 \times 3$.
3. **Calculer avec les retenues** : $5 \times 3 = 15$ ; $8 \times 3 + 1 = 25$ ; $1 \times 3 + 2 = 5$ : $185 \times 3 = 555$.

::: resultat
Le cheval pèse $555$ kg.
:::

::: attention Erreur fréquente
Lire « trois de plus » : $185 + 3 = 188$ kg ; « fois autant » demande une multiplication.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Poser avec un zéro",
        "partie": _P[3],
        "enonce": r"On pose $368 \times 205$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Multiplier par le chiffre des unités : $368 \times 5 = 1\,840.$",
            r"Passer aux dizaines : le chiffre $0$ donne une ligne nulle.",
            r"Multiplier par le chiffre des centaines : $368 \times 200 = 73\,600.$",
            r"Additionner les produits partiels : $1\,840 + 73\,600 = 75\,440.$",
            r"Contrôler : $400 \times 200 = 80\,000$, le résultat est plausible.",
        ],
        "explication": r"""1. **Un produit partiel par rang** : on commence par les unités, puis les dizaines, puis les centaines (figure).
2. **Le zéro de position** : $205$ n'a pas de dizaines ; son $2$ vaut $200$ : $368 \times 200 = 73\,600$.
3. **Additionner, puis contrôler** : $1\,840 + 73\,600 = 75\,440$, proche de l'estimation $400 \times 200 = 80\,000$.

::: resultat
Unités, dizaines (ligne nulle), centaines, addition, contrôle : $368 \times 205 = 75\,440$.
:::

::: attention Erreur fréquente
Prendre le $2$ pour $20$ : $368 \times 20 = 7\,360$, et le total serait bien trop petit.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Reconnaître un multiple de 10",
        "partie": _P[5],
        "enonce": r"Le produit $135 \times 6$ est un multiple de $10$.",
        "reponse": True,
        "explication": r"""1. **Calculer le produit** : $135 \times 6 = 810$ (figure).
2. **Lire le chiffre des unités** : $810$ se termine par $0$.
3. **Conclure** : un nombre qui se termine par $0$ est un multiple de $10$, et aussi de $2$ et de $5$.

::: resultat
Vrai : $135 \times 6 = 810$, qui se termine par $0$.
:::

::: attention Erreur fréquente
Regarder seulement les facteurs : ni $135$ ni $6$ ne se terminent par $0$, mais leur produit, oui.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un problème en deux étapes",
        "partie": _P[4],
        "enonce": r"Une salle compte $38$ rangées de $27$ fauteuils. $645$ fauteuils sont occupés. Combien de fauteuils sont libres ?",
        "nature": "nombre",
        "reponses": ["381"],
        "acceptees": ["381"],
        "refusees": ["1026", "1671"],
        "placeholder": "nombre",
        "explication": r"""1. **Le nombre de fauteuils** : $38$ rangées de $27$ fauteuils : $38 \times 27$ (figure).
2. **Poser** : $38 \times 7 = 266$ et $38 \times 20 = 760$, puis $266 + 760 = 1\,026$.
3. **Les fauteuils libres** : c'est la partie manquante : $1\,026 - 645 = 381$.

::: resultat
$381$ fauteuils sont libres.
:::

::: attention Erreur fréquente
S'arrêter au nombre total de fauteuils, $1\,026$ : la question porte sur les fauteuils libres.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Groupes égaux, calcul de tête, retenues",
        "intro": "Compter des groupes égaux, multiplier par 10 ou 100, doubler, prendre la moitié, poser avec un chiffre.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Poser, modéliser, reconnaître des multiples",
        "intro": "Un produit partiel par rang, « fois autant » ou « de plus », multiples de 2, 5 et 10, problèmes en deux étapes.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
