# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fractions, quotients et comparaisons » (5e, notion 265).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (barres partagées, sauts sur une droite graduée, flèches « × 5 », tableaux de contrôle,
droites graduées en sixièmes, seizièmes et tiers, bandes de quantités, le potager de l'épreuve).
Vérifications : verif_quiz.py (fractions égales, comparaisons, abscisses, fractions de quantités recalculées en
fractions exactes ; égalités des corrigés recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à V du cours (cours_260.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_265", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 265,
    "titre": "Fractions, quotients et comparaisons",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : fraction et quotient, fractions égales
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une fraction",
        "partie": _P[0],
        "enonce": r"Une barre est partagée en parts égales ; certaines sont coloriées (figure). Quelle fraction de la barre est coloriée ?",
        "figure": "a1_enonce",
        "choix": [r"$\dfrac{5}{7}$", r"$\dfrac{7}{5}$", r"$\dfrac{2}{7}$", r"$\dfrac{5}{12}$"],
        "bonne": 0,
        "explication": r"""1. **Le dénominateur** : la barre est partagée en $7$ parts égales (figure).
2. **Le numérateur** : $5$ de ces parts sont coloriées.
3. **La fraction** : $5$ parts sur $7$ : $\dfrac{5}{7}$ de la barre.

::: resultat
$\dfrac{5}{7}$
:::

::: attention Erreur fréquente
Écrire $\dfrac{5}{12}$ en ajoutant parts coloriées et parts blanches : le dénominateur est le nombre total de parts, ici $7$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le quotient",
        "partie": _P[0],
        "enonce": r"$6 \times \dfrac{5}{6} = 5$",
        "reponse": True,
        "explication": r"""1. **La définition** : $\dfrac{5}{6}$ est le nombre qui, multiplié par $6$, donne $5$ (figure).
2. **Le partage** : $6$ sauts de $\dfrac{5}{6}$ sur une droite graduée en sixièmes font $6 \times 5 = 30$ sixièmes.
3. **Le résultat** : $\dfrac{30}{6} = 5$ : l’affirmation est vraie.

::: resultat
Vrai : $6 \times \dfrac{5}{6} = 5$.
:::

::: attention Erreur fréquente
Multiplier aussi le dénominateur et écrire $\dfrac{30}{36}$ : multiplier une fraction par un entier ne change que le numérateur.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un nombre manquant",
        "partie": _P[0],
        "enonce": r"Quel est le nombre $x$ tel que $11 \times x = 6$ ? Donner sa valeur exacte.",
        "nature": "nombre",
        "reponses": ["6/11"],
        "placeholder": "une fraction",
        "acceptees": ["6/11", "12/22"],
        "refusees": ["11/6", "66", "5", "0,55"],
        "explication": r"""1. **La définition du quotient** : le nombre qui, multiplié par $11$, donne $6$ est le quotient de $6$ par $11$ (figure).
2. **L’écriture** : ce quotient s’écrit $\dfrac{6}{11}$.
3. **La vérification** : $11 \times \dfrac{6}{11} = 6$ ; l’écriture décimale $0{,}5454\ldots$ ne s’arrête pas : on garde la fraction.

::: resultat
$x = \dfrac{6}{11}$
:::

::: attention Erreur fréquente
Écrire $\dfrac{11}{6}$ : le numérateur est le nombre à obtenir ($6$), le dénominateur le nombre par lequel on multiplie ($11$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compléter une égalité",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes pour compléter l’égalité $\dfrac{5}{12} = \dfrac{\ldots}{60}$.",
        "etapes": [
            r"Chercher par quoi on a multiplié le dénominateur : $12 \times 5 = 60.$",
            r"Faire la même chose au numérateur : $5 \times 5 = 25.$",
            r"Écrire l’égalité : $\dfrac{5}{12} = \dfrac{25}{60}.$",
            r"Vérifier en simplifiant par $5$ : $\dfrac{25 \div 5}{60 \div 5} = \dfrac{5}{12}.$",
        ],
        "explication": r"""1. **Le dénominateur** : on passe de $12$ à $60$ en multipliant par $5$ (figure).
2. **Le numérateur** : on le multiplie aussi par $5$ : $5 \times 5 = 25$, d’où $\dfrac{5}{12} = \dfrac{25}{60}$.
3. **La vérification** : en divisant les deux termes de $\dfrac{25}{60}$ par $5$, on retrouve $\dfrac{5}{12}$.

::: resultat
$\dfrac{5}{12} = \dfrac{25}{60}$
:::

::: attention Erreur fréquente
Ajouter $48$ au numérateur parce que $12 + 48 = 60$ : on multiplie les deux termes par le même nombre, on n’ajoute pas.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des fractions égales",
        "partie": _P[1],
        "enonce": r"Cocher toutes les fractions égales à $\dfrac{7}{9}$.",
        "choix": [r"$\dfrac{14}{18}$", r"$\dfrac{8}{10}$", r"$\dfrac{35}{45}$", r"$\dfrac{49}{81}$", r"$\dfrac{70}{90}$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La règle** : une fraction égale s’obtient en multipliant numérateur **et** dénominateur par le même nombre (figure).
2. **Les fractions égales** : $\dfrac{7 \times 2}{9 \times 2} = \dfrac{14}{18}$ ; $\dfrac{7 \times 5}{9 \times 5} = \dfrac{35}{45}$ ; $\dfrac{7 \times 10}{9 \times 10} = \dfrac{70}{90}$.
3. **Les pièges** : $\dfrac{8}{10}$ ajoute $1$ aux deux termes ; $\dfrac{49}{81}$ multiplie $7$ par $7$ mais $9$ par $9$ : ni l’une ni l’autre n’est égale à $\dfrac{7}{9}$.

::: resultat
Vraies : $\dfrac{14}{18}$ ; $\dfrac{35}{45}$ ; $\dfrac{70}{90}$.
:::

::: attention Erreur fréquente
Multiplier les deux termes par des nombres différents ($7$ et $9$) : le nombre doit être **le même** en haut et en bas.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : comparer, droite graduée, quantité
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Fractions de quantités",
        "partie": _P[4],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$\dfrac{3}{4}$ de $28$", r"$\dfrac{2}{9}$ de $45$", r"$\dfrac{5}{6}$ de $42$", r"$\dfrac{4}{7}$ de $49$"],
        "droite": [r"$21$", r"$10$", r"$35$", r"$28$"],
        "explication": r"""1. **La méthode** : on divise par le dénominateur, puis on multiplie par le numérateur (figure).
2. **Les parts** : $28 \div 4 = 7$ ; $45 \div 9 = 5$ ; $42 \div 6 = 7$ ; $49 \div 7 = 7$.
3. **Les résultats** : $3 \times 7 = 21$ ; $2 \times 5 = 10$ ; $5 \times 7 = 35$ ; $4 \times 7 = 28$.

::: resultat
$\dfrac{3}{4}$ de $28$ : $21$ ; $\dfrac{2}{9}$ de $45$ : $10$ ; $\dfrac{5}{6}$ de $42$ : $35$ ; $\dfrac{4}{7}$ de $49$ : $28$.
:::

::: attention Erreur fréquente
S’arrêter après la division ($28 \div 4 = 7$) : c’est la valeur d’**une** part, il faut encore multiplier par le numérateur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux fractions de numérateur 1",
        "partie": _P[2],
        "enonce": r"$\dfrac{1}{9} > \dfrac{1}{5}$, car $9 > 5$.",
        "reponse": False,
        "explication": r"""1. **Le sens du dénominateur** : il indique en combien de parts on partage l’unité (figure).
2. **La taille des parts** : une unité partagée en $9$ donne des parts plus petites qu’une unité partagée en $5$.
3. **La comparaison** : une part de $9$ est plus petite qu’une part de $5$ : $\dfrac{1}{9} < \dfrac{1}{5}$ ; l’affirmation est fausse.

::: resultat
Faux : $\dfrac{1}{9} < \dfrac{1}{5}$.
:::

::: attention Erreur fréquente
Comparer les dénominateurs comme des nombres entiers : plus on partage, plus chaque part est petite.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une abscisse",
        "partie": _P[3],
        "enonce": r"Quelle est l’abscisse du point $M$ (figure) ? Donner une fraction.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["13/6"],
        "placeholder": "une fraction",
        "acceptees": ["13/6", "26/12"],
        "refusees": ["13", "6/13", "14/6", "12/6"],
        "explication": r"""1. **Un intervalle** : chaque unité est partagée en $6$ parts égales : un intervalle vaut $\dfrac{1}{6}$ (figure).
2. **Compter** : de $0$ à $M$, il y a $13$ intervalles : $2$ unités ($12$ intervalles) et encore $1$.
3. **L’abscisse** : $M\left(\dfrac{13}{6}\right)$, et $\dfrac{13}{6} = 2 + \dfrac{1}{6}$.

::: resultat
$\dfrac{13}{6}$
:::

::: attention Erreur fréquente
Compter les traits au lieu des intervalles ($\dfrac{14}{6}$, en comptant le trait de $0$) : on compte les intervalles depuis $0$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Intercaler une fraction",
        "partie": _P[2],
        "enonce": r"Quelle fraction est comprise entre $\dfrac{5}{8}$ et $\dfrac{3}{4}$ ?",
        "choix": [r"$\dfrac{11}{16}$", r"$\dfrac{9}{16}$", r"$\dfrac{13}{16}$", r"$\dfrac{5}{16}$"],
        "bonne": 0,
        "explication": r"""1. **Le même dénominateur** : $16$ est un multiple de $8$ et de $4$ : $\dfrac{5}{8} = \dfrac{10}{16}$ et $\dfrac{3}{4} = \dfrac{12}{16}$ (figure).
2. **Comparer les numérateurs** : on cherche un numérateur entre $10$ et $12$ : c’est $11$.
3. **Le contrôle** : $\dfrac{10}{16} < \dfrac{11}{16} < \dfrac{12}{16}$ ; $\dfrac{9}{16}$ et $\dfrac{5}{16}$ sont trop petites, $\dfrac{13}{16}$ trop grande.

::: resultat
$\dfrac{11}{16}$
:::

::: attention Erreur fréquente
Comparer des fractions de dénominateurs différents sans les écrire en seizièmes : $\dfrac{9}{16}$ a l’air proche, mais il vaut moins que $\dfrac{10}{16}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le club de sport",
        "partie": _P[4],
        "enonce": r"Un club compte $45$ adhérents : $\dfrac{2}{5}$ font du judo, $\dfrac{1}{3}$ de la natation et les autres du tennis. Cocher toutes les affirmations justes.",
        "choix": [
            r"$9$ adhérents font de la natation.",
            r"$18$ adhérents font du judo.",
            r"$12$ adhérents font du tennis.",
            r"Plus de la moitié des adhérents font du judo.",
            r"Le judo compte plus d’adhérents que la natation.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le judo** : $45 \div 5 = 9$, puis $2 \times 9 = 18$ adhérents (figure).
2. **La natation et le tennis** : $45 \div 3 = 15$ adhérents en natation, et $45 - 18 - 15 = 12$ au tennis.
3. **Les comparaisons** : $18 > 15$, donc le judo compte plus d’adhérents que la natation ; la moitié de $45$ est $22{,}5$ et $18 < 22{,}5$.

::: resultat
Vraies : $18$ adhérents font du judo ; $12$ font du tennis ; le judo compte plus d’adhérents que la natation.
:::

::: attention Erreur fréquente
Diviser $45$ par $5$ pour la natation ($9$) : pour $\dfrac{1}{3}$, on divise par $3$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fractions, quotients et fractions égales",
        "intro": "Lire une fraction, utiliser le quotient, compléter et reconnaître des fractions égales.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Comparer, placer, prendre une fraction",
        "intro": "Comparer et intercaler des fractions, lire une abscisse, calculer une fraction d’une quantité.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
