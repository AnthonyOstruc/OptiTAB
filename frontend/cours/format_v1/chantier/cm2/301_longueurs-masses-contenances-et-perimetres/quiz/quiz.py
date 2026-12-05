# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Longueurs, masses, contenances et périmètres » (CM2, notion 301).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (repères d'estimation, tableau de conversion, masses converties et rangées, barre de
contenance, règle cassée, rectangle et carré, figure en L avec trait intérieur, enclos avec portillon, portions).
Vérifications : verif_quiz.py (chaque égalité recalculée avec ses unités, conversions relues dans le tableau,
lecture de la règle, périmètres recalculés à partir des sommets, pièges expliqués, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Estimer avant de mesurer",
    "Les unités et leurs relations",
    "Lire une règle",
    "Le périmètre",
    "Résoudre et contrôler",
]

_CHAPITRE = {
    "notion": 301,
    "titre": "Longueurs, masses, contenances et périmètres",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : estimer et convertir
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un repère pour estimer une masse",
        "partie": _P[0],
        "enonce": r"Un vélo d'enfant pèse environ $12\ \text{kg}$. Cette masse est plausible.",
        "reponse": True,
        "explication": r"""1. **Choisir un repère** : un paquet de farine pèse $1\ \text{kg}$ (figure).
2. **Comparer** : $12\ \text{kg}$, c'est la masse de $12$ paquets de farine : un enfant peut soulever son vélo, mais il est lourd.
3. **Écarter les autres unités** : $12\ \text{g}$, ce serait à peine quelques morceaux de sucre ; $12\ \text{t}$, la masse d'un gros camion.

::: resultat
Vrai : $12\ \text{kg}$, la masse de $12$ paquets de farine, convient pour un vélo d'enfant.
:::

::: attention Erreur fréquente
Valider une mesure sans la comparer à un repère : le nombre seul ne suffit pas, l'unité compte autant que lui.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une mesure invraisemblable",
        "partie": _P[0],
        "enonce": r"Lucas mesure la longueur de sa trousse et annonce $210\ \text{cm}$. Cette mesure est plausible.",
        "reponse": False,
        "explication": r"""1. **Choisir un repère** : une règle d'écolier mesure $30\ \text{cm}$, et une trousse est un peu plus courte qu'une règle (figure).
2. **Comparer** : $210 = 30 \times 7$ : $210\ \text{cm}$, c'est $7$ règles bout à bout, soit $2{,}1\ \text{m}$, plus que la taille d'un adulte.
3. **Trouver l'erreur probable** : $210\ \text{mm} = 21\ \text{cm}$, un peu moins qu'une règle : Lucas a sans doute lu des millimètres.

::: resultat
Faux : $210\ \text{cm}$ est impossible pour une trousse ; $210\ \text{mm}$, soit $21\ \text{cm}$, conviendrait.
:::

::: attention Erreur fréquente
Recopier le nombre lu sans vérifier l'unité : on compare toujours le résultat à un repère avant de l'annoncer.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Convertir en centimètres",
        "partie": _P[1],
        "enonce": r"Associer chaque longueur à son écriture en centimètres.",
        "gauche": [r"$4{,}6\ \text{m}$", r"$46\ \text{mm}$", r"$4{,}6\ \text{dm}$", r"$46\ \text{m}$"],
        "droite": [r"$460\ \text{cm}$", r"$4{,}6\ \text{cm}$", r"$46\ \text{cm}$", r"$4\,600\ \text{cm}$"],
        "explication": r"""1. **Les relations utiles** : $1\ \text{m} = 100\ \text{cm}$, $1\ \text{dm} = 10\ \text{cm}$ et $1\ \text{cm} = 10\ \text{mm}$ ; dans le tableau, le chiffre des unités va dans la colonne de l'unité (figure).
2. **Convertir chaque longueur** : $4{,}6\ \text{m} = 460\ \text{cm}$ ; $46\ \text{m} = 4\,600\ \text{cm}$ ; $4{,}6\ \text{dm} = 46\ \text{cm}$ ; $46\ \text{mm} = 4{,}6\ \text{cm}$.
3. **Contrôler la vraisemblance** : $46\ \text{m}$ est la plus grande longueur et $46\ \text{mm}$ la plus petite : on retrouve $4\,600\ \text{cm}$ et $4{,}6\ \text{cm}$.

::: resultat
$4{,}6\ \text{m}$ : $460\ \text{cm}$. $46\ \text{mm}$ : $4{,}6\ \text{cm}$. $4{,}6\ \text{dm}$ : $46\ \text{cm}$. $46\ \text{m}$ : $4\,600\ \text{cm}$.
:::

::: attention Erreur fréquente
Recopier les chiffres sans tenir compte de l'unité de départ : $46\ \text{mm}$ et $46\ \text{m}$ s'écrivent avec les mêmes chiffres, mais la seconde longueur est mille fois plus grande.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des masses",
        "partie": _P[1],
        "enonce": r"Ranger ces masses de la plus légère à la plus lourde.",
        "etapes": [r"$8{,}7\ \text{hg}$", r"$0{,}91\ \text{kg}$", r"$97\ \text{dag}$", r"$1\,020\ \text{g}$", r"$1{,}1\ \text{kg}$"],
        "explication": r"""1. **Choisir une unité commune, le gramme** : $1\ \text{kg} = 1\,000\ \text{g}$, $1\ \text{hg} = 100\ \text{g}$ et $1\ \text{dag} = 10\ \text{g}$ (figure).
2. **Convertir** : $8{,}7\ \text{hg} = 870\ \text{g}$ ; $0{,}91\ \text{kg} = 910\ \text{g}$ ; $97\ \text{dag} = 970\ \text{g}$ ; $1{,}1\ \text{kg} = 1\,100\ \text{g}$.
3. **Ranger les nombres de grammes** : $870 < 910 < 970 < 1\,020 < 1\,100$.

::: resultat
$8{,}7\ \text{hg}$, puis $0{,}91\ \text{kg}$, $97\ \text{dag}$, $1\,020\ \text{g}$ et enfin $1{,}1\ \text{kg}$.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : $1{,}1$ paraît plus petit que $1\,020$, pourtant $1{,}1\ \text{kg}$ est la masse la plus lourde.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une carafe qui se vide",
        "partie": _P[1],
        "enonce": r"Une carafe contient $0{,}9\ \text{L}$ d'eau. On remplit un verre de $25\ \text{cL}$, puis un gobelet de $160\ \text{mL}$. Combien de millilitres d'eau reste-t-il dans la carafe ?",
        "nature": "nombre",
        "reponses": ["490"],
        "acceptees": ["490"],
        "refusees": ["715", "650", "49"],
        "placeholder": "contenance en mL",
        "explication": r"""1. **Tout écrire en millilitres** : $0{,}9\ \text{L} = 900\ \text{mL}$ et $25\ \text{cL} = 250\ \text{mL}$ (figure).
2. **Retirer ce qui est versé** : $900 - 250 - 160 = 490\ \text{mL}$.
3. **Contrôler** : $490 + 250 + 160 = 900\ \text{mL}$ : on retrouve le contenu de la carafe.

::: resultat
Il reste $490\ \text{mL}$ d'eau dans la carafe.
:::

::: attention Erreur fréquente
Retirer $25$ au lieu de $250$ (on trouverait $715\ \text{mL}$) : avant de calculer, on écrit toutes les contenances dans la même unité.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : règle, périmètre, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une règle cassée",
        "partie": _P[2],
        "enonce": r"Cette règle est cassée : elle commence à la graduation $3$. Quelle est la longueur du segment ?",
        "figure": "b1_enonce",
        "choix": [r"$47\ \text{mm}$", r"$81\ \text{mm}$", r"$115\ \text{mm}$", r"$51\ \text{mm}$"],
        "bonne": 0,
        "explication": r"""1. **Lire les deux extrémités** : le segment commence à $3\ \text{cm}$ et $4\ \text{mm}$, soit $34\ \text{mm}$, et finit à $81\ \text{mm}$ (figure).
2. **Soustraire** : $81 - 34 = 47\ \text{mm}$.
3. **Contrôler** : $34 + 47 = 81$ : en partant du début du segment, on arrive bien à sa fin.

::: resultat
Le segment mesure $47\ \text{mm}$, soit $4{,}7\ \text{cm}$.
:::

::: attention Erreur fréquente
Lire seulement la fin ($81\ \text{mm}$) ou compter depuis le bord cassé ($81 - 30 = 51$) : la longueur, c'est la lecture de fin moins la lecture du début du segment.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un rectangle et un carré",
        "partie": _P[3],
        "enonce": r"Un rectangle de $11\ \text{cm}$ sur $5\ \text{cm}$ et un carré de $8\ \text{cm}$ de côté ont le même périmètre.",
        "reponse": True,
        "explication": r"""1. **Le rectangle** : deux longueurs et deux largeurs : $2 \times 11 + 2 \times 5 = 32\ \text{cm}$ (figure).
2. **Le carré** : quatre côtés égaux : $4 \times 8 = 32\ \text{cm}$.
3. **Comparer** : on trouve $32\ \text{cm}$ dans les deux cas.

::: resultat
Vrai : les deux figures ont un périmètre de $32\ \text{cm}$.
:::

::: attention Erreur fréquente
Ne compter qu'une longueur et une largeur ($11 + 5 = 16$) : le contour passe par les quatre côtés.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Une figure en L",
        "partie": _P[3],
        "enonce": r"Cette figure en L est formée de deux rectangles, séparés par le trait pointillé. Cocher les affirmations justes.",
        "figure": "b3_enonce",
        "choix": [r"Le périmètre de la figure est $34\ \text{cm}$.",
                  r"Le trait pointillé fait partie du contour.",
                  r"Le contour de la figure a six côtés.",
                  r"Le périmètre de la figure est $39\ \text{cm}$.",
                  r"Le calcul $11 + 2 + 6 + 4 + 5 + 6$ donne le périmètre."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Suivre le bord** : en partant du coin en bas à gauche, on rencontre six côtés : $11$, $2$, $6$, $4$, $5$ et $6\ \text{cm}$ (figure).
2. **Additionner chaque côté une fois** : $11 + 2 + 6 + 4 + 5 + 6 = 34\ \text{cm}$.
3. **Écarter le trait pointillé** : il est à l'intérieur de la figure ; l'ajouter donnerait $34 + 5 = 39$, un périmètre faux.

::: resultat
Justes : le périmètre est $34\ \text{cm}$ ; le contour a six côtés ; le calcul $11 + 2 + 6 + 4 + 5 + 6$ donne le périmètre.
:::

::: attention Erreur fréquente
Ajouter le trait intérieur : il sépare les deux rectangles, mais il ne fait pas partie du contour.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une clôture avec un portillon",
        "partie": _P[4],
        "enonce": r"Un enclos rectangulaire mesure $15\ \text{m}$ sur $10\ \text{m}$. On laisse un portillon de $2\ \text{m}$ sans grillage. Il faut $50\ \text{m}$ de grillage.",
        "reponse": False,
        "explication": r"""1. **Le périmètre de l'enclos** : $2 \times 15 + 2 \times 10 = 50\ \text{m}$ (figure).
2. **Retirer l'ouverture** : le portillon n'a pas de grillage : $50 - 2 = 48\ \text{m}$.
3. **Comparer** : $48 \neq 50$ : l'affirmation est fausse.

::: resultat
Faux : il faut $48\ \text{m}$ de grillage.
:::

::: attention Erreur fréquente
S'arrêter au périmètre ($50\ \text{m}$) : pour une clôture, on retire les ouvertures.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des portions complètes",
        "partie": _P[4],
        "enonce": r"Un sac contient $3\ \text{kg}$ de riz. On prépare des portions de $70\ \text{g}$. Combien de portions complètes peut-on préparer ?",
        "nature": "nombre",
        "reponses": ["42"],
        "acceptees": ["42"],
        "refusees": ["43", "4", "2940"],
        "placeholder": "nombre de portions",
        "explication": r"""1. **Une seule unité** : $3\ \text{kg} = 3\,000\ \text{g}$ (figure).
2. **Combien de fois $70\ \text{g}$ dans $3\,000\ \text{g}$ ?** $70 \times 42 = 2\,940$ et $70 \times 43 = 3\,010$ : on peut faire $42$ portions, et il reste $3\,000 - 2\,940 = 60\ \text{g}$.
3. **Contrôler** : $60 < 70$ : le reste ne suffit pas pour une portion de plus.

::: resultat
On peut préparer $42$ portions complètes ; il reste $60\ \text{g}$ de riz.
:::

::: attention Erreur fréquente
Répondre $43$ : $43$ portions demanderaient $3\,010\ \text{g}$, plus que les $3\,000\ \text{g}$ du sac ; on ne compte que les portions complètes.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Estimer et convertir",
        "intro": "Estimer une mesure avec un repère, puis convertir et comparer des longueurs, des masses et des contenances dans une même unité.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Règle, périmètre et problèmes",
        "intro": "Lire une règle qui ne commence pas à zéro, calculer un périmètre sans les traits intérieurs, puis résoudre des problèmes de mesure.",
        "duree": 7,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
