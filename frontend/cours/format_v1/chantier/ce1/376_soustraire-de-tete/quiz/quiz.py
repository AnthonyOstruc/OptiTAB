# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Soustraire de tête » (CE1, notion 376).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (droites vides : on retire sous la droite, on rajoute au-dessus ; cahier de calculs ;
bocaux de perles).
Vérifications : verif_quiz.py (soustractions recalculées ; chaque saut relu sur la figure et comparé à l'écart entre
ses deux nombres ; détours ; vérifications par l'addition ; erreurs des élèves retrouvées).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Retirer des dizaines et des centaines",
    "Passer une dizaine ou une centaine",
    "Le détour pour retirer 9",
    "Partir d’un nombre rond",
    "Vérifier avec une addition",
]

_CHAPITRE = {
    "notion": 376,
    "titre": "Soustraire de tête",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : dizaines, centaines, passer, détour
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Retirer des dizaines",
        "partie": _P[0],
        "enonce": r"Combien font $674 - 40$ ?",
        "figure": "o1_enonce",
        "choix": [r"$634$", r"$670$", r"$274$", r"$644$"],
        "bonne": 0,
        "explication": r"""1. **Les dizaines** : $40$, c'est $4$ dizaines ; $674$ a $7$ dizaines (figure).
2. **Retirer** : $7$ dizaines moins $4$ dizaines, il reste $3$ dizaines ; les unités ne bougent pas.
3. **Le résultat** : $674 - 40 = 634$.

::: resultat
$634$.
:::

::: attention Erreur fréquente
Retirer $4$ aux unités ($670$) ou aux centaines ($274$) : $40$, ce sont $4$ dizaines.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retirer des centaines",
        "partie": _P[0],
        "enonce": r"$583 - 200 = 383$",
        "figure": "o2_enonce",
        "reponse": True,
        "explication": r"""1. **Les centaines** : $200$, c'est $2$ centaines ; $583$ en a $5$ (figure).
2. **Retirer** : $5 - 2 = 3$ centaines ; les dizaines et les unités ne bougent pas.
3. **Le résultat** : $583 - 200 = 383$.

::: resultat
Vrai : $583 - 200 = 383$.
:::

::: attention Erreur fréquente
Retirer $2$ aux unités et écrire $581$ : retirer $200$ ne change que les centaines.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Deux petits sauts",
        "partie": _P[1],
        "enonce": r"Associer chaque calcul à son résultat.",
        "figure": "o3_enonce",
        "gauche": [r"$902 - 5$", r"$920 - 5$", r"$925 - 5$", r"$952 - 5$"],
        "droite": [r"$897$", r"$915$", r"$920$", r"$947$"],
        "explication": r"""1. **Passer la centaine** : $902 - 2 = 900$, puis $900 - 3 = 897$ (figure).
2. **Passer une dizaine** : $920 - 5 = 915$ ; $952 - 2 = 950$, puis $950 - 3 = 947$.
3. **Sans passage** : $925 - 5 = 920$, on reste dans la même dizaine.

::: resultat
$902 - 5 = 897$ ; $920 - 5 = 915$ ; $925 - 5 = 920$ ; $952 - 5 = 947$.
:::

::: attention Erreur fréquente
Reculer sans changer de dizaine, comme $902 - 5 = 907$ : en retirant, on trouve toujours plus petit que le départ.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sens du détour",
        "partie": _P[2],
        "enonce": r"Pour calculer $463 - 9$, on fait $463 - 10 = 453$, puis on retire encore $1$ : on trouve $452$.",
        "figure": "o4_enonce",
        "reponse": False,
        "explication": r"""1. **Presque 10** : $9$, c'est $10$ moins $1$ (figure).
2. **Le détour** : $463 - 10 = 453$ ; on a retiré $1$ de trop, on le rajoute : $453 + 1 = 454$.
3. **Vérifier** : $454 + 9 = 463$ : on retrouve le départ.

::: resultat
Faux : $463 - 9 = 454$.
:::

::: attention Erreur fréquente
Retirer encore $1$ au lieu de le rajouter : on aurait retiré $11$, pas $9$.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Sacha",
        "partie": _P[2],
        "enonce": r"Sacha a fait ces calculs de tête. Cocher les calculs justes.",
        "figure": "o5_enonce",
        "choix": [r"$644 - 9 = 635$", r"$644 - 19 = 623$", r"$711 - 19 = 692$", r"$306 - 9 = 315$", r"$860 - 9 = 851$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Retirer 9** : $644 - 10 = 634$, puis $634 + 1 = 635$ ; $860 - 10 = 850$, puis $850 + 1 = 851$ (figure).
2. **Retirer 19** : $711 - 20 = 691$, puis $691 + 1 = 692$ ; mais $644 - 20 = 624$, puis $624 + 1 = 625$.
3. **Le bon sens** : $306 - 9$ doit être plus petit que $306$ : en réalité, $306 - 9 = 297$.

::: resultat
Justes : $644 - 9 = 635$ ; $711 - 19 = 692$ ; $860 - 9 = 851$.
:::

::: attention Erreur fréquente
Retirer le $1$ au lieu de le rajouter ($623$), ou ajouter au lieu de retirer ($315$).
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : nombres ronds, vérifier
    {
        "id": "p1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Juste avant 900",
        "partie": _P[3],
        "enonce": r"$900 - 4 = 896$",
        "figure": "p1_enonce",
        "reponse": True,
        "explication": r"""1. **Reculer depuis $900$** : juste avant, il y a $899$, $898$, $897$, $896$ (figure).
2. **Compter les pas** : $4$ pas en arrière.
3. **Vérifier** : $896 + 4 = 900$.

::: resultat
Vrai : $900 - 4 = 896$.
:::

::: attention Erreur fréquente
Écrire $904$ ou $804$ : avant $900$ viennent les nombres en $89$.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Retirer des dizaines à un nombre rond",
        "partie": _P[3],
        "enonce": r"Combien font $900 - 30$ ?",
        "figure": "p2_enonce",
        "choix": [r"$870$", r"$600$", r"$930$", r"$880$"],
        "bonne": 0,
        "explication": r"""1. **Trois sauts de 10** : $30$, c'est $3$ dizaines ; on recule $3$ fois de $10$ (figure).
2. **Les sauts** : $900 - 10 = 890$, puis $890 - 10 = 880$, puis $880 - 10 = 870$.
3. **Vérifier** : $870 + 30 = 900$.

::: resultat
$870$.
:::

::: attention Erreur fréquente
Retirer $3$ centaines ($600$) ou ajouter ($930$) : on retire $3$ dizaines et le résultat est plus petit.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer puis vérifier",
        "partie": _P[4],
        "enonce": r"Pour calculer $731 - 6$ puis vérifier, ranger les étapes dans l'ordre.",
        "figure": "p3_enonce",
        "etapes": [r"Reculer jusqu'à la dizaine : $731 - 1 = 730.$",
                   r"Reculer du reste : $730 - 5 = 725.$",
                   r"Vérifier en rajoutant : $725 + 6 = 731.$",
                   r"Conclure : $731 - 6 = 725.$"],
        "explication": r"""1. **Jusqu'à la dizaine** : $6 = 1 + 5$ ; $731 - 1 = 730$ (figure).
2. **Le reste** : $730 - 5 = 725$.
3. **Vérifier** : $725 + 6 = 731$ : on retrouve le départ, le calcul est juste.

::: resultat
Reculer jusqu'à $730$, reculer de $5$, vérifier, conclure : $731 - 6 = 725$.
:::

::: attention Erreur fréquente
Conclure avant de vérifier : c'est l'addition qui montre que le calcul est juste.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La vérification de Léo",
        "partie": _P[4],
        "enonce": r"Léo calcule $546 - 30$ et trouve $526$. Il vérifie : $526 + 30 = 556$. Son calcul est juste.",
        "figure": "p4_enonce",
        "reponse": False,
        "explication": r"""1. **La vérification** : on doit retrouver le départ, $546$ ; Léo trouve $556$ (figure).
2. **Refaire le calcul** : $546$ a $4$ dizaines ; $4 - 3 = 1$ dizaine : $546 - 30 = 516$.
3. **Vérifier** : $516 + 30 = 546$ : cette fois, on retrouve bien le départ.

::: resultat
Faux : $546 - 30 = 516$.
:::

::: attention Erreur fréquente
Vérifier sans comparer au départ : $556$ n'est pas $546$, donc le calcul est faux.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les perles",
        "partie": _P[4],
        "enonce": r"Un bocal contient $305$ perles. Mila en prend. Il en reste $298$. Combien de perles Mila a-t-elle prises ?",
        "figure": "p5_enonce",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["5", "2", "603"],
        "unite": "perles",
        "placeholder": "nombre",
        "explication": r"""1. **De $298$ à $300$** : $298 + 2 = 300$ (figure).
2. **De $300$ à $305$** : $300 + 5 = 305$ ; en tout, $2 + 5 = 7$.
3. **Vérifier** : $305 - 7 = 298$ : il reste bien $298$ perles.

::: resultat
$7$ perles.
:::

::: attention Erreur fréquente
Oublier un des deux sauts ($2$ ou $5$), ou ajouter les deux nombres au lieu de chercher l'écart.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reculer par sauts",
        "intro": "Retirer des dizaines ou des centaines, passer une dizaine en deux petits sauts, faire le détour pour retirer 9.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Nombres ronds et vérification",
        "intro": "Reculer depuis un nombre rond, vérifier une soustraction par une addition, trouver ce qu'on a enlevé.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
