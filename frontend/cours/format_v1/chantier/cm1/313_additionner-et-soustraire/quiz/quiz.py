# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner et soustraire » (CM1, notion 313).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (schéma en bandes, opérations posées avec retenues ou quantités après échanges,
tableaux, sauts de calcul de tête, histoire en deux étapes).
Vérifications : verif_quiz.py (opérations recalculées, retenues et échanges refaits, bandes proportionnelles,
choix de l'opération, parenthèses, compléments, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Réunir, compléter, comparer",
    "Poser une addition",
    "Soustraire avec des échanges",
    "Calculer de tête",
    "Estimer, puis vérifier",
    "Une histoire en plusieurs étapes",
]

_CHAPITRE = {
    "notion": 313,
    "titre": "Additionner et soustraire",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : choisir l'opération, poser les calculs
    {
        "id": "y1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "« De plus » et soustraction",
        "partie": _P[0],
        "enonce": r"Inès a $231$ billes. Elle a $58$ billes de plus que Tom. Combien Tom a-t-il de billes ?",
        "choix": [r"$173$", r"$289$", r"$227$", r"$283$"],
        "bonne": 0,
        "explication": r"""1. **Dessiner** : la bande d'Inès est la plus longue ; celle de Tom est plus courte de $58$ (figure).
2. **Choisir l'opération** : Tom a moins de billes qu'Inès : on retire l'écart, $231 - 58$.
3. **Calculer avec des échanges** : $231 - 58 = 173$ ; contrôle : $173 + 58 = 231$.

::: resultat
Tom a $173$ billes.
:::

::: attention Erreur fréquente
Additionner parce qu'on lit « de plus » : $231 + 58 = 289$ donnerait à Tom plus de billes qu'Inès.
:::""",
        "figure_corrige": "y1_corrige",
    },
    {
        "id": "y2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les retenues",
        "partie": _P[1],
        "enonce": r"En posant $27\,586 + 6\,947$, on écrit quatre retenues et on trouve $34\,533$.",
        "reponse": True,
        "explication": r"""1. **Aligner les unités** : le $6$ de $6\,947$ se place au rang des milliers, sous le $7$ (figure).
2. **Rang par rang, depuis la droite** : $6 + 7 = 13$ ; $8 + 4 + 1 = 13$ ; $5 + 9 + 1 = 15$ ; $7 + 6 + 1 = 14$ ; $2 + 1 = 3$.
3. **Compter les retenues** : les unités, les dizaines, les centaines et les milliers en donnent chacun une : quatre retenues.

::: resultat
Vrai : $27\,586 + 6\,947 = 34\,533$, avec quatre retenues.
:::

::: attention Erreur fréquente
Aligner les nombres à gauche : le $6$ des milliers se retrouverait sous le $2$ des dizaines de mille.
:::""",
        "figure_corrige": "y2_corrige",
    },
    {
        "id": "y3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Préparer les échanges",
        "partie": _P[2],
        "enonce": r"Pour poser chaque soustraction, on échange ce qu'il faut dans le nombre du haut. Associer chaque soustraction aux quantités obtenues (M : milliers, C : centaines, D : dizaines, U : unités).",
        "gauche": [r"$6\,002 - 1\,475$", r"$3\,050 - 1\,784$", r"$4\,600 - 1\,385$", r"$7\,040 - 2\,516$"],
        "droite": [r"$5$ M, $9$ C, $9$ D, $12$ U", r"$2$ M, $9$ C, $14$ D, $10$ U", r"$4$ M, $5$ C, $9$ D, $10$ U",
                   r"$6$ M, $10$ C, $3$ D, $10$ U"],
        "explication": r"""1. **Partir des unités** : quand le chiffre du haut est trop petit, on échange une unité du rang de gauche contre $10$ (figure).
2. **Traverser les zéros** : $6\,002$ n'a ni dizaines ni centaines : un millier devient $9$ centaines, $9$ dizaines et $10$ unités, qui s'ajoutent aux $2$ unités.
3. **Contrôler** : la valeur ne change pas : $5\,000 + 900 + 90 + 12 = 6\,002$.

::: resultat
$6\,002$ devient $5$ M, $9$ C, $9$ D, $12$ U ; $3\,050$ devient $2$ M, $9$ C, $14$ D, $10$ U ; $4\,600$ devient $4$ M, $5$ C, $9$ D, $10$ U ; $7\,040$ devient $6$ M, $10$ C, $3$ D, $10$ U.
:::

::: attention Erreur fréquente
Oublier qu'un rang a déjà donné une unité : après le premier échange, $7\,040$ n'a plus que $3$ dizaines.
:::""",
        "figure_corrige": "y3_corrige",
    },
    {
        "id": "y4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Échanger à travers les zéros",
        "partie": _P[2],
        "enonce": r"Pour calculer $5\,000 - 2\,374$ en colonnes, on remplace $5\,000$ par $4$ milliers, $10$ centaines, $10$ dizaines et $10$ unités.",
        "reponse": False,
        "explication": r"""1. **Échanger un millier** : il n'y a ni unités, ni dizaines, ni centaines : un millier devient $10$ centaines (figure).
2. **Continuer les échanges** : une centaine devient $10$ dizaines, puis une dizaine devient $10$ unités : il reste $9$ centaines et $9$ dizaines.
3. **Calculer** : avec $4$ milliers, $9$ centaines, $9$ dizaines et $10$ unités : $5\,000 - 2\,374 = 2\,626$.

::: resultat
Faux : $5\,000$ devient $4$ milliers, $9$ centaines, $9$ dizaines et $10$ unités ; $5\,000 - 2\,374 = 2\,626$.
:::

::: attention Erreur fréquente
Garder $10$ centaines et $10$ dizaines : $4\,000 + 1\,000 + 100 + 10 = 5\,110$, ce n'est plus $5\,000$.
:::""",
        "figure_corrige": "y4_corrige",
    },
    {
        "id": "y5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir l'opération",
        "partie": _P[0],
        "enonce": r"Quelles situations se résolvent par une soustraction ?",
        "choix": [
            r"Un livre a $326$ pages ; Zoé en a lu $187$. Combien de pages lui reste-t-il à lire ?",
            r"Paul a $145$ timbres, $38$ de plus que Léa. Combien Léa en a-t-elle ?",
            r"Un car transporte $52$ adultes et $37$ enfants. Combien de passagers en tout ?",
            r"Nora a $96$ €, $25$ € de moins que Sam. Combien Sam a-t-il ?",
            r"Une boîte de $180$ perles en perd $64$. Combien en reste-t-il ?",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Un reste** : on enlève une partie du tout : $326 - 187 = 139$ pages et $180 - 64 = 116$ perles (figure).
2. **Une comparaison** : Léa a $38$ timbres de moins que Paul : $145 - 38 = 107$ ; Sam a $25$ € de plus que Nora : $96 + 25 = 121$, c'est une addition.
3. **Un tout** : on réunit les adultes et les enfants : $52 + 37 = 89$, c'est une addition.

::: resultat
Justes : le livre de Zoé ; les timbres de Paul et de Léa ; la boîte de perles.
:::

::: attention Erreur fréquente
Se fier au mot « moins » : Nora a $25$ € de moins que Sam, donc Sam en a plus : on additionne.
:::""",
        "figure_corrige": "y5_corrige",
    },
    # ================================================================ quiz 2 : de tête, vérifier, enchaîner
    {
        "id": "z1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter presque une dizaine ronde",
        "partie": _P[3],
        "enonce": r"Pour calculer $548 + 39$, on ajoute $40$, puis on retire $1$ : on trouve $587$.",
        "reponse": True,
        "explication": r"""1. **Arrondir le nombre ajouté** : $39 = 40 - 1$ (figure).
2. **Ajouter la dizaine ronde** : $548 + 40 = 588$.
3. **Corriger** : on a ajouté $1$ de trop : $588 - 1 = 587$.

::: resultat
Vrai : $548 + 39 = 587$.
:::

::: attention Erreur fréquente
Corriger dans le mauvais sens : $588 + 1 = 589$ ; on a ajouté trop, il faut retirer.
:::""",
        "figure_corrige": "z1_corrige",
    },
    {
        "id": "z2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compléter jusqu'au millier",
        "partie": _P[3],
        "enonce": r"Combien faut-il ajouter à $238$ pour obtenir $1\,000$ ?",
        "choix": [r"$762$", r"$872$", r"$760$", r"$662$"],
        "bonne": 0,
        "explication": r"""1. **Aller à la dizaine** : $238 + 2 = 240$ (figure).
2. **Aller à la centaine, puis au millier** : $240 + 60 = 300$, puis $300 + 700 = 1\,000$.
3. **Additionner les sauts** : $2 + 60 + 700 = 762$ ; contrôle : $238 + 762 = 1\,000$.

::: resultat
Il faut ajouter $762$.
:::

::: attention Erreur fréquente
Compléter chaque chiffre à $10$ : on trouverait $872$, mais $238 + 872 = 1\,110$.
:::""",
        "figure_corrige": "z2_corrige",
    },
    {
        "id": "z3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des résultats",
        "partie": _P[3],
        "enonce": r"Ranger ces calculs du plus petit résultat au plus grand.",
        "etapes": [r"$(800 - 370) - 130$", r"$612 - 297$", r"$236 + 199$", r"$147 + 268 + 53$", r"$800 - (370 - 130)$"],
        "explication": r"""1. **Les parenthèses d'abord** : $(800 - 370) - 130 = 430 - 130 = 300$ et $800 - (370 - 130) = 800 - 240 = 560$ (figure).
2. **Passer par un nombre rond** : $236 + 199 = 236 + 200 - 1 = 435$ ; $612 - 297 = 615 - 300 = 315$, en gardant l'écart.
3. **Regrouper** : $147 + 53 = 200$, puis $200 + 268 = 468$.

::: resultat
$(800 - 370) - 130 = 300$ ; $612 - 297 = 315$ ; $236 + 199 = 435$ ; $147 + 268 + 53 = 468$ ; $800 - (370 - 130) = 560$.
:::

::: attention Erreur fréquente
Calculer $800 - (370 - 130)$ de gauche à droite, sans les parenthèses : on trouverait $300$ au lieu de $560$.
:::""",
        "figure_corrige": "z3_corrige",
    },
    {
        "id": "z4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier par une addition",
        "partie": _P[4],
        "enonce": r"Léa a posé $7\,215 - 2\,869$ et trouvé $4\,446$. Son résultat est juste.",
        "figure": "z4_enonce",
        "reponse": False,
        "explication": r"""1. **Estimer** : $7\,000 - 3\,000 = 4\,000$ : $4\,446$ semble possible, mais une estimation ne prouve rien.
2. **Vérifier par une addition** : $4\,446 + 2\,869 = 7\,315$, et non $7\,215$ : il y a $100$ de trop (figure).
3. **Refaire la soustraction** : avec les échanges, $7\,215$ devient $6$ M, $11$ C, $10$ D et $15$ U : $7\,215 - 2\,869 = 4\,346$.

::: resultat
Faux : $7\,215 - 2\,869 = 4\,346$, car $4\,346 + 2\,869 = 7\,215$.
:::

::: attention Erreur fréquente
Oublier qu'une centaine a été échangée : Léa a gardé $12$ centaines au lieu de $11$, d'où $100$ de trop.
:::""",
        "figure_corrige": "z4_corrige",
    },
    {
        "id": "z5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une histoire en deux étapes",
        "partie": _P[5],
        "enonce": r"Un train part avec $638$ voyageurs. À la première gare, $175$ voyageurs descendent et $94$ montent. Combien de voyageurs y a-t-il dans le train quand il repart ?",
        "nature": "nombre",
        "reponses": ["557"],
        "acceptees": ["557"],
        "refusees": ["907", "369"],
        "placeholder": "nombre",
        "explication": r"""1. **Les descentes** : des voyageurs quittent le train : on soustrait : $638 - 175 = 463$ (figure).
2. **Les montées** : des voyageurs entrent : on additionne : $463 + 94 = 557$.
3. **Vérifier en remontant** : $557 - 94 = 463$, puis $463 + 175 = 638$.

::: resultat
Le train repart avec $557$ voyageurs.
:::

::: attention Erreur fréquente
Additionner tous les nombres : $638 + 175 + 94 = 907$ ; les voyageurs qui descendent sont retirés.
:::""",
        "figure_corrige": "z5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Choisir l'opération, poser les calculs",
        "intro": "Réunir, compléter ou comparer, poser une addition avec retenues et une soustraction avec échanges.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("y1", "y2", "y3", "y4", "y5")],
    },
    {
        "titre": "Calculer de tête, vérifier, enchaîner",
        "intro": "Passer par un nombre rond, compléter, respecter les parenthèses, vérifier une différence, suivre une histoire.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("z1", "z2", "z3", "z4", "z5")],
    },
]}
