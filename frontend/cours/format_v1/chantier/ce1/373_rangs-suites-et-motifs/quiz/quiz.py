# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Rangs, suites et motifs » (CE1, notion 373).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (files d'enfants avec la tête de la file ; frises de formes R, S, T ; cartes de suites
avec bonds ; rangs écrits sous les cartes).
Vérifications : verif_quiz.py (rangs recalculés depuis la tête de la file ; devant + moi + derrière ; motif minimal
recalculé sur chaque frise ; élément d'un rang lointain ; règles des suites retrouvées ; rang et valeur ; erreurs des
élèves retrouvées).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le rang",
    "Devant et derrière",
    "Un motif qui se répète",
    "Les suites de nombres",
    "La place et la valeur",
]

_CHAPITRE = {
    "notion": 373,
    "titre": "Rangs, suites et motifs",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : rangs, devant et derrière, motifs
    {
        "id": "i1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter depuis la tête",
        "partie": _P[0],
        "enonce": r"La file avance vers la droite. Quel est le rang de Zoé ?",
        "figure": "i1_enonce",
        "choix": [r"5e", r"3e", r"4e", r"7e"],
        "bonne": 0,
        "explication": r"""1. **La tête de la file** : la file avance vers la droite ; le premier enfant est tout à droite (figure).
2. **Compter depuis la tête** : 1er, 2e, 3e, 4e, puis Zoé.
3. **Conclure** : Zoé a $4$ enfants devant elle : elle est 5e.

::: resultat
Zoé est 5e.
:::

::: attention Erreur fréquente
Compter depuis la gauche et trouver 3e : on compte toujours depuis la tête de la file.
:::""",
        "figure_corrige": "i1_corrige",
    },
    {
        "id": "i2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Devant lui",
        "partie": _P[1],
        "enonce": r"Malo est 8e dans cette file. Il a $7$ personnes devant lui.",
        "figure": "i2_enonce",
        "reponse": True,
        "explication": r"""1. **Le rang** : Malo est à la 8e place depuis la tête (figure).
2. **Devant lui** : les places du 1er au 7e : $7$ personnes.
3. **Vérifier** : toujours une de moins que le rang : $8 - 1 = 7$.

::: resultat
Vrai : Malo a $7$ personnes devant lui.
:::

::: attention Erreur fréquente
Répondre $8$ en comptant Malo avec ceux qui sont devant lui.
:::""",
        "figure_corrige": "i2_corrige",
    },
    {
        "id": "i3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Trouver le motif",
        "partie": _P[2],
        "enonce": r"Chaque frise répète toujours le même motif. Associer chaque frise à son motif.",
        "figure": "i3_enonce",
        "gauche": ["Frise K", "Frise L", "Frise M", "Frise N"],
        "droite": ["R S", "R R S", "R S S", "R S T"],
        "explication": r"""1. **Le plus petit groupe** : dans la frise K, le groupe R S revient sans fin (figure).
2. **L et M** : L répète R R S ; M répète R S S : mêmes lettres, mais pas le même ordre.
3. **N** : trois formes différentes, R S T, qui reviennent toujours dans le même ordre.

::: resultat
K : R S ; L : R R S ; M : R S S ; N : R S T.
:::

::: attention Erreur fréquente
Prendre un groupe trop long, comme R S R S pour K : le motif est le plus petit groupe qui se répète.
:::""",
        "figure_corrige": "i3_corrige",
    },
    {
        "id": "i4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Toute la file",
        "partie": _P[1],
        "enonce": r"Inès a $6$ personnes devant elle et $5$ derrière. La file compte $11$ personnes.",
        "figure": "i4_enonce",
        "reponse": False,
        "explication": r"""1. **Devant et derrière** : $6$ personnes devant, $5$ personnes derrière (figure).
2. **Ne pas oublier Inès** : elle est dans la file, elle compte pour $1$.
3. **Le total** : $6 + 1 + 5 = 12$ personnes.

::: resultat
Faux : la file compte $12$ personnes.
:::

::: attention Erreur fréquente
Faire seulement $6 + 5 = 11$ : on oublie Inès.
:::""",
        "figure_corrige": "i4_corrige",
    },
    {
        "id": "i5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un rang loin",
        "partie": _P[2],
        "enonce": r"Cette frise continue toujours avec le même motif. Cocher les phrases justes.",
        "figure": "i5_enonce",
        "choix": [r"Le motif a $4$ éléments.", r"Le 12e est un T.", r"Le 10e est un R.", r"Le motif est R S.", r"Le 13e est un R."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le motif** : R S S T, $4$ éléments ; les rangs 4e, 8e, 12e finissent un motif (figure).
2. **Le 12e et le 13e** : le 12e finit un motif, c'est un T ; le 13e en commence un nouveau, c'est un R.
3. **Le 10e** : après le 8e viennent R (9e) puis S (10e).

::: resultat
Justes : le motif a $4$ éléments ; le 12e est un T ; le 13e est un R.
:::

::: attention Erreur fréquente
Prendre R S comme motif parce que la frise commence par R S : il faut chercher le groupe qui revient vraiment.
:::""",
        "figure_corrige": "i5_corrige",
    },
    # ================================================================ quiz 2 : suites, place et valeur
    {
        "id": "j1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La règle",
        "partie": _P[3],
        "enonce": r"Dans la suite $30$, $34$, $38$, $42$, on ajoute $3$ à chaque fois.",
        "figure": "j1_enonce",
        "reponse": False,
        "explication": r"""1. **Du 1er au 2e nombre** : $30 + 4 = 34$ : on avance de $4$ (figure).
2. **Vérifier** : $34 + 4 = 38$ et $38 + 4 = 42$.
3. **La règle** : on ajoute $4$ à chaque fois, pas $3$.

::: resultat
Faux : on ajoute $4$ à chaque fois.
:::

::: attention Erreur fréquente
Compter les nombres entre $30$ et $34$ ($31$, $32$, $33$) : il y en a $3$, mais on avance de $4$.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le nombre caché",
        "partie": _P[3],
        "enonce": r"Quel nombre est caché dans cette suite ?",
        "figure": "j2_enonce",
        "choix": [r"$18$", r"$16$", r"$20$", r"$17$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : $12 + 3 = 15$ : on ajoute $3$ (figure).
2. **Vérifier** : $21 + 3 = 24$ : la règle marche aussi à la fin.
3. **Le nombre caché** : $15 + 3 = 18$, et $18 + 3 = 21$.

::: resultat
$18$.
:::

::: attention Erreur fréquente
Ajouter $1$ au nombre d'avant, ce qui donne $16$ : il faut appliquer la règle de la suite.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Continuer une suite",
        "partie": _P[3],
        "enonce": r"Pour trouver le nombre qui suit $5$, $10$, $20$, $40$, ranger les étapes dans l'ordre.",
        "figure": "j3_enonce",
        "etapes": ["Regarder comment on passe du 1er nombre au 2e.",
                   "Vérifier avec les nombres suivants.",
                   "Écrire la règle qui marche pour tous les nombres.",
                   "Appliquer la règle au dernier nombre."],
        "explication": r"""1. **Du 1er au 2e** : $5 + 5 = 10$ ; on pourrait croire qu'on ajoute $5$ (figure).
2. **Vérifier** : $10 + 10 = 20$ et $20 + 20 = 40$ : on ajoute le nombre à lui-même, on double.
3. **Appliquer** : $40 + 40 = 80$.

::: resultat
Regarder, vérifier, écrire la règle, l'appliquer : le nombre suivant est $80$.
:::

::: attention Erreur fréquente
Ne pas vérifier et répondre $40 + 5 = 45$ : ajouter $5$ ne marche que pour les deux premiers nombres.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le rang et la valeur",
        "partie": _P[4],
        "enonce": r"Dans la suite $6$, $12$, $18$, $24$, $30$, $36$, le nombre au rang 4 est $24$.",
        "figure": "j4_enonce",
        "reponse": True,
        "explication": r"""1. **Les rangs** : au rang 1, $6$ ; au rang 2, $12$ ; au rang 3, $18$ (figure).
2. **Le rang 4** : juste après vient $24$.
3. **Ne pas confondre** : le rang, 4, dit la place ; la valeur, $24$, dit le nombre écrit.

::: resultat
Vrai : au rang 4, le nombre est $24$.
:::

::: attention Erreur fréquente
Répondre $4$ : au rang 4, le nombre n'est pas forcément $4$ ; c'est le nombre écrit à cette place.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le 10e nombre",
        "partie": _P[4],
        "enonce": r"Une suite commence par $13$, $18$, $23$, $28$ et garde la même règle. Quel est son 10e nombre ?",
        "figure": "j5_enonce",
        "nature": "nombre",
        "reponses": ["58"],
        "acceptees": ["58"],
        "refusees": ["63", "10"],
        "unite": "",
        "placeholder": "nombre",
        "explication": r"""1. **La règle** : $13 + 5 = 18$ et $18 + 5 = 23$ : on ajoute $5$ (figure).
2. **Continuer jusqu'au 10e** : 5e $33$, 6e $38$, 7e $43$, 8e $48$, 9e $53$, 10e $58$.
3. **Compter les bonds** : du 1er au 10e, il y a $9$ bonds de $5$.

::: resultat
$58$.
:::

::: attention Erreur fréquente
Faire $10$ bonds au lieu de $9$ et trouver $63$, ou répondre $10$ : c'est le rang, pas la valeur.
:::""",
        "figure_corrige": "j5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Rangs et motifs",
        "intro": "Compter depuis la tête de la file, devant et derrière, trouver le motif d'une frise.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("i1", "i2", "i3", "i4", "i5")],
    },
    {
        "titre": "Suites de nombres",
        "intro": "Trouver la règle d'une suite, la vérifier, l'appliquer ; ne pas confondre le rang et la valeur.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
]}
