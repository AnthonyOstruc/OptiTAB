# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Distinguer « de plus » et « fois plus » » (CE2, notion 350).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (bandes : la référence, puis un supplément ou des bandes égales répétées ; l'écart en
pointillés ; cubes comptés un par un ; tableau « de plus » / « fois autant »).
Vérifications : verif_quiz.py (chaque calcul refait, bandes relues : nombre de bandes égales, supplément, écart ;
pièges recalculés : « fois plus » pris pour un ajout, « de plus » pris pour une multiplication, « fois moins » pris
pour un retrait, écart pris pour un nombre de groupes, arrêt à l'étape intermédiaire).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Un supplément ou des groupes égaux ?",
    "Trouver la grande quantité",
    "Retrouver la petite quantité",
    "Lire qui possède la grande quantité",
    "Vérifier",
]

_CHAPITRE = {
    "notion": 350,
    "titre": "Distinguer « de plus » et « fois plus »",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : ajouter ou multiplier
    {
        "id": "p1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un supplément",
        "partie": _P[0],
        "enonce": r"Ana a $5$ perles. Jade en a $4$ de plus qu'Ana. Combien de perles a Jade ?",
        "choix": [r"$9$ perles", r"$20$ perles", r"$1$ perle", r"$4$ perles"],
        "bonne": 0,
        "explication": r"""1. **La référence** : les $5$ perles d'Ana (figure).
2. **Un supplément** : « $4$ de plus », c'est $4$ perles ajoutées, pas $4$ groupes.
3. **Calculer** : $5 + 4 = 9$ perles.

::: resultat
Jade a $9$ perles : $5 + 4 = 9$.
:::

::: attention Erreur fréquente
Multiplier : $4 \times 5 = 20$ correspondrait à « $4$ fois autant », pas à « $4$ de plus ».
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un prix plusieurs fois plus élevé",
        "partie": _P[1],
        "enonce": r"Une gomme coûte $2$ €. Un cartable coûte $8$ fois plus cher. Le cartable coûte $16$ €.",
        "reponse": True,
        "explication": r"""1. **La référence** : le prix de la gomme, $2$ € (figure).
2. **Des groupes égaux** : « $8$ fois plus cher », c'est $8$ fois le prix de la gomme.
3. **Calculer** : $8 \times 2 = 16$ €.

::: resultat
Vrai : le cartable coûte $8 \times 2 = 16$ €.
:::

::: attention Erreur fréquente
Ajouter $8$ € : $2 + 8 = 10$ € serait « $8$ € de plus », pas « $8$ fois plus cher ».
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le même nombre, deux sens",
        "partie": _P[0],
        "enonce": r"Léo a $9$ jetons. Associer chaque collection à son nombre de jetons.",
        "gauche": [r"$3$ jetons de plus que Léo",
                   r"$3$ fois autant que Léo",
                   r"$5$ jetons de plus que Léo",
                   r"$5$ fois autant que Léo"],
        "droite": [r"$12$", r"$27$", r"$14$", r"$45$"],
        "explication": r"""1. **La référence** : les $9$ jetons de Léo (figure).
2. **De plus : on ajoute** : $9 + 3 = 12$ et $9 + 5 = 14$.
3. **Fois autant : on multiplie** : $3 \times 9 = 27$ et $5 \times 9 = 45$.

::: resultat
$3$ de plus : $12$ ; $3$ fois autant : $27$ ; $5$ de plus : $14$ ; $5$ fois autant : $45$.
:::

::: attention Erreur fréquente
Lire seulement le nombre : $3$ compte des jetons ajoutés dans « $3$ de plus », mais des groupes égaux dans « $3$ fois autant ».
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Fois plus, pas de plus",
        "partie": _P[1],
        "enonce": r"Un petit seau contient $6$ litres. Un grand seau contient $4$ fois plus d'eau. Paul dit : « Le grand seau contient $10$ litres. »",
        "reponse": False,
        "explication": r"""1. **La référence** : le petit seau, $6$ litres (figure).
2. **Des groupes égaux** : le grand seau contient autant que $4$ petits seaux : $4 \times 6 = 24$ litres.
3. **Le calcul de Paul** : $6 + 4 = 10$ ajoute $4$ litres ; ce serait « $4$ litres de plus ».

::: resultat
Faux : le grand seau contient $4 \times 6 = 24$ litres.
:::

::: attention Erreur fréquente
Ajouter le nombre de fois : « $4$ fois plus » se calcule par une multiplication, pas par une addition.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une masse sept fois plus grande",
        "partie": _P[1],
        "enonce": r"Une pomme pèse $120$ g. Un melon pèse $7$ fois plus. Cocher les affirmations justes.",
        "choix": [r"Le melon pèse $7 \times 120 = 840$ g.",
                  r"Le melon pèse autant que $7$ pommes.",
                  r"On contrôle : $840 \div 7 = 120$.",
                  r"Le melon pèse $120 + 7 = 127$ g.",
                  r"La pomme pèse $7$ fois plus que le melon."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Dessiner** : une bande pour la pomme, puis $7$ bandes égales pour le melon (figure).
2. **Calculer** : $7 \times 120 = 840$ g ; le melon pèse autant que $7$ pommes.
3. **Contrôler** : $840 \div 7 = 120$ ; on retrouve la masse de la pomme. C'est le melon le plus lourd, pas la pomme.

::: resultat
Justes : le melon pèse $7 \times 120 = 840$ g ; il pèse autant que $7$ pommes ; on contrôle avec $840 \div 7 = 120$.
:::

::: attention Erreur fréquente
Ajouter $7$ g : $127$ g serait « $7$ g de plus », pas « $7$ fois plus ».
:::""",
        "figure_corrige": "p5_corrige",
    },
    # ================================================================ quiz 2 : la petite quantité et le contrôle
    {
        "id": "r1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Partager la grande quantité",
        "partie": _P[2],
        "enonce": r"Une boîte contient $42$ crayons, soit $6$ fois plus qu'une trousse. La trousse contient $7$ crayons.",
        "reponse": True,
        "explication": r"""1. **La grande quantité** : la boîte, $42$ crayons ; elle vaut $6$ trousses égales (figure).
2. **Partager** : $42 \div 6 = 7$ crayons dans la trousse.
3. **Vérifier** : $6 \times 7 = 42$ ; on retrouve la boîte.

::: resultat
Vrai : la trousse contient $42 \div 6 = 7$ crayons.
:::

::: attention Erreur fréquente
Multiplier $42$ par $6$ : on cherche la petite quantité, il faut partager, pas répéter.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fois moins",
        "partie": _P[2],
        "enonce": r"Léo a $30$ images. Zoé en a $5$ fois moins. Combien d'images a Zoé ?",
        "choix": [r"$6$ images", r"$25$ images", r"$150$ images", r"$35$ images"],
        "bonne": 0,
        "explication": r"""1. **La grande quantité** : les $30$ images de Léo valent $5$ collections comme celle de Zoé (figure).
2. **Partager** : $30 \div 5 = 6$ images.
3. **Vérifier** : $5 \times 6 = 30$ ; on retrouve les images de Léo.

::: resultat
Zoé a $6$ images : $30 \div 5 = 6$.
:::

::: attention Erreur fréquente
Retirer $5$ : $30 - 5 = 25$ correspondrait à « $5$ images de moins », pas à « $5$ fois moins ».
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Vérifier avec une phrase juste",
        "partie": _P[4],
        "enonce": r"Max a $41$ cartes, soit $16$ cartes de plus que Léa. Remettre dans l'ordre les étapes pour trouver les cartes de Léa.",
        "etapes": [r"Lire : Max a $16$ cartes de plus, donc Max a la grande quantité.",
                   r"Reconnaître un supplément : l'écart entre Max et Léa vaut $16$ cartes.",
                   r"Retirer l'écart : $41 - 16 = 25$ cartes pour Léa.",
                   r"Vérifier : $25 + 16 = 41$ redonne bien les cartes de Max."],
        "explication": r"""1. **Lire la comparaison** : « de plus » se rapporte à Max ; Léa a la petite quantité (figure).
2. **Retirer l'écart** : $41 - 16 = 25$ cartes.
3. **Vérifier** : on rejoue la phrase : $25 + 16 = 41$ ; Max a bien $16$ cartes de plus que Léa.

::: resultat
Lire, reconnaître l'écart, retirer ($41 - 16 = 25$), puis vérifier : Léa a $25$ cartes.
:::

::: attention Erreur fréquente
Ajouter parce qu'on lit « de plus » : on cherche la petite quantité, il faut retirer l'écart.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Écart ou nombre de fois ?",
        "partie": _P[3],
        "enonce": r"Hugo a $9$ cartes et Mia en a $27$. Mia dit : « J'ai $18$ cartes de plus que toi, donc j'en ai $18$ fois autant. »",
        "reponse": False,
        "explication": r"""1. **L'écart** : $27 - 9 = 18$ ; Mia a bien $18$ cartes de plus (figure).
2. **Les groupes** : $3 \times 9 = 27$ ; la collection de Mia vaut $3$ collections de Hugo.
3. **Conclure** : Mia a $3$ fois autant de cartes, pas $18$ fois autant.

::: resultat
Faux : Mia a $18$ cartes de plus, et $3$ fois autant, car $3 \times 9 = 27$.
:::

::: attention Erreur fréquente
Prendre l'écart pour un nombre de fois : l'écart se trouve en retirant, le nombre de fois en cherchant des groupes égaux.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux comparaisons",
        "partie": _P[2],
        "enonce": r"Sam a $36$ billes. Léa en a $4$ fois moins que Sam. Tom en a $6$ de plus que Léa. Combien de billes a Tom ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["38", "9"],
        "placeholder": "nombre",
        "unite": "billes",
        "explication": r"""1. **Léa, fois moins** : on partage les billes de Sam en $4$ parts égales : $36 \div 4 = 9$ billes (figure).
2. **Tom, de plus** : on ajoute l'écart à Léa : $9 + 6 = 15$ billes.
3. **Vérifier** : $4 \times 9 = 36$ et $15 - 6 = 9$ ; les deux phrases sont respectées.

::: resultat
Tom a $15$ billes : $36 \div 4 = 9$, puis $9 + 6 = 15$.
:::

::: attention Erreur fréquente
Retirer $4$ au lieu de partager : $36 - 4 = 32$ donnerait $38$ billes pour Tom. Et $9$ ne compte que les billes de Léa.
:::""",
        "figure_corrige": "r5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ajouter ou multiplier ?",
        "intro": "Reconnaître un supplément ou des groupes égaux, puis trouver la grande quantité.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
    {
        "titre": "La petite quantité et le contrôle",
        "intro": "Retrouver la petite quantité en retirant ou en partageant, lire qui a le plus et vérifier sa réponse.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
]}
