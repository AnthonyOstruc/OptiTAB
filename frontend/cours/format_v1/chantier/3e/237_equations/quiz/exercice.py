# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Équations » (3e, notion 237).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le club de football aménage un terrain : rectangle de périmètre 130 m dont la longueur dépasse la largeur de 15 m
(2(x + x + 15) = 130, x = 25) ; aire d'échauffement carrée de 196 m² (c = 14) ; ballon frappé, hauteur
h(t) = 5t(3 − t) en mètres (g ≈ 10 m/s² : vitesse verticale initiale 15 m/s, sommet 11,25 m à 1,5 s, retour au sol à 3 s,
10 m à 1 s et à 2 s) ; commande de x ballons à 18 € et 3x chasubles à 7 € pour 429 € (x = 11).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Équation et solution",
    "Résoudre une équation du premier degré",
    "Équations produit nul et équations $x^2 = a$",
    "Mettre un problème en équation",
    "Lire graphiquement les solutions d'une équation",
]
_SOL, _PREM, _PROD, _PB, _GRAPH = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le nouveau terrain du club",
    "intro": "Une épreuve en 8 questions : tester une solution, mettre en équation, résoudre, produit nul, équation x² = a et lecture graphique, autour d'un terrain de football.",
    "duree": 25,
    "parties": [_SOL, _PREM, _PROD, _PB, _GRAPH],
    "contexte": r"""Le club de football de la ville aménage un nouveau terrain.

Le terrain est un rectangle : sa longueur dépasse sa largeur de $15$ m, et son périmètre mesure $130$ m. À côté, une aire d'échauffement carrée doit avoir une aire de $196$ m².

Lors du premier entraînement, un joueur frappe le ballon vers le haut : $t$ secondes après la frappe, la hauteur du ballon, en mètres, est $h(t) = 5t(3 - t)$.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Tester une largeur",
            "partie": _SOL,
            "enonce": r"Affirmation : « La largeur du terrain est $30$ m. »",
            "reponse": False,
            "explication": r"""1. **Calculer la longueur** : avec une largeur de $30$ m, la longueur serait $30 + 15 = 45$ m (figure).
2. **Calculer le périmètre** : $2 \times (30 + 45) = 2 \times 75 = 150$ m.
3. **Comparer** : $150 \neq 130$ : $30$ ne convient pas ; l'affirmation est fausse.

::: resultat
Faux : avec $30$ m de large, le périmètre serait $150$ m, et non $130$ m.
:::

::: attention Erreur fréquente
Oublier de doubler : $30 + 45 = 75$ n'est que la moitié du périmètre ; le périmètre d'un rectangle vaut $2 \times (\text{longueur} + \text{largeur})$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mettre le périmètre en équation",
            "partie": _PB,
            "enonce": r"On note $x$ la largeur du terrain, en mètres. Quelle équation traduit l'énoncé ?",
            "choix": [r"$2(x + x + 15) = 130$", r"$x + x + 15 = 130$", r"$x(x + 15) = 130$", r"$2x + 15 = 130$"],
            "bonne": 0,
            "explication": r"""1. **Exprimer la longueur** : elle dépasse la largeur de $15$ m, donc elle vaut $x + 15$ (figure).
2. **Écrire le périmètre** : $2 \times (\text{largeur} + \text{longueur}) = 2(x + x + 15)$.
3. **Traduire l'égalité** : le périmètre mesure $130$ m, donc $2(x + x + 15) = 130$.

::: resultat
$2(x + x + 15) = 130$.
:::

::: attention Erreur fréquente
Écrire $x(x + 15) = 130$ : ce produit est l'aire du terrain, pas son périmètre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Résoudre l'équation du périmètre",
            "partie": _PREM,
            "enonce": r"Résoudre l'équation $2(x + x + 15) = 130$. Quelle est la largeur du terrain ?",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25"],
            "refusees": ["40", "57,5", "28,75"],
            "unite": "m",
            "placeholder": "largeur",
            "explication": r"""1. **Développer** : $2(x + x + 15) = 2(2x + 15) = 4x + 30$, donc $4x + 30 = 130$ (figure).
2. **Isoler $x$** : $4x = 100$, puis $x = 100 \div 4 = 25$.
3. **Vérifier** : la longueur vaut $25 + 15 = 40$ m et $2 \times (25 + 40) = 130$ m.

::: resultat
La largeur du terrain est $25$ m (et sa longueur $40$ m).
:::

::: attention Erreur fréquente
Développer $2(2x + 15)$ en $4x + 15$ : le $2$ multiplie aussi le $15$ ; on trouverait $28{,}75$ m, qui ne vérifie pas l'équation.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'aire d'échauffement",
            "partie": _PROD,
            "enonce": r"On note $c$ le côté de l'aire d'échauffement, en mètres : $c^2 = 196$. Quelles sont les solutions de l'équation $c^2 = 196$ ?",
            "choix": [r"$14$ et $-14$", r"$14$ seulement", r"$98$ et $-98$", r"aucune solution"],
            "bonne": 0,
            "explication": r"""1. **Reconnaître $x^2 = a$** : $a = 196 > 0$, donc deux solutions, $\sqrt{196}$ et $-\sqrt{196}$ (figure).
2. **Calculer** : $14^2 = 196$, donc $\sqrt{196} = 14$ ; les solutions sont $14$ et $-14$.
3. **Revenir au contexte** : un côté est positif, donc l'aire d'échauffement a $14$ m de côté.

::: resultat
L'équation a deux solutions, $14$ et $-14$ ; le côté mesure $14$ m.
:::

::: attention Erreur fréquente
Diviser $196$ par $2$ : la solution de $c^2 = 196$ est le nombre dont le carré vaut $196$, pas la moitié de $196$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Quand le ballon retombe-t-il ?",
            "partie": _PROD,
            "enonce": r"Ranger dans l'ordre les étapes pour trouver au bout de combien de secondes le ballon retombe au sol.",
            "etapes": [
                r"Le ballon est au sol quand sa hauteur est nulle : $h(t) = 0$.",
                r"On écrit l'équation $5t(3 - t) = 0$.",
                r"Un produit est nul si l'un de ses facteurs est nul : $5t = 0$ ou $3 - t = 0$.",
                r"Les solutions sont $0$ et $3$.",
                r"$t = 0$ est l'instant de la frappe : le ballon retombe au bout de $3$ s.",
            ],
            "explication": r"""1. **Traduire** : « au sol » signifie hauteur nulle, d'où l'équation $5t(3 - t) = 0$ (figure).
