# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Raisonner et démontrer » (3e, notion 250).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La recette de Yasmine : pour un entier n ≥ 2, le triangle de côtés 2n, n² − 1 et n² + 1 (en cm) est rectangle.
Conjecture et contre-exemple (deux questions), réciproque (deux questions), démonstration en géométrie sur le
triangle n = 4 (8, 15, 17), puis démonstration avec le calcul littéral : identité (n² − 1)² + (2n)² = (n² + 1)²
et périmètre 2n(n + 1), multiple de 4. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Conjecture, contre-exemple et démonstration",
    "Hypothèse, conclusion, réciproque et contraposée",
    "Démontrer en géométrie",
    "Démontrer avec le calcul littéral",
]
_CONJ, _RECI, _GEO, _LIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la recette des triangles rectangles",
    "intro": "Une épreuve en 8 questions : conjecture, contre-exemple, réciproque, démonstration en géométrie et avec des lettres.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Au club de mathématiques, Yasmine propose une recette pour fabriquer des triangles rectangles dont les côtés sont des nombres entiers : on choisit un entier $n$ supérieur ou égal à $2$, et on trace le triangle dont les côtés mesurent $2n$, $n^2 - 1$ et $n^2 + 1$ centimètres. Le plus grand côté mesure toujours $n^2 + 1$.

Le tableau donne ses premiers essais. Elle écrit la propriété P : « Si un triangle est obtenu par la recette, alors il est rectangle. »""",
    "contexte_figure": "x_recette",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Quatre essais réussis",
            "partie": _CONJ,
            "enonce": r"Pour $n = 2$, $3$, $4$ et $5$, le carré du plus grand côté est égal à la somme des carrés des deux autres (tableau). Que peut-on dire de la propriété P à ce stade ?",
            "choix": [
                r"C'est une conjecture : il reste à la démontrer pour tous les entiers $n \geq 2$.",
                r"Elle est démontrée pour tous les entiers $n \geq 2$.",
                r"Elle est fausse, car on ne l'a pas testée pour $n = 6$.",
                r"Elle est démontrée, car quatre essais suffisent.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce que prouvent les essais** : chaque ligne du tableau montre un triangle rectangle, mais seulement pour $4$ valeurs de $n$ (figure).
2. **Ce qui manque** : il y a une infinité d'entiers $n \geq 2$ ; des exemples, même nombreux, ne prouvent jamais une affirmation générale.
3. **Conclure** : P est une conjecture ; pour la prouver, il faut une démonstration avec la lettre $n$. Un cas non testé ne la rend pas fausse : il faudrait un contre-exemple.

::: resultat
À ce stade, P est une conjecture : il reste à la démontrer.
:::

::: attention Erreur fréquente
Croire que plusieurs exemples démontrent une propriété : seule une démonstration valable pour tout $n$ la prouve.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un contre-exemple",
            "partie": _CONJ,
            "enonce": r"Paul affirme : « Avec la recette, le plus grand côté mesure toujours un nombre impair de centimètres. » Affirmation : « Le cas $n = 3$ est un contre-exemple à l'affirmation de Paul. »",
            "reponse": True,
            "explication": r"""1. **Le cas $n = 3$** : les côtés mesurent $2 \times 3 = 6$, $3^2 - 1 = 8$ et $3^2 + 1 = 10$ cm (figure).
2. **Le plus grand côté** mesure $10$ cm : $10$ est un nombre pair.
3. **Conclure** : un seul cas où l'affirmation de Paul est fausse suffit ; $n = 3$ est bien un contre-exemple, et l'affirmation de Paul est fausse.

::: resultat
Vrai : pour $n = 3$, le plus grand côté mesure $10$ cm, un nombre pair.
:::

