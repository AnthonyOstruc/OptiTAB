# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Doubles, moitiés et faits utiles » (CE1, notion 382).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (matériel de numération doublé ou partagé en deux ; bandes partagées en deux moitiés ;
billes et bonbons partagés en deux parts égales).
Vérifications : verif_quiz.py (matériel recompté ; doubles et moitiés recalculés morceau par morceau ; bandes
relues ; parts recomptées ; erreurs des élèves retrouvées).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le double",
    "La moitié",
    "Moitiés de nombres ronds",
    "Faits utiles",
]

_CHAPITRE = {
    "notion": 382,
    "titre": "Doubles, moitiés et faits utiles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le double, la moitié
    {
        "id": "g1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le double de 43",
        "partie": _P[0],
        "enonce": r"Quel est le double de $43$ ?",
        "figure": "g1_enonce",
        "choix": [r"$86$", r"$45$", r"$83$", r"$46$"],
        "bonne": 0,
        "explication": r"""1. **Deux parts égales** : le double de $43$, c'est $43 + 43$ (figure).
2. **En morceaux** : $43 = 40 + 3$ ; double de $40$ : $80$ ; double de $3$ : $6$.
3. **Ajouter** : $80 + 6 = 86$.

::: resultat
Le double de $43$ est $86$.
:::

::: attention Erreur fréquente
Ajouter $2$ ($43 + 2 = 45$) : doubler, c'est ajouter le nombre à lui-même.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La moitié de 62",
        "partie": _P[1],
        "enonce": r"La moitié de $62$ est $31$.",
        "figure": "g2_enonce",
        "reponse": True,
        "explication": r"""1. **Deux parts égales** : on partage $62$ en deux parts de même longueur (figure).
2. **En morceaux** : $62 = 60 + 2$ ; moitié de $60$ : $30$ ; moitié de $2$ : $1$ ; donc $31$.
3. **Vérifier par le double** : $31 + 31 = 62$.

::: resultat
Vrai : la moitié de $62$ est $31$.
:::

::: attention Erreur fréquente
Partager seulement les dizaines ($30$) : il faut aussi partager les $2$ unités.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des moitiés en morceaux",
        "partie": _P[1],
        "enonce": r"Associer chaque nombre à sa moitié.",
        "figure": "g3_enonce",
        "gauche": [r"$46$", r"$64$", r"$48$", r"$84$"],
        "droite": [r"$23$", r"$32$", r"$24$", r"$42$"],
        "explication": r"""1. **Couper en morceaux** : $46 = 40 + 6$ ; $64 = 60 + 4$ ; $48 = 40 + 8$ ; $84 = 80 + 4$ (figure).
2. **La moitié de chaque morceau** : $20 + 3 = 23$ ; $30 + 2 = 32$ ; $20 + 4 = 24$ ; $40 + 2 = 42$.
3. **Vérifier par le double** : $23 + 23 = 46$ ; $32 + 32 = 64$ ; $24 + 24 = 48$ ; $42 + 42 = 84$.

::: resultat
$46 \to 23$ ; $64 \to 32$ ; $48 \to 24$ ; $84 \to 42$.
:::

::: attention Erreur fréquente
Échanger les chiffres ($23$ et $32$) : on vérifie toujours avec le double.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le double de Malo",
        "partie": _P[0],
        "enonce": r"Malo double $36$ en doublant chaque chiffre : il écrit $612$. Il a raison.",
        "figure": "g4_enonce",
        "reponse": False,
        "explication": r"""1. **Doubler chaque morceau** : $36 = 30 + 6$ ; double de $30$ : $60$ ; double de $6$ : $12$ (figure).
2. **Échanger** : $12$ unités, c'est $1$ dizaine et $2$ unités.
3. **Ajouter** : $60 + 12 = 72$.

::: resultat
Faux : le double de $36$ est $72$.
:::

::: attention Erreur fréquente
Coller les morceaux ($6$ et $12$) au lieu de les ajouter : $60 + 12 = 72$, et non $612$.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vérifier une moitié",
        "partie": _P[1],
        "enonce": r"Pour vérifier que la moitié de $94$ est $47$, quels calculs peut-on faire ?",
        "figure": "g5_enonce",
        "choix": [r"$47 + 47$", r"$2 \times 47$", r"$94 - 2$", r"$47 + 2$", r"le double de $47$"],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La règle** : pour vérifier une moitié, on calcule son double (figure).
2. **Le double de 47** : $47 + 47$, c'est aussi $2 \times 47$ : $80 + 14 = 94$.
3. **Les autres** : $94 - 2$ et $47 + 2$ ne sont pas des doubles.

::: resultat
Justes : $47 + 47$ ; $2 \times 47$ ; le double de $47$.
:::

::: attention Erreur fréquente
Enlever $2$ au nombre de départ : une moitié n'est pas « moins $2$ ».
:::""",
        "figure_corrige": "g5_corrige",
    },
    # ================================================================ quiz 2 : moitiés de nombres ronds, faits utiles
    {
        "id": "h1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pas « moins 2 »",
        "partie": _P[2],
        "enonce": r"La moitié de $60$ est $58$.",
        "figure": "h1_enonce",
        "reponse": False,
        "explication": r"""1. **Partager** : $60$, c'est $6$ barres de $10$ ; on fait deux parts égales (figure).
2. **Chaque part** : $3$ barres, c'est $30$.
3. **Vérifier par le double** : $30 + 30 = 60$.

::: resultat
Faux : la moitié de $60$ est $30$.
:::

::: attention Erreur fréquente
Enlever $2$ ($58$) : la moitié, c'est une des deux parts égales.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La moitié de 140",
        "partie": _P[2],
        "enonce": r"Quelle est la moitié de $140$ ?",
        "figure": "h2_enonce",
        "choix": [r"$70$", r"$138$", r"$90$", r"$20$"],
        "bonne": 0,
        "explication": r"""1. **Échanger** : $140$, c'est $1$ plaque et $4$ barres, donc $14$ barres de $10$ (figure).
2. **Partager** : $7$ barres de chaque côté : $70$.
3. **Vérifier par le double** : $70 + 70 = 140$.

::: resultat
La moitié de $140$ est $70$.
:::

::: attention Erreur fréquente
Ne partager qu'un morceau ($50 + 40 = 90$) : on partage $100$ et aussi $40$.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La moitié de 260",
        "partie": _P[2],
        "enonce": r"Pour trouver la moitié de $260$, ranger les étapes dans l'ordre.",
        "figure": "h3_enonce",
        "etapes": [r"Couper $260$ en $200$ et $60.$",
                   r"Prendre la moitié de chaque morceau : $100$ et $30.$",
                   r"Ajouter les deux moitiés : $100 + 30 = 130.$",
                   r"Vérifier avec le double : $130 + 130 = 260.$"],
        "explication": r"""1. **Couper en morceaux faciles** : $260 = 200 + 60$ (figure).
2. **Les moitiés** : moitié de $200$ : $100$ ; moitié de $60$ : $30$ ; ensemble : $130$.
3. **Vérifier** : $130 + 130 = 260$ : on retrouve le nombre de départ.

::: resultat
Couper, prendre la moitié de chaque morceau, ajouter, vérifier : la moitié de $260$ est $130$.
:::

::: attention Erreur fréquente
Oublier un morceau ($100$ seulement) : on ajoute la moitié de chaque morceau.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un nombre pair",
        "partie": _P[3],
        "enonce": r"On peut partager $34$ billes en deux parts égales, sans qu'il en reste.",
        "figure": "h4_enonce",
        "reponse": True,
        "explication": r"""1. **Faire des paires** : on range les billes deux par deux (figure).
2. **Partager** : $34 = 30 + 4$ ; moitié de $30$ : $15$ ; moitié de $4$ : $2$ ; donc $17$ billes par part.
3. **Vérifier** : $17 + 17 = 34$ : il ne reste aucune bille.

::: resultat
Vrai : $17$ billes dans chaque part.
:::

::: attention Erreur fréquente
Croire qu'il reste une bille : $34$ finit par $4$, c'est un nombre pair.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un nombre impair",
        "partie": _P[3],
        "enonce": r"Ana partage $27$ bonbons entre $2$ enfants. Chacun reçoit le même nombre de bonbons, le plus possible. Combien chacun en reçoit-il ?",
        "figure": "h5_enonce",
        "nature": "nombre",
        "reponses": ["13"],
        "acceptees": ["13"],
        "refusees": ["14", "25", "54"],
        "unite": "bonbons",
        "placeholder": "nombre",
        "explication": r"""1. **Impair** : $27$ finit par $7$ ; on ne peut pas faire deux parts égales sans reste (figure).
2. **Le plus grand nombre pair avant 27** : $26$, et $13 + 13 = 26$.
3. **Le reste** : $27 = 26 + 1$ : chacun reçoit $13$ bonbons et il en reste $1$.

::: resultat
$13$ bonbons chacun, et il reste $1$ bonbon.
:::

::: attention Erreur fréquente
Répondre $14$ : $14 + 14 = 28$, c'est plus que $27$ bonbons.
:::""",
        "figure_corrige": "h5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le double et la moitié",
        "intro": "Doubler et partager en deux en coupant le nombre en morceaux faciles, vérifier une moitié par un double.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
    {
        "titre": "Nombres ronds et faits utiles",
        "intro": "Les moitiés des nombres ronds, les nombres pairs et impairs.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
]}
