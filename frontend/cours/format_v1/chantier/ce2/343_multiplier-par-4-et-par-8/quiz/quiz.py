# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiplier par 4 et par 8 » (CE2, notion 343).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (sachets qui doublent ; chaînes de doubles avec « 1 fois, 2 fois, 4 fois, 8 fois » sous
chaque nombre ; tableau des produits par 4 ; seaux d'un problème).
Vérifications : verif_quiz.py (chaque chaîne de doubles refaite, nombre de doubles compté, produits recalculés,
vérification par décomposition refaite ; pièges recalculés : un double de moins, nombre de départ ajouté au lieu
d'un double, dizaines oubliées, double de trop).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Voir les groupes qui doublent",
    "Multiplier par quatre",
    "Multiplier par huit",
    "Choisir et contrôler",
    "Les doubles dans les problèmes",
]

_CHAPITRE = {
    "notion": 343,
    "titre": "Multiplier par 4 et par 8",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : doubler pour multiplier par 4
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Deux doubles",
        "partie": _P[0],
        "enonce": r"Un sachet contient $7$ jetons. On double le nombre de sachets, puis on le double encore : on obtient $7$, $14$, puis $28$ jetons. Combien de fois $7$ jetons a-t-on à la fin ?",
        "choix": [r"$4$ fois", r"$2$ fois", r"$3$ fois", r"$8$ fois"],
        "bonne": 0,
        "explication": r"""1. **Premier double** : $1$ sachet devient $2$ sachets ; $7 + 7 = 14$, c'est $2$ fois $7$ (figure).
2. **Deuxième double** : $2$ sachets deviennent $4$ sachets ; $14 + 14 = 28$, c'est $4$ fois $7$.
3. **Conclure** : deux doubles font $4$ fois le nombre de départ : $4 \times 7 = 28$.

::: resultat
On a $4$ fois $7$ jetons : $4 \times 7 = 28$.
:::

::: attention Erreur fréquente
Compter un « fois » par double et répondre $2$ fois : chaque double multiplie encore par $2$, donc $2 \times 2 = 4$.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trois doubles",
        "partie": _P[0],
        "enonce": r"$4 + 4 = 8$ ; $8 + 8 = 16$ ; $16 + 16 = 32$ : huit sachets de $4$ jetons font $32$ jetons.",
        "reponse": True,
        "explication": r"""1. **Compter les doubles** : on a doublé trois fois : $4$, $8$, $16$, $32$ (figure).
2. **Un, deux, quatre, huit** : un double donne $2$ fois, deux doubles $4$ fois, trois doubles $8$ fois.
3. **Conclure** : $8 \times 4 = 32$ ; huit sachets de $4$ jetons font bien $32$ jetons.

::: resultat
Vrai : $8 \times 4 = 32$.
:::

::: attention Erreur fréquente
Croire que trois doubles donnent $6$ fois : on multiplie par $2$ à chaque double, $2 \times 2 \times 2 = 8$.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fois quatre",
        "partie": _P[1],
        "enonce": r"Associer chaque produit à son résultat.",
        "gauche": [r"$21 \times 4$", r"$33 \times 4$", r"$38 \times 4$", r"$42 \times 4$"],
        "droite": [r"$84$", r"$132$", r"$152$", r"$168$"],
        "explication": r"""1. **Deux doubles** : multiplier par $4$, c'est doubler, puis doubler encore (figure).
2. **Les chaînes** : $21$, $42$, $84$ ; $33$, $66$, $132$ ; $38$, $76$, $152$ ; $42$, $84$, $168$.
3. **Contrôler** : $42 \times 4$ passe par $84$, mais ne s'y arrête pas ; il faut le second double, $84 + 84 = 168$.

::: resultat
$21 \times 4$ : $84$ ; $33 \times 4$ : $132$ ; $38 \times 4$ : $152$ ; $42 \times 4$ : $168$.
:::

::: attention Erreur fréquente
S'arrêter après un seul double : on n'a alors que $2$ fois le nombre, par exemple $42 \times 2 = 84$.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Compter les doubles",
        "partie": _P[1],
        "enonce": r"Pour $31 \times 4$, Hugo calcule $31 + 31 = 62$, puis $62 + 31 = 93$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Ce qu'a fait Hugo** : $62$, c'est $2$ fois $31$ ; en ajoutant $31$, il n'obtient que $3$ fois $31$ (figure).
2. **Le second double** : il faut doubler $62$ : $62 + 62 = 124$.
3. **Conclure** : $31 \times 4 = 124$, pas $93$.

::: resultat
Faux : $31 \times 4 = 124$.
:::

::: attention Erreur fréquente
Ajouter encore le nombre de départ au lieu de doubler : pour $4$ fois, il faut deux doubles.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un double qui passe la centaine",
        "partie": _P[1],
        "enonce": r"On calcule $55 \times 4$. Cocher les affirmations justes.",
        "choix": [r"On double deux fois : $55 + 55 = 110$, puis $110 + 110$.",
                  r"Le produit vaut $220$.",
                  r"Le premier double dépasse déjà $100$.",
                  r"Le produit vaut $165$.",
                  r"Il faut faire trois doubles."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Premier double** : $55 + 55 = 110$, qui dépasse déjà $100$ (figure).
2. **Second double** : $110 + 110 = 220$.
3. **Conclure** : deux doubles donnent $4$ fois : $55 \times 4 = 220$ ; $165$ n'est que $3$ fois $55$, et trois doubles donneraient $8$ fois.

::: resultat
Justes : on double deux fois, $55 + 55 = 110$, puis $110 + 110$ ; le produit vaut $220$ ; le premier double dépasse déjà $100$.
:::

::: attention Erreur fréquente
Faire un double de trop : trois doubles, c'est multiplier par $8$, pas par $4$.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : par 8, contrôler, problèmes
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trois doubles pour huit",
        "partie": _P[2],
        "enonce": r"Pour $41 \times 8$, on double trois fois : $82$, puis $164$, puis $328$.",
        "reponse": True,
        "explication": r"""1. **Premier et deuxième doubles** : $41 + 41 = 82$, puis $82 + 82 = 164$ (figure).
2. **Troisième double** : $164 + 164 = 328$.
3. **Conclure** : trois doubles font $8$ fois : $41 \times 8 = 328$.

::: resultat
Vrai : $41 \times 8 = 328$.
:::

::: attention Erreur fréquente
S'arrêter à $164$ : après deux doubles, on n'a que $4$ fois $41$.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ne pas s'arrêter trop tôt",
        "partie": _P[2],
        "enonce": r"Pour $29 \times 8$, Léa a déjà écrit $29$, $58$, $116$. Que lui reste-t-il à faire ?",
        "choix": [r"Doubler encore une fois : $116 + 116 = 232$.",
                  r"Rien : le produit est $116$.",
                  r"Ajouter $29$ : $116 + 29 = 145$.",
                  r"Doubler encore deux fois."],
        "bonne": 0,
        "explication": r"""1. **Compter les doubles déjà faits** : $29$ à $58$, puis $58$ à $116$ : deux doubles, donc $4$ fois $29$ (figure).
2. **Le double qui manque** : pour $8$ fois, il faut un troisième double : $116 + 116 = 232$.
3. **Conclure** : $29 \times 8 = 232$ ; un double de plus donnerait $16$ fois.

::: resultat
Il reste un double : $116 + 116 = 232$, donc $29 \times 8 = 232$.
:::

::: attention Erreur fréquente
S'arrêter après deux doubles : $116$, c'est $29 \times 4$, pas $29 \times 8$.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Doubler, puis vérifier",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $57 \times 8$, puis de sa vérification.",
        "etapes": [r"$57 + 57 = 114$",
                   r"$114 + 114 = 228$",
                   r"$228 + 228 = 456$",
                   r"Vérifier : $(50 \times 8) + (7 \times 8) = 400 + 56$, soit $456$ aussi."],
        "explication": r"""1. **Trois doubles** : $57$, puis $114$, puis $228$, puis $456$ ; chaque ligne double la précédente (figure).
2. **Vérifier par une décomposition** : $57 = 50 + 7$ ; $50 \times 8 = 400$ et $7 \times 8 = 56$.
3. **Comparer** : $400 + 56 = 456$, le même résultat que la chaîne de doubles.

::: resultat
$57 \to 114 \to 228 \to 456$, puis la vérification : $57 \times 8 = 456$.
:::

::: attention Erreur fréquente
Doubler le nombre de départ à chaque ligne : $57 + 57$ trois fois ne donne que $114$ ; on double toujours le dernier résultat.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Avec les dizaines",
        "partie": _P[3],
        "enonce": r"$7 \times 4 = 28$, donc $70 \times 4 = 28$.",
        "reponse": False,
        "explication": r"""1. **Voir les dizaines** : $70$, c'est $7$ dizaines ; $7 \times 4 = 28$ donne $28$ dizaines (figure).
2. **Convertir** : $28$ dizaines font $280$.
3. **Contrôler par les doubles** : $70$, $140$, $280$ ; on retrouve $70 \times 4 = 280$.

::: resultat
Faux : $70 \times 4 = 280$.
:::

::: attention Erreur fréquente
Oublier que l'on compte des dizaines : $28$ dizaines, ce n'est pas $28$ unités.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Seaux de roses",
        "partie": _P[4],
        "enonce": r"Un fleuriste a $8$ seaux de $39$ roses. Combien de roses a-t-il en tout ?",
        "figure": "v5_enonce",
        "nature": "nombre",
        "reponses": ["312"],
        "acceptees": ["312"],
        "refusees": ["156", "47"],
        "placeholder": "nombre",
        "unite": "roses",
        "explication": r"""1. **Repérer** : $8$ groupes égaux de $39$ roses, c'est $8 \times 39$, donc trois doubles (figure).
2. **Doubler** : $39 + 39 = 78$ ; $78 + 78 = 156$ ; $156 + 156 = 312$.
3. **Vérifier** : $(30 \times 8) + (9 \times 8) = 240 + 72 = 312$.

::: resultat
Le fleuriste a $312$ roses.
:::

::: attention Erreur fréquente
S'arrêter à $156$, qui ne compte que $4$ seaux : pour $8$ seaux, il faut trois doubles.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Doubler pour multiplier par 4",
        "intro": "Voir les groupes qui doublent, compter les doubles et multiplier par 4 avec deux doubles.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Par 8, contrôler et résoudre",
        "intro": "Multiplier par 8 avec trois doubles, choisir la méthode, vérifier et résoudre un problème.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