::: attention Erreur fréquente
Tester seulement $n = 2$ ($5$ cm, impair) puis conclure que Paul a raison : il faut chercher un cas où l'affirmation tombe en défaut.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La réciproque de P",
            "partie": _RECI,
            "enonce": r"Quelle est la réciproque de la propriété P ?",
            "choix": [
                r"« Si un triangle est rectangle, alors il est obtenu par la recette. »",
                r"« Si un triangle n'est pas rectangle, alors il n'est pas obtenu par la recette. »",
                r"« Si un triangle n'est pas obtenu par la recette, alors il n'est pas rectangle. »",
                r"« Si un triangle est obtenu par la recette, alors il est rectangle. »",
            ],
            "bonne": 0,
            "explication": r"""1. **Hypothèse et conclusion de P** : l'hypothèse est « le triangle est obtenu par la recette », la conclusion est « il est rectangle » (figure).
2. **La réciproque** échange l'hypothèse et la conclusion : « Si un triangle est rectangle, alors il est obtenu par la recette. »
3. **Les autres phrases** : « si pas rectangle, alors pas obtenu par la recette » est la contraposée ; « si pas obtenu par la recette, alors pas rectangle » n'est ni l'une ni l'autre ; la dernière phrase est P elle-même.

::: resultat
La réciproque de P est : « Si un triangle est rectangle, alors il est obtenu par la recette. »
:::

::: attention Erreur fréquente
Confondre la réciproque (on échange) et la contraposée (on échange et on nie les deux parties).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le triangle 12, 16, 20",
            "partie": _RECI,
            "enonce": r"Un triangle a des côtés de $12$ cm, $16$ cm et $20$ cm. Cocher les affirmations vraies.",
            "choix": [
                r"Ce triangle est rectangle.",
                r"Ce triangle est obtenu par la recette de Yasmine.",
                r"Ce triangle est un contre-exemple à la réciproque de P.",
                r"Ce triangle est un contre-exemple à la propriété P.",
                r"La réciproque de P est vraie.",
            ],
            "bonnes": [0, 2],
            "explication": r"""1. **Rectangle ?** Le plus grand côté mesure $20$ cm : $20^2 = 400$ et $12^2 + 16^2 = 144 + 256 = 400$. D'après la réciproque du théorème de Pythagore, le triangle est rectangle (vrai) (figure).
2. **Obtenu par la recette ?** Son plus grand côté vaudrait $n^2 + 1 = 20$, donc $n^2 = 19$ : aucun entier n'a pour carré $19$. Il n'est pas obtenu par la recette (faux).
3. **Contre-exemple** : il est rectangle sans être obtenu par la recette, donc il réfute la réciproque de P (vrai), qui est fausse (faux). Il ne réfute pas P, qui ne parle que des triangles de la recette (faux).

::: resultat
Vraies : ce triangle est rectangle ; il est un contre-exemple à la réciproque de P.
:::

::: attention Erreur fréquente
Croire qu'un contre-exemple à la réciproque rend P fausse : une propriété vraie peut avoir une réciproque fausse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démontrer pour n = 4",
            "partie": _GEO,
            "enonce": r"Avec $n = 4$, Yasmine trace le triangle $ABC$ tel que $AB = 8$ cm, $BC = 15$ cm et $AC = 17$ cm (figure). Ranger dans l'ordre les phrases de sa démonstration.",
            "figure": "x5_enonce",
            "etapes": [
                r"On repère le plus grand côté : $[AC]$.",
                r"On calcule $AC^2 = 289$ et $AB^2 + BC^2 = 64 + 225 = 289$.",
                r"Or, si le carré du plus grand côté est égal à la somme des carrés des deux autres côtés, alors le triangle est rectangle.",
                r"Donc le triangle $ABC$ est rectangle en $B$.",
            ],
            "explication": r"""1. **On sait que** : on repère d'abord le plus grand côté $[AC]$, puis on calcule $AC^2 = 17^2 = 289$ et $AB^2 + BC^2 = 8^2 + 15^2 = 64 + 225 = 289$ : les deux nombres sont égaux (figure).
2. **Or** : on cite la propriété utilisée, ici la réciproque du théorème de Pythagore, en entier.
3. **Donc** : la conclusion vient en dernier ; l'angle droit est en $B$, le sommet opposé au plus grand côté $[AC]$.

::: resultat
Plus grand côté $[AC]$ ; calculs $289 = 289$ ; propriété « Or… » ; conclusion « $ABC$ est rectangle en $B$ ».
:::

::: attention Erreur fréquente
Écrire la conclusion avant d'avoir vérifié l'égalité, ou citer le théorème de Pythagore au lieu de sa réciproque.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une droite parallèle",
            "partie": _GEO,
            "enonce": r"Yasmine trace la droite $(d)$ qui passe par $A$ et qui est perpendiculaire à $(AB)$ (figure). Que peut-on démontrer ?",
            "figure": "x6_enonce",
            "choix": [
                r"Les droites $(d)$ et $(BC)$ sont parallèles.",
                r"Les droites $(d)$ et $(BC)$ sont perpendiculaires.",
                r"Les droites $(d)$ et $(BC)$ se coupent en $C$.",
                r"Rien, sans mesurer sur la figure.",
            ],
            "bonne": 0,
            "explication": r"""1. **Une donnée démontrée** : la question précédente a prouvé que $ABC$ est rectangle en $B$, donc $(BC) \perp (AB)$ (figure).
