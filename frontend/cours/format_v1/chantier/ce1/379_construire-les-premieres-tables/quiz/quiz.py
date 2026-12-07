# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire les premières tables » (CE1, notion 379).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (droites graduées avec des bonds égaux ; suites de la table ; chaînes « double, puis
double » ; rectangles de points ; barres de dix ; cartes de nombres ; tricycles et groupes de roues).
Vérifications : verif_quiz.py (bonds recomptés sur les figures ; tables reconstruites par ajouts successifs ;
doubles recalculés ; nombre manquant retrouvé par les bonds ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Une table, ce sont des bonds égaux",
    "La table de 4 : doubler deux fois",
    "La table de 3 : un groupe de plus",
    "Les tables de 5 et de 10",
    "Trouver le nombre manquant",
    "Un résultat oublié",
]

_CHAPITRE = {
    "notion": 379,
    "titre": "Construire les premières tables",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : bonds, table de 4, table de 3
    {
        "id": "v1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des bonds de 2",
        "partie": _P[0],
        "enonce": r"Un jeton part de $0$ et fait $7$ bonds de $2$. Où arrive-t-il ?",
        "figure": "v1_enonce",
        "choix": [r"$14$", r"$9$", r"$16$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Des bonds égaux** : chaque bond avance de $2$ (figure).
2. **Compter** : $2$, $4$, $6$, $8$, $10$, $12$, $14$ : $7$ bonds.
3. **Écrire** : $7$ bonds de $2$, c'est $7 \times 2 = 14$.

::: resultat
Au nombre $14$.
:::

::: attention Erreur fréquente
Ajouter $7$ et $2$ ($9$) : on fait $7$ fois un bond de $2$.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le résultat suivant",
        "partie": _P[0],
        "enonce": r"Dans la table de $3$, juste après $12$ vient $16$.",
        "figure": "v2_enonce",
        "reponse": False,
        "explication": r"""1. **La règle** : chaque résultat, c'est le résultat d'avant plus un groupe de $3$ (figure).
2. **Avancer** : $12 + 3 = 15$.
3. **Vérifier** : $5 \times 3 = 15$.

::: resultat
Faux : après $12$ vient $15$.
:::

::: attention Erreur fréquente
Avancer de $4$ au lieu de $3$ : dans la table de $3$, chaque bond vaut $3$.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Doubler deux fois",
        "partie": _P[1],
        "enonce": r"Associer chaque multiplication à son résultat, en doublant deux fois.",
        "figure": "v3_enonce",
        "gauche": [r"$4 \times 3$", r"$4 \times 2$", r"$4 \times 0$", r"$4 \times 10$"],
        "droite": [r"$12$", r"$8$", r"$0$", r"$40$"],
        "explication": r"""1. **Fois 4** : c'est doubler, puis doubler encore (figure).
2. **Doubler deux fois** : $3$, puis $6$, puis $12$ ; $2$, puis $4$, puis $8$ ; $10$, puis $20$, puis $40$.
3. **Fois 0** : le double de $0$ est $0$ : $4 \times 0 = 0$.

::: resultat
$4 \times 3 = 12$ ; $4 \times 2 = 8$ ; $4 \times 0 = 0$ ; $4 \times 10 = 40$.
:::

::: attention Erreur fréquente
Doubler une seule fois : on trouve alors fois $2$, pas fois $4$.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le calcul de Léa",
        "partie": _P[1],
        "enonce": r"Pour calculer $4 \times 6$, Léa double $6$ une seule fois et trouve $12$. Elle a raison.",
        "figure": "v4_enonce",
        "reponse": False,
        "explication": r"""1. **Un seul double** : le double de $6$ est $12$, c'est $2 \times 6$ (figure).
2. **Doubler encore** : le double de $12$ est $24$.
3. **Conclure** : $4 \times 6 = 24$.

::: resultat
Faux : $4 \times 6 = 24$.
:::

::: attention Erreur fréquente
S'arrêter après un seul double : fois $4$, c'est doubler deux fois.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un groupe de plus",
        "partie": _P[2],
        "enonce": r"Ce rectangle a $3$ lignes de $9$ points. Cocher les calculs qui donnent $3 \times 9$.",
        "figure": "v5_enonce",
        "choix": [r"$2 \times 9 + 9$", r"$9 + 9 + 9$", r"$2 \times 9 + 3$", r"$3 + 9$", r"$3 \times 8 + 3$"],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Partir de la table de 2** : $2$ lignes de $9$ : $2 \times 9 = 18$ ; une ligne de plus : $18 + 9 = 27$ (figure).
2. **Additionner** : $9 + 9 + 9 = 27$ ; et $3 \times 8 = 24$, plus un groupe de $3$ : $24 + 3 = 27$.
3. **Les autres** : $2 \times 9 + 3 = 21$ et $3 + 9 = 12$ : ce n'est pas $27$.

::: resultat
Justes : $2 \times 9 + 9$ ; $9 + 9 + 9$ ; $3 \times 8 + 3$.
:::

::: attention Erreur fréquente
Ajouter $3$ au lieu d'ajouter une ligne de $9$ ($2 \times 9 + 3$) : le groupe de plus, c'est une ligne entière.
:::""",
        "figure_corrige": "v5_corrige",
    },
    # ================================================================ quiz 2 : tables de 5 et 10, nombre manquant, résultat oublié
    {
        "id": "w1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Fois 10",
        "partie": _P[3],
        "enonce": r"$9 \times 10 = 90$",
        "figure": "w1_enonce",
        "reponse": True,
        "explication": r"""1. **Des dizaines** : $9 \times 10$, c'est $9$ barres de $10$ (figure).
2. **Compter** : $9$ dizaines, c'est $90$.
3. **La règle** : fois $10$, on écrit un $0$ à droite du $9$.

::: resultat
Vrai : $9 \times 10 = 90$.
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier ($9 + 10 = 19$) : on compte $9$ dizaines.
:::""",
        "figure_corrige": "w1_corrige",
    },
    {
        "id": "w2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La table de 5",
        "partie": _P[3],
        "enonce": r"Lequel de ces nombres est dans la table de $5$ ?",
        "figure": "w2_enonce",
        "choix": [r"$25$", r"$22$", r"$28$", r"$32$"],
        "bonne": 0,
        "explication": r"""1. **La table de 5** : $0$, $5$, $10$, $15$, $20$, $25$, $30$, $35$ (figure).
2. **Le chiffre des unités** : tous ces résultats finissent par $0$ ou par $5$.
3. **Conclure** : $25$ finit par $5$ : $5 \times 5 = 25$.

::: resultat
$25$.
:::

::: attention Erreur fréquente
Choisir un nombre qui contient un $2$ : dans la table de $5$, on regarde le chiffre des unités, $0$ ou $5$.
:::""",
        "figure_corrige": "w2_corrige",
    },
    {
        "id": "w3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le nombre caché",
        "partie": _P[4],
        "enonce": r"Pour trouver le nombre caché dans $? \times 3 = 24$, ranger les étapes dans l'ordre.",
        "figure": "w3_enonce",
        "etapes": [r"Partir de $0$ sur la droite.",
                   r"Avancer de $3$ en $3$ jusqu'à $24.$",
                   r"Compter les bonds : il y en a $8.$",
                   r"Conclure : $8 \times 3 = 24.$"],
        "explication": r"""1. **Partir de 0** : la table de $3$ commence à $0$ (figure).
2. **Avancer et compter** : $3$, $6$, $9$, $12$, $15$, $18$, $21$, $24$ : $8$ bonds.
3. **Conclure** : le nombre caché est $8$, car $8 \times 3 = 24$.

::: resultat
Partir de $0$, avancer de $3$ en $3$, compter les bonds, conclure : $8 \times 3 = 24$.
:::

::: attention Erreur fréquente
Répondre $24$ : le nombre cherché n'est pas le résultat, c'est le nombre de bonds.
:::""",
        "figure_corrige": "w3_corrige",
    },
    {
        "id": "w4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un groupe de plus",
        "partie": _P[5],
        "enonce": r"Je sais que $5 \times 5 = 25$. Donc $6 \times 5 = 30$.",
        "figure": "w4_enonce",
        "reponse": True,
        "explication": r"""1. **Le résultat connu** : $5$ lignes de $5$ points : $25$ (figure).
2. **Un groupe de plus** : $6 \times 5$, c'est une ligne de $5$ en plus : $25 + 5 = 30$.
3. **Vérifier** : $5$, $10$, $15$, $20$, $25$, $30$ : $6$ bonds de $5$.

::: resultat
Vrai : $6 \times 5 = 30$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu d'un groupe ($25 + 1$) : on ajoute toujours la taille d'un groupe, ici $5$.
:::""",
        "figure_corrige": "w4_corrige",
    },
    {
        "id": "w5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les tricycles",
        "partie": _P[4],
        "enonce": r"Des tricycles ont en tout $27$ roues. Chaque tricycle a $3$ roues. Combien y a-t-il de tricycles ?",
        "figure": "w5_enonce",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["27", "8", "81"],
        "unite": "tricycles",
        "placeholder": "nombre",
        "explication": r"""1. **Le nombre caché** : on cherche combien de groupes de $3$ roues font $27$ roues (figure).
2. **Avancer de 3 en 3** : $3$, $6$, $9$, $12$, $15$, $18$, $21$, $24$, $27$ : $9$ bonds.
3. **Conclure** : $9 \times 3 = 27$ : il y a $9$ tricycles.

::: resultat
$9$ tricycles.
:::

::: attention Erreur fréquente
Répondre $27$ : c'est le nombre de roues ; on cherche le nombre de groupes de $3$.
:::""",
        "figure_corrige": "w5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Bonds, doubles et un groupe de plus",
        "intro": "Construire une table par bonds égaux, la table de 4 en doublant deux fois, la table de 3 avec un groupe de plus.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
    {
        "titre": "Tables de 5 et 10, nombres cachés",
        "intro": "Les tables de 5 et de 10, trouver un nombre caché, retrouver un résultat oublié.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("w1", "w2", "w3", "w4", "w5")],
    },
]}
