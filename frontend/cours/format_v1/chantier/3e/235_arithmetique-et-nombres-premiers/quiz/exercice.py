# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Arithmétique et nombres premiers » (3e, notion 235).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le marché de Noël du collège : 308 sablés (2² × 7 × 11) et 396 chocolats (2² × 3² × 11) ; boîtes de 5 chocolats
(396 = 5 × 79 + 1) ; 319 visiteurs (319 = 11 × 29) ; 308/396 = 7/9 ; 44 sachets de 7 sablés et 9 chocolats ;
guirlandes de 32 s (2⁵) et 56 s (2³ × 7), ensemble toutes les 224 s = 3 min 44 s, 8 fois entre 17 h 00 et 17 h 30.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Multiples, diviseurs et division euclidienne",
    "Les nombres premiers",
    "La décomposition en produit de facteurs premiers",
    "Les fractions irréductibles",
    "Problèmes de partages et de rencontres",
]
_DIV, _PREM, _DEC, _FRAC, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le marché de Noël",
    "intro": "Une épreuve en 8 questions : division euclidienne, nombre premier, décomposition, fraction irréductible, partage en sachets et rencontre de deux guirlandes.",
    "duree": 25,
    "parties": [_DIV, _PREM, _DEC, _FRAC, _PB],
    "contexte": r"""Pour le marché de Noël du collège, les élèves ont reçu $308$ sablés et $396$ chocolats.

Leur stand est décoré de deux guirlandes lumineuses, allumées ensemble à 17 h 00 : la guirlande dorée recommence son cycle toutes les $32$ s, la guirlande bleue toutes les $56$ s.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Des boîtes de chocolats",
            "partie": _DIV,
            "enonce": r"Les élèves rangent d'abord les $396$ chocolats dans des boîtes de $5$. Combien de boîtes complètes obtiennent-ils, et combien de chocolats reste-t-il ?",
            "choix": [
                r"$79$ boîtes, et il reste $1$ chocolat",
                r"$78$ boîtes, et il reste $6$ chocolats",
                r"$80$ boîtes, et il manque $4$ chocolats",
                r"$79{,}2$ boîtes",
            ],
            "bonne": 0,
            "explication": r"""1. **La division euclidienne** : on cherche $q$ et $r$ tels que $396 = 5 \times q + r$, avec $0 \le r < 5$ (figure).
2. **Calculer** : $5 \times 79 = 395$, donc $396 = 5 \times 79 + 1$, et $1 < 5$.
3. **Interpréter** : $79$ boîtes complètes et $1$ chocolat en trop ; $396 \div 5 = 79{,}2$ n'est pas un nombre de boîtes.

::: resultat
$396 = 5 \times 79 + 1$ : $79$ boîtes complètes, il reste $1$ chocolat.
:::

::: attention Erreur fréquente
Garder un reste de $6$ ($396 = 5 \times 78 + 6$) : le reste doit être strictement inférieur au diviseur ; avec $6$ chocolats, on remplit une boîte de plus.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le nombre de visiteurs",
            "partie": _PREM,
            "enonce": r"Le premier soir, $319$ personnes ont visité le stand. Affirmation : « $319$ est un nombre premier. »",
            "reponse": False,
            "explication": r"""1. **Les premiers tests** : $319$ est impair ; $3 + 1 + 9 = 13$ n'est pas divisible par $3$ ; il ne finit ni par $0$ ni par $5$ ; $319 = 7 \times 45 + 4$ (figure).
2. **Tester $11$** : $11 \times 29 = 319$ ; $319$ a donc un diviseur autre que $1$ et lui-même.
3. **Conclure** : $319 = 11 \times 29$ n'est pas premier ; l'affirmation est fausse.

::: resultat
Faux : $319 = 11 \times 29$.
:::

::: attention Erreur fréquente
S'arrêter après $2$, $3$, $5$ et $7$ : il faut tester tous les nombres premiers $p$ tels que $p \times p \le 319$, donc jusqu'à $17$ ($17 \times 17 = 289$).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Décomposer le nombre de chocolats",
            "partie": _DEC,
            "enonce": r"On décompose $396$ en produit de facteurs premiers. Quel est le plus grand facteur premier de cette décomposition ?",
            "nature": "nombre",
            "reponses": ["11"],
            "acceptees": ["11"],
            "refusees": ["99", "33", "9"],
            "unite": "",
            "placeholder": "facteur premier",
            "explication": r"""1. **Diviser par $2$** : $396 = 2 \times 198 = 2 \times 2 \times 99$, et $99$ est impair (figure).
