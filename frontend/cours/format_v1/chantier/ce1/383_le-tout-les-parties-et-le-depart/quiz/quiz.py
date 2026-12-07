# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le tout, les parties et le départ » (CE1, notion 383).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (schémas en barres : le tout en haut, les parties en dessous, un « ? » pour ce que
l'on cherche ; au corrigé, la case cherchée en vert et le calcul).
Vérifications : verif_quiz.py (chaque schéma relu : tout = somme des parties ; nombre cherché recalculé ;
opération choisie retrouvée ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Le tout et les parties",
    "Chercher le tout",
    "Retrouver le départ avant un retrait",
    "Retrouver le départ avant un ajout",
    "Chercher ce qui a changé",
    "Vérifier",
]

_CHAPITRE = {
    "notion": 383,
    "titre": "Le tout, les parties et le départ",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le tout, les parties, le départ avant un retrait
    {
        "id": "j1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Chercher une partie",
        "partie": _P[0],
        "enonce": r"Une boîte contient $390$ jetons : $170$ sont rouges, les autres sont bleus. Combien de jetons bleus ?",
        "figure": "j1_enonce",
        "choix": [r"$220$", r"$560$", r"$170$", r"$390$"],
        "bonne": 0,
        "explication": r"""1. **Dessiner** : le tout, $390$ jetons, en haut ; dessous, les rouges ($170$) et les bleus (« ? ») (figure).
2. **Choisir** : on cherche une partie, on enlève l'autre partie au tout.
3. **Calculer** : $390 - 170 = 220$.

::: resultat
$220$ jetons bleus.
:::

::: attention Erreur fréquente
Ajouter ($390 + 170 = 560$) : la partie cherchée est plus petite que le tout.
:::""",
        "figure_corrige": "j1_corrige",
    },
    {
        "id": "j2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Chercher le tout",
        "partie": _P[1],
        "enonce": r"Un bac a $143$ cubes, un autre bac a $124$ cubes. Pour trouver le nombre total de cubes, on calcule $143 - 124$.",
        "figure": "j2_enonce",
        "reponse": False,
        "explication": r"""1. **Dessiner** : les deux bacs sont les parties ; le tout est le « ? » (figure).
2. **Choisir** : on cherche le tout, on ajoute les parties.
3. **Calculer** : $143 + 124 = 267$ cubes.

::: resultat
Faux : on calcule $143 + 124 = 267$.
:::

::: attention Erreur fréquente
Soustraire deux nombres donnés sans dessiner : le tout est plus grand que chaque partie.
:::""",
        "figure_corrige": "j2_corrige",
    },
    {
        "id": "j3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les barres",
        "partie": _P[0],
        "enonce": r"Associer chaque schéma à son nombre caché.",
        "figure": "j3_enonce",
        "gauche": [r"Schéma E", r"Schéma F", r"Schéma G", r"Schéma H"],
        "droite": [r"$65$", r"$87$", r"$43$", r"$69$"],
        "explication": r"""1. **Repérer le « ? »** : en haut, c'est le tout ; en bas, c'est une partie (figure).
2. **Le tout caché** : on ajoute : F : $62 + 25 = 87$ ; H : $36 + 33 = 69$.
3. **Une partie cachée** : on enlève : E : $95 - 30 = 65$ ; G : $84 - 41 = 43$.

::: resultat
E : $65$ ; F : $87$ ; G : $43$ ; H : $69$.
:::

::: attention Erreur fréquente
Toujours ajouter : quand le « ? » est en bas, on cherche une partie et on soustrait.
:::""",
        "figure_corrige": "j3_corrige",
    },
    {
        "id": "j4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le départ de Léa",
        "partie": _P[2],
        "enonce": r"Léa a donné $30$ images. Il lui en reste $120$. Au départ, elle avait $90$ images.",
        "figure": "j4_enonce",
        "reponse": False,
        "explication": r"""1. **Dessiner** : le départ est le tout ; ce qui reste et ce qui est donné sont les parties (figure).
2. **Revenir en arrière** : avant de donner, Léa avait plus ; on rajoute ce qu'elle a donné.
3. **Calculer** : $120 + 30 = 150$ images au départ.

::: resultat
Faux : Léa avait $150$ images au départ.
:::

::: attention Erreur fréquente
Soustraire parce qu'on lit « donné » : quand on cherche le départ avant un retrait, on ajoute.
:::""",
        "figure_corrige": "j4_corrige",
    },
    {
        "id": "j5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Revenir en arrière",
        "partie": _P[2],
        "enonce": r"Tom a perdu $25$ billes. Il lui en reste $136$. Cocher les calculs qui donnent le nombre de billes de Tom au départ.",
        "figure": "j5_enonce",
        "choix": [r"$136 + 25$", r"$136 - 25$", r"$25 + 136$", r"$136 + 20 + 5$", r"$136 - 20 - 5$"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Dessiner** : le départ est le tout ; $136$ et $25$ sont les parties (figure).
2. **Ajouter les parties** : $136 + 25 = 161$ ; dans l'autre ordre, $25 + 136 = 161$ ; en deux fois, $136 + 20 + 5 = 161$.
3. **Les autres** : $136 - 25$ et $136 - 20 - 5$ donnent $111$, c'est moins que ce qui reste.

::: resultat
Justes : $136 + 25$ ; $25 + 136$ ; $136 + 20 + 5$.
:::

::: attention Erreur fréquente
Soustraire parce que Tom a « perdu » : au départ, il avait plus qu'à la fin.
:::""",
        "figure_corrige": "j5_corrige",
    },
    # ================================================================ quiz 2 : départ avant un ajout, ce qui a changé, vérifier
    {
        "id": "k1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le départ de Sam",
        "partie": _P[3],
        "enonce": r"Sam a reçu $20$ billes. Maintenant, il en a $70$. Au départ, il en avait $50$.",
        "figure": "k1_enonce",
        "reponse": True,
        "explication": r"""1. **Dessiner** : maintenant, c'est le tout ; le départ et ce qu'il a reçu sont les parties (figure).
2. **Défaire l'ajout** : avant de recevoir, Sam avait moins ; on enlève ce qu'il a reçu.
3. **Calculer** : $70 - 20 = 50$.

::: resultat
Vrai : Sam avait $50$ billes au départ.
:::

::: attention Erreur fréquente
Ajouter parce qu'on lit « reçu » ($70 + 20$) : avant un ajout, il y avait moins.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qui a changé",
        "partie": _P[4],
        "enonce": r"Il y avait $96$ pommes dans le panier. Il en reste $71$. Combien de pommes ont été mangées ?",
        "figure": "k2_enonce",
        "choix": [r"$25$", r"$167$", r"$71$", r"$96$"],
        "bonne": 0,
        "explication": r"""1. **Dessiner** : le départ ($96$) est le tout ; ce qui reste ($71$) et ce qui est mangé (« ? ») sont les parties (figure).
2. **Choisir** : on cherche une partie, on enlève l'autre partie au tout.
3. **Calculer** : $96 - 71 = 25$.

::: resultat
$25$ pommes mangées.
:::

::: attention Erreur fréquente
Ajouter ($96 + 71 = 167$) : on ne peut pas manger plus de pommes qu'il n'y en avait.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rejouer l'histoire",
        "partie": _P[5],
        "enonce": r"J'avais $270$ cartes, j'en ai donné $120$ et je trouve qu'il m'en reste $150$. Je vérifie : ranger les étapes dans l'ordre.",
        "figure": "k3_enonce",
        "etapes": [r"Écrire le calcul fait : $270 - 120 = 150.$",
                   r"Écrire l'opération inverse : $150 + 120.$",
                   r"Calculer : $150 + 120 = 270.$",
                   r"Comparer : on retrouve le départ, la réponse est juste."],
        "explication": r"""1. **Le calcul fait** : $270 - 120 = 150$ (figure).
2. **L'opération inverse** : on rajoute ce qui a été donné : $150 + 120 = 270$.
3. **Comparer** : on retrouve $270$, le nombre de cartes du départ.

::: resultat
Écrire le calcul, écrire l'opération inverse, la calculer, comparer : la réponse $150$ est juste.
:::

::: attention Erreur fréquente
Refaire le même calcul pour vérifier : on vérifie avec l'opération inverse.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les perles de Zoé",
        "partie": _P[4],
        "enonce": r"Zoé avait $82$ perles. Maintenant, elle en a $100$. Elle a reçu $18$ perles.",
        "figure": "k4_enonce",
        "reponse": True,
        "explication": r"""1. **Dessiner** : maintenant ($100$) est le tout ; le départ ($82$) et ce qu'elle a reçu sont les parties (figure).
2. **Chercher ce qui a changé** : c'est une partie, on enlève : $100 - 82 = 18$.
3. **Vérifier** : $82 + 18 = 100$.

::: resultat
Vrai : Zoé a reçu $18$ perles.
:::

::: attention Erreur fréquente
Ajouter $82$ et $100$ : ce qui a changé est une partie, plus petite que le tout.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le bus",
        "partie": _P[3],
        "enonce": r"À l'arrêt, $15$ personnes montent dans le bus. Il y a maintenant $52$ personnes dans le bus. Combien y en avait-il avant l'arrêt ?",
        "figure": "k5_enonce",
        "nature": "nombre",
        "reponses": ["37"],
        "acceptees": ["37"],
        "refusees": ["67", "52", "15"],
        "unite": "personnes",
        "placeholder": "nombre",
        "explication": r"""1. **Dessiner** : maintenant ($52$) est le tout ; avant l'arrêt (« ? ») et les $15$ qui montent sont les parties (figure).
2. **Défaire l'ajout** : avant l'arrêt, il y avait moins ; on enlève : $52 - 15 = 37$.
3. **Vérifier** : $37 + 15 = 52$.

::: resultat
$37$ personnes avant l'arrêt.
:::

::: attention Erreur fréquente
Ajouter ($52 + 15 = 67$) : les $15$ personnes sont montées, il y en avait donc moins avant.
:::""",
        "figure_corrige": "k5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le tout, les parties, le départ",
        "intro": "Dessiner le tout et les parties, chercher une partie ou le tout, retrouver un départ avant un retrait.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("j1", "j2", "j3", "j4", "j5")],
    },
    {
        "titre": "Avant un ajout, ce qui a changé",
        "intro": "Retrouver un départ avant un ajout, chercher ce qui a changé et vérifier avec l'opération inverse.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
]}
