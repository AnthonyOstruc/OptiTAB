# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Inconnues et équations simples » (5e, notion 270).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (vocabulaire d'une équation, tableaux de tests et d'essais, balances, schémas en barres,
programmes à l'endroit et à l'envers).
Vérifications : verif_quiz.py (solutions recalculées avec sympy, tests recalculés, égalités des corrigés et des
figures recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à III du cours (cours_265.txt) ; quiz _P[0:1] et _P[1:3].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_270", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 270,
    "titre": "Inconnues et équations simples",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : équation, inconnue, solution
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Le vocabulaire d’une équation",
        "partie": _P[0],
        "enonce": r"On considère l’équation $4y - 7 = 2y + 3$ et le nombre $5$. Associer chaque élément à son rôle.",
        "gauche": [r"$4y - 7$", r"$2y + 3$", r"$y$", r"$5$"],
        "droite": [r"Le membre de gauche", r"Le membre de droite", r"L’inconnue", r"La solution"],
        "explication": r"""1. **Les deux membres** : $4y - 7$ est écrit à gauche du signe $=$, $2y + 3$ à droite (figure).
2. **L’inconnue** : c’est le nombre cherché, désigné par la lettre $y$.
3. **La solution** : pour $y = 5$ : $4 \times 5 - 7 = 13$ et $2 \times 5 + 3 = 13$ ; l’égalité est vraie, donc $5$ est la solution.

::: resultat
$4y - 7$ : le membre de gauche ; $2y + 3$ : le membre de droite ; $y$ : l’inconnue ; $5$ : la solution.
:::

::: attention Erreur fréquente
Confondre l’inconnue et la solution : l’inconnue est la lettre ; la solution est le nombre qui rend l’égalité vraie.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Égalité ou équation ?",
        "partie": _P[0],
        "enonce": r"$7 + 9 = 16$ est une équation.",
        "reponse": False,
        "explication": r"""1. **La définition** : une équation est une égalité qui contient une inconnue, désignée par une lettre (figure).
2. **Chercher une lettre** : $7 + 9 = 16$ ne contient que des nombres ; il n’y a rien à chercher.
3. **Conclure** : c’est une égalité (vraie), mais pas une équation ; $n + 9 = 16$, elle, est une équation d’inconnue $n$.

::: resultat
Faux : $7 + 9 = 16$ est une égalité sans inconnue.
:::

::: attention Erreur fréquente
Croire que tout calcul avec un signe $=$ est une équation : sans lettre, il n’y a pas d’inconnue.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Trouver la solution parmi quatre nombres",
        "partie": _P[0],
        "enonce": r"Quel nombre est solution de l’équation $4x + 3 = 7x - 9$ ?",
        "choix": [r"$2$", r"$3$", r"$4$", r"$6$"],
        "bonne": 2,
        "explication": r"""1. **Tester chaque nombre** : on remplace $x$ dans chaque membre et on calcule séparément (figure).
2. **Le bon nombre** : pour $x = 4$ : $4 \times 4 + 3 = 19$ et $7 \times 4 - 9 = 19$.
3. **Les autres** : pour $2$, on trouve $11$ et $5$ ; pour $3$, on trouve $15$ et $12$ ; pour $6$, on trouve $27$ et $33$ : les membres diffèrent.

::: resultat
$4$
:::

::: attention Erreur fréquente
Remplacer $x$ dans un seul membre : il faut calculer les deux membres avec la même valeur, puis les comparer.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trouver par essais",
        "partie": _P[0],
        "enonce": r"On cherche un nombre entier $n$ tel que $n \times (n + 1) = 56$. Trouver $n$ par essais.",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "valeur de n",
        "acceptees": ["7"],
        "refusees": ["8", "28", "6"],
        "explication": r"""1. **Essayer** : on calcule $n \times (n + 1)$ pour quelques entiers (figure).
2. **Ajuster** : $6 \times 7 = 42$ est trop petit, $8 \times 9 = 72$ est trop grand.
3. **Trouver** : $7 \times 8 = 56$ : l’égalité est vraie pour $n = 7$.

::: resultat
$n = 7$
:::

::: attention Erreur fréquente
Répondre $8$ parce que $56 = 7 \times 8$ : $n$ est le plus petit des deux facteurs ; pour $n = 8$, on trouve $8 \times 9 = 72$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le nombre 3 est-il solution ?",
        "partie": _P[0],
        "enonce": r"Cocher toutes les équations dont $3$ est une solution.",
        "choix": [r"$2x + 6 = 3x$", r"$4x - 5 = 7$", r"$x^2 = 3x$", r"$5x = 53$", r"$\frac{x}{3} + 4 = 2x - 1$"],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **La méthode** : on remplace $x$ par $3$ dans chaque membre, on calcule séparément, on compare (figure).
2. **Les égalités vraies** : $4 \times 3 - 5 = 7$ ; $3^2 = 9$ et $3 \times 3 = 9$ ; $\frac{3}{3} + 4 = 5$ et $2 \times 3 - 1 = 5$.
3. **Les autres** : $2 \times 3 + 6 = 12$ alors que $3 \times 3 = 9$ ; $5 \times 3 = 15$, et non $53$.

::: resultat
Vraies : $4x - 5 = 7$ ; $x^2 = 3x$ ; $\frac{x}{3} + 4 = 2x - 1$.
:::

::: attention Erreur fréquente
Remplacer $x$ par $3$ dans $5x$ en écrivant « $53$ » : $5x$ signifie $5 \times x$, donc $5 \times 3 = 15$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : opérations inverses, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Défaire une addition",
        "partie": _P[1],
        "enonce": r"La balance est en équilibre (figure). Résoudre l’équation $x + 2{,}7 = 9$.",
        "figure": "b1_enonce",
        "choix": [r"$x = 6{,}3$", r"$x = 11{,}7$", r"$x = 7{,}3$", r"$x = 6{,}7$"],
        "bonne": 0,
        "explication": r"""1. **L’opération à défaire** : on a ajouté $2{,}7$ à $x$ ; on enlève $2{,}7$ sur chaque plateau (figure).
2. **Calculer** : $x = 9 - 2{,}7 = 6{,}3$.
3. **Vérifier** : $6{,}3 + 2{,}7 = 9$.

::: resultat
$x = 6{,}3$
:::

::: attention Erreur fréquente
Ajouter au lieu de soustraire : $9 + 2{,}7 = 11{,}7$, et la vérification donne $11{,}7 + 2{,}7 = 14{,}4$, et non $9$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Défaire une division",
        "partie": _P[1],
        "enonce": r"$10{,}5$ est la solution de l’équation $\frac{x}{7} = 1{,}5$.",
        "reponse": True,
        "explication": r"""1. **L’opération à défaire** : $x$ est partagé en $7$ parts égales de $1{,}5$ (figure).
2. **Résoudre** : on défait la division par une multiplication : $x = 1{,}5 \times 7 = 10{,}5$.
3. **Vérifier** : $10{,}5 \div 7 = 1{,}5$ : l’affirmation est vraie.

::: resultat
Vrai : $x = 1{,}5 \times 7 = 10{,}5$.
:::

::: attention Erreur fréquente
Diviser $1{,}5$ par $7$ : on défait une division par une multiplication, pas par une autre division.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre équations, quatre opérations inverses",
        "partie": _P[1],
        "enonce": r"Associer chaque équation à sa solution.",
        "gauche": [r"$x - 8 = 14$", r"$8x = 14$", r"$\frac{x}{8} = 14$", r"$x + 8 = 14$"],
        "droite": [r"$22$", r"$1{,}75$", r"$112$", r"$6$"],
        "explication": r"""1. **Repérer l’opération** : dans chaque équation, on repère ce qui est fait à $x$, puis on fait l’opération inverse (figure).
2. **La défaire** : $x = 14 + 8 = 22$ ; $x = 14 \div 8 = 1{,}75$ ; $x = 14 \times 8 = 112$ ; $x = 14 - 8 = 6$.
3. **Vérifier** : $22 - 8 = 14$ ; $8 \times 1{,}75 = 14$ ; $112 \div 8 = 14$ ; $6 + 8 = 14$.

::: resultat
$x - 8 = 14$ : $22$ ; $8x = 14$ : $1{,}75$ ; $\frac{x}{8} = 14$ : $112$ ; $x + 8 = 14$ : $6$.
:::

::: attention Erreur fréquente
Écrire $\frac{8}{14}$ pour $8x = 14$ : le nombre à partager, $14$, va au numérateur : $x = \frac{14}{8} = 1{,}75$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les bouquets du fleuriste",
        "partie": _P[2],
        "enonce": r"Un fleuriste répartit $126$ roses en bouquets de $9$ roses (figure). Remettre dans l’ordre les étapes pour trouver le nombre de bouquets.",
        "figure": "b4_enonce",
        "etapes": [
            r"Choisir l’inconnue, le nombre de bouquets : $b.$",
            r"Traduire l’énoncé : $9b = 126.$",
            r"Résoudre : $b = 126 \div 9 = 14.$",
            r"Vérifier : $9 \times 14 = 126.$",
        ],
        "explication": r"""1. **Choisir l’inconnue** : on nomme $b$ le nombre de bouquets (figure).
2. **Traduire puis résoudre** : $b$ bouquets de $9$ roses font $126$ roses : $9b = 126$ ; on divise : $b = 126 \div 9 = 14$.
3. **Vérifier et conclure** : $9 \times 14 = 126$ : le fleuriste fait $14$ bouquets.

::: resultat
$b = 14$ bouquets
:::

::: attention Erreur fréquente
Calculer avant d’avoir écrit l’équation : on choisit l’inconnue, on traduit, puis seulement on résout et on vérifie.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les classeurs de Mila",
        "partie": _P[2],
        "enonce": r"Mila achète $4$ classeurs identiques et une trousse à $5{,}60$ €. Elle paie $21{,}60$ € en tout. On note $x$ le prix d’un classeur, en euros. Cocher toutes les affirmations justes.",
        "choix": [
            r"$4x + 5{,}60 = 21{,}60$ traduit la situation.",
            r"$x + 5{,}60 = 21{,}60$ traduit la situation.",
            r"Un classeur coûte $6{,}80$ €.",
            r"Sans la trousse, les $4$ classeurs coûtent $16$ €.",
            r"Un classeur coûte $4$ €.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Traduire** : $4$ classeurs coûtent $4x$ € ; avec la trousse : $4x + 5{,}60 = 21{,}60$ (figure).
2. **Remonter en partant de la fin** : on enlève d’abord la trousse : $21{,}60 - 5{,}60 = 16$ € pour les $4$ classeurs ; puis $16 \div 4 = 4$ €.
3. **Vérifier** : $4 \times 4 + 5{,}60 = 21{,}60$. Le prix de $6{,}80$ € vient d’une erreur : $(21{,}60 + 5{,}60) \div 4 = 6{,}80$ ajoute la trousse au lieu de l’enlever.

::: resultat
Vraies : $4x + 5{,}60 = 21{,}60$ ; les classeurs coûtent $16$ € sans la trousse ; un classeur coûte $4$ €.
:::

::: attention Erreur fréquente
Écrire $x + 5{,}60 = 21{,}60$ : il y a $4$ classeurs, le prix $x$ est compté quatre fois.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Équation, inconnue, solution",
        "intro": "Reconnaître une équation, nommer ses membres, tester si un nombre est solution, chercher par essais.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Opérations inverses et problèmes",
        "intro": "Résoudre en défaisant une opération, mettre un problème en équation, remonter deux opérations.",
        "duree": 6,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
