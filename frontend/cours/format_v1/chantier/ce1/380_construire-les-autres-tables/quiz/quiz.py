# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Construire les autres tables » (CE1, notion 380).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (rectangles de points coupés après 5 lignes ; chaînes « fois 4, puis le double » ;
groupes de 2 dont un est retiré ; carré et rectangle de points ; droite graduée avec des bonds de 6 ; lignes de 8
points avec leurs totaux ; carré de 10 lignes de 10 points).
Vérifications : verif_quiz.py (points recomptés sur les figures ; morceaux « fois 5 + le reste » recalculés ; doubles
recalculés ; bonds recomptés ; erreurs des élèves retrouvées).
Parties = sections 1 à 7 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Fois 6 : fois 5, puis encore une fois",
    "Fois 7 : fois 5, puis encore deux fois",
    "Fois 8 : le double de fois 4",
    "Fois 9 : fois 10, moins une fois",
    "Les carrés",
    "Trouver le nombre manquant",
    "Les tables sur la ligne graduée",
]

_CHAPITRE = {
    "notion": 380,
    "titre": "Construire les autres tables",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : fois 6, fois 7, fois 8
    {
        "id": "x1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fois 6",
        "partie": _P[0],
        "enonce": r"Ce rectangle a $6$ lignes de $3$ points. Combien de points y a-t-il ?",
        "figure": "x1_enonce",
        "choix": [r"$18$", r"$15$", r"$9$", r"$21$"],
        "bonne": 0,
        "explication": r"""1. **Couper après 5 lignes** : $5$ lignes de $3$ points, c'est $5 \times 3 = 15$ (figure).
2. **Encore une ligne** : il reste $1$ ligne de $3$ points : $15 + 3 = 18$.
3. **Écrire** : $6$ lignes de $3$, c'est $6 \times 3 = 18$.

::: resultat
$18$ points.
:::

::: attention Erreur fréquente
S'arrêter à $5 \times 3 = 15$ : fois $6$, c'est fois $5$ puis encore une ligne.
:::""",
        "figure_corrige": "x1_corrige",
    },
    {
        "id": "x2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le calcul de Léo",
        "partie": _P[1],
        "enonce": r"Léo calcule $7 \times 3$ : $5 \times 3 = 15$, puis $15 + 2 = 17$. Il a raison.",
        "figure": "x2_enonce",
        "reponse": False,
        "explication": r"""1. **Couper après 5 lignes** : $7$ lignes, c'est $5$ lignes et encore $2$ lignes (figure).
2. **Les deux morceaux** : $5 \times 3 = 15$ et $2 \times 3 = 6$.
3. **Ajouter** : $15 + 6 = 21$, donc $7 \times 3 = 21$.

::: resultat
Faux : $7 \times 3 = 21$.
:::

::: attention Erreur fréquente
Ajouter $2$ au lieu de $2$ lignes de $3$ : Léo trouve $17$, mais on ajoute $2 \times 3 = 6$.
:::""",
        "figure_corrige": "x2_corrige",
    },
    {
        "id": "x3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fois 8 en doublant",
        "partie": _P[2],
        "enonce": r"Associer chaque multiplication à son résultat, en doublant le résultat de fois $4$.",
        "figure": "x3_enonce",
        "gauche": [r"$8 \times 1$", r"$8 \times 2$", r"$8 \times 3$", r"$8 \times 10$"],
        "droite": [r"$8$", r"$16$", r"$24$", r"$80$"],
        "explication": r"""1. **Fois 8** : c'est le double de fois $4$ (figure).
2. **Fois 4 d'abord** : $4 \times 1 = 4$ ; $4 \times 2 = 8$ ; $4 \times 3 = 12$ ; $4 \times 10 = 40$.
3. **Doubler** : $4 + 4 = 8$ ; $8 + 8 = 16$ ; $12 + 12 = 24$ ; $40 + 40 = 80$.

::: resultat
$8 \times 1 = 8$ ; $8 \times 2 = 16$ ; $8 \times 3 = 24$ ; $8 \times 10 = 80$.
:::

::: attention Erreur fréquente
Oublier de doubler : $4 \times 2 = 8$ n'est que la moitié de $8 \times 2$.
:::""",
        "figure_corrige": "x3_corrige",
    },
    {
        "id": "x4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le calcul d'Inès",
        "partie": _P[0],
        "enonce": r"Pour calculer $6 \times 10$, Inès fait $5 \times 10 = 50$, puis elle ajoute encore $10$. Elle trouve $60$.",
        "figure": "x4_enonce",
        "reponse": True,
        "explication": r"""1. **Couper après 5 lignes** : $5$ lignes de $10$ points : $5 \times 10 = 50$ (figure).
2. **Encore une ligne** : une ligne de $10$ points de plus : $50 + 10 = 60$.
3. **Vérifier** : $6$ lignes de $10$, ce sont $6$ dizaines, donc $60$.

::: resultat
Vrai : $6 \times 10 = 60$.
:::

::: attention Erreur fréquente
Ajouter $1$ au lieu d'une ligne ($50 + 1$) : on ajoute toute une ligne, ici $10$ points.
:::""",
        "figure_corrige": "x4_corrige",
    },
    {
        "id": "x5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux morceaux",
        "partie": _P[1],
        "enonce": r"Ce rectangle a $7$ lignes de $2$ points. Cocher les calculs qui donnent $7 \times 2$.",
        "figure": "x5_enonce",
        "choix": [r"$5 \times 2 + 2 \times 2$", r"$2 \times 7$", r"$5 \times 2 + 2$", r"$10 + 4$", r"$7 + 2$"],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Couper après 5 lignes** : $5 \times 2 = 10$, puis $2$ lignes de plus : $2 \times 2 = 4$ (figure).
2. **Les bons calculs** : $5 \times 2 + 2 \times 2 = 10 + 4 = 14$ ; et $2 \times 7 = 14$, car on peut changer l'ordre.
3. **Les autres** : $5 \times 2 + 2 = 12$ et $7 + 2 = 9$ : ce n'est pas $14$.

::: resultat
Justes : $5 \times 2 + 2 \times 2$ ; $2 \times 7$ ; $10 + 4$.
:::

::: attention Erreur fréquente
Ajouter $2$ points au lieu de $2$ lignes ($5 \times 2 + 2$) : le deuxième morceau, ce sont $2$ lignes entières.
:::""",
        "figure_corrige": "x5_corrige",
    },
    # ================================================================ quiz 2 : fois 9, carrés, nombre manquant, ligne graduée
    {
        "id": "y1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un carré ?",
        "partie": _P[4],
        "enonce": r"Ces $4$ lignes de $6$ points forment un carré.",
        "figure": "y1_enonce",
        "reponse": False,
        "explication": r"""1. **Un carré** : il a autant de lignes que de points dans chaque ligne (figure).
2. **Compter** : ici, $4$ lignes, mais $6$ points dans chaque ligne.
3. **Comparer** : $4$ et $6$ ne sont pas égaux ; un carré de $4$ lignes a $4$ points par ligne : $4 \times 4 = 16$.

::: resultat
Faux : c'est un rectangle de $4 \times 6 = 24$ points, pas un carré.
:::

::: attention Erreur fréquente
Croire que toute forme pleine de points est un carré : on vérifie qu'il y a autant de lignes que de colonnes.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La table de 6 sur la ligne",
        "partie": _P[6],
        "enonce": r"Un jeton part de $0$ et avance de $6$ en $6$. Quel nombre est au point d'interrogation ?",
        "figure": "y2_enonce",
        "choix": [r"$30$", r"$18$", r"$24$", r"$36$"],
        "bonne": 0,
        "explication": r"""1. **Des bonds de 6** : $0$, $6$, $12$, $18$, $24$, $30$ (figure).
2. **Compter les bonds** : le point d'interrogation est au bout du $5^e$ bond.
3. **Écrire** : $5$ bonds de $6$, c'est $5 \times 6 = 30$.

::: resultat
$30$.
:::

::: attention Erreur fréquente
Avancer d'un bond de trop ou de moins ($24$ ou $36$) : on compte les bonds un par un sur la ligne.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le nombre manquant",
        "partie": _P[5],
        "enonce": r"Pour trouver le nombre manquant dans $? \times 8 = 40$, ranger les étapes dans l'ordre.",
        "figure": "y3_enonce",
        "etapes": [r"Dessiner une ligne de $8$ points.",
                   r"Ajouter des lignes de $8$ jusqu'à $40$ points.",
                   r"Compter les lignes : il y en a $5.$",
                   r"Conclure : $5 \times 8 = 40.$"],
        "explication": r"""1. **Une ligne de 8** : on part d'une ligne de $8$ points (figure).
2. **Ajouter des lignes** : $8$, $16$, $24$, $32$, $40$ : on s'arrête à $40$.
3. **Compter les lignes** : il y en a $5$, donc $5 \times 8 = 40$.

::: resultat
Dessiner une ligne de $8$ points, ajouter des lignes jusqu'à $40$, compter les lignes, conclure : $5 \times 8 = 40$.
:::

::: attention Erreur fréquente
Répondre $40$ : le nombre manquant n'est pas le résultat, c'est le nombre de lignes.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le calcul de Tom",
        "partie": _P[3],
        "enonce": r"Tom calcule $9 \times 2$ : $10 \times 2 = 20$, puis $20 - 2 = 18$. Il a raison.",
        "figure": "y4_enonce",
        "reponse": True,
        "explication": r"""1. **Dix groupes** : $10$ groupes de $2$, c'est $10 \times 2 = 20$ (figure).
2. **Un groupe de moins** : $9$ groupes, c'est retirer un groupe entier de $2$ : $20 - 2 = 18$.
3. **Vérifier** : $2$, $4$, $6$, $8$, $10$, $12$, $14$, $16$, $18$ : $9$ bonds de $2$.

::: resultat
Vrai : $9 \times 2 = 18$.
:::

::: attention Erreur fréquente
Retirer $1$ au lieu d'un groupe ($20 - 1 = 19$) : on retire toujours un groupe entier, ici $2$.
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un grand carré",
        "partie": _P[4],
        "enonce": r"Un carré a $10$ lignes de $10$ points. Combien de points a-t-il en tout ?",
        "figure": "y5_enonce",
        "nature": "nombre",
        "reponses": ["100"],
        "acceptees": ["100"],
        "refusees": ["20", "90", "1000"],
        "unite": "points",
        "placeholder": "nombre",
        "explication": r"""1. **Des dizaines** : chaque ligne a $10$ points, c'est une dizaine (figure).
2. **Compter les lignes** : $10$ lignes, ce sont $10$ dizaines.
3. **Conclure** : $10$ dizaines, c'est une centaine : $10 \times 10 = 100$.

::: resultat
$100$ points.
:::

::: attention Erreur fréquente
Additionner au lieu de multiplier ($10 + 10 = 20$) : on compte $10$ lignes de $10$ points.
:::""",
        "figure_corrige": "y5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fois 6, fois 7 et fois 8",
        "intro": "Couper après 5 lignes pour fois 6 et fois 7, doubler fois 4 pour trouver fois 8.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("x1", "x2", "x3", "x4", "x5")],
    },
    {
        "titre": "Fois 9, carrés et nombre manquant",
        "intro": "Fois 9 avec fois 10, les carrés, le nombre manquant et les tables sur la ligne graduée.",
        "duree": 6,
        "parties": _P[3:7],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
]}
