# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer deux quantités » (CE1, notion 384).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (deux barres alignées à gauche, la grande en haut ; l'écart en pointillés au bout de la
petite barre ; au corrigé, la quantité cherchée en vert et le calcul).
Vérifications : verif_quiz.py (barres relues : grande = petite + écart ; quantité cherchée recalculée ; opération
choisie retrouvée ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Deux barres pour comparer",
    "Calculer l’écart",
    "« De plus » : chercher la grande quantité",
    "« De moins » : chercher la petite quantité",
    "Autant",
    "Vérifier et faire varier",
]

_CHAPITRE = {
    "notion": 384,
    "titre": "Comparer deux quantités",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : deux barres, l'écart, « de plus »
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Qui en a le plus ?",
        "partie": _P[0],
        "enonce": r"Nina a $84$ billes, Paul en a $69$. Qui a le plus de billes ?",
        "figure": "a1_enonce",
        "choix": [r"Nina", r"Paul", r"Ils en ont autant.", r"On ne peut pas savoir."],
        "bonne": 0,
        "explication": r"""1. **Deux barres** : on aligne les deux barres à gauche (figure).
2. **Regarder** : la barre de Nina dépasse : Nina a plus de billes.
3. **L'écart** : ce qui dépasse, c'est $84 - 69 = 15$ billes.

::: resultat
Nina : elle a $15$ billes de plus que Paul.
:::

::: attention Erreur fréquente
Regarder le premier chiffre seulement sans aligner : on compare $84$ et $69$ en entier, $8$ dizaines contre $6$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'écart",
        "partie": _P[1],
        "enonce": r"Lou a $92$ cartes, Rémi en a $57$. L'écart entre eux est de $35$ cartes.",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **L'écart** : c'est la partie de la grande barre qui dépasse (figure).
2. **Calculer** : on enlève la petite quantité à la grande : $92 - 57 = 35$.
3. **Vérifier** : $57 + 35 = 92$.

::: resultat
Vrai : l'écart est de $35$ cartes.
:::

::: attention Erreur fréquente
Ajouter les deux quantités ($92 + 57$) : l'écart est ce qui dépasse, on soustrait.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre écarts",
        "partie": _P[1],
        "enonce": r"Associer chaque paire de nombres à son écart.",
        "figure": "a3_enonce",
        "gauche": [r"$48$ et $31$", r"$62$ et $40$", r"$81$ et $67$", r"$100$ et $71$"],
        "droite": [r"$17$", r"$22$", r"$14$", r"$29$"],
        "explication": r"""1. **L'écart** : grande quantité moins petite quantité (figure).
2. **Calculer** : $48 - 31 = 17$ ; $62 - 40 = 22$ ; $81 - 67 = 14$ ; $100 - 71 = 29$.
3. **Vérifier** : $31 + 17 = 48$ ; $40 + 22 = 62$ ; $67 + 14 = 81$ ; $71 + 29 = 100$.

::: resultat
$48$ et $31$ : $17$ ; $62$ et $40$ : $22$ ; $81$ et $67$ : $14$ ; $100$ et $71$ : $29$.
:::

::: attention Erreur fréquente
Soustraire chiffre par chiffre sans échange ($81 - 67$ donne alors $26$) : on vérifie avec l'addition.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "« De plus »",
        "partie": _P[2],
        "enonce": r"Inès a $37$ perles. Chloé en a $18$ de plus. Chloé a $19$ perles.",
        "figure": "a4_enonce",
        "reponse": False,
        "explication": r"""1. **Dessiner** : Chloé a plus de perles : sa barre est en haut, elle dépasse de $18$ (figure).
2. **Chercher la grande quantité** : on ajoute l'écart à la petite : $37 + 18$.
3. **Calculer** : $37 + 18 = 55$.

::: resultat
Faux : Chloé a $55$ perles.
:::

::: attention Erreur fréquente
Soustraire ($37 - 18 = 19$) : Chloé en a plus qu'Inès, on ajoute l'écart.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une comparaison",
        "partie": _P[2],
        "enonce": r"Hugo a $68$ billes. Tim en a $24$ de plus. Cocher les phrases justes.",
        "figure": "a5_enonce",
        "choix": [r"Tim a $92$ billes.", r"Tim a plus de billes que Hugo.", r"Hugo a $24$ billes de moins que Tim.",
                  r"Tim a $44$ billes.", r"L'écart entre Tim et Hugo est de $68$ billes."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Dessiner** : la barre de Tim est en haut ; elle dépasse celle de Hugo de $24$ (figure).
2. **Tim** : $68 + 24 = 92$ billes ; et « $24$ de plus » pour Tim, c'est « $24$ de moins » pour Hugo.
3. **Les autres** : $44$, c'est $68 - 24$ ; et l'écart est $24$, pas $68$.

::: resultat
Justes : Tim a $92$ billes ; Tim a plus de billes que Hugo ; Hugo a $24$ billes de moins que Tim.
:::

::: attention Erreur fréquente
Confondre l'écart et une quantité : l'écart, c'est seulement ce qui dépasse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : « de moins », autant, vérifier et faire varier
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Autant",
        "partie": _P[4],
        "enonce": r"Lily et Noa ont chacun $47$ images. L'écart entre eux est de $47$ images.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""1. **Deux barres** : elles ont la même longueur (figure).
2. **Rien ne dépasse** : il n'y a pas de partie en plus.
3. **Calculer** : $47 - 47 = 0$.

::: resultat
Faux : l'écart est $0$, ils en ont autant.
:::

::: attention Erreur fréquente
Prendre une des quantités pour l'écart : l'écart, c'est ce qui dépasse, ici rien.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "« De moins »",
        "partie": _P[3],
        "enonce": r"Léo a $82$ billes. Sacha en a $25$ de moins. Combien de billes a Sacha ?",
        "figure": "b2_enonce",
        "choix": [r"$57$", r"$107$", r"$25$", r"$82$"],
        "bonne": 0,
        "explication": r"""1. **Dessiner** : Léo a plus ; sa barre est en haut, celle de Sacha a $25$ de moins (figure).
2. **Chercher la petite quantité** : on enlève l'écart : $82 - 25$.
3. **Calculer** : $82 - 25 = 57$.

::: resultat
Sacha a $57$ billes.
:::

::: attention Erreur fréquente
Ajouter ($82 + 25 = 107$) : Sacha en a moins que Léo.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier un écart",
        "partie": _P[5],
        "enonce": r"Mia a $93$ cartes, Malik en a $58$. J'ai trouvé un écart de $35$. Ranger les étapes pour vérifier.",
        "figure": "b3_enonce",
        "etapes": [r"Prendre la petite quantité : $58.$",
                   r"Lui ajouter l'écart : $58 + 35.$",
                   r"Calculer : $58 + 35 = 93.$",
                   r"Comparer : on retrouve la grande quantité, l'écart est juste."],
        "explication": r"""1. **La règle** : petite quantité + écart = grande quantité (figure).
2. **Calculer** : $58 + 35 = 93$.
3. **Comparer** : $93$, c'est bien le nombre de cartes de Mia.

::: resultat
Prendre $58$, lui ajouter $35$, calculer $93$, comparer : l'écart $35$ est juste.
:::

::: attention Erreur fréquente
Ajouter l'écart à la grande quantité ($93 + 35$) : c'est la petite quantité qui, avec l'écart, donne la grande.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L'écart change",
        "partie": _P[5],
        "enonce": r"Adam a $70$ billes, Lise en a $50$. Lise reçoit $5$ billes. L'écart passe de $20$ à $15$.",
        "figure": "b4_enonce",
        "reponse": True,
        "explication": r"""1. **Avant** : $70 - 50 = 20$ (figure).
2. **Après** : Lise a $50 + 5 = 55$ billes ; Adam en a toujours $70$.
3. **Le nouvel écart** : $70 - 55 = 15$ : la petite barre s'allonge, l'écart diminue de $5$.

::: resultat
Vrai : l'écart passe de $20$ à $15$.
:::

::: attention Erreur fréquente
Augmenter l'écart de $5$ ($25$) : quand la petite quantité grandit, l'écart diminue.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les mots qui trompent",
        "partie": _P[3],
        "enonce": r"Nour a $85$ timbres. Elle en a $26$ de plus que Jules. Combien Jules a-t-il de timbres ?",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["59"],
        "acceptees": ["59"],
        "refusees": ["111", "26", "85"],
        "unite": "timbres",
        "placeholder": "nombre",
        "explication": r"""1. **Dessiner** : Nour en a plus ; sa barre est en haut, celle de Jules en bas (figure).
2. **Chercher la petite quantité** : « $26$ de plus » pour Nour, c'est « $26$ de moins » pour Jules ; on enlève : $85 - 26$.
3. **Calculer** : $85 - 26 = 59$ ; vérification : $59 + 26 = 85$.

::: resultat
Jules a $59$ timbres.
:::

::: attention Erreur fréquente
Ajouter parce qu'on lit « de plus » ($85 + 26 = 111$) : c'est Nour qui en a plus, Jules en a moins.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L'écart et « de plus »",
        "intro": "Comparer avec deux barres, calculer l'écart, trouver la grande quantité quand on lit « de plus ».",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "« De moins », autant, vérifier",
        "intro": "Trouver la petite quantité, reconnaître deux quantités égales, vérifier un écart et le voir changer.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
