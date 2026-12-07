# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Multiples, diviseurs et partages » (5e, notion 262).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (divisions posées, objets rangés par paquets, rectangles de diviseurs, chiffres et
critères, tests de primalité, diviseurs communs, frise des rendez-vous).
Vérifications : verif_quiz.py (divisions euclidiennes, diviseurs, critères, nombres premiers, diviseurs et multiples
communs recalculés ; données absentes du cours, des exercices et de la fiche).
Parties = sections I à V du cours (cours_257.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_262", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 262,
    "titre": "Multiples, diviseurs et partages",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : division euclidienne, multiples et diviseurs
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des crayons dans des pots",
        "partie": _P[0],
        "enonce": r"On range $59$ crayons dans des pots de $8$. Quelle égalité est la division euclidienne de $59$ par $8$ ?",
        "choix": [
            r"$59 = 8 \times 7 + 3$",
            r"$59 = 8 \times 6 + 11$",
            r"$59 = 8 \times 8 - 5$",
            r"$59 = 3 \times 19 + 2$",
        ],
        "bonne": 0,
        "explication": r"""1. **Remplir les pots** : $8 \times 7 = 56$ crayons remplissent $7$ pots ; un $8^\text{e}$ pot demanderait $64$ crayons (figure).
2. **Le reste** : $59 - 56 = 3$ crayons restent, et $3 < 8$.
3. **L’égalité** : $59 = 8 \times 7 + 3$, avec un quotient $7$ et un reste $3$ plus petit que le diviseur $8$.

::: resultat
$59 = 8 \times 7 + 3$
:::

::: attention Erreur fréquente
Choisir $59 = 8 \times 6 + 11$ : l’égalité est juste, mais avec $11$ crayons restants on peut encore remplir un pot ; le reste doit être plus petit que $8$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un diviseur",
        "partie": _P[1],
        "enonce": r"$6$ est un diviseur de $78$.",
        "reponse": True,
        "explication": r"""1. **La division** : on divise $78$ par $6$ (figure).
2. **Le reste** : $78 = 6 \times 13 + 0$ : le reste est nul.
3. **La conclusion** : $78 = 6 \times 13$, donc $6$ divise $78$ ($78$ est un multiple de $6$) : l’affirmation est vraie.

::: resultat
Vrai : $78 = 6 \times 13$.
:::

::: attention Erreur fréquente
Inverser les mots : $6$ est un **diviseur** de $78$, et c’est $78$ qui est un **multiple** de $6$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le reste d’une division",
        "partie": _P[0],
        "enonce": r"Quel est le reste de la division euclidienne de $317$ par $8$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "reste",
        "acceptees": ["5"],
        "refusees": ["39", "13", "39,625"],
        "explication": r"""1. **Poser la division** : dans $31$, il y a $3$ fois $8$ ($24$), reste $7$ ; on abaisse le $7$ : dans $77$, il y a $9$ fois $8$ ($72$), reste $5$ (figure).
2. **Contrôler** : $8 \times 39 + 5 = 312 + 5 = 317$.
3. **Vérifier le reste** : $5 < 8$ : c’est bien la division euclidienne ; le quotient est $39$, le reste $5$.

::: resultat
Le reste est $5$ : $317 = 8 \times 39 + 5$.
:::

::: attention Erreur fréquente
Donner le quotient ($39$) au lieu du reste, ou poursuivre après la virgule ($39{,}625$) : la division euclidienne s’arrête aux unités.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tous les diviseurs de 40",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes pour trouver tous les diviseurs de $40$.",
        "etapes": [
            r"Tester $1$ et $2$ : $40 = 1 \times 40$ et $40 = 2 \times 20.$",
            r"Tester $3$, $4$ et $5$ : $3$ ne divise pas $40$, mais $40 = 4 \times 10$ et $40 = 5 \times 8.$",
            r"Tester $6$ et $7$ : ils ne divisent pas $40$ ; le suivant, $8$, figure déjà dans $5 \times 8.$",
            r"Conclure : les diviseurs de $40$ sont $1$ ; $2$ ; $4$ ; $5$ ; $8$ ; $10$ ; $20$ ; $40.$",
        ],
        "explication": r"""1. **Tester dans l’ordre** : $1$, $2$, $3$… ; chaque diviseur trouvé donne une paire : $1 \times 40$, $2 \times 20$, $4 \times 10$, $5 \times 8$ (figure).
2. **S’arrêter** : après $7$, on arrive à $8$, déjà dans la paire $5 \times 8$ : les paires recommencent.
3. **Lister** : $1$ ; $2$ ; $4$ ; $5$ ; $8$ ; $10$ ; $20$ ; $40$, soit $8$ diviseurs.

::: resultat
Diviseurs de $40$ : $1$ ; $2$ ; $4$ ; $5$ ; $8$ ; $10$ ; $20$ ; $40$.
:::

::: attention Erreur fréquente
Oublier le second nombre de chaque paire ($10$, $20$, $40$) : chaque produit donne deux diviseurs.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Multiple ou diviseur ?",
        "partie": _P[1],
        "enonce": r"On sait que $108 = 12 \times 9$. Cocher toutes les affirmations justes.",
        "choix": [
            r"$108$ est un multiple de $12$.",
            r"$12$ est un multiple de $108$.",
            r"$9$ est un diviseur de $108$.",
            r"$108$ est un diviseur de $216$.",
            r"$5$ est un diviseur de $108$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Lire l’égalité** : $108 = 12 \times 9$, donc $108$ est un multiple de $12$ et de $9$ ; $12$ et $9$ sont des diviseurs de $108$ (figure).
2. **Le double** : $216 = 108 \times 2$ : $216$ est un multiple de $108$, donc $108$ divise $216$ ; en revanche, $12$ est plus petit que $108$ et n’en est pas un multiple.
3. **Le cas de 5** : $108$ se termine par $8$ : $108 = 5 \times 21 + 3$, le reste n’est pas nul, $5$ ne divise pas $108$.

::: resultat
Vraies : $108$ multiple de $12$ ; $9$ diviseur de $108$ ; $108$ diviseur de $216$.
:::

::: attention Erreur fréquente
Inverser les mots : dans $108 = 12 \times 9$, le grand nombre $108$ est le **multiple**, les facteurs $12$ et $9$ sont les **diviseurs**.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : critères, nombres premiers, partages
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les critères de divisibilité",
        "partie": _P[2],
        "enonce": r"Associer chaque divisibilité au critère qui permet de la reconnaître.",
        "gauche": [
            r"Divisible par $4$",
            r"Divisible par $9$",
            r"Divisible par $5$",
            r"Divisible par $10$",
        ],
        "droite": [
            r"Les deux derniers chiffres forment un multiple de $4$",
            r"La somme des chiffres est un multiple de $9$",
            r"Le chiffre des unités est $0$ ou $5$",
            r"Le chiffre des unités est $0$",
        ],
        "explication": r"""1. **Le dernier chiffre** : il suffit pour $5$ ($0$ ou $5$) et pour $10$ ($0$ seulement) (figure).
2. **Les deux derniers chiffres** : pour $4$, on regarde le nombre qu’ils forment, par exemple $16$ dans $2\,316$.
3. **La somme des chiffres** : pour $9$ (comme pour $3$), on additionne tous les chiffres : $4 + 7 + 4 + 3 = 18$ pour $4\,743$.

::: resultat
Par $4$ : les deux derniers chiffres ; par $9$ : la somme des chiffres ; par $5$ : unités $0$ ou $5$ ; par $10$ : unités $0$.
:::

::: attention Erreur fréquente
Juger la divisibilité par $4$ sur le seul chiffre des unités : $34$ se termine par $4$ mais n’est pas divisible par $4$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un nombre premier ?",
        "partie": _P[3],
        "enonce": r"$83$ est un nombre premier.",
        "reponse": True,
        "explication": r"""1. **La méthode** : $83$ est inférieur à $100$ ; on teste $2$, $3$, $5$ et $7$ (figure).
2. **Les tests** : $83$ est impair ; $8 + 3 = 11$ n’est pas un multiple de $3$ ; il ne se termine ni par $0$ ni par $5$ ; $83 = 7 \times 11 + 6$.
3. **La conclusion** : aucun de ces nombres ne divise $83$ : ses seuls diviseurs sont $1$ et $83$, il est premier ; l’affirmation est vraie.

::: resultat
Vrai : $83$ est premier.
:::

::: attention Erreur fréquente
S’arrêter au premier test : un nombre impair n’est pas forcément premier ($81 = 9 \times 9$) ; il faut tester aussi $3$, $5$ et $7$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le chiffre manquant",
        "partie": _P[2],
        "enonce": r"Le nombre $52\square6$ est divisible par $9$. Quel chiffre remplace le carré ?",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "chiffre",
        "acceptees": ["5"],
        "refusees": ["4", "14", "9"],
        "explication": r"""1. **Le critère de 9** : la somme des chiffres doit être un multiple de $9$ (figure).
2. **La somme connue** : $5 + 2 + 6 = 13$ ; avec le chiffre manquant, la somme va de $13$ à $22$.
3. **Le seul multiple de 9 possible** : $18$, donc le chiffre est $18 - 13 = 5$ : $5\,256 = 9 \times 584$.

::: resultat
Le chiffre est $5$ : $5\,256$.
:::

::: attention Erreur fréquente
Répondre $14$ (pour atteindre $27$) : un chiffre va de $0$ à $9$ ; seule la somme $18$ est possible.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’intrus",
        "partie": _P[3],
        "enonce": r"Lequel de ces nombres n’est **pas** premier ?",
        "choix": [r"$69$", r"$61$", r"$67$", r"$73$"],
        "bonne": 0,
        "explication": r"""1. **Le critère de 3** : $6 + 9 = 15$ est un multiple de $3$, donc $69 = 3 \times 23$ : $69$ n’est pas premier (figure).
2. **Les autres nombres** : $61$, $67$ et $73$ sont impairs, leur somme des chiffres ($7$, $13$, $10$) n’est pas un multiple de $3$, ils ne se terminent ni par $0$ ni par $5$.
3. **Le test de 7** : $61 = 7 \times 8 + 5$, $67 = 7 \times 9 + 4$, $73 = 7 \times 10 + 3$ : ils sont premiers.

::: resultat
$69 = 3 \times 23$ n’est pas premier.
:::

::: attention Erreur fréquente
Croire que tous ces nombres impairs sont premiers : on teste toujours $3$ avec la somme des chiffres.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les bouquets du fleuriste",
        "partie": _P[4],
        "enonce": r"Un fleuriste a $45$ tulipes et $75$ roses. Il veut faire des bouquets identiques en utilisant toutes les fleurs. Cocher toutes les affirmations justes.",
        "choix": [
            r"Il peut faire $10$ bouquets.",
            r"Il peut faire $5$ bouquets.",
            r"Il peut faire au maximum $15$ bouquets.",
            r"Avec $5$ bouquets, chacun a $15$ tulipes et $9$ roses.",
            r"Avec $15$ bouquets, chacun a $3$ tulipes et $5$ roses.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Les diviseurs communs** : le nombre de bouquets doit diviser $45$ et $75$ : diviseurs communs $1$ ; $3$ ; $5$ ; $15$ (figure).
2. **Les cas proposés** : $5$ convient ; $10$ ne divise pas $45$ ; le plus grand diviseur commun est $15$.
3. **Les compositions** : avec $5$ bouquets, $45 \div 5 = 9$ tulipes et $75 \div 5 = 15$ roses (et non l’inverse) ; avec $15$ bouquets, $3$ tulipes et $5$ roses.

::: resultat
Vraies : $5$ bouquets possibles ; au maximum $15$ ; avec $15$ bouquets, $3$ tulipes et $5$ roses.
:::

::: attention Erreur fréquente
Inverser les quantités dans un bouquet : on divise **chaque** quantité par le nombre de bouquets, les tulipes d’un côté, les roses de l’autre.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Division euclidienne, multiples et diviseurs",
        "intro": "Écrire une division euclidienne, trouver un reste, reconnaître un multiple ou un diviseur, lister tous les diviseurs.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Critères, nombres premiers et partages",
        "intro": "Utiliser les critères de divisibilité, reconnaître un nombre premier, partager sans reste.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
