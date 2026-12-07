# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire les heures et les quarts d'heure » (CE1, notion 393).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (cadrans à aiguilles : petite courte et épaisse, grande longue et fine ; soleil ou lune
pour le moment de la journée ; écran d'horloge numérique ; au corrigé, les minutes écoulées en vert).
Vérifications : verif_quiz.py (aiguilles relues sur le dessin et comparées à l'heure voulue ; quarts d'heure,
« moins le quart » et heures sur 24 heures recalculés ; erreurs des élèves retrouvées : aiguilles inversées, 3 lu
pour 3 minutes, petite aiguille laissée sur un nombre, 12 oublié l'après-midi).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Les deux aiguilles",
    "Quart, demie, trois quarts",
    "Moins le quart",
    "Matin, après-midi, soir",
    "Dessiner une heure",
]

_CHAPITRE = {
    "notion": 393,
    "titre": "Lire les heures et les quarts d’heure",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : les deux aiguilles, quart, demie, trois quarts
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une heure pile",
        "partie": _P[0],
        "enonce": r"Quelle heure indique l'horloge ?",
        "figure": "g1_enonce",
        "choix": [r"$9$ h", r"$12$ h $45$", r"$12$ h", r"$9$ h $12$"],
        "bonne": 0,
        "explication": r"""1. **La petite aiguille d'abord** : la courte montre les heures ; elle est sur le $9$ (figure).
2. **La grande aiguille** : la longue montre les minutes ; elle est sur le $12$.
3. **Grande sur le $12$** : c'est une heure pile.

::: resultat
Il est $9$ h.
:::

::: attention Erreur fréquente
Inverser les aiguilles : on lirait $12$ h $45$. La plus longue donne les minutes.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Heure pile",
        "partie": _P[0],
        "enonce": r"La grande aiguille est sur le $12$ : il est $3$ h pile.",
        "figure": "g2_enonce",
        "reponse": True,
        "explication": r"""1. **La grande aiguille** est sur le $12$ : aucune minute après l'heure (figure).
2. **La petite aiguille** est sur le $3$ : l'heure est $3$.
3. **Lire** : $3$ heures pile.

::: resultat
Vrai : il est $3$ h pile.
:::

::: attention Erreur fréquente
Lire $12$ h en partant de la grande aiguille : on lit toujours la petite d'abord.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quart, demie, trois quarts",
        "partie": _P[1],
        "enonce": r"Associer chaque horloge à l'heure qu'elle indique.",
        "figure": "g3_enonce",
        "gauche": [r"Horloge E", r"Horloge F", r"Horloge G", r"Horloge H"],
        "droite": [r"$4$ h et quart", r"$4$ h et demie", r"$5$ h moins le quart", r"$4$ h pile"],
        "explication": r"""1. **La grande aiguille** : sur le $3$, $15$ minutes ; sur le $6$, $30$ minutes ; sur le $9$, $45$ minutes ; sur le $12$, heure pile (figure).
2. **La petite aiguille** : elle a passé le $4$ sur E, F et G ; elle est sur le $4$ pour H.
3. **Dire l'heure** : $15$ minutes, et quart ; $30$ minutes, et demie ; $45$ minutes, moins le quart de l'heure suivante.

::: resultat
E : $4$ h et quart ; F : $4$ h et demie ; G : $5$ h moins le quart ; H : $4$ h pile.
:::

::: attention Erreur fréquente
Dire « $4$ h moins le quart » pour G : à $45$ minutes, il manque un quart d'heure pour arriver à $5$ h.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Compter de 5 en 5",
        "partie": _P[1],
        "enonce": r"La grande aiguille est sur le $4$ : il est $1$ h $04$.",
        "figure": "g4_enonce",
        "reponse": False,
        "explication": r"""1. **Compter de $5$ en $5$ depuis le $12$** : $5$, $10$, $15$, $20$ (figure).
2. **La grande aiguille sur le $4$** : $20$ minutes.
3. **La petite aiguille** a passé le $1$ : il est $1$ h $20$.

::: resultat
Faux : il est $1$ h $20$.
:::

::: attention Erreur fréquente
Lire le nombre du cadran comme des minutes : sur le $4$, la grande aiguille indique $20$ minutes.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Et demie",
        "partie": _P[1],
        "enonce": r"Voici l'horloge de la cantine, le matin. Cocher les phrases justes.",
        "figure": "g5_enonce",
        "choix": [r"Il est $10$ h et demie.", r"La grande aiguille est sur le $6$.",
                  r"La petite aiguille est au milieu entre le $10$ et le $11$.", r"La petite aiguille est exactement sur le $10$.",
                  r"Il est $6$ h $50$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La grande aiguille** est sur le $6$ : $30$ minutes, une demi-heure (figure).
2. **La petite aiguille** a avancé : elle est au milieu entre le $10$ et le $11$.
3. **Les autres** : la petite n'est plus sur le $10$ ; et $6$ h $50$ inverse les aiguilles.

::: resultat
Justes : Il est $10$ h et demie ; La grande aiguille est sur le $6$ ; La petite aiguille est au milieu entre le $10$ et le $11$.
:::

::: attention Erreur fréquente
Croire que la petite aiguille reste sur le $10$ : elle avance pendant que la grande tourne.
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : moins le quart, matin et soir, dessiner une heure
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Moins le quart",
        "partie": _P[2],
        "enonce": r"Il est $8$ h moins le quart.",
        "figure": "h1_enonce",
        "reponse": True,
        "explication": r"""1. **La grande aiguille** est sur le $9$ : $45$ minutes (figure).
2. **La petite aiguille** est presque sur le $8$ : il est $7$ h $45$.
3. **Ce qui manque** : $15$ minutes, un quart d'heure, pour arriver à $8$ h.

::: resultat
Vrai : $7$ h $45$, c'est $8$ h moins le quart.
:::

::: attention Erreur fréquente
Dire « $7$ h moins le quart » : on nomme l'heure qui arrive, pas celle qui est passée.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'heure du soir",
        "partie": _P[3],
        "enonce": r"Il est $9$ h du soir. Comment écrire cette heure sur $24$ heures ?",
        "figure": "h2_enonce",
        "choix": [r"$21$ h", r"$9$ h", r"$19$ h", r"$3$ h"],
        "bonne": 0,
        "explication": r"""1. **Le soir** : on est après midi (figure).
2. **Ajouter $12$ aux heures** : $9 + 12 = 21$.
3. **Les minutes ne changent pas** : il n'y en a pas ici.

::: resultat
$9$ h du soir, c'est $21$ h.
:::

::: attention Erreur fréquente
Garder $9$ h : sur $24$ heures, $9$ h, c'est le matin.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Dessiner une heure",
        "partie": _P[4],
        "enonce": r"Ranger les étapes pour dessiner $2$ h $30$ sur un cadran.",
        "figure": "h3_enonce",
        "etapes": [r"Lire les minutes : $30$ minutes, une demi-heure.",
                   r"Placer la grande aiguille sur le $6$ du cadran.",
                   r"Placer la petite aiguille au milieu, entre le $2$ et le $3$ du cadran.",
                   r"Relire le dessin : $2$ h et demie."],
        "explication": r"""1. **Les minutes d'abord** : $30$ minutes, la grande aiguille va sur le $6$ (figure).
2. **Puis la petite aiguille** : l'heure $2$ a commencé, elle est au milieu entre le $2$ et le $3$.
3. **Relire** : $2$ h et demie.

::: resultat
Lire les minutes, placer la grande, placer la petite, relire : $2$ h $30$.
:::

::: attention Erreur fréquente
Laisser la petite aiguille sur le $2$ : à la demie, elle est au milieu.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Sur 24 heures",
        "partie": _P[3],
        "enonce": r"L'horloge numérique affiche « 15:00 » : il est $5$ h de l'après-midi.",
        "figure": "h4_enonce",
        "reponse": False,
        "explication": r"""1. **L'après-midi** : on a ajouté $12$ aux heures (figure).
2. **Enlever $12$** : $15 - 12 = 3$.
3. **Vérifier sur le cadran** (figure) : petite aiguille sur le $3$, grande sur le $12$.

::: resultat
Faux : il est $3$ h de l'après-midi.
:::

::: attention Erreur fréquente
Lire seulement le $5$ de $15$ : $15$ h, c'est $3$ h de l'après-midi.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Moins le quart, l'après-midi",
        "partie": _P[3],
        "enonce": r"Il est $4$ h moins le quart de l'après-midi. Combien d'heures affiche l'horloge numérique, avant les minutes ?",
        "figure": "h5_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["16", "4", "3"],
        "unite": "h",
        "placeholder": "nombre",
        "explication": r"""1. **Moins le quart** : $4$ h moins le quart, c'est $3$ h $45$ (figure).
2. **L'après-midi** : on ajoute $12$ aux heures, $3 + 12 = 15$.
3. **Écrire** : l'horloge affiche « 15:45 ».

::: resultat
L'horloge affiche $15$ heures et $45$ minutes.
:::

::: attention Erreur fréquente
Répondre $16$ : $4$ h moins le quart, ce n'est pas encore $4$ h ; l'heure commencée est $3$ h.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les aiguilles et les quarts d'heure",
        "intro": "La petite pour les heures, la grande pour les minutes ; et quart, et demie, moins le quart.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Moins le quart, sur 24 heures, dessiner",
        "intro": "Nommer l'heure qui arrive, écrire l'heure de l'après-midi et du soir, placer la grande puis la petite aiguille.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