2. **Une donnée de l'énoncé** : $(d) \perp (AB)$.
3. **La propriété** : si deux droites sont perpendiculaires à une même droite, alors elles sont parallèles. Donc $(d) \parallel (BC)$.

::: resultat
Les droites $(d)$ et $(BC)$ sont parallèles.
:::

::: attention Erreur fréquente
Se contenter de « on voit qu'elles sont parallèles » : il faut citer les deux angles droits et la propriété.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La démonstration avec n",
            "partie": _LIT,
            "enonce": r"Pour démontrer P, Yasmine développe et réduit $(n^2 - 1)^2 + (2n)^2$. Quelle expression obtient-elle ?",
            "nature": "expression",
            "variable": "n",
            "reponses": ["n^4+2n^2+1"],
            "acceptees": ["n^4+2n^2+1", "n^4 + 2n^2 + 1", "1+2n^2+n^4", "(n^2+1)^2"],
            "refusees": ["n^4+1", "n^4+4n^2+1", "n^4-2n^2+1", "n^4+2n^2-1"],
            "placeholder": "expression en n",
            "explication": r"""1. **Premier carré** : $(n^2 - 1)^2 = n^4 - 2n^2 + 1$, avec l'identité $(a - b)^2 = a^2 - 2ab + b^2$ (figure).
2. **Second carré** : $(2n)^2 = 4n^2$, puis la somme : $n^4 - 2n^2 + 1 + 4n^2 = n^4 + 2n^2 + 1$.
3. **Conclure** : $n^4 + 2n^2 + 1 = (n^2 + 1)^2$, le carré du plus grand côté. D'après la réciproque du théorème de Pythagore, le triangle est rectangle pour **tout** entier $n \geq 2$ : P est démontrée.

::: resultat
$(n^2 - 1)^2 + (2n)^2 = n^4 + 2n^2 + 1$, c'est-à-dire $(n^2 + 1)^2$.
:::

::: attention Erreur fréquente
Écrire $(n^2 - 1)^2 = n^4 + 1$ ou $n^4 - 1$ : on oublie le double produit $-2n^2$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le périmètre",
            "partie": _LIT,
            "enonce": r"Le périmètre du triangle obtenu par la recette vaut $2n + (n^2 - 1) + (n^2 + 1) = 2n^2 + 2n$ cm. Pour tout entier $n \geq 2$, ce périmètre est :",
            "choix": [r"un multiple de $4$.", r"un nombre impair.", r"un multiple de $3$.", r"un carré parfait."],
            "bonne": 0,
            "explication": r"""1. **Factoriser** : $2n^2 + 2n = 2n(n + 1)$ (figure).
2. **Raisonner par cas** : si $n$ est pair, $n(n + 1)$ est pair ; si $n$ est impair, $n + 1$ est pair, donc $n(n + 1)$ est pair. Dans les deux cas, $n(n + 1) = 2k$ avec $k$ entier, et le périmètre vaut $2 \times 2k = 4k$ : un multiple de $4$.
3. **Les autres choix** : le périmètre est pair, donc pas impair ; $n = 4$ donne $40$, qui n'est pas un multiple de $3$ ; $n = 2$ donne $12$, qui n'est pas un carré.

::: resultat
Le périmètre est toujours un multiple de $4$.
:::

::: attention Erreur fréquente
S'arrêter à $2n(n + 1)$, « pair » : il faut encore voir que $n(n + 1)$ est pair pour obtenir un multiple de $4$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
