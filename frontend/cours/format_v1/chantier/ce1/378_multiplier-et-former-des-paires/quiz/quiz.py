# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier et former des paires » (CE1, notion 378).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (assiettes de cerises, sacs de billes, groupes de points, rectangles de points comptés
par lignes et par colonnes, boîtes vides, crayons, jetons et chaussettes rangés par paires, chiffre des unités).
Vérifications : verif_quiz.py (objets dessinés recomptés ; groupes égaux ; produits recalculés ; parité par les paires
et par le chiffre des unités ; erreurs des élèves retrouvées).
Parties = sections 1 à 6 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Des groupes égaux",
    "De l’addition à la multiplication",
    "Lignes et colonnes",
    "Fois 1 et fois 0",
    "Les paires",
    "Pair ou impair d’un coup d’œil",
]

_CHAPITRE = {
    "notion": 378,
    "titre": "Multiplier et former des paires",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : groupes, addition, lignes et colonnes
    {
        "id": "t1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les assiettes de cerises",
        "partie": _P[0],
        "enonce": r"Quelle multiplication correspond à ces assiettes de cerises ?",
        "figure": "t1_enonce",
        "choix": [r"$4 \times 5$", r"$4 + 5$", r"$5 \times 5$", r"$4 \times 4$"],
        "bonne": 0,
        "explication": r"""1. **Combien de groupes** : $4$ assiettes (figure).
2. **Combien dans chaque groupe** : $5$ cerises dans chaque assiette ; les groupes sont égaux.
3. **Écrire** : $4$ groupes de $5$, c'est $4 \times 5$ ; et $5 + 5 + 5 + 5 = 20$ cerises.

::: resultat
$4 \times 5$ : $4$ fois $5$.
:::

::: attention Erreur fréquente
Écrire $4 + 5$ : on n'ajoute pas les assiettes et les cerises, on répète $4$ fois le même groupe de $5$.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des sacs de billes",
        "partie": _P[0],
        "enonce": r"Pour ces $4$ sacs de billes, on peut écrire la multiplication $4 \times 3$.",
        "figure": "t2_enonce",
        "reponse": False,
        "explication": r"""1. **Compter chaque sac** : $3$, $3$, $4$ et $3$ billes (figure).
2. **Des groupes égaux ?** Non : un sac a $4$ billes, les autres en ont $3$.
3. **Conclure** : pas de multiplication ; on additionne : $3 + 3 + 4 + 3 = 13$ billes.

::: resultat
Faux : les groupes ne sont pas égaux.
:::

::: attention Erreur fréquente
Écrire une multiplication sans vérifier que tous les groupes ont la même quantité.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "De l'addition à la multiplication",
        "partie": _P[1],
        "enonce": r"Associer chaque addition à sa multiplication.",
        "figure": "t3_enonce",
        "gauche": [r"$6 + 6 + 6 + 6 + 6$", r"$9 + 9 + 9 + 9$", r"$7 + 7$", r"$2 + 2 + 2 + 2 + 2 + 2$"],
        "droite": [r"$5 \times 6$", r"$4 \times 9$", r"$2 \times 7$", r"$6 \times 2$"],
        "explication": r"""1. **Compter les termes** : combien de fois on ajoute le même nombre (figure).
2. **Écrire** : $5$ fois $6$, c'est $5 \times 6$ ; $4$ fois $9$, c'est $4 \times 9$ ; $2$ fois $7$, c'est $2 \times 7$ ; $6$ fois $2$, c'est $6 \times 2$.
3. **Vérifier** : $6 + 6 + 6 + 6 + 6 = 30$ et $5 \times 6 = 30$ ; $7 + 7 = 14$ et $2 \times 7 = 14$.

::: resultat
$6 + 6 + 6 + 6 + 6 = 5 \times 6$ ; $9 + 9 + 9 + 9 = 4 \times 9$ ; $7 + 7 = 2 \times 7$ ; $2 + 2 + 2 + 2 + 2 + 2 = 6 \times 2$.
:::

::: attention Erreur fréquente
Multiplier le nombre ajouté par lui-même : $7 + 7$, ce n'est pas $7 \times 7$, c'est $2$ fois $7$.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Changer l'ordre",
        "partie": _P[2],
        "enonce": r"Ce rectangle a $3$ lignes de $7$ points. On peut aussi le compter en $7$ colonnes de $3$ points : $7 \times 3 = 3 \times 7$.",
        "figure": "t4_enonce",
        "reponse": True,
        "explication": r"""1. **Par lignes** : $3$ lignes de $7$ points : $3 \times 7 = 21$ (figure).
2. **Par colonnes** : $7$ colonnes de $3$ points : $7 \times 3 = 21$.
3. **Conclure** : ce sont les mêmes points, regroupés autrement : $7 \times 3 = 3 \times 7$.

::: resultat
Vrai : $3 \times 7 = 7 \times 3 = 21$.
:::

::: attention Erreur fréquente
Croire que changer l'ordre change le total : les points ne bougent pas.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Compter un rectangle",
        "partie": _P[2],
        "enonce": r"Ce rectangle a $5$ lignes de $8$ points. Cocher les calculs qui donnent le nombre de points.",
        "figure": "t5_enonce",
        "choix": [r"$5 \times 8$", r"$8 \times 5$", r"$5 + 8$", r"$4 \times 8 + 8$", r"$5 \times 5$"],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Par lignes, par colonnes** : $5$ lignes de $8$ : $5 \times 8 = 40$ ; $8$ colonnes de $5$ : $8 \times 5 = 40$ (figure).
2. **Une ligne de plus** : $4$ lignes font $4 \times 8 = 32$ ; avec une ligne de plus, $32 + 8 = 40$.
3. **Les autres** : $5 + 8 = 13$ et $5 \times 5 = 25$ : ce n'est pas $40$.

::: resultat
Justes : $5 \times 8$ ; $8 \times 5$ ; $4 \times 8 + 8$.
:::

::: attention Erreur fréquente
Ajouter le nombre de lignes et le nombre de colonnes ($5 + 8$) : chaque ligne compte $8$ points.
:::""",
        "figure_corrige": "t5_corrige",
    },
    # ================================================================ quiz 2 : fois 1 et fois 0, paires, pair ou impair
    {
        "id": "u1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des boîtes vides",
        "partie": _P[3],
        "enonce": r"Il y a $4$ boîtes vides : $4 \times 0 = 4$.",
        "figure": "u1_enonce",
        "reponse": False,
        "explication": r"""1. **Les groupes** : $4$ boîtes, mais $0$ objet dans chacune (figure).
2. **Ajouter** : $0 + 0 + 0 + 0 = 0$.
3. **Conclure** : $4 \times 0 = 0$.

::: resultat
Faux : $4 \times 0 = 0$.
:::

::: attention Erreur fréquente
Croire que $4 \times 0$ fait $4$ : des groupes vides ne donnent rien.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un seul groupe",
        "partie": _P[3],
        "enonce": r"Combien font $1 \times 7$ ?",
        "figure": "u2_enonce",
        "choix": [r"$7$", r"$1$", r"$8$", r"$0$"],
        "bonne": 0,
        "explication": r"""1. **Un seul groupe** : $1 \times 7$, c'est $1$ groupe de $7$ (figure).
2. **Il garde tout** : la boîte garde ses $7$ crayons.
3. **Conclure** : $1 \times 7 = 7$.

::: resultat
$7$.
:::

::: attention Erreur fréquente
Ajouter ($1 + 7 = 8$) : $1 \times 7$, c'est une seule fois $7$.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les jetons par paires",
        "partie": _P[4],
        "enonce": r"Pour savoir si $15$ est pair ou impair, ranger les étapes dans l'ordre.",
        "figure": "u3_enonce",
        "etapes": [r"Ranger les $15$ jetons $2$ par $2.$",
                   r"Compter les paires : $7$ paires.",
                   r"Regarder ce qui reste : $1$ jeton seul.",
                   r"Conclure : $15$ est impair."],
        "explication": r"""1. **Former des paires** : on range les jetons $2$ par $2$ (figure).
2. **Compter** : $7$ paires, c'est $14$ jetons, et il reste $1$ jeton seul : $14 + 1 = 15$.
3. **Conclure** : un jeton reste seul, donc $15$ est impair.

::: resultat
Ranger $2$ par $2$, compter les paires, regarder ce qui reste, conclure : $15$ est impair.
:::

::: attention Erreur fréquente
Conclure sans regarder ce qui reste : c'est le jeton seul qui montre que le nombre est impair.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le chiffre des unités",
        "partie": _P[5],
        "enonce": r"Le nombre $841$ est impair.",
        "figure": "u4_enonce",
        "reponse": True,
        "explication": r"""1. **Le chiffre des unités** : dans $841$, c'est $1$ (figure).
2. **La règle** : un nombre est pair si ses unités sont $0$, $2$, $4$, $6$ ou $8$ ; $1$ n'en fait pas partie.
3. **Conclure** : $841$ est impair, même s'il commence par $8$.

::: resultat
Vrai : $841$ se termine par $1$, il est impair.
:::

::: attention Erreur fréquente
Regarder le premier chiffre ($8$) au lieu du chiffre des unités.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Les chaussettes de Lou",
        "partie": _P[4],
        "enonce": r"Lou a $23$ chaussettes. Elle les range par paires. Combien de paires complètes peut-elle faire ?",
        "figure": "u5_enonce",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["12", "46", "23"],
        "unite": "paires",
        "placeholder": "nombre",
        "explication": r"""1. **Former des paires** : on range les chaussettes $2$ par $2$ (figure).
2. **Compter** : $11$ paires font $22$ chaussettes ; il en reste $1$ seule : $22 + 1 = 23$.
3. **Conclure** : $11$ paires complètes ; une chaussette reste seule, donc $23$ est impair.

::: resultat
$11$ paires.
:::

::: attention Erreur fréquente
Compter la chaussette seule comme une paire ($12$), ou doubler au lieu de ranger $2$ par $2$ ($46$).
:::""",
        "figure_corrige": "u5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Des groupes égaux",
        "intro": "Reconnaître des groupes égaux, passer de l'addition à la multiplication, compter un rectangle de points.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
    {
        "titre": "Fois 0, fois 1 et les paires",
        "intro": "Multiplier par 1 et par 0, former des paires, dire si un nombre est pair ou impair.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
]}
