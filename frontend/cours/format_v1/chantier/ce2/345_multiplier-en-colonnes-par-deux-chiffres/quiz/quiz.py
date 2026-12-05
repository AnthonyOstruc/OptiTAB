# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier en colonnes par deux chiffres » (CE2, notion 345).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (multiplications posées par deux chiffres : ligne des unités, ligne des dizaines avec
son 0 en vert, somme ; arbre des deux produits ; tableau des lignes des dizaines ; encadrement sur une droite).
Vérifications : verif_quiz.py (chaque ligne refaite, chaque somme refaite, encadrements recalculés ; pièges recalculés :
le chiffre des dizaines pris pour des unités, 0 oublié, une seule ligne, bornes non multipliées).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Deux parties pour un même total",
    "La ligne des unités",
    "La ligne des dizaines",
    "Additionner les deux lignes",
    "Choisir et vérifier",
    "Dans les problèmes",
]

_CHAPITRE = {
    "notion": 345,
    "titre": "Multiplier en colonnes par deux chiffres",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : les deux lignes
    {
        "id": "y1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux produits à réunir",
        "partie": _P[0],
        "enonce": r"Pour calculer $143 \times 12$, quels produits réunit-on ?",
        "choix": [r"$(143 \times 2) + (143 \times 10)$", r"$(143 \times 1) + (143 \times 2)$", r"$(143 \times 2) + 10$", r"$(143 + 2) \times 10$"],
        "bonne": 0,
        "explication": r"""1. **Couper le petit facteur** : $12 = 10 + 2$ ; $12$ groupes de $143$, ce sont $10$ groupes et $2$ groupes (figure).
2. **Les deux produits** : $143 \times 2 = 286$ et $143 \times 10 = 1\,430$.
3. **Réunir** : $286 + 1\,430 = 1\,716$, donc $143 \times 12 = 1\,716$.

::: resultat
On réunit $(143 \times 2) + (143 \times 10)$ : $143 \times 12 = 1\,716$.
:::

::: attention Erreur fréquente
Lire le $1$ de $12$ comme $1$ unité : il vaut $1$ dizaine, donc on calcule $143 \times 10$, pas $143 \times 1$.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La ligne des unités",
        "partie": _P[1],
        "enonce": r"Dans $312 \times 23$ posée, la ligne des unités est $312 \times 3 = 936$.",
        "reponse": True,
        "explication": r"""1. **Le chiffre des unités de $23$** : c'est $3$ ; la ligne des unités est $312 \times 3$ (figure).
2. **Calculer comme avec un chiffre** : $2 \times 3 = 6$ ; $1 \times 3 = 3$ ; $3 \times 3 = 9$ ; on obtient $936$.
3. **La suite** : la ligne des dizaines vaut $312 \times 20 = 6\,240$, puis $936 + 6\,240 = 7\,176$.

::: resultat
Vrai : la ligne des unités est $312 \times 3 = 936$.
:::

::: attention Erreur fréquente
Commencer par le $2$ de $23$ : la ligne des unités utilise le chiffre des unités, $3$.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La ligne des dizaines",
        "partie": _P[2],
        "enonce": r"Associer chaque multiplication posée à sa ligne des dizaines.",
        "gauche": [r"$13 \times 23$", r"$13 \times 32$", r"$31 \times 32$", r"$31 \times 23$"],
        "droite": [r"$260$", r"$390$", r"$930$", r"$620$"],
        "explication": r"""1. **Le chiffre des dizaines** : dans $23$, le $2$ vaut $20$ ; dans $32$, le $3$ vaut $30$ (figure).
2. **Multiplier par ces dizaines** : $13 \times 20 = 260$ ; $13 \times 30 = 390$ ; $31 \times 30 = 930$ ; $31 \times 20 = 620$.
3. **Contrôler** : chaque ligne des dizaines se termine par un $0$ aux unités.

::: resultat
$13 \times 23$ : $260$ ; $13 \times 32$ : $390$ ; $31 \times 32$ : $930$ ; $31 \times 23$ : $620$.
:::

::: attention Erreur fréquente
Confondre les deux chiffres du petit facteur : dans $32$, la ligne des dizaines utilise le $3$, pas le $2$.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le chiffre des dizaines vaut des dizaines",
        "partie": _P[2],
        "enonce": r"Pour $32 \times 14$, Inès écrit $32$ comme ligne des dizaines. Elle a raison.",
        "reponse": False,
        "explication": r"""1. **Le $1$ de $14$** : il vaut $1$ dizaine, c'est-à-dire $10$ (figure).
2. **La ligne des dizaines** : $32 \times 10 = 320$ ; on écrit un $0$ aux unités, puis les chiffres avancent d'un rang.
3. **Finir** : ligne des unités $32 \times 4 = 128$ ; $128 + 320 = 448$.

::: resultat
Faux : la ligne des dizaines vaut $320$, et $32 \times 14 = 448$.
:::

::: attention Erreur fréquente
Oublier le $0$ de la ligne des dizaines : on écrit $32$ au lieu de $320$, un nombre dix fois trop petit.
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux lignes, deux séries de retenues",
        "partie": _P[2],
        "enonce": r"On pose $127 \times 35$. Cocher les affirmations justes.",
        "choix": [r"La ligne des unités vaut $635$.",
                  r"La ligne des dizaines vaut $127 \times 30 = 3\,810$.",
                  r"Pour la ligne des dizaines, on repart sans les retenues de la ligne des unités.",
                  r"La ligne des dizaines vaut $381$.",
                  r"Le produit vaut $1\,016$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Ligne des unités** : $127 \times 5$ : $7 \times 5 = 35$, on retient $3$ ; $2 \times 5 + 3 = 13$, on retient $1$ ; $1 \times 5 + 1 = 6$ ; on obtient $635$ (figure).
2. **Ligne des dizaines** : on repart de zéro pour les retenues ; $127 \times 3 = 381$, avec le $0$ : $127 \times 30 = 3\,810$.
3. **Additionner** : $635 + 3\,810 = 4\,445$.

::: resultat
Justes : la ligne des unités vaut $635$ ; la ligne des dizaines vaut $127 \times 30 = 3\,810$ ; on repart sans les retenues de la ligne des unités.
:::

::: attention Erreur fréquente
Oublier le $0$ de la ligne des dizaines : on écrit $381$ et on trouve $635 + 381 = 1\,016$ au lieu de $4\,445$.
:::""",
        "figure_corrige": "y5_corrige",
    },
    # ================================================================ quiz 2 : additionner, vérifier, résoudre
    {
        "id": "z1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Additionner les deux lignes",
        "partie": _P[3],
        "enonce": r"$23 \times 21 = 23 + 460 = 483$.",
        "reponse": True,
        "explication": r"""1. **Ligne des unités** : $23 \times 1 = 23$ (figure).
2. **Ligne des dizaines** : $23 \times 20 = 460$, avec le $0$ aux unités.
3. **Additionner rang par rang** : $23 + 460 = 483$.

::: resultat
Vrai : $23 \times 21 = 483$.
:::

::: attention Erreur fréquente
Aligner $23$ sous les dizaines de $460$ : les deux lignes s'additionnent unités sous unités.
:::""",
        "figure_corrige": "z1_corrige",
    },
    {
        "id": "z2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Encadrer",
        "partie": _P[4],
        "enonce": r"Entre quels nombres se trouve $53 \times 18$ ?",
        "choix": [r"Entre $530$ et $1\,060$.", r"Entre $53$ et $106$.", r"Entre $1\,060$ et $1\,590$.", r"Entre $400$ et $500$."],
        "bonne": 0,
        "explication": r"""1. **Encadrer $18$** : $18$ est entre $10$ et $20$ (figure).
2. **Multiplier les bornes** : $53 \times 10 = 530$ et $53 \times 20 = 1\,060$.
3. **Conclure** : $53 \times 18$ est entre $530$ et $1\,060$ ; en effet, $53 \times 18 = 954$.

::: resultat
$53 \times 18$ est entre $530$ et $1\,060$.
:::

::: attention Erreur fréquente
Oublier que $10$ et $20$ sont des dizaines : $53 \times 1$ et $53 \times 2$ donnent des bornes dix fois trop petites.
:::""",
        "figure_corrige": "z2_corrige",
    },
    {
        "id": "z3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les étapes du calcul posé",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $203 \times 24$.",
        "etapes": [r"$203 \times 4 = 812$ : c'est la ligne des unités.",
                   r"$203 \times 20 = 4\,060$ : c'est la ligne des dizaines, avec un $0$ aux unités.",
                   r"$812 + 4\,060 = 4\,872$ en additionnant rang par rang.",
                   r"Vérifier par un encadrement : entre $4\,060$ et $6\,090$, le résultat convient."],
        "explication": r"""1. **Les deux lignes** : $203 \times 4 = 812$, puis $203 \times 20 = 4\,060$ (figure).
2. **Additionner** : $812 + 4\,060 = 4\,872$, unités sous unités.
3. **Vérifier** : $203 \times 20 = 4\,060$ et $203 \times 30 = 6\,090$ ; $4\,872$ est bien entre les deux.

::: resultat
Ligne des unités ; ligne des dizaines ; somme ; encadrement : $203 \times 24 = 4\,872$.
:::

::: attention Erreur fréquente
Vérifier avant d'avoir additionné : l'encadrement contrôle le résultat final, il vient en dernier.
:::""",
        "figure_corrige": "z3_corrige",
    },
    {
        "id": "z4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Aligner avant d'additionner",
        "partie": _P[3],
        "enonce": r"Pour $62 \times 13$, Noé additionne $186$ et $62$ et trouve $248$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Ligne des unités** : $62 \times 3 = 186$ (figure).
2. **Ligne des dizaines** : le $1$ de $13$ vaut $10$ : $62 \times 10 = 620$, pas $62$.
3. **Additionner** : $186 + 620 = 806$ ; Noé a oublié le $0$ et décalé la ligne des dizaines.

::: resultat
Faux : $62 \times 13 = 806$.
:::

::: attention Erreur fréquente
Écrire la ligne des dizaines sans son $0$ : elle se retrouve sous les unités, et le produit est beaucoup trop petit.
:::""",
        "figure_corrige": "z4_corrige",
    },
    {
        "id": "z5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des rangées de sièges",
        "partie": _P[5],
        "enonce": r"Une salle de spectacle a $24$ rangées de $37$ sièges. Combien de sièges a-t-elle ?",
        "nature": "nombre",
        "reponses": ["888"],
        "acceptees": ["888"],
        "refusees": ["222", "148"],
        "placeholder": "nombre",
        "unite": "sièges",
        "explication": r"""1. **Repérer et poser** : $24$ rangées de $37$ sièges, c'est $37 \times 24$ (figure).
2. **Les deux lignes** : $37 \times 4 = 148$ ; $37 \times 20 = 740$ ; puis $148 + 740 = 888$.
3. **Vérifier** : $37 \times 20 = 740$ et $37 \times 30 = 1\,110$ ; $888$ est bien entre les deux.

::: resultat
La salle a $888$ sièges.
:::

::: attention Erreur fréquente
Oublier le $0$ de la ligne des dizaines : $148 + 74 = 222$, moins que $20$ rangées seulement.
:::""",
        "figure_corrige": "z5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les deux lignes",
        "intro": "Couper le petit facteur en dizaines et unités, calculer la ligne des unités, puis la ligne des dizaines avec son 0.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
    {
        "titre": "Additionner, vérifier, résoudre",
        "intro": "Additionner les deux lignes rang par rang, encadrer le produit et résoudre un problème.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("z1", "z2", "z3", "z4", "z5")],
    },
]}
