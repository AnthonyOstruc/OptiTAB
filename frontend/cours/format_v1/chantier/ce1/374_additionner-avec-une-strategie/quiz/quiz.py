# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner avec une stratégie » (CE1, notion 374).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (droites vides avec sauts au-dessus pour ajouter, au-dessous pour retirer ; ardoise ;
livraisons de la bibliothèque).
Vérifications : verif_quiz.py (additions recalculées ; chaque saut relu sur la figure et comparé à l'écart entre ses
deux nombres ; décompositions par morceaux ; détours ; compléments ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Ajouter des dizaines",
    "Ajouter des centaines",
    "Décomposer le nombre ajouté",
    "Le détour",
    "Trouver un complément",
    "Choisir sa stratégie",
]

_CHAPITRE = {
    "notion": 374,
    "titre": "Additionner avec une stratégie",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : dizaines, centaines, par morceaux
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ajouter des dizaines",
        "partie": _P[0],
        "enonce": r"Combien font $563 + 30$ ?",
        "figure": "k1_enonce",
        "choix": [r"$593$", r"$566$", r"$863$", r"$583$"],
        "bonne": 0,
        "explication": r"""1. **Les dizaines** : $30$, c'est $3$ dizaines ; $563$ a $6$ dizaines (figure).
2. **Ajouter** : $6$ dizaines et $3$ dizaines font $9$ dizaines ; les unités ne bougent pas.
3. **Le résultat** : $563 + 30 = 593$.

::: resultat
$593$.
:::

::: attention Erreur fréquente
Ajouter $3$ aux unités ($566$) ou aux centaines ($863$) : $30$, ce sont $3$ dizaines.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter des centaines",
        "partie": _P[1],
        "enonce": r"Ajouter $200$ à $463$ donne $663$.",
        "figure": "k2_enonce",
        "reponse": True,
        "explication": r"""1. **Les centaines** : $200$, c'est $2$ centaines ; $463$ en a $4$ (figure).
2. **Ajouter** : $4 + 2 = 6$ centaines ; les dizaines et les unités ne bougent pas.
3. **Le résultat** : $463 + 200 = 663$.

::: resultat
Vrai : $463 + 200 = 663$.
:::

::: attention Erreur fréquente
Ajouter $2$ aux unités et écrire $465$ : ajouter $200$ ne change que les centaines.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Par morceaux",
        "partie": _P[2],
        "enonce": r"Calculer par morceaux, puis associer chaque addition à son résultat.",
        "figure": "k3_enonce",
        "gauche": [r"$412 + 127$", r"$412 + 172$", r"$421 + 127$", r"$412 + 271$"],
        "droite": [r"$539$", r"$584$", r"$548$", r"$683$"],
        "explication": r"""1. **Par morceaux** : pour $412 + 127$, on fait $+ 100$, $+ 20$, $+ 7$ : $512$, $532$, puis $539$ (figure).
2. **Mêmes chiffres, autres nombres** : $412 + 172 = 584$ et $421 + 127 = 548$.
3. **Avec $271$** : $+ 200$, $+ 70$, $+ 1$ : $612$, $682$, puis $683$.

::: resultat
$412 + 127 = 539$ ; $412 + 172 = 584$ ; $421 + 127 = 548$ ; $412 + 271 = 683$.
:::

::: attention Erreur fréquente
Mélanger les nombres qui ont les mêmes chiffres : $127$ se décompose en $100 + 20 + 7$, mais $172$ en $100 + 70 + 2$.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un morceau oublié",
        "partie": _P[2],
        "enonce": r"Pour calculer $254 + 135$, Léo fait $+ 100$ puis $+ 30$. Son résultat, $384$, est juste.",
        "figure": "k4_enonce",
        "reponse": False,
        "explication": r"""1. **Décomposer $135$** : $135 = 100 + 30 + 5$ : il faut trois sauts (figure).
2. **Les sauts de Léo** : $254 + 100 = 354$, puis $354 + 30 = 384$ ; il manque le saut de $5$.
3. **Finir** : $384 + 5 = 389$.

::: resultat
Faux : $254 + 135 = 389$.
:::

::: attention Erreur fréquente
Oublier un morceau : on vérifie que les sauts redonnent bien $100 + 30 + 5 = 135$.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'ardoise de Tom",
        "partie": _P[1],
        "enonce": r"Tom a écrit ces calculs sur son ardoise. Cocher les calculs justes.",
        "figure": "k5_enonce",
        "choix": [r"$608 + 300 = 908$", r"$516 + 200 = 518$", r"$570 + 60 = 630$", r"$426 + 30 = 429$", r"$190 + 800 = 990$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Des centaines** : $608 + 300 = 908$ et $190 + 800 = 990$ : seul le chiffre des centaines change (figure).
2. **Passer la centaine** : $570 + 30 = 600$, puis $600 + 30 = 630$.
3. **Les calculs faux** : en réalité, $516 + 200 = 716$ et $426 + 30 = 456$.

::: resultat
Justes : $608 + 300 = 908$ ; $570 + 60 = 630$ ; $190 + 800 = 990$.
:::

::: attention Erreur fréquente
Ajouter des centaines ou des dizaines aux unités : $200$, ce sont $2$ centaines, pas $2$ unités.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : détour, complément, choisir
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter 9",
        "partie": _P[3],
        "enonce": r"Pour calculer $437 + 9$, on fait $437 + 10 = 447$, puis on enlève $1$ : on trouve $446$.",
        "figure": "l1_enonce",
        "reponse": True,
        "explication": r"""1. **Presque 10** : $9$, c'est $10$ moins $1$ (figure).
2. **Le détour** : $437 + 10 = 447$, puis on retire le $1$ de trop : $447 - 1 = 446$.
3. **Vérifier** : $437 + 3 = 440$, puis $440 + 6 = 446$ : on a bien ajouté $9$.

::: resultat
Vrai : $437 + 9 = 446$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu de le retirer et trouver $448$ : on a ajouté $1$ de trop, on le retire.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Combien manque-t-il ?",
        "partie": _P[4],
        "enonce": r"Combien manque-t-il à $364$ pour aller à $400$ ?",
        "figure": "l2_enonce",
        "choix": [r"$36$", r"$30$", r"$46$", r"$6$"],
        "bonne": 0,
        "explication": r"""1. **Jusqu'à la dizaine** : $364 + 6 = 370$ (figure).
2. **Jusqu'à la centaine** : $370 + 30 = 400$.
3. **Ajouter les sauts** : $6 + 30 = 36$.

::: resultat
Il manque $36$.
:::

::: attention Erreur fréquente
Oublier un saut et répondre $30$ ou $6$ : le complément, c'est la somme de tous les sauts.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ajouter 39",
        "partie": _P[3],
        "enonce": r"Pour calculer $517 + 39$ avec un détour, ranger les étapes dans l'ordre.",
        "figure": "l3_enonce",
        "etapes": [r"Remplacer $39$ par $40$ : c'est $1$ de trop.",
                   r"Calculer $517 + 40 = 557.$",
                   r"Retirer le $1$ de trop : $557 - 1 = 556.$",
                   r"Écrire le résultat : $517 + 39 = 556.$"],
        "explication": r"""1. **Presque 40** : $39$, c'est $40$ moins $1$ (figure).
2. **Le détour** : $517 + 40 = 557$, puis $557 - 1 = 556$.
3. **Conclure** : $517 + 39 = 556$.

::: resultat
Remplacer $39$ par $40$, calculer, retirer le $1$, écrire : $517 + 39 = 556$.
:::

::: attention Erreur fréquente
Ajouter le $1$ au lieu de le retirer : on trouverait $558$, c'est $2$ de trop.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Jusqu'à 500",
        "partie": _P[4],
        "enonce": r"Pour aller de $473$ à $500$, il manque $37$.",
        "figure": "l4_enonce",
        "reponse": False,
        "explication": r"""1. **Jusqu'à la dizaine** : $473 + 7 = 480$ (figure).
2. **Jusqu'à $500$** : $480 + 20 = 500$.
3. **Ajouter les sauts** : $7 + 20 = 27$.

::: resultat
Faux : il manque $27$.
:::

::: attention Erreur fréquente
Compléter chaque chiffre à $10$ et écrire $37$ : on fait des sauts jusqu'aux nombres ronds.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La bibliothèque",
        "partie": _P[5],
        "enonce": r"Une bibliothèque a $286$ livres. Elle en reçoit $29$ lundi, puis $300$ mardi. Combien de livres a-t-elle maintenant ?",
        "figure": "l5_enonce",
        "nature": "nombre",
        "reponses": ["615"],
        "acceptees": ["615"],
        "refusees": ["617", "315"],
        "unite": "livres",
        "placeholder": "nombre",
        "explication": r"""1. **Choisir** : $29$ est presque $30$, on fait un détour ; $300$, ce sont des centaines (figure).
2. **Lundi** : $286 + 30 = 316$, puis $316 - 1 = 315$.
3. **Mardi** : $315 + 300 = 615$.

::: resultat
$615$ livres.
:::

::: attention Erreur fréquente
Ajouter le $1$ après le détour ($617$) ou oublier la livraison du mardi ($315$).
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Dizaines, centaines, morceaux",
        "intro": "Ajouter des dizaines ou des centaines sans toucher aux autres chiffres, décomposer le nombre ajouté.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Détours et compléments",
        "intro": "Ajouter 9 ou 39 par un détour, trouver ce qui manque jusqu'au nombre rond, choisir sa stratégie.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
