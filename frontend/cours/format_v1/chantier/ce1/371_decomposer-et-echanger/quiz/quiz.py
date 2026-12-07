# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décomposer et échanger » (CE1, notion 371).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (plaques, barres et petits cubes en perspective ; échanges entourés en vert ; tableaux
centaines, dizaines, unités).
Vérifications : verif_quiz.py (pièces recomptées dans le code des figures ; échanges refaits par un rangement
automatique ; nombre de dizaines recalculé ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Décomposer un nombre",
    "10 unités = 1 dizaine",
    "10 dizaines = 1 centaine",
    "Défaire un groupe",
    "Le chiffre ou le nombre de groupes",
    "Ranger une collection",
]

_CHAPITRE = {
    "notion": 371,
    "titre": "Décomposer et échanger",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : décomposer, échanger
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Décomposer",
        "partie": _P[0],
        "enonce": r"Quelle addition décompose $629$ ?",
        "figure": "e1_enonce",
        "choix": [r"$600 + 20 + 9$", r"$6 + 2 + 9$", r"$600 + 200 + 9$", r"$60 + 20 + 9$"],
        "bonne": 0,
        "explication": r"""1. **Les chiffres** : $6$ centaines, $2$ dizaines, $9$ unités (figure).
2. **Les valeurs** : $6$ centaines, c'est $600$ ; $2$ dizaines, c'est $20$ ; $9$ unités, c'est $9$.
3. **L'addition** : $600 + 20 + 9 = 629$.

::: resultat
$600 + 20 + 9$.
:::

::: attention Erreur fréquente
Additionner les chiffres, $6 + 2 + 9$ : chaque chiffre vaut selon sa place.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dix cubes, une barre",
        "partie": _P[1],
        "enonce": r"Les collections K et L ont le même nombre de petits cubes.",
        "figure": "e2_enonce",
        "reponse": True,
        "explication": r"""1. **K** : $16$ petits cubes ; on en entoure $10$ (figure).
2. **Échanger** : $10$ cubes, c'est $1$ barre ; il reste $6$ cubes.
3. **L** : $1$ barre et $6$ cubes, comme K après l'échange : $10 + 6 = 16$.

::: resultat
Vrai : les deux collections ont $16$ cubes.
:::

::: attention Erreur fréquente
Compter la barre comme $1$ cube : une barre vaut $10$ cubes.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Faire des dizaines",
        "partie": _P[1],
        "enonce": r"On échange $10$ unités contre $1$ dizaine. Associer chaque nombre d'unités à ce que l'on obtient.",
        "figure": "e3_enonce",
        "gauche": [r"$14$ unités", r"$41$ unités", r"$30$ unités", r"$19$ unités"],
        "droite": [r"$1$ dizaine et $4$ unités", r"$4$ dizaines et $1$ unité", r"$3$ dizaines et $0$ unité", r"$1$ dizaine et $9$ unités"],
        "explication": r"""1. **Faire des paquets de 10** : chaque paquet de $10$ unités devient $1$ dizaine (figure).
2. **$14$ et $41$** : $14 = 10 + 4$, $1$ dizaine et $4$ unités ; $41 = 40 + 1$, $4$ dizaines et $1$ unité.
3. **$30$ et $19$** : $30$, c'est $3$ dizaines tout juste ; $19 = 10 + 9$, $1$ dizaine et $9$ unités.

::: resultat
$14$ : $1$ dizaine et $4$ unités ; $41$ : $4$ dizaines et $1$ unité ; $30$ : $3$ dizaines et $0$ unité ; $19$ : $1$ dizaine et $9$ unités.
:::

::: attention Erreur fréquente
Confondre $14$ et $41$ : dans $41$, on fait $4$ paquets de $10$, pas un seul.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Trop de barres",
        "partie": _P[2],
        "enonce": r"Ce matériel fait $213$ petits cubes.",
        "figure": "e4_enonce",
        "reponse": False,
        "explication": r"""1. **Trop de barres** : il y a $13$ barres ; on en échange $10$ contre $1$ plaque (figure).
2. **Après l'échange** : $3$ plaques et $3$ barres.
3. **Le nombre** : $300 + 30 = 330$.

::: resultat
Faux : ce matériel fait $330$ petits cubes.
:::

::: attention Erreur fréquente
Recopier $2$ puis $13$ : il faut d'abord échanger $10$ barres contre $1$ plaque.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Échanger des barres",
        "partie": _P[2],
        "enonce": r"Voici $3$ plaques et $14$ barres. Cocher les phrases justes.",
        "figure": "e5_enonce",
        "choix": [r"On peut échanger $10$ barres contre $1$ plaque.", r"Après l'échange, il y a $4$ plaques et $4$ barres.",
                  r"Ce matériel fait $314$ cubes.", r"Ce matériel fait $440$ cubes.", r"Après l'échange, il y a $13$ plaques."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'échange** : $14$ barres, c'est $10$ barres et $4$ barres ; les $10$ barres font $1$ plaque (figure).
2. **Après l'échange** : $3 + 1 = 4$ plaques, et il reste $4$ barres.
3. **Le nombre** : $400 + 40 = 440$ cubes.

::: resultat
Justes : on peut échanger $10$ barres contre $1$ plaque ; après l'échange, $4$ plaques et $4$ barres ; $440$ cubes.
:::

::: attention Erreur fréquente
Recopier $3$ et $14$ pour écrire $314$ : on échange d'abord.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : défaire, compter les groupes, ranger
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ouvrir des plaques",
        "partie": _P[3],
        "enonce": r"Ces $3$ plaques, c'est $30$ barres.",
        "figure": "f1_enonce",
        "reponse": True,
        "explication": r"""1. **Une plaque** : on l'ouvre, elle donne $10$ barres (figure).
2. **Trois plaques** : $10 + 10 + 10 = 30$ barres.
3. **Le total** : $3$ centaines, c'est $30$ dizaines ; le nombre de cubes ne change pas.

::: resultat
Vrai : $3$ plaques, c'est $30$ barres.
:::

::: attention Erreur fréquente
Penser qu'une plaque donne $1$ barre : une plaque, c'est $10$ barres.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le nombre de dizaines",
        "partie": _P[4],
        "enonce": r"Dans $753$, combien y a-t-il de dizaines en tout ?",
        "figure": "f2_enonce",
        "choix": [r"$75$ dizaines", r"$5$ dizaines", r"$7$ dizaines", r"$53$ dizaines"],
        "bonne": 0,
        "explication": r"""1. **Dans les centaines** : $7$ centaines, c'est $70$ dizaines (figure).
2. **Le chiffre des dizaines** : $5$ dizaines de plus.
3. **En tout** : $70 + 5 = 75$ dizaines.

::: resultat
$75$ dizaines.
:::

::: attention Erreur fréquente
Répondre $5$ : c'est le chiffre des dizaines, pas le nombre de dizaines en tout.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger une collection",
        "partie": _P[5],
        "enonce": r"On range ce matériel : moins de $10$ pièces dans chaque rang. Ranger les étapes dans l'ordre.",
        "figure": "f3_enonce",
        "etapes": [r"Échanger $10$ cubes contre $1$ barre : il reste $3$ cubes.",
                   r"Compter les barres : $11 + 1 = 12$ barres.",
                   r"Échanger $10$ barres contre $1$ plaque : il reste $2$ barres.",
                   r"Écrire le nombre : $5$ plaques, $2$ barres et $3$ cubes, soit $523.$"],
        "explication": r"""1. **Les cubes** : $13$ cubes, c'est $1$ barre et $3$ cubes (figure).
2. **Les barres** : $11 + 1 = 12$ barres, c'est $1$ plaque et $2$ barres.
3. **Le nombre** : $4 + 1 = 5$ plaques, $2$ barres, $3$ cubes : $523$.

::: resultat
Échanger les cubes, compter les barres, échanger les barres, puis écrire $523$.
:::

::: attention Erreur fréquente
Échanger les barres avant les cubes : on oublie alors la barre faite avec les cubes.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Sans plaque",
        "partie": _P[3],
        "enonce": r"Lucas n'a plus de plaque. Pour faire $260$, il prend $6$ barres.",
        "figure": "f4_enonce",
        "reponse": False,
        "explication": r"""1. **Les centaines** : $260$, c'est $2$ centaines et $6$ dizaines (figure).
2. **Ouvrir** : sans plaque, $2$ centaines deviennent $20$ barres.
3. **En tout** : $20 + 6 = 26$ barres.

::: resultat
Faux : il faut $26$ barres.
:::

::: attention Erreur fréquente
Prendre seulement le chiffre des dizaines : $6$ barres ne font que $60$ cubes.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux échanges",
        "partie": _P[5],
        "enonce": r"On range ces $5$ plaques, $9$ barres et $12$ cubes. Quel nombre écrit-on ?",
        "figure": "f5_enonce",
        "nature": "nombre",
        "reponses": ["602"],
        "acceptees": ["602"],
        "refusees": ["5912", "62"],
        "placeholder": "nombre",
        "explication": r"""1. **Les cubes** : $12$ cubes, c'est $1$ barre et $2$ cubes (figure).
2. **Les barres** : $9 + 1 = 10$ barres, c'est $1$ plaque et $0$ barre.
3. **Le nombre** : $5 + 1 = 6$ plaques, $0$ barre, $2$ cubes : $602$.

::: resultat
$602$.
:::

::: attention Erreur fréquente
Oublier le zéro et écrire $62$, ou recopier $5$, $9$ et $12$ sans ranger.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Décomposer et échanger",
        "intro": "Décomposer un nombre ; échanger 10 unités contre 1 dizaine et 10 dizaines contre 1 centaine.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Ouvrir, compter et ranger",
        "intro": "Ouvrir une centaine, compter toutes les dizaines d'un nombre, ranger une collection.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
