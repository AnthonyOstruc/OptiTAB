# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Enquêter et construire un graphique » (CE1, notion 400).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (enquêteur et élèves avec bulles, relevés en étiquettes, tableaux de marques et
d'effectifs, diagrammes en barres une case par personne avec axe gradué ; au corrigé, les comptes, les totaux, les
hauteurs lues et les écarts en vert).
Vérifications : verif_quiz.py (marques recomptées sur les relevés, effectifs et totaux recalculés, hauteurs des barres
recomptées case par case, écarts recalculés, catégorie à zéro gardée ; erreurs des élèves : deux réponses pour une
personne, lignes comptées au lieu des marques, plus grand effectif pris pour le total, hauteur prise pour l'écart).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Aucun choix de qcm ni d'associer n'est nommé A, B, C ou D (le site met déjà ces lettres sur les boutons).
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Poser une question",
    "Noter les réponses",
    "Compter : le tableau des effectifs",
    "Le diagramme en barres",
    "Lire le diagramme",
]

_CHAPITRE = {
    "notion": 400,
    "titre": "Enquêter et construire un graphique",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser une question, noter les réponses
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une bonne question",
        "partie": _P[0],
        "enonce": r"Pour une enquête dans la classe, quelle question faut-il poser à chaque élève ?",
        "figure": "u1_enonce",
        "choix": [r"Quel animal préfères-tu : chat, chien ou lapin ?", r"Quels animaux aimes-tu ?",
                  r"Qu'as-tu fait dimanche ?", r"Aimes-tu les chats, les chiens et les lapins ?"],
        "bonne": 0,
        "explication": r"""1. **Une bonne question** : la même pour tous, avec quelques choix (figure).
2. **Une seule réponse** : « Quel animal préfères-tu » demande un seul animal, parmi trois.
3. **Les autres** : « Quels animaux » ou « Aimes-tu… » permettent plusieurs réponses ; « Qu'as-tu fait » ne propose aucun choix.

::: resultat
« Quel animal préfères-tu : chat, chien ou lapin ? »
:::

::: attention Erreur fréquente
Poser une question où l'on peut répondre plusieurs choses : on ne peut plus compter une réponse par élève.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une seule réponse",
        "partie": _P[0],
        "enonce": r"Un élève répond « chat et chien ». On compte ses deux réponses.",
        "figure": "u2_enonce",
        "reponse": False,
        "explication": r"""1. **Deux réponses** : l'élève donne deux animaux (figure).
2. **Lui demander de choisir** : chaque personne ne donne qu'une seule réponse.
3. **Le total** : avec deux marques pour un élève, il y aurait plus de réponses que d'élèves interrogés.

::: resultat
Faux : on lui demande de choisir un seul animal.
:::

::: attention Erreur fréquente
Compter les deux réponses : le total ne correspond plus au nombre d'élèves.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Du relevé aux marques",
        "partie": _P[1],
        "enonce": r"Voici le relevé : une étiquette par élève. Associer chaque animal à son nombre de marques.",
        "figure": "u3_enonce",
        "gauche": [r"chat", r"chien", r"lapin", r"poisson"],
        "droite": [r"$4$ marques", r"$3$ marques", r"$1$ marque", r"$2$ marques"],
        "explication": r"""1. **Le relevé** : $10$ étiquettes, une par élève (figure).
2. **Les marques** : pour chaque étiquette, une marque dans la ligne de l'animal.
3. **Compter** : chat $4$, chien $3$, poisson $2$, lapin $1$ ; $4 + 3 + 2 + 1 = 10$, comme les étiquettes.

::: resultat
Chat : $4$ ; chien : $3$ ; lapin : $1$ ; poisson : $2$.
:::

::: attention Erreur fréquente
Oublier ou compter deux fois une étiquette : je barre chaque étiquette dès que sa marque est tracée.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une marque par réponse",
        "partie": _P[1],
        "enonce": r"Dans ce tableau de marques, il y a $9$ réponses en tout.",
        "figure": "u4_enonce",
        "reponse": True,
        "explication": r"""1. **Une marque = une réponse** : chaque trait est la réponse d'une personne (figure).
2. **Compter chaque ligne** : été $4$, hiver $2$, automne $3$.
3. **Le total** : $4 + 2 + 3 = 9$ marques, donc $9$ réponses.

::: resultat
Vrai : il y a $9$ réponses.
:::

::: attention Erreur fréquente
Compter les lignes du tableau au lieu des marques : $3$ lignes, mais $9$ réponses.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire des marques",
        "partie": _P[1],
        "enonce": r"Voici les marques d'une enquête sur le goûter préféré. Cocher les phrases justes.",
        "figure": "u5_enonce",
        "choix": [r"Le gâteau a $7$ marques.", r"$15$ élèves ont répondu.", r"Personne n'a choisi le fromage.",
                  r"Le yaourt a plus de marques que le gâteau.", r"Il faut effacer la ligne du fromage."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Compter les marques** : yaourt $5$, gâteau $7$, compote $3$, fromage $0$ (figure).
2. **Le total** : $5 + 7 + 3 + 0 = 15$ élèves ont répondu.
3. **La ligne vide** : personne n'a choisi le fromage, on garde sa ligne avec $0$ ; et le yaourt a moins de marques que le gâteau.

::: resultat
Justes : Le gâteau a $7$ marques ; $15$ élèves ont répondu ; Personne n'a choisi le fromage.
:::

::: attention Erreur fréquente
Effacer un choix sans réponse : il fait partie de l'enquête, son effectif est $0$.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : effectifs, diagramme en barres, lire
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le total des effectifs",
        "partie": _P[2],
        "enonce": r"D'après ce tableau des effectifs, $22$ enfants ont répondu à l'enquête.",
        "figure": "v1_enonce",
        "reponse": True,
        "explication": r"""1. **Les effectifs** : natation $6$, judo $4$, danse $7$, foot $5$ (figure).
2. **Additionner** : $6 + 4 + 7 + 5 = 22$.
3. **Conclure** : chaque enfant a donné une réponse, donc $22$ enfants ont répondu.

::: resultat
Vrai : $22$ enfants ont répondu.
:::

::: attention Erreur fréquente
Prendre le plus grand effectif, $7$, pour le nombre d'enfants : il faut additionner tous les effectifs.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une hauteur",
        "partie": _P[3],
        "enonce": r"Sur ce diagramme des jeux préférés, combien d'enfants ont choisi le cache-cache ?",
        "figure": "v2_enonce",
        "choix": [r"$4$", r"$5$", r"$3$", r"$8$"],
        "bonne": 0,
        "explication": r"""1. **La barre du cache-cache** : je suis le haut de la barre jusqu'à l'axe gradué (figure).
2. **Lire la graduation** : le haut de la barre est au niveau du $4$.
3. **Vérifier** : la barre a $4$ cases, une case par enfant.

::: resultat
$4$ enfants ont choisi le cache-cache.
:::

::: attention Erreur fréquente
Compter les traits de la graduation en partant du $0$ : on trouve un enfant de trop.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des réponses aux barres",
        "partie": _P[3],
        "enonce": r"Ranger les étapes pour passer des réponses au diagramme en barres.",
        "figure": "v3_enonce",
        "etapes": [r"Tracer une marque par réponse dans la ligne du bon choix.",
                   r"Compter les marques de chaque ligne pour écrire les effectifs.",
                   r"Colorier, pour chaque choix, autant de cases que son effectif.",
                   r"Vérifier que le diagramme a autant de cases que le total du tableau."],
        "explication": r"""1. **Noter** : d'abord les marques, une par réponse (figure).
2. **Compter puis dessiner** : les marques donnent les effectifs ; chaque effectif donne la hauteur d'une barre.
3. **Contrôler** : à la fin, le nombre de cases coloriées doit être égal au total.

::: resultat
Les marques, les effectifs, les barres, puis le contrôle du total.
:::

::: attention Erreur fréquente
Colorier les barres directement depuis le relevé : on risque d'oublier une réponse ; on passe par les marques et le tableau.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'écart",
        "partie": _P[4],
        "enonce": r"Sur ce diagramme, la guitare a $5$ réponses de plus que le piano.",
        "figure": "v4_enonce",
        "reponse": False,
        "explication": r"""1. **Lire les hauteurs** : guitare $8$, piano $5$ (figure).
2. **L'écart** : $8 - 5 = 3$.
3. **Conclure** : la guitare a $3$ réponses de plus que le piano, pas $5$.

::: resultat
Faux : l'écart est de $3$ réponses.
:::

::: attention Erreur fréquente
Prendre la hauteur du piano, $5$, pour l'écart : l'écart se calcule par une soustraction.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le total sur le diagramme",
        "partie": _P[4],
        "enonce": r"Sur ce diagramme des boissons préférées, combien d'enfants ont répondu à l'enquête ?",
        "figure": "v5_enonce",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20"],
        "refusees": ["9", "4", "3"],
        "unite": "enfants",
        "placeholder": "nombre",
        "explication": r"""1. **Lire chaque barre** : lait $7$, jus $9$, chocolat $4$ ; l'eau n'a pas de barre, son effectif est $0$ (figure).
2. **Additionner** : $7 + 9 + 4 + 0 = 20$.
3. **Conclure** : $20$ enfants ont répondu, une case par enfant.

::: resultat
$20$ enfants ont répondu.
:::

::: attention Erreur fréquente
Répondre $9$ : c'est la barre la plus haute, pas le total.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser la question, noter les réponses",
        "intro": "La même question pour tous, une seule réponse chacun ; une marque par réponse.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Effectifs et diagramme en barres",
        "intro": "Compter les effectifs et le total, une case par personne, lire une hauteur et un écart.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
