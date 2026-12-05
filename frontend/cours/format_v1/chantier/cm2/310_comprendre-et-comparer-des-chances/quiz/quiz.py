# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comprendre et comparer des chances » (CM2, notion 310).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (roues à secteurs égaux, sacs de jetons, boules numérotées, tableau des issues, dé sans
mémoire, sac sans remise, arbres à deux étapes, tableau des sommes).
Vérifications : verif_quiz.py (issues recomptées dans les figures, chances « a sur b » recalculées, comparaisons à
la moitié et sur un même total, tirage sans remise, arbres et tableau des couples, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Ce qui peut arriver",
    "Compter des chances",
    "Comparer des chances",
    "Pas de mémoire",
    "Deux étapes",
]

_CHAPITRE = {
    "notion": 310,
    "titre": "Comprendre et comparer des chances",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : issues, chances et comparaisons
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Possible, impossible, certain",
        "partie": _P[0],
        "enonce": r"Cette roue a $8$ secteurs égaux, numérotés de $1$ à $8$. Quel évènement est impossible ?",
        "figure": "s1_enonce",
        "choix": [r"Obtenir $9$", r"Obtenir un nombre pair", r"Obtenir un nombre de $1$ à $8$", r"Obtenir un multiple de $3$"],
        "bonne": 0,
        "explication": r"""1. **Les issues** : la roue peut donner $1$, $2$, $3$, $4$, $5$, $6$, $7$ ou $8$ : huit issues (figure).
2. **Chercher les favorables** : pair : $2$, $4$, $6$, $8$ ; multiple de $3$ : $3$ et $6$ ; de $1$ à $8$ : toutes les issues ; le $9$ : aucune.
3. **Conclure** : un évènement est impossible quand aucune issue ne le vérifie : $0$ chance sur $8$.

::: resultat
« Obtenir $9$ » est impossible : aucun secteur ne porte le $9$.
:::

::: attention Erreur fréquente
Confondre impossible et certain : « obtenir un nombre de $1$ à $8$ » arrive à chaque fois, c'est certain.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les couleurs ne sont pas des issues",
        "partie": _P[1],
        "enonce": r"Un sac contient $1$ jeton blanc, $2$ jetons gris et $5$ jetons noirs, identiques au toucher. Il y a trois couleurs, donc on a $1$ chance sur $3$ de tirer le jeton blanc.",
        "figure": "s2_enonce",
        "reponse": False,
        "explication": r"""1. **Les issues** : ce sont les jetons, pas les couleurs : $1 + 2 + 5 = 8$ jetons (figure).
2. **Mêmes chances** : les jetons sont identiques au toucher et tirés sans regarder : chacun a la même chance.
3. **Compter** : un seul jeton est blanc : $1$ chance sur $8$.

::: resultat
Faux : on a $1$ chance sur $8$ de tirer le jeton blanc.
:::

::: attention Erreur fréquente
Compter les couleurs comme des issues : le noir, avec $5$ jetons, a bien plus de chances que le blanc.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "a chances sur b",
        "partie": _P[1],
        "enonce": r"Un sac contient $12$ boules identiques, numérotées de $1$ à $12$. On en tire une sans regarder. Associer chaque évènement à ses chances.",
        "figure": "s3_enonce",
        "gauche": [r"Obtenir un nombre pair", r"Obtenir un multiple de $5$", r"Obtenir un nombre plus grand que $8$", r"Obtenir un multiple de $4$"],
        "droite": [r"$6$ chances sur $12$", r"$2$ chances sur $12$", r"$4$ chances sur $12$", r"$3$ chances sur $12$"],
        "explication": r"""1. **Les issues** : $12$ boules identiques tirées sans regarder : $12$ issues de mêmes chances (figure).
2. **Lister les favorables** : pairs : $2$, $4$, $6$, $8$, $10$, $12$ ; multiples de $5$ : $5$, $10$ ; plus grands que $8$ : $9$, $10$, $11$, $12$ ; multiples de $4$ : $4$, $8$, $12$.
3. **Compter** : $6$, $2$, $4$ et $3$ favorables, toujours sur $12$.

::: resultat
Pair : $6$ sur $12$. Multiple de $5$ : $2$ sur $12$. Plus grand que $8$ : $4$ sur $12$. Multiple de $4$ : $3$ sur $12$.
:::

::: attention Erreur fréquente
Compter le $8$ dans « plus grand que $8$ » : on trouverait $5$ chances au lieu de $4$.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer à la moitié",
        "partie": _P[2],
        "enonce": r"La roue A a $7$ secteurs égaux, dont $4$ gris. La roue B a $10$ secteurs égaux, dont $5$ gris. Pour obtenir gris, la roue A donne plus de chances que la roue B, même si elle a moins de secteurs gris.",
        "figure": "s4_enonce",
        "reponse": True,
        "explication": r"""1. **Roue A** : $4$ chances sur $7$ ; le double de $4$ est $4 + 4 = 8$ et $8 > 7$ : plus d'une chance sur deux (figure).
2. **Roue B** : $5$ chances sur $10$ ; $5 + 5 = 10$ : exactement une chance sur deux.
3. **Comparer** : plus d'une chance sur deux, c'est mieux qu'une chance sur deux.

::: resultat
Vrai : la roue A donne plus de chances d'obtenir gris que la roue B.
:::

::: attention Erreur fréquente
Comparer seulement les secteurs gris, $5$ contre $4$ : les totaux sont différents, il faut comparer chaque roue à la moitié.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Totaux différents",
        "partie": _P[2],
        "enonce": r"Trois sacs contiennent des jetons noirs et blancs identiques au toucher : sac A, $2$ noirs et $3$ blancs ; sac B, $4$ noirs et $4$ blancs ; sac C, $5$ noirs et $10$ blancs. On veut tirer un noir. Quelles affirmations sont justes ?",
        "figure": "s5_enonce",
        "choix": [
            r"Le sac B donne exactement une chance sur deux.",
            r"$2$ chances sur $5$, c'est autant que $6$ chances sur $15$.",
            r"Le sac C donne le plus de chances, car il a le plus de noirs.",
            r"Le sac A donne plus de chances que le sac C.",
            r"Le sac A donne plus d'une chance sur deux.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les chances** : A : $2$ sur $5$ ; B : $4$ sur $8$ ; C : $5$ sur $15$ (figure).
2. **À la moitié** : B : $4 + 4 = 8$, une chance sur deux ; A : $2 + 2 = 4$ et $4 < 5$, moins d'une chance sur deux.
3. **Même total** : $2 \times 3 = 6$ et $5 \times 3 = 15$ : A donne $6$ chances sur $15$, plus que C avec $5$ sur $15$.

::: resultat
Justes : B donne exactement une chance sur deux ; $2$ sur $5$, c'est autant que $6$ sur $15$ ; A donne plus de chances que C.
:::

::: attention Erreur fréquente
Croire que le sac C est le meilleur parce qu'il a le plus de noirs : il a aussi beaucoup plus de jetons en tout.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : pas de mémoire et deux étapes
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le dé ne se souvient de rien",
        "partie": _P[3],
        "enonce": r"Un dé équilibré n'a donné aucun $6$ lors des $9$ derniers lancers. Au lancer suivant, le $6$ a toujours $1$ chance sur $6$.",
        "reponse": True,
        "explication": r"""1. **Les issues du lancer suivant** : $1$, $2$, $3$, $4$, $5$ ou $6$ ; le dé est équilibré : six issues de mêmes chances (figure).
2. **Pas de mémoire** : le dé ne se souvient pas des lancers d'avant ; ils ne changent rien à ses faces.
3. **Compter** : une seule face porte le $6$ : $1$ chance sur $6$.

::: resultat
Vrai : le $6$ a toujours $1$ chance sur $6$, quels que soient les lancers d'avant.
:::

::: attention Erreur fréquente
Croire que le $6$ « doit » bientôt sortir pour rattraper son retard : chaque lancer recommence à zéro.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Sans remise",
        "partie": _P[3],
        "enonce": r"Un sac contient $3$ jetons blancs et $2$ jetons noirs. On tire un jeton blanc et on ne le remet pas. Quelles sont maintenant les chances de tirer un jeton blanc ?",
        "choix": [r"$2$ chances sur $4$", r"$3$ chances sur $5$", r"$2$ chances sur $5$", r"$3$ chances sur $4$"],
        "bonne": 0,
        "explication": r"""1. **Le sac change** : le jeton tiré n'est pas remis : il reste $5 - 1 = 4$ jetons (figure).
2. **Les blancs** : il en reste $3 - 1 = 2$ ; les $2$ noirs sont toujours là.
3. **Compter** : $2$ blancs sur $4$ jetons : $2$ chances sur $4$.

::: resultat
Il y a maintenant $2$ chances sur $4$ de tirer un blanc.
:::

::: attention Erreur fréquente
Garder les chances du début, $3$ sur $5$ : sans remise, le contenu du sac a changé.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L'arbre",
        "partie": _P[4],
        "enonce": r"On lance une pièce équilibrée (P ou F), puis on tourne une roue à $3$ secteurs égaux numérotés $1$, $2$, $3$. Remettre dans l'ordre les étapes pour trouver les chances d'obtenir pile puis un nombre impair.",
        "etapes": [
            r"Vérifier que chaque étape a des issues de mêmes chances : pièce équilibrée, secteurs égaux.",
            r"Tracer l'arbre : deux branches pour la pièce, puis trois au bout de chacune.",
            r"Compter les chemins : $2 \times 3 = 6$ couples.",
            r"Repérer les couples favorables : (P ; $1$) et (P ; $3$).",
            r"Conclure : $2$ chances sur $6$ d'obtenir pile puis un impair.",
        ],
        "explication": r"""1. **Les conditions d'abord** : on ne compte des chances qu'avec des issues de mêmes chances (figure).
2. **L'arbre puis le total** : chaque côté de la pièce se prolonge par trois branches : $2 \times 3 = 6$ chemins.
3. **Favorables puis conclusion** : on garde les chemins qui commencent par P et finissent par $1$ ou $3$ : $2$ sur $6$.

::: resultat
Vérifier, tracer l'arbre, compter les chemins, repérer les favorables, conclure.
:::

::: attention Erreur fréquente
Additionner au lieu de multiplier : $2 + 3 = 5$ chemins oublie que chaque côté de la pièce a ses trois branches.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Garder l'ordre",
        "partie": _P[4],
        "enonce": r"Un sac contient un jeton blanc (B) et un jeton noir (N). On tire un jeton, on le remet, puis on en tire un second. Il y a trois résultats : deux blancs, deux noirs, ou un de chaque ; on a donc $1$ chance sur $3$ d'obtenir un jeton de chaque couleur.",
        "reponse": False,
        "explication": r"""1. **L'arbre** : deux branches au premier tirage, puis deux au second : $2 \times 2 = 4$ couples de mêmes chances (figure).
2. **Garder l'ordre** : (B ; N) et (N ; B) sont deux couples différents.
3. **Compter** : un de chaque couleur, c'est (B ; N) ou (N ; B) : $2$ chances sur $4$.

::: resultat
Faux : on a $2$ chances sur $4$ d'obtenir un jeton de chaque couleur, soit une chance sur deux.
:::

::: attention Erreur fréquente
Regrouper (B ; N) et (N ; B) en un seul résultat : les trois résultats n'ont alors plus les mêmes chances.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le tableau des sommes",
        "partie": _P[4],
        "enonce": r"On tourne deux fois cette roue à $3$ secteurs égaux et on additionne les deux numéros. Combien de chances sur $9$ a-t-on d'obtenir une somme égale à $4$ ?",
        "figure": "t5_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "1"],
        "placeholder": "nombre de chances",
        "explication": r"""1. **Le tableau** : une ligne par résultat du premier tour, une colonne par résultat du second : $3 \times 3 = 9$ couples de mêmes chances (figure).
2. **Les sommes égales à $4$** : $1 + 3 = 4$, $2 + 2 = 4$ et $3 + 1 = 4$.
3. **Compter** : $3$ couples favorables sur $9$.

::: resultat
On a $3$ chances sur $9$ d'obtenir une somme égale à $4$ : il faut écrire $3$.
:::

::: attention Erreur fréquente
Compter une seule fois $1$ puis $3$ et $3$ puis $1$ : on trouverait $2$ chances au lieu de $3$.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Issues, chances et comparaisons",
        "intro": "Lister les issues, reconnaître l'impossible et le certain, compter « a chances sur b » et comparer des chances.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Pas de mémoire et deux étapes",
        "intro": "Comprendre que le hasard n'a pas de mémoire, tenir compte d'un tirage sans remise, utiliser un arbre ou un tableau.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