2. **Diviser par $3$** : $9 + 9 = 18$, donc $99 = 3 \times 33 = 3 \times 3 \times 11$, et $11$ est premier.
3. **Conclure** : $396 = 2^2 \times 3^2 \times 11$ ; contrôle : $4 \times 9 \times 11 = 396$. Le plus grand facteur premier est $11$.

::: resultat
$396 = 2^2 \times 3^2 \times 11$ : le plus grand facteur premier est $11$.
:::

::: attention Erreur fréquente
Répondre $99$ ou $33$ : ces nombres ne sont pas premiers ($99 = 9 \times 11$ et $33 = 3 \times 11$), la décomposition n'est pas finie.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La fraction de sablés",
            "partie": _FRAC,
            "enonce": r"Quelle est l'écriture irréductible de la fraction $\dfrac{308}{396}$ ?",
            "choix": [
                r"$\dfrac{7}{9}$",
                r"$\dfrac{154}{198}$",
                r"$\dfrac{77}{99}$",
                r"$\dfrac{14}{18}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Décomposer** : $308 = 2^2 \times 7 \times 11$ et $396 = 2^2 \times 3^2 \times 11$ (figure).
2. **Simplifier par tous les facteurs communs** : $2^2$ et $11$, soit $44$ : $\dfrac{308}{396} = \dfrac{7 \times 44}{9 \times 44} = \dfrac{7}{9}$.
3. **Contrôler** : $7$ et $9 = 3^2$ n'ont aucun facteur premier commun, donc $\dfrac{7}{9}$ est irréductible.

::: resultat
$\dfrac{308}{396} = \dfrac{7}{9}$.
:::

::: attention Erreur fréquente
S'arrêter à $\dfrac{154}{198}$, $\dfrac{77}{99}$ ou $\dfrac{14}{18}$ : il reste un facteur commun ($2$ ou $11$) ; on simplifie par tous les facteurs premiers communs.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le plus grand nombre de sachets",
            "partie": _PB,
            "enonce": r"Les élèves veulent préparer le plus grand nombre possible de sachets identiques, en utilisant tous les sablés et tous les chocolats. Ranger dans l'ordre les étapes de la résolution.",
            "etapes": [
                r"Décomposer : $308 = 2^2 \times 7 \times 11$ et $396 = 2^2 \times 3^2 \times 11$.",
                r"Garder les facteurs premiers communs, avec le plus petit exposant : $2^2$ et $11$.",
                r"Le plus grand diviseur commun vaut $2^2 \times 11 = 44$ : on fait $44$ sachets.",
                r"Chaque sachet contient $308 \div 44 = 7$ sablés et $396 \div 44 = 9$ chocolats.",
                r"On ne peut pas faire mieux : $7$ et $9$ n'ont aucun facteur premier commun.",
            ],
            "explication": r"""1. **Un diviseur commun** : le nombre de sachets doit diviser $308$ et $396$, sinon il resterait des sablés ou des chocolats (figure).
2. **Le plus grand** : facteurs communs $2^2$ et $11$, avec le plus petit exposant : $2^2 \times 11 = 44$ sachets, de $7$ sablés et $9$ chocolats.
3. **Justifier** : $7$ et $9$ n'ont aucun facteur commun, donc aucun nombre de sachets plus grand ne convient.

::: resultat
Décomposer → facteurs communs → $44$ sachets → $7$ sablés et $9$ chocolats par sachet → justification.
:::

::: attention Erreur fréquente
Donner un partage possible (par exemple $4$ sachets) sans prouver qu'il est le plus grand : il faut montrer que les quotients n'ont plus de facteur commun.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "D'autres façons de partager",
            "partie": _PB,
            "enonce": r"Les élèves envisagent d'autres nombres de sachets identiques, toujours en utilisant tout. Cocher les affirmations vraies.",
            "choix": [
                r"On peut faire $22$ sachets identiques, de $14$ sablés et $18$ chocolats.",
                r"On peut faire $36$ sachets identiques.",
                r"On peut faire $88$ sachets identiques.",
                r"Le nombre de sachets doit être un diviseur commun de $308$ et $396$.",
                r"Avec $44$ sachets, chaque sachet contient $16$ friandises.",
            ],
            "bonnes": [0, 3, 4],
            "explication": r"""1. **La condition** : le nombre de sachets doit diviser $308$ et $396$ (vrai) ; ce sont les diviseurs de $44$ : $1$, $2$, $4$, $11$, $22$ et $44$ (figure).
2. **Tester** : $308 \div 22 = 14$ et $396 \div 22 = 18$ (vrai) ; $308 \div 36$ et $308 \div 88 = 3{,}5$ ne tombent pas juste (faux).
3. **La composition** : avec $44$ sachets, chacun contient $7 + 9 = 16$ friandises (vrai).

::: resultat
Vraies : $22$ sachets de $14$ sablés et $18$ chocolats ; le nombre de sachets est un diviseur commun de $308$ et $396$ ; $44$ sachets de $16$ friandises.
:::

::: attention Erreur fréquente
Prendre un nombre qui divise un seul des deux stocks : $36$ divise $396$ ($396 = 36 \times 11$), mais pas $308$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les deux guirlandes",
            "partie": _PB,
            "enonce": r"Au bout de combien de secondes les deux guirlandes recommencent-elles leur cycle ensemble pour la première fois après 17 h 00 ?",
            "nature": "nombre",
            "reponses": ["224"],
            "acceptees": ["224"],
            "refusees": ["1792", "8", "88"],
            "unite": "s",
            "placeholder": "durée",
            "explication": r"""1. **Un multiple commun** : la dorée recommence aux multiples de $32$ s, la bleue aux multiples de $56$ s ; elles se retrouvent à un multiple commun (figure).
2. **Décomposer** : $32 = 2^5$ et $56 = 2^3 \times 7$ ; on prend tous les facteurs, avec le plus grand exposant : $2^5 \times 7 = 224$.
3. **Contrôler** : $224 = 32 \times 7 = 56 \times 4$, et $7$ et $4$ n'ont aucun facteur commun : aucun multiple commun plus petit.

::: resultat
Les guirlandes recommencent ensemble au bout de $224$ s.
:::

::: attention Erreur fréquente
Multiplier $32 \times 56 = 1\,792$ : c'est un multiple commun, mais pas le plus petit ; on prend chaque facteur premier une seule fois, avec le plus grand exposant.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les rencontres de la soirée",
            "partie": _PB,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$224 = 2^5 \times 7$",
                r"Les guirlandes recommencent ensemble à 17 h 03 min 44 s.",
                r"Entre 17 h 00 et 17 h 30, elles recommencent ensemble $8$ fois (sans compter 17 h 00).",
                r"Elles recommencent ensemble pour la première fois au bout de $1\,792$ s.",
                r"Pendant ces $224$ s, la guirlande dorée fait $4$ cycles.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La décomposition** : $224 = 2 \times 112 = 2^5 \times 7$ (vrai) ; c'est le plus petit multiple commun, pas $1\,792$ (faux) (figure).
2. **L'heure** : $224$ s $= 3 \times 60 + 44$ s, soit $3$ min $44$ s : 17 h 03 min 44 s (vrai) ; la dorée fait $224 \div 32 = 7$ cycles, pas $4$ (faux).
3. **Compter** : $30$ min $= 1\,800$ s et $1\,800 = 224 \times 8 + 8$ : $8$ rencontres après 17 h 00 (vrai).

::: resultat
Vraies : $224 = 2^5 \times 7$ ; elles recommencent ensemble à 17 h 03 min 44 s ; $8$ fois entre 17 h 00 et 17 h 30.
:::

::: attention Erreur fréquente
Inverser les cycles : la dorée, plus rapide, fait $7$ cycles de $32$ s pendant que la bleue en fait $4$ de $56$ s.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
