# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner en colonnes » (CE2, notion 336).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (additions posées dans un support en colonnes M, C, D, U, retenues en orange au-dessus
des colonnes qui les reçoivent, somme en vert ; tableau d'estimation).
Vérifications : verif_quiz.py (chaque addition posée refaite colonne par colonne, retenues recalculées, pièges
recalculés : retenues oubliées, retenue de 2 réduite à 1, estimations).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Poser l'addition",
    "Les retenues",
    "Additionner trois nombres",
    "Estimer et contrôler",
]

_CHAPITRE = {
    "notion": 336,
    "titre": "Additionner en colonnes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser et retenir
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aligner par la droite",
        "partie": _P[0],
        "enonce": r"Pour poser $6\,172 + 25$, sous quels chiffres de $6\,172$ place-t-on les chiffres de $25$ ?",
        "choix": [r"le $2$ sous le $7$ et le $5$ sous le $2$",
                  r"le $2$ sous le $6$ et le $5$ sous le $1$",
                  r"le $2$ sous le $1$ et le $5$ sous le $7$",
                  r"le $5$ sous le $7$ et le $2$ sous le $1$"],
        "bonne": 0,
        "explication": r"""1. **Aligner par la droite** : les unités sous les unités ; le $5$ de $25$ va sous le $2$, chiffre des unités de $6\,172$ (figure).
2. **Les dizaines** : le $2$ de $25$ compte des dizaines ; il va sous le $7$, chiffre des dizaines de $6\,172$.
3. **Calculer** : $2 + 5 = 7$ unités, $7 + 2 = 9$ dizaines : $6\,172 + 25 = 6\,197$.

::: resultat
Le $2$ se place sous le $7$ et le $5$ sous le $2$.
:::

::: attention Erreur fréquente
Aligner par la gauche, sous le $6$ et le $1$ : on ajouterait des dizaines à des milliers.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une retenue",
        "partie": _P[1],
        "enonce": r"Pour $3\,248 + 1\,536$, aux unités : $8 + 6 = 14$ ; on écrit $4$ et on retient $1$ dizaine.",
        "reponse": True,
        "explication": r"""1. **Les unités** : $8 + 6 = 14$, c'est $1$ dizaine et $4$ unités (figure).
2. **La retenue** : on écrit $4$ aux unités et on reporte $1$ dizaine en haut de la colonne des dizaines.
3. **Continuer** : $4 + 3 + 1 = 8$ dizaines, $2 + 5 = 7$ centaines, $3 + 1 = 4$ milliers : $4\,784$.

::: resultat
Vrai : on écrit $4$ et on retient $1$ dizaine ; la somme est $4\,784$.
:::

::: attention Erreur fréquente
Écrire $14$ en entier sous les unités : une colonne ne reçoit qu'un chiffre, la dizaine part dans la colonne suivante.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer avec des retenues",
        "partie": _P[1],
        "enonce": r"Poser chaque addition, puis l'associer à sa somme.",
        "gauche": [r"$2\,457 + 1\,368$", r"$4\,609 + 2\,293$", r"$1\,875 + 3\,149$", r"$5\,006 + 798$"],
        "droite": [r"$3\,825$", r"$6\,902$", r"$5\,024$", r"$5\,804$"],
        "explication": r"""1. **Poser** : chaque addition est posée en alignant les unités ; on calcule de droite à gauche (figure).
2. **Les retenues** : $7 + 8 = 15$ et $5 + 6 + 1 = 12$ dans $2\,457 + 1\,368$ ; $0 + 9 + 1 = 10$ dans $4\,609 + 2\,293$ : on écrit $0$.
3. **Les sommes** : $2\,457 + 1\,368 = 3\,825$ ; $4\,609 + 2\,293 = 6\,902$ ; $1\,875 + 3\,149 = 5\,024$ ; $5\,006 + 798 = 5\,804$.

::: resultat
$2\,457 + 1\,368$ : $3\,825$ ; $4\,609 + 2\,293$ : $6\,902$ ; $1\,875 + 3\,149$ : $5\,024$ ; $5\,006 + 798$ : $5\,804$.
:::

::: attention Erreur fréquente
Oublier le zéro quand une colonne fait $10$ : on écrit $0$ et on retient $1$ ; le rang ne reste pas vide.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des retenues oubliées",
        "partie": _P[1],
        "enonce": r"Léo calcule $2\,685 + 1\,347$ en colonnes et trouve $3\,922$.",
        "reponse": False,
        "explication": r"""1. **Les unités et les dizaines** : $5 + 7 = 12$, on écrit $2$ et on retient $1$ ; $8 + 4 + 1 = 13$, on écrit $3$ et on retient $1$ (figure).
2. **Les centaines et les milliers** : $6 + 3 + 1 = 10$, on écrit $0$ et on retient $1$ ; $2 + 1 + 1 = 4$.
3. **Conclure** : $2\,685 + 1\,347 = 4\,032$ ; Léo n'a reporté aucune retenue.

::: resultat
Faux : $2\,685 + 1\,347 = 4\,032$.
:::

::: attention Erreur fréquente
Écrire le chiffre des unités de chaque colonne sans reporter la retenue : on perd une dizaine, une centaine, un millier.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Suivre les retenues",
        "partie": _P[1],
        "enonce": r"On pose $4\,509 + 1\,867$. Cocher les affirmations justes.",
        "choix": [r"La somme est $6\,376$.",
                  r"La colonne des unités donne une retenue.",
                  r"Aux dizaines, on calcule $0 + 6 + 1 = 7$.",
                  r"La somme est $5\,376$.",
                  r"La colonne des centaines ne donne pas de retenue."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les unités** : $9 + 7 = 16$ : on écrit $6$ et on retient $1$ (figure).
2. **Les dizaines et les centaines** : $0 + 6 + 1 = 7$ ; puis $5 + 8 = 13$ : on écrit $3$ et on retient $1$.
3. **Les milliers** : $4 + 1 + 1 = 6$ : $4\,509 + 1\,867 = 6\,376$.

::: resultat
Justes : la somme est $6\,376$ ; la colonne des unités donne une retenue ; aux dizaines, on calcule $0 + 6 + 1 = 7$.
:::

::: attention Erreur fréquente
Oublier la retenue des centaines aux milliers : on trouve $5\,376$ au lieu de $6\,376$.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : trois termes et contrôle
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'ordre des termes",
        "partie": _P[2],
        "enonce": r"$1\,246 + 2\,375$ et $2\,375 + 1\,246$ donnent la même somme.",
        "reponse": True,
        "explication": r"""1. **Poser dans un ordre** : $1\,246 + 2\,375 = 3\,621$ (figure).
2. **Poser dans l'autre ordre** : $2\,375 + 1\,246 = 3\,621$ ; chaque colonne réunit les mêmes chiffres.
3. **Conclure** : on peut additionner les termes dans l'ordre qu'on veut.

::: resultat
Vrai : les deux additions donnent $3\,621$.
:::

::: attention Erreur fréquente
Croire qu'il faut toujours mettre le plus grand nombre en haut : la somme ne dépend pas de l'ordre des termes.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Estimer une somme",
        "partie": _P[3],
        "enonce": r"Quelle estimation convient pour $2\,894 + 4\,105$ ?",
        "choix": [r"environ $7\,000$", r"environ $6\,000$", r"environ $700$", r"environ $8\,000$"],
        "bonne": 0,
        "explication": r"""1. **Arrondir les termes** : $2\,894$ est proche de $2\,900$ et $4\,105$ de $4\,100$ (figure).
2. **Calculer de tête** : $2\,900 + 4\,100 = 7\,000$.
3. **Contrôler** : le calcul exact donne $2\,894 + 4\,105 = 6\,999$, bien proche de $7\,000$.

::: resultat
La somme vaut environ $7\,000$.
:::

::: attention Erreur fréquente
Arrondir au millier inférieur, $2\,000 + 4\,000 = 6\,000$ : $2\,894$ est bien plus proche de $3\,000$ que de $2\,000$.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Trois termes",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes du calcul posé de $1\,539 + 274 + 2\,087$.",
        "etapes": [r"Aligner les trois termes par la droite, unités sous unités.",
                   r"Unités : $9 + 4 + 7 = 20$, on écrit $0$ et on retient $2$ dizaines.",
                   r"Dizaines : $3 + 7 + 8 + 2 = 20$, on écrit $0$ et on retient $2$ centaines.",
                   r"Centaines : $5 + 2 + 0 + 2 = 9$, on écrit $9$ centaines.",
                   r"Milliers : $1 + 2 = 3$, on lit la somme : trois-mille-neuf-cents."],
        "explication": r"""1. **Poser** : on aligne les trois termes par la droite, puis on commence par les unités (figure).
2. **Des retenues de deux** : $9 + 4 + 7 = 20$ unités, soit $2$ dizaines ; aux dizaines, $3 + 7 + 8 + 2 = 20$, soit $2$ centaines.
3. **Finir** : $5 + 2 + 0 + 2 = 9$ centaines et $1 + 2 = 3$ milliers : $3\,900$.

::: resultat
Aligner ; unités ; dizaines ; centaines ; milliers : $1\,539 + 274 + 2\,087 = 3\,900$.
:::

::: attention Erreur fréquente
Retenir $1$ au lieu de $2$ : $20$ unités font $2$ dizaines, il faut les reporter toutes les deux.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Contrôler un résultat",
        "partie": _P[3],
        "enonce": r"Pour $2\,496 + 352$, Inès trouve $6\,016$. Ce résultat est vraisemblable.",
        "reponse": False,
        "explication": r"""1. **Estimer** : $2\,496$ est proche de $2\,500$ et $352$ de $350$ ; $2\,500 + 350 = 2\,850$ (figure).
2. **Comparer** : $6\,016$ est très loin de $2\,850$ : ce n'est pas vraisemblable ; Inès a aligné $352$ par la gauche, comme si c'était $3\,520$.
3. **Calculer** : en alignant par la droite, $6 + 2 = 8$ ; $9 + 5 = 14$, on écrit $4$ et on retient $1$ ; $4 + 3 + 1 = 8$ ; $2$ milliers : $2\,848$.

::: resultat
Faux : $6\,016$ est loin de l'estimation $2\,850$ ; la somme exacte est $2\,848$.
:::

::: attention Erreur fréquente
Aligner par la gauche : $352$ devient $3\,520$ ; l'estimation permet de repérer cette erreur.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un problème à trois termes",
        "partie": _P[2],
        "enonce": r"Un club de cyclisme parcourt $2\,385$ km en mai, $1\,450$ km en juin et $1\,278$ km en juillet. Combien de kilomètres le club parcourt-il en tout ?",
        "nature": "nombre",
        "reponses": ["5113"],
        "acceptees": ["5113", "5 113"],
        "refusees": ["4903", "5013", "3835"],
        "placeholder": "nombre",
        "unite": "km",
        "explication": r"""1. **Choisir l'opération** : on réunit trois distances : $2\,385 + 1\,450 + 1\,278$ (figure).
2. **Poser et calculer** : unités $5 + 0 + 8 = 13$, retenue $1$ ; dizaines $8 + 5 + 7 + 1 = 21$, retenue $2$ ; centaines $3 + 4 + 2 + 2 = 11$, retenue $1$ ; milliers $2 + 1 + 1 + 1 = 5$.
3. **Contrôler** : $2\,400 + 1\,500 + 1\,300 = 5\,200$, proche de $5\,113$.

::: resultat
Le club parcourt $5\,113$ km en tout.
:::

::: attention Erreur fréquente
Reporter $1$ au lieu de $2$ après les dizaines ($21$) : on trouverait $5\,013$.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser et retenir",
        "intro": "Aligner les nombres par la droite, calculer de droite à gauche, écrire et reporter les retenues.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Trois termes et contrôle",
        "intro": "Additionner trois nombres, changer l'ordre des termes, estimer pour contrôler une somme.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
