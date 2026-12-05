# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Égalités, inconnues et régularités » (CM1, notion 316).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (balance, parts égales, tableaux, programmes de calcul en cases, suite alternée,
triangles d'allumettes, carreaux qui grandissent).
Vérifications : verif_quiz.py (côtés des égalités recalculés, nombres cachés remplacés, programmes exécutés et
remontés, suites et motifs prolongés, allumettes comptées sur le dessin, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le signe égal",
    "Un nombre caché",
    "Les programmes de calcul",
    "Les suites de nombres",
    "Les motifs qui grandissent",
]

_CHAPITRE = {
    "notion": 316,
    "titre": "Égalités, inconnues et régularités",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le signe égal, un nombre caché
    {
        "id": "e1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux côtés de même valeur",
        "partie": _P[0],
        "enonce": r"L'égalité $34 + 19 = 40 + 13$ est vraie.",
        "reponse": True,
        "explication": r"""1. **Le côté gauche** : $34 + 19 = 53$ (figure).
2. **Le côté droit** : $40 + 13 = 53$.
3. **Comparer** : les deux côtés valent $53$ : le signe égal est à sa place.

::: resultat
Vrai : chaque côté vaut $53$.
:::

::: attention Erreur fréquente
Comparer les nombres un à un ($34$ et $40$, $19$ et $13$) : il faut calculer la valeur de chaque côté.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un facteur caché",
        "partie": _P[1],
        "enonce": r"Quel nombre cache la case dans $7 \times \square = 112$ ?",
        "choix": [r"$16$", r"$105$", r"$784$", r"$119$"],
        "bonne": 0,
        "explication": r"""1. **Lire l'égalité** : $7$ fois le nombre caché donne $112$ : $112$ est partagé en $7$ parts égales (figure).
2. **L'opération contraire** : on a multiplié par $7$, on divise par $7$ : $112 \div 7 = 16$.
3. **Vérifier** : on remplace la case : $7 \times 16 = 112$.

::: resultat
La case cache $16$.
:::

::: attention Erreur fréquente
Prendre la mauvaise opération contraire : $112 - 7 = 105$ défait une addition, pas une multiplication.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des symboles à remplacer",
        "partie": _P[1],
        "enonce": r"Dans chaque égalité, un même symbole cache toujours le même nombre. Associer chaque égalité à la valeur du symbole.",
        "gauche": [r"$\triangle + \triangle + 7 = 31$", r"$3 \times \square = 51$", r"$\diamond \div 4 = 9$", r"$\circ - 26 = 19$"],
        "droite": [r"$12$", r"$17$", r"$36$", r"$45$"],
        "explication": r"""1. **Défaire dans l'ordre inverse** : $31 - 7 = 24$, puis $24 \div 2 = 12$ pour les deux triangles (figure).
2. **Multiplier ou diviser** : $51 \div 3 = 17$ défait la multiplication ; $9 \times 4 = 36$ défait la division.
3. **Ajouter** : $19 + 26 = 45$ défait la soustraction ; contrôle : $45 - 26 = 19$.

::: resultat
Le triangle vaut $12$ ; le carré vaut $17$ ; le losange vaut $36$ ; le rond vaut $45$.
:::

::: attention Erreur fréquente
Donner $24$ à chaque triangle : $24$ est le total des deux triangles, chacun vaut $12$.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une chaîne d'égalités",
        "partie": _P[0],
        "enonce": r"Pour calculer $36 + 27$, puis retirer $8$, Tom écrit $36 + 27 = 63 - 8 = 55$. Son écriture est juste.",
        "reponse": False,
        "explication": r"""1. **Lire le premier signe égal** : il relie $36 + 27$, qui vaut $63$, à $63 - 8$, qui vaut $55$ (figure).
2. **Comparer** : $63 \neq 55$ : ce signe égal relie deux valeurs différentes.
3. **Écrire juste** : $36 + 27 = 63$, puis $63 - 8 = 55$ ; ou directement $36 + 27 - 8 = 55$.

::: resultat
Faux : le calcul trouve bien $55$, mais l'écriture est fausse ; il faut deux égalités séparées.
:::

::: attention Erreur fréquente
Enchaîner les étapes avec un seul signe égal : chaque signe égal doit relier deux valeurs égales.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une lettre dans une formule",
        "partie": _P[1],
        "enonce": r"Un club fait payer $15$ € d'inscription, puis $6$ € par séance. Pour $N$ séances, le prix est $15 + N \times 6$ euros. Quelles affirmations sont justes ?",
        "choix": [
            r"Pour $5$ séances, on paie $45$ €.",
            r"Pour $10$ séances, on paie deux fois le prix de $5$ séances.",
            r"Avec $63$ €, on paie exactement $8$ séances.",
            r"Le prix de $N$ séances s'écrit aussi $N \times (15 + 6)$.",
            r"Chaque séance de plus coûte $6$ € de plus.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Remplacer la lettre** : pour $N = 5$, $15 + 5 \times 6 = 45$ ; pour $N = 8$, $15 + 8 \times 6 = 63$ (figure).
2. **Comparer** : pour $N = 10$, $15 + 10 \times 6 = 75$, et non $2 \times 45 = 90$ ; seule la partie $N \times 6$ change, de $6$ € par séance.
3. **La partie fixe** : les $15$ € d'inscription se paient une seule fois : $N \times (15 + 6)$ les ferait payer à chaque séance.

::: resultat
Justes : $5$ séances coûtent $45$ € ; avec $63$ €, on paie $8$ séances ; chaque séance de plus coûte $6$ €.
:::

::: attention Erreur fréquente
Doubler le prix de $5$ séances : on paierait deux fois l'inscription.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : programmes, suites, motifs
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Exécuter un programme",
        "partie": _P[2],
        "enonce": r"Programme : multiplier par $4$, puis ajouter $9$. Avec $8$ au départ, on obtient $41$.",
        "reponse": True,
        "explication": r"""1. **Première étape** : $8 \times 4 = 32$ (figure).
2. **Deuxième étape, à partir du résultat** : $32 + 9 = 41$.
3. **Conclure** : on obtient bien $41$.

::: resultat
Vrai : $8 \times 4 = 32$, puis $32 + 9 = 41$.
:::

::: attention Erreur fréquente
Changer l'ordre : ajouter $9$ d'abord donne $8 + 9 = 17$, puis $17 \times 4 = 68$.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Remonter un programme",
        "partie": _P[2],
        "enonce": r"Programme : ajouter $6$, puis multiplier par $3$. On obtient $57$. Quel était le nombre de départ ?",
        "choix": [r"$13$", r"$17$", r"$25$", r"$165$"],
        "bonne": 0,
        "explication": r"""1. **Défaire la dernière étape** : on a multiplié par $3$ : $57 \div 3 = 19$ (figure).
2. **Défaire la première étape** : on a ajouté $6$ : $19 - 6 = 13$.
3. **Vérifier** : $13 + 6 = 19$, puis $19 \times 3 = 57$.

::: resultat
Le nombre de départ était $13$.
:::

::: attention Erreur fréquente
Défaire les étapes dans l'ordre du programme : $57 - 6 = 51$, puis $51 \div 3 = 17$ ; on commence par la dernière étape.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Deux actions qui alternent",
        "partie": _P[3],
        "enonce": r"Une suite commence par $23$. On ajoute $8$, puis on retire $3$, et on recommence. Ranger ces nombres dans l'ordre où ils apparaissent dans la suite.",
        "etapes": [r"$23$", r"$31$", r"$28$", r"$36$", r"$33$"],
        "explication": r"""1. **Ajouter $8$** : $23 + 8 = 31$ (figure).
2. **Retirer $3$, puis recommencer** : $31 - 3 = 28$ ; $28 + 8 = 36$ ; $36 - 3 = 33$.
3. **Contrôler** : en deux passages, on avance de $8 - 3 = 5$ : $23 + 5 = 28$ et $31 + 5 = 36$.

::: resultat
$23$ ; $31$ ; $28$ ; $36$ ; $33$.
:::

::: attention Erreur fréquente
Ranger les nombres du plus petit au plus grand : la suite monte puis redescend un peu à chaque retrait.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des côtés partagés",
        "partie": _P[4],
        "enonce": r"On accole des triangles faits d'allumettes, comme sur le dessin. Pour $9$ triangles, il faut $27$ allumettes.",
        "figure": "f4_enonce",
        "reponse": False,
        "explication": r"""1. **Compter sur le dessin** : $3$ allumettes, puis $5$, puis $7$ : chaque triangle ajouté demande $2$ allumettes, car il partage un côté (figure).
2. **Compter les ajouts** : après le premier triangle, on en ajoute $8$ : $8 \times 2 = 16$ allumettes.
3. **Calculer** : $3 + 16 = 19$ allumettes.

::: resultat
Faux : pour $9$ triangles, il faut $19$ allumettes.
:::

::: attention Erreur fréquente
Compter $3$ allumettes par triangle : $9 \times 3 = 27$ compte deux fois chaque côté partagé.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un ajout qui grandit",
        "partie": _P[4],
        "enonce": r"Un motif de carreaux grandit : $1$ carreau à l'étape $1$, $4$ à l'étape $2$, $9$ à l'étape $3$. À chaque étape, on ajoute $2$ carreaux de plus qu'à l'étape d'avant. Combien de carreaux y a-t-il à l'étape $7$ ?",
        "figure": "f5_enonce",
        "nature": "nombre",
        "reponses": ["49"],
        "acceptees": ["49"],
        "refusees": ["13", "37"],
        "placeholder": "nombre",
        "explication": r"""1. **Les premiers ajouts** : $4 - 1 = 3$, puis $9 - 4 = 5$ : l'ajout grandit de $2$ (figure).
2. **Les ajouts suivants** : $7$, $9$, $11$, $13$ : $9 + 7 = 16$ ; $16 + 9 = 25$ ; $25 + 11 = 36$ ; $36 + 13 = 49$.
3. **Contrôler** : à l'étape $7$, le motif est un carré de $7$ carreaux sur $7$ : $7 \times 7 = 49$.

::: resultat
À l'étape $7$, il y a $49$ carreaux.
:::

::: attention Erreur fréquente
Garder un ajout constant : avec $+ 7$ à chaque étape après l'étape $3$, on trouverait $37$ ; ici l'ajout change à chaque étape.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le signe égal, un nombre caché",
        "intro": "Comparer les deux côtés d'une égalité, retrouver un nombre caché, garder un même symbole, utiliser une lettre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Programmes, suites et motifs",
        "intro": "Exécuter et remonter un programme de calcul, poursuivre une suite, compter un motif qui grandit.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