2. **Produit nul** : $5t = 0$ donne $t = 0$ ; $3 - t = 0$ donne $t = 3$.
3. **Choisir dans le contexte** : $t = 0$ est le départ ; le ballon retombe donc au bout de $3$ s.

::: resultat
Traduire → écrire l'équation → produit nul → solutions $0$ et $3$ → conclure : $3$ s.
:::

::: attention Erreur fréquente
Développer $5t(3 - t)$ avant de résoudre : on obtient $15t - 5t^2 = 0$, plus difficile ; la forme factorisée donne directement les solutions.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire la trajectoire du ballon",
            "partie": _GRAPH,
            "enonce": r"La figure représente la hauteur $h(t)$ du ballon en fonction du temps $t$. Cocher les affirmations vraies.",
            "figure": "x6_enonce",
            "choix": [
                r"Le ballon est à $10$ m de hauteur à $t = 1$ s et à $t = 2$ s.",
                r"La hauteur maximale est atteinte à $t = 3$ s.",
                r"Le ballon est à plus de $10$ m de hauteur pendant $1$ s.",
                r"L'équation $h(t) = 12$ a deux solutions.",
                r"On le confirme par le calcul : $h(2) = 5 \times 2 \times (3 - 2) = 10$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Lire $h(t) = 10$** : la droite horizontale de hauteur $10$ coupe la courbe aux abscisses $1$ et $2$ (vrai) ; entre ces deux instants, la courbe est au-dessus : plus de $10$ m pendant $1$ s (vrai) (figure).
2. **Le sommet** : il est atteint à $t = 1{,}5$ s, à $11{,}25$ m ; à $t = 3$ s, le ballon est au sol (faux) ; $12$ m n'est jamais atteint, $h(t) = 12$ n'a pas de solution (faux).
3. **Confirmer par le calcul** : $h(1) = 5 \times 1 \times 2 = 10$ et $h(2) = 5 \times 2 \times 1 = 10$ (vrai).

::: resultat
Vraies : $10$ m à $t = 1$ s et à $t = 2$ s ; plus de $10$ m pendant $1$ s ; $h(2) = 10$ par le calcul.
:::

::: attention Erreur fréquente
Lire les solutions sur l'axe vertical : les solutions de $h(t) = 10$ sont des instants, lus sur l'axe horizontal.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La commande du club",
            "partie": _PB,
            "enonce": r"Le club commande des ballons à $18$ € l'un et trois fois plus de chasubles, à $7$ € l'une. La facture s'élève à $429$ €. Combien de ballons le club commande-t-il ?",
            "nature": "nombre",
            "reponses": ["11"],
            "acceptees": ["11"],
            "refusees": ["33", "39", "17,16"],
            "unite": "ballons",
            "placeholder": "nombre de ballons",
            "explication": r"""1. **Choisir l'inconnue** : soit $x$ le nombre de ballons ; il y a $3x$ chasubles (figure).
2. **Écrire et résoudre** : $18x + 7 \times 3x = 429$, soit $39x = 429$, donc $x = 429 \div 39 = 11$.
3. **Vérifier et conclure** : $18 \times 11 + 7 \times 33 = 198 + 231 = 429$ € : $11$ ballons et $33$ chasubles.

::: resultat
Le club commande $11$ ballons (et $33$ chasubles).
:::

::: attention Erreur fréquente
Oublier « trois fois plus » et écrire $18x + 7x = 429$ : on trouve $x \approx 17{,}16$, qui n'est pas un nombre entier de ballons.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Conclure dans le contexte",
            "partie": _PB,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"La longueur du terrain est $40$ m et son aire $1\,000$ m².",
                r"Le côté de l'aire d'échauffement peut valoir $-14$ m.",
                r"Le ballon retombe au sol au bout de $3$ s.",
                r"L'équation $5t(3 - t) = 0$ a une seule solution.",
                r"Le club commande $33$ chasubles.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le terrain** : $25$ m de large, $25 + 15 = 40$ m de long, aire $25 \times 40 = 1\,000$ m² (vrai) (figure).
2. **Garder les solutions qui ont un sens** : $-14$ est solution de $c^2 = 196$, mais une longueur est positive (faux) ; $5t(3 - t) = 0$ a deux solutions, $0$ et $3$, et la seconde donne le retour au sol (vrai pour $3$ s, faux pour « une seule solution »).
3. **La commande** : $3 \times 11 = 33$ chasubles (vrai).

::: resultat
Vraies : longueur $40$ m et aire $1\,000$ m² ; retour au sol au bout de $3$ s ; $33$ chasubles.
:::

::: attention Erreur fréquente
Recopier toutes les solutions d'une équation sans les relire : on conclut par une phrase qui a du sens (longueur positive, nombre entier d'objets, instant après la frappe).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
