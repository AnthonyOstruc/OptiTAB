# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les fractions comme nombres » (6e, notion 132).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (rectangles et carrés partagés, demi-droites graduées en septièmes et en tiers, bandes
d'unités partagées pour le quotient, bandes de fractions égales, carré de cent cases, schémas en barres d'une
fraction d'une quantité, division posée qui ne s'arrête pas).
Vérifications : verif_quiz.py (fractions exactes, lectures d'abscisses relues dans les données des figures, nombres
mixtes, fractions égales, écritures décimales, fractions d'une quantité, appariements et rangement uniques).
Parties = sections I à VII du cours (cours_135.txt) ; quiz _P[0:4] et _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_132", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 132,
    "titre": "Les fractions comme nombres",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : partager, quotient, placer, dépasser 1
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une fraction",
        "partie": _P[0],
        "enonce": r"Le rectangle est partagé en parts égales (figure). Quelle fraction du rectangle est coloriée ?",
        "figure": "a1_enonce",
        "choix": [r"$\dfrac{3}{8}$", r"$\dfrac{3}{5}$", r"$\dfrac{5}{8}$", r"$\dfrac{8}{3}$"],
        "bonne": 0,
        "explication": r"""1. **Le dénominateur** : le rectangle est partagé en $8$ parts égales (figure).
2. **Le numérateur** : $3$ parts sont coloriées, même si elles ne se touchent pas.
3. **Écrire la fraction** : $3$ parts sur $8$, soit $\dfrac{3}{8}$.

::: resultat
$\dfrac{3}{8}$ du rectangle est colorié.
:::

::: attention Erreur fréquente
Comparer les parts coloriées aux parts blanches, $\dfrac{3}{5}$ : le dénominateur compte **toutes** les parts de l'unité.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des parts égales",
        "partie": _P[0],
        "enonce": r"Le carré est partagé en $4$ parts (figure). La partie coloriée représente $\dfrac{1}{4}$ du carré.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Les parts sont-elles égales ?** Non : la partie coloriée occupe la moitié gauche du carré, les trois autres se partagent la moitié droite (figure).
2. **Partager en parts égales** : la moitié droite est coupée en $3$ bandes égales, chacune vaut $\dfrac{1}{6}$ du carré.
3. **Conclure** : la partie coloriée vaut $\dfrac{1}{2}$ du carré, pas $\dfrac{1}{4}$.

::: resultat
Faux : la partie coloriée représente $\dfrac{1}{2}$ du carré.
:::

::: attention Erreur fréquente
Compter les parts sans regarder leur taille : on ne parle de quarts que si les $4$ parts sont égales.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une abscisse",
        "partie": _P[2],
        "enonce": r"Quelle est l'abscisse du point $M$ sur la demi-droite graduée (figure) ? Écrire une fraction.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["10/7"],
        "acceptees": ["10/7", "20/14"],
        "refusees": ["10/8", "7/10", "3/7", "11/7", "1,4"],
        "placeholder": "fraction, par exemple 2/7",
        "explication": r"""1. **Valeur d'un intervalle** : l'unité, de $0$ à $1$, est partagée en $7$ intervalles égaux ; un intervalle vaut $\dfrac{1}{7}$ (figure).
2. **Compter les intervalles depuis $0$** : $7$ jusqu'à $1$, puis $3$ de plus jusqu'à $M$, soit $10$ intervalles.
3. **Écrire l'abscisse** : $10$ fois $\dfrac{1}{7}$, c'est $\dfrac{10}{7} = 1 + \dfrac{3}{7}$.

::: resultat
$M\left(\dfrac{10}{7}\right)$.
:::

::: attention Erreur fréquente
Compter les intervalles à partir de $1$ et oublier la première unité ($\dfrac{3}{7}$), ou compter les traits en partant de $0$ ($\dfrac{11}{7}$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nombre mixte",
        "partie": _P[3],
        "enonce": r"Associer chaque fraction à son écriture en nombre mixte.",
        "gauche": [r"$\dfrac{8}{5}$", r"$\dfrac{13}{5}$", r"$\dfrac{11}{5}$", r"$\dfrac{16}{5}$"],
        "droite": [r"$1 + \dfrac{3}{5}$", r"$2 + \dfrac{3}{5}$", r"$2 + \dfrac{1}{5}$", r"$3 + \dfrac{1}{5}$"],
        "explication": r"""1. **Chercher les unités entières** : $\dfrac{5}{5} = 1$, $\dfrac{10}{5} = 2$, $\dfrac{15}{5} = 3$ (figure).
2. **Écrire chaque numérateur** : $8 = 5 \times 1 + 3$ ; $13 = 5 \times 2 + 3$ ; $11 = 5 \times 2 + 1$ ; $16 = 5 \times 3 + 1$.
3. **En déduire le nombre mixte** : le quotient donne l'entier, le reste donne les cinquièmes.

::: resultat
$\dfrac{8}{5} = 1 + \dfrac{3}{5}$ ; $\dfrac{13}{5} = 2 + \dfrac{3}{5}$ ; $\dfrac{11}{5} = 2 + \dfrac{1}{5}$ ; $\dfrac{16}{5} = 3 + \dfrac{1}{5}$.
:::

::: attention Erreur fréquente
Ne regarder que le reste : $\dfrac{8}{5}$ et $\dfrac{13}{5}$ ont tous deux $3$ cinquièmes en plus, mais $1$ et $2$ unités entières.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une fraction est un quotient",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes sur le nombre $\dfrac{11}{6}$.",
        "choix": [
            r"$6 \times \dfrac{11}{6} = 11$",
            r"C'est le résultat exact de $11 \div 6$",
            r"C'est le sixième de $11$",
            r"Il complète l'égalité $11 \times \ldots = 6$",
            r"$\dfrac{11}{6} \times 11 = 6$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La définition** : $\dfrac{11}{6}$ est le nombre qui, multiplié par $6$, donne $11$ ; c'est le résultat exact de $11 \div 6$.
2. **Le sixième de $11$** : $11$ unités partagées en $6$ parts égales, chaque part vaut $\dfrac{11}{6}$ (figure).
3. **Les affirmations fausses** : $11 \times \ldots = 6$ se complète par $\dfrac{6}{11}$ ; et $\dfrac{11}{6} \times 11$ vaut bien plus que $6$, car $\dfrac{11}{6} > 1$.

::: resultat
Justes : $6 \times \dfrac{11}{6} = 11$ ; le résultat exact de $11 \div 6$ ; le sixième de $11$.
:::

::: attention Erreur fréquente
Inverser numérateur et dénominateur dans une égalité à trou : le résultat du produit va en haut, $11 \times \ldots = 6$ donne $\dfrac{6}{11}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fractions égales, décimaux, quantités
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fractions égales",
        "partie": _P[4],
        "enonce": r"Quelle fraction est égale à $\dfrac{3}{10}$ ?",
        "choix": [r"$\dfrac{9}{30}$", r"$\dfrac{4}{11}$", r"$\dfrac{6}{10}$", r"$\dfrac{3}{100}$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : on multiplie le numérateur **et** le dénominateur par un même nombre.
2. **Multiplier par $3$** : $\dfrac{3 \times 3}{10 \times 3} = \dfrac{9}{30}$ ; les deux bandes coloriées ont la même longueur (figure).
3. **Les autres** : $\dfrac{4}{11}$ ajoute $1$ ; $\dfrac{6}{10}$ ne multiplie que le numérateur ; $\dfrac{3}{100}$ ne multiplie que le dénominateur.

::: resultat
$\dfrac{3}{10} = \dfrac{9}{30}$.
:::

::: attention Erreur fréquente
Ajouter $1$ en haut et en bas, $\dfrac{4}{11}$ : la fraction change.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écriture décimale",
        "partie": _P[5],
        "enonce": r"$\dfrac{9}{25} = 0{,}36$.",
        "reponse": True,
        "explication": r"""1. **Chercher une fraction décimale égale** : $25 \times 4 = 100$, on multiplie en haut et en bas par $4$.
2. **Calculer** : $\dfrac{9}{25} = \dfrac{9 \times 4}{25 \times 4} = \dfrac{36}{100}$ ; $36$ cases sur $100$ (figure).
3. **Écrire le décimal** : $\dfrac{36}{100} = 0{,}36$.

::: resultat
Vrai : $\dfrac{9}{25} = 0{,}36$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{9}{25} = 9{,}25$ ou $0{,}925$ en accolant les nombres : la barre de fraction est une division, pas une virgule.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fraction d'une quantité",
        "partie": _P[6],
        "enonce": r"Une randonnée fait $36$ km. Le premier jour, on en parcourt les $\dfrac{4}{9}$. Combien de kilomètres cela fait-il ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16"],
        "refusees": ["9", "4", "81", "144"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Diviser par le dénominateur** : $36 \div 9 = 4$ ; un neuvième du trajet fait $4$ km (figure).
2. **Multiplier par le numérateur** : $4 \times 4 = 16$.
3. **Contrôler** : $\dfrac{4}{9}$ est un peu moins que la moitié, et $16$ est un peu moins que $18$, la moitié de $36$.

::: resultat
Le premier jour, on parcourt $16$ km.
:::

::: attention Erreur fréquente
Diviser par le numérateur, $36 \div 4 = 9$ : on divise toujours par le dénominateur, le nombre de parts égales.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer fractions et décimaux",
        "partie": _P[5],
        "enonce": r"Ranger ces nombres du plus petit au plus grand.",
        "etapes": [r"$\dfrac{3}{20}$", r"$0{,}21$", r"$\dfrac{1}{4}$", r"$\dfrac{1}{3}$", r"$\dfrac{7}{20}$"],
        "explication": r"""1. **Écrire chaque fraction en décimal** : $\dfrac{3}{20} = \dfrac{15}{100} = 0{,}15$ ; $\dfrac{1}{4} = 0{,}25$ ; $\dfrac{7}{20} = \dfrac{35}{100} = 0{,}35$ (figure).
2. **La fraction non décimale** : $\dfrac{1}{3} = 0{,}333\ldots$, entre $0{,}33$ et $0{,}34$.
3. **Ranger** : $0{,}15 < 0{,}21 < 0{,}25 < 0{,}333\ldots < 0{,}35$.

::: resultat
$\dfrac{3}{20} < 0{,}21 < \dfrac{1}{4} < \dfrac{1}{3} < \dfrac{7}{20}$.
:::

::: attention Erreur fréquente
Comparer les dénominateurs seuls : $\dfrac{7}{20}$ a un plus grand dénominateur que $\dfrac{1}{3}$, mais c'est le plus grand nombre de la liste.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fractions d'une quantité",
        "partie": _P[6],
        "enonce": r"Un gâteau pèse $600$ g. Léa en mange $\dfrac{1}{4}$ et Tom $\dfrac{1}{3}$. Cocher les affirmations justes.",
        "choix": [
            r"Léa mange $150$ g",
            r"Tom mange $200$ g",
            r"À eux deux, ils mangent plus de la moitié du gâteau",
            r"Il reste $300$ g de gâteau",
            r"Tom mange moins que Léa",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La part de Léa** : $600 \div 4 = 150$, soit $150$ g ; **celle de Tom** : $600 \div 3 = 200$, soit $200$ g (figure).
2. **À eux deux** : $150 + 200 = 350$ g, plus que la moitié, $300$ g.
3. **Ce qui reste** : $600 - 350 = 250$ g, et non $300$ g ; Tom mange plus que Léa, car un tiers est plus grand qu'un quart.

::: resultat
Justes : Léa mange $150$ g ; Tom mange $200$ g ; ensemble, plus de la moitié.
:::

::: attention Erreur fréquente
Croire que $\dfrac{1}{4}$ est plus grand que $\dfrac{1}{3}$ parce que $4 > 3$ : plus on partage en parts nombreuses, plus chaque part est petite.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Partager, quotient, demi-droite",
        "intro": "Lire une fraction, reconnaître des parts égales, une fraction comme quotient, lire une abscisse, écrire un nombre mixte.",
        "duree": 6,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fractions égales, décimaux, quantités",
        "intro": "Trouver une fraction égale, passer à l'écriture décimale, comparer, prendre une fraction d'une quantité.",
        "duree": 6,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
