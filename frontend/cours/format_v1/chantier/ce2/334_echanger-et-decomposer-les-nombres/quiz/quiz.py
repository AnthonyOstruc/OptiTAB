# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Échanger et décomposer les nombres » (CE2, notion 334).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (matériel de numération en perspective, tableaux des groupes avant et après échange,
chiffres d'un nombre avec les groupes entiers en accolades, droite des lots de cent).
Vérifications : verif_quiz.py (groupes recomptés, échanges refaits, groupes entiers recalculés, lots recalculés).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Dix groupes deviennent un groupe plus grand",
    "Regrouper une collection",
    "Décomposer de plusieurs façons",
    "Chiffre des centaines et nombre de centaines",
    "Acheter des lots complets",
]

_CHAPITRE = {
    "notion": 334,
    "titre": "Échanger et décomposer les nombres",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : échanger et regrouper
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dix barres",
        "partie": _P[0],
        "enonce": r"On échange ces $10$ barres contre une seule pièce du matériel. Laquelle ?",
        "figure": "c1_enonce",
        "choix": [r"une plaque de cent", r"un gros cube de mille", r"une barre de dix", r"un petit cube"],
        "bonne": 0,
        "explication": r"""1. **Compter** : $10$ barres de $10$ petits cubes, c'est $10$ dizaines (figure).
2. **La règle d'échange** : $10$ dizaines font $1$ centaine.
3. **La pièce** : une centaine, c'est une plaque de cent ; la quantité reste $100$ petits cubes.

::: resultat
Les $10$ barres s'échangent contre une plaque de cent.
:::

::: attention Erreur fréquente
Croire que $10$ barres font un gros cube : il faut $10$ plaques pour faire un millier.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ouvrir un gros cube",
        "partie": _P[0],
        "enonce": r"Sami a $1$ gros cube, $2$ plaques et $4$ petits cubes. Il ouvre le gros cube et le remplace par $10$ plaques. Sa collection vaut toujours $1\,204$.",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Avant** : $1\,000 + 200 + 4 = 1\,204$ (figure).
2. **L'échange** : le gros cube devient $10$ plaques ; Sami a maintenant $12$ plaques et $4$ petits cubes.
3. **Après** : $12$ plaques valent $1\,200$ ; $1\,200 + 4 = 1\,204$.

::: resultat
Vrai : ouvrir un groupe change le rangement, pas la quantité : la collection vaut toujours $1\,204$.
:::

::: attention Erreur fréquente
Croire qu'en ouvrant le gros cube on perd $1\,000$ : ses $1\,000$ petits cubes sont dans les $10$ plaques.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Collections mélangées",
        "partie": _P[1],
        "enonce": r"Ces collections sont mélangées. Associer chaque collection au nombre qu'elle représente.",
        "gauche": [r"$3$ milliers, $14$ centaines et $5$ unités", r"$6$ centaines, $21$ dizaines et $8$ unités",
                   r"$2$ milliers, $9$ centaines et $13$ dizaines", r"$1$ millier, $11$ dizaines et $26$ unités"],
        "droite": [r"$4\,405$", r"$818$", r"$3\,030$", r"$1\,136$"],
        "explication": r"""1. **La valeur de chaque groupe** : $14$ centaines valent $1\,400$, $21$ dizaines $210$ et $13$ dizaines $130$ (figure).
2. **Ajouter** : $3\,000 + 1\,400 + 5 = 4\,405$ et $600 + 210 + 8 = 818$.
3. **Les deux autres** : $2\,000 + 900 + 130 = 3\,030$ et $1\,000 + 110 + 26 = 1\,136$.

::: resultat
$3$ milliers, $14$ centaines et $5$ unités : $4\,405$ ; $6$ centaines, $21$ dizaines et $8$ unités : $818$ ; $2$ milliers, $9$ centaines et $13$ dizaines : $3\,030$ ; $1$ millier, $11$ dizaines et $26$ unités : $1\,136$.
:::

::: attention Erreur fréquente
Coller les nombres de groupes les uns derrière les autres : il faut d'abord calculer la valeur de chaque groupe, puis ajouter.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Douze centaines",
        "partie": _P[1],
        "enonce": r"Une collection contient $4$ milliers, $12$ centaines, $6$ dizaines et $3$ unités. Elle vaut $4\,263$.",
        "reponse": False,
        "explication": r"""1. **Échanger les centaines** : $12$ centaines, c'est $1$ millier et $2$ centaines (figure).
2. **Le nouveau rangement** : $5$ milliers, $2$ centaines, $6$ dizaines et $3$ unités.
3. **Calculer** : $4\,000 + 1\,200 + 60 + 3 = 5\,263$.

::: resultat
Faux : la collection vaut $5\,263$.
:::

::: attention Erreur fréquente
Garder seulement le $2$ de $12$ centaines : le millier formé par l'échange doit rejoindre les milliers.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux échanges",
        "partie": _P[1],
        "enonce": r"Une collection contient $2$ milliers, $13$ centaines, $11$ dizaines et $4$ unités. Cocher les affirmations justes.",
        "choix": [r"Elle vaut $3\,414$.",
                  r"On peut échanger $10$ de ses centaines contre $1$ millier.",
                  r"Elle vaut $2\,314$.",
                  r"Après tous les échanges, il y a $4$ dizaines.",
                  r"Après tous les échanges, il reste $4$ unités."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les dizaines** : $11$ dizaines font $1$ centaine et $1$ dizaine ; il y a alors $14$ centaines (figure).
2. **Les centaines** : $14$ centaines font $1$ millier et $4$ centaines ; il y a alors $3$ milliers.
3. **Écrire** : $3$ milliers, $4$ centaines, $1$ dizaine et $4$ unités ; vérification : $2\,000 + 1\,300 + 110 + 4 = 3\,414$.

::: resultat
Justes : elle vaut $3\,414$ ; on peut échanger $10$ de ses centaines contre $1$ millier ; après tous les échanges, il reste $4$ unités.
:::

::: attention Erreur fréquente
Oublier les groupes formés par les échanges : sans eux, on trouve $2\,314$ au lieu de $3\,414$.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : décompositions et groupes entiers
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une autre décomposition",
        "partie": _P[2],
        "enonce": r"$6\,340$, c'est aussi $63$ centaines et $4$ dizaines.",
        "reponse": True,
        "explication": r"""1. **Les centaines entières** : on cache les deux derniers chiffres de $6\,340$ : il reste $63$ centaines (figure).
2. **Ce qui reste** : $40$, c'est $4$ dizaines.
3. **Vérifier** : $6\,300 + 40 = 6\,340$.

::: resultat
Vrai : $6\,340$, c'est $63$ centaines et $4$ dizaines.
:::

::: attention Erreur fréquente
Croire qu'un nombre n'a qu'une décomposition : $6$ milliers, $3$ centaines et $4$ dizaines en est une autre, de même valeur.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Centaines entières",
        "partie": _P[3],
        "enonce": r"Combien de centaines entières peut-on former avec $5\,382$ objets ?",
        "choix": [r"$53$", r"$3$", r"$538$", r"$82$"],
        "bonne": 0,
        "explication": r"""1. **Cacher les deux derniers chiffres** : il reste $53$ (figure).
2. **Les milliers comptent aussi** : $5$ milliers contiennent $50$ centaines ; avec les $3$ autres, cela fait $53$ centaines.
3. **Vérifier** : $53 \times 100 + 82 = 5\,382$ ; le reste, $82$, est plus petit que $100$.

::: resultat
Avec $5\,382$ objets, on forme $53$ centaines entières ; il reste $82$ objets.
:::

::: attention Erreur fréquente
Répondre $3$, le chiffre des centaines : il ne compte pas les centaines contenues dans les milliers.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des lots de cent",
        "partie": _P[4],
        "enonce": r"Une cantine a besoin de $2\,730$ gobelets, vendus seulement par lots de $100$. Remettre dans l'ordre les étapes pour choisir le nombre de lots.",
        "etapes": [r"Compter les centaines entières : $27$ lots donnent $2\,700$ gobelets.",
                   r"Comparer : $2\,700 < 2\,730$, il manque $30$ gobelets.",
                   r"Prendre un lot de plus : $28$ lots en tout.",
                   r"Vérifier : $28$ lots donnent $2\,800$ gobelets, c'est assez.",
                   r"Calculer ce qui restera : $2\,800 - 2\,730 = 70$ gobelets."],
        "explication": r"""1. **Les lots complets** : $2\,730$ contient $27$ centaines entières ; $27$ lots donnent $2\,700$ gobelets (figure).
2. **Il en manque** : $2\,730 - 2\,700 = 30$ ; il faut donc un lot de plus, soit $28$ lots.
3. **Vérifier** : $28$ lots donnent $2\,800$ gobelets ; il en restera $2\,800 - 2\,730 = 70$.

::: resultat
Compter les centaines entières ; comparer avec le besoin ; prendre un lot de plus ; vérifier ; calculer ce qui restera.
:::

::: attention Erreur fréquente
S'arrêter à $27$ lots : il manquerait $30$ gobelets ; s'il reste des objets à couvrir, on prend un lot de plus.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le zéro des dizaines",
        "partie": _P[2],
        "enonce": r"$3\,507$, c'est $35$ centaines et $7$ dizaines.",
        "reponse": False,
        "explication": r"""1. **Les centaines entières** : on cache les deux derniers chiffres de $3\,507$ : $35$ centaines, soit $3\,500$ (figure).
2. **Ce qui reste** : $3\,507 - 3\,500 = 7$ : ce sont $7$ unités ; le chiffre des dizaines est $0$.
3. **Vérifier** : $35$ centaines et $7$ dizaines font $3\,500 + 70 = 3\,570$, pas $3\,507$.

::: resultat
Faux : $3\,507$, c'est $35$ centaines et $7$ unités.
:::

::: attention Erreur fréquente
Lire le $7$ comme des dizaines : il est au rang des unités ; le zéro garde le rang des dizaines vide.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des sachets de dix",
        "partie": _P[3],
        "enonce": r"On range $6\,072$ perles dans des sachets de $10$ perles. Combien de sachets complets peut-on remplir ?",
        "nature": "nombre",
        "reponses": ["607"],
        "acceptees": ["607"],
        "refusees": ["7", "60", "608"],
        "placeholder": "nombre",
        "unite": "sachets",
        "explication": r"""1. **Un sachet, une dizaine** : on cherche le nombre de dizaines entières de $6\,072$ (figure).
2. **Cacher le dernier chiffre** : il reste $607$ ; on remplit $607$ sachets et il reste $2$ perles.
3. **Vérifier** : $607 \times 10 + 2 = 6\,072$ ; le reste, $2$, est plus petit que $10$.

::: resultat
On remplit $607$ sachets complets ; il reste $2$ perles.
:::

::: attention Erreur fréquente
Répondre $7$, le chiffre des dizaines : les milliers et les centaines contiennent aussi des dizaines.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Échanger et regrouper",
        "intro": "Échanger dix groupes contre un groupe plus grand, ouvrir un groupe, regrouper une collection mélangée.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Décompositions et groupes entiers",
        "intro": "Décomposer un nombre de plusieurs façons, compter les groupes entiers, choisir un nombre de lots.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
