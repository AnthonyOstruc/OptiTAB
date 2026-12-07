# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Additionner et soustraire des fractions » (5e, notion 266).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (barres partagées, entier écrit en fraction, tableaux de contrôle, tablette de chocolat,
parcours du triathlon, le mur de la fresque de l'épreuve).
Vérifications : verif_quiz.py (sommes, différences, simplifications, parts restantes et quantités recalculées en
fractions exactes ; égalités des corrigés recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à IV du cours (cours_261.txt) ; quiz _P[0:2] et _P[2:4].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_266", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 266,
    "titre": "Additionner et soustraire des fractions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : même dénominateur, dénominateur multiple
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner des neuvièmes",
        "partie": _P[0],
        "enonce": r"Combien vaut $\dfrac{5}{9} + \dfrac{2}{9}$ ?",
        "choix": [r"$\dfrac{7}{9}$", r"$\dfrac{7}{18}$", r"$\dfrac{10}{81}$", r"$\dfrac{3}{9}$"],
        "bonne": 0,
        "explication": r"""1. **Le même dénominateur** : les deux fractions sont des neuvièmes, des parts de même taille (figure).
2. **Additionner les numérateurs** : $5 + 2 = 7$ ; on garde le dénominateur $9$.
3. **Le résultat** : $\dfrac{5}{9} + \dfrac{2}{9} = \dfrac{5 + 2}{9} = \dfrac{7}{9}$.

::: resultat
$\dfrac{7}{9}$
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs ($\dfrac{7}{18}$) : des neuvièmes plus des neuvièmes donnent des neuvièmes.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retirer une fraction de 1",
        "partie": _P[0],
        "enonce": r"$1 - \dfrac{5}{8} = \dfrac{3}{8}$",
        "reponse": True,
        "explication": r"""1. **L’entier en fraction** : $1 = \dfrac{8}{8}$ : la barre entière compte $8$ huitièmes (figure).
2. **La soustraction** : $\dfrac{8}{8} - \dfrac{5}{8} = \dfrac{8 - 5}{8} = \dfrac{3}{8}$.
3. **Le contrôle** : $\dfrac{3}{8} + \dfrac{5}{8} = \dfrac{8}{8} = 1$ : l’affirmation est vraie.

::: resultat
Vrai : $1 - \dfrac{5}{8} = \dfrac{3}{8}$.
:::

::: attention Erreur fréquente
Calculer $1 - 5$ au numérateur : on écrit d’abord $1$ en huitièmes, $1 = \dfrac{8}{8}$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un entier plus une fraction",
        "partie": _P[0],
        "enonce": r"Calculer $3 + \dfrac{2}{7}$. Donner le résultat sous la forme d’une fraction.",
        "nature": "nombre",
        "reponses": ["23/7"],
        "placeholder": "une fraction",
        "acceptees": ["23/7", "46/14"],
        "refusees": ["5/7", "6/7", "5/10"],
        "explication": r"""1. **L’entier en septièmes** : $1 = \dfrac{7}{7}$, donc $3 = \dfrac{21}{7}$ (figure).
2. **Additionner** : $\dfrac{21}{7} + \dfrac{2}{7} = \dfrac{23}{7}$.
3. **Le contrôle** : $\dfrac{23}{7} = 3 + \dfrac{2}{7}$ est un peu plus grand que $3$.

::: resultat
$\dfrac{23}{7}$
:::

::: attention Erreur fréquente
Écrire $\dfrac{3 + 2}{7}$ : $3$, ce n’est pas $3$ septièmes, c’est $21$ septièmes.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des quinzièmes et des cinquièmes",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes du calcul de $\dfrac{8}{15} + \dfrac{1}{5}$.",
        "etapes": [
            r"Repérer le plus grand dénominateur : $15 = 5 \times 3.$",
            r"Écrire $\dfrac{1}{5}$ en quinzièmes : $\dfrac{1 \times 3}{5 \times 3} = \dfrac{3}{15}.$",
            r"Additionner les numérateurs : $\dfrac{8}{15} + \dfrac{3}{15} = \dfrac{11}{15}.$",
            r"Contrôler : la somme dépasse chaque terme, $\dfrac{11}{15} > \dfrac{8}{15}.$",
        ],
        "explication": r"""1. **Le dénominateur commun** : $15$ est un multiple de $5$ : $15 = 5 \times 3$ (figure).
2. **Transformer, puis additionner** : $\dfrac{1}{5} = \dfrac{1 \times 3}{5 \times 3} = \dfrac{3}{15}$, puis $\dfrac{8}{15} + \dfrac{3}{15} = \dfrac{11}{15}$.
3. **Contrôler** : $\dfrac{11}{15} > \dfrac{8}{15}$ : la somme dépasse chacun de ses termes.

::: resultat
$\dfrac{8}{15} + \dfrac{1}{5} = \dfrac{11}{15}$
:::

::: attention Erreur fréquente
Additionner tout de suite numérateurs et dénominateurs ($\dfrac{9}{20}$) : on écrit d’abord les deux fractions en quinzièmes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Relire des calculs",
        "partie": _P[1],
        "enonce": r"Cocher tous les calculs justes.",
        "choix": [
            r"$\dfrac{5}{6} + \dfrac{1}{12} = \dfrac{11}{12}$",
            r"$\dfrac{2}{3} - \dfrac{1}{9} = \dfrac{1}{6}$",
            r"$\dfrac{3}{10} + \dfrac{3}{5} = \dfrac{9}{10}$",
            r"$\dfrac{7}{8} - \dfrac{1}{4} = \dfrac{5}{8}$",
            r"$\dfrac{4}{7} + \dfrac{3}{14} = \dfrac{7}{21}$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La méthode** : on écrit la fraction de plus petit dénominateur avec le plus grand, puis on calcule avec les numérateurs (figure).
2. **Les calculs justes** : $\dfrac{10}{12} + \dfrac{1}{12} = \dfrac{11}{12}$ ; $\dfrac{3}{10} + \dfrac{6}{10} = \dfrac{9}{10}$ ; $\dfrac{7}{8} - \dfrac{2}{8} = \dfrac{5}{8}$.
3. **Les calculs faux** : $\dfrac{6}{9} - \dfrac{1}{9} = \dfrac{5}{9}$, et non $\dfrac{1}{6}$ ; $\dfrac{8}{14} + \dfrac{3}{14} = \dfrac{11}{14}$, et non $\dfrac{7}{21}$.

::: resultat
Vraies : $\dfrac{5}{6} + \dfrac{1}{12} = \dfrac{11}{12}$ ; $\dfrac{3}{10} + \dfrac{3}{5} = \dfrac{9}{10}$ ; $\dfrac{7}{8} - \dfrac{1}{4} = \dfrac{5}{8}$.
:::

::: attention Erreur fréquente
Opérer à la fois sur les numérateurs et sur les dénominateurs ($\dfrac{4 + 3}{7 + 14}$) : on ne touche jamais au dénominateur commun.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : simplifier, contrôler, partager
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Calculer puis simplifier",
        "partie": _P[2],
        "enonce": r"Associer chaque calcul à son résultat simplifié.",
        "gauche": [r"$\dfrac{5}{12} + \dfrac{4}{12}$", r"$\dfrac{11}{10} - \dfrac{3}{10}$", r"$\dfrac{7}{9} - \dfrac{4}{9}$",
                   r"$\dfrac{9}{16} - \dfrac{1}{16}$"],
        "droite": [r"$\dfrac{3}{4}$", r"$\dfrac{4}{5}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{2}$"],
        "explication": r"""1. **Calculer** : on garde le dénominateur : $\dfrac{9}{12}$ ; $\dfrac{8}{10}$ ; $\dfrac{3}{9}$ ; $\dfrac{8}{16}$ (figure).
2. **Simplifier** : $\dfrac{9 \div 3}{12 \div 3} = \dfrac{3}{4}$ ; $\dfrac{8 \div 2}{10 \div 2} = \dfrac{4}{5}$ ; $\dfrac{3 \div 3}{9 \div 3} = \dfrac{1}{3}$ ; $\dfrac{8 \div 8}{16 \div 8} = \dfrac{1}{2}$.
3. **Le contrôle** : chaque fraction simplifiée est égale au résultat de départ, par exemple $\dfrac{3}{4} = \dfrac{9}{12}$.

::: resultat
$\dfrac{5}{12} + \dfrac{4}{12} = \dfrac{3}{4}$ ; $\dfrac{11}{10} - \dfrac{3}{10} = \dfrac{4}{5}$ ; $\dfrac{7}{9} - \dfrac{4}{9} = \dfrac{1}{3}$ ; $\dfrac{9}{16} - \dfrac{1}{16} = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
S’arrêter après une première division : $\dfrac{8}{16} = \dfrac{4}{8}$ se simplifie encore ; on recommence tant que c’est possible.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Contrôler une somme",
        "partie": _P[2],
        "enonce": r"$\dfrac{3}{11} + \dfrac{5}{11} = \dfrac{8}{22}$",
        "reponse": False,
        "explication": r"""1. **Contrôler** : $\dfrac{8}{22} = \dfrac{4}{11}$, plus petit que le terme $\dfrac{5}{11}$ (figure).
2. **La règle** : une somme est plus grande que chacun de ses termes : $\dfrac{8}{22}$ ne peut pas convenir.
3. **Le bon calcul** : même dénominateur : $\dfrac{3 + 5}{11} = \dfrac{8}{11}$ ; l’affirmation est fausse.

::: resultat
Faux : $\dfrac{3}{11} + \dfrac{5}{11} = \dfrac{8}{11}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : des onzièmes plus des onzièmes donnent des onzièmes.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer et simplifier",
        "partie": _P[2],
        "enonce": r"Calculer $\dfrac{7}{12} + \dfrac{1}{6}$, puis simplifier le résultat.",
        "nature": "nombre",
        "reponses": ["3/4"],
        "placeholder": "une fraction",
        "acceptees": ["3/4", "9/12"],
        "refusees": ["8/18", "8/12", "2/3"],
        "explication": r"""1. **Le dénominateur commun** : $12 = 6 \times 2$ : $\dfrac{1}{6} = \dfrac{1 \times 2}{6 \times 2} = \dfrac{2}{12}$ (figure).
2. **La somme** : $\dfrac{7}{12} + \dfrac{2}{12} = \dfrac{9}{12}$.
3. **Simplifier** : $9$ et $12$ sont dans la table de $3$ : $\dfrac{9 \div 3}{12 \div 3} = \dfrac{3}{4}$.

::: resultat
$\dfrac{3}{4}$
:::

::: attention Erreur fréquente
Ne changer que le dénominateur de $\dfrac{1}{6}$ (on écrit $\dfrac{1}{12}$ et on trouve $\dfrac{8}{12}$) : on multiplie aussi le numérateur par $2$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La tablette de chocolat",
        "partie": _P[3],
        "enonce": r"Malik mange $\dfrac{1}{6}$ d’une tablette de chocolat (figure) et Sofia en mange $\dfrac{5}{12}$. Quelle fraction de la tablette reste-t-il ?",
        "figure": "b4_enonce",
        "choix": [r"$\dfrac{5}{12}$", r"$\dfrac{7}{12}$", r"$\dfrac{1}{2}$", r"$\dfrac{12}{18}$"],
        "bonne": 0,
        "explication": r"""1. **La part mangée** : $\dfrac{1}{6} = \dfrac{2}{12}$, donc $\dfrac{2}{12} + \dfrac{5}{12} = \dfrac{7}{12}$ (figure).
2. **La tablette entière** : $1 = \dfrac{12}{12}$.
3. **La part restante** : $\dfrac{12}{12} - \dfrac{7}{12} = \dfrac{5}{12}$, soit $5$ carrés sur $12$.

::: resultat
$\dfrac{5}{12}$ de la tablette.
:::

::: attention Erreur fréquente
Répondre $\dfrac{7}{12}$ : c’est la part mangée ; la part restante vaut $1$ moins la part mangée.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le triathlon",
        "partie": _P[3],
        "enonce": r"Un triathlon de $32$ km se fait à la nage sur $\dfrac{1}{16}$ du parcours, à vélo sur $\dfrac{5}{8}$ et en courant sur le reste. Cocher toutes les affirmations justes.",
        "choix": [
            r"La nage et le vélo représentent $\dfrac{11}{16}$ du parcours.",
            r"La course à pied représente $\dfrac{5}{16}$ du parcours.",
            r"La course à pied mesure $5$ km.",
            r"Le vélo mesure $20$ km.",
            r"La nage et le vélo représentent $\dfrac{6}{24}$ du parcours.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Nage et vélo** : $\dfrac{5}{8} = \dfrac{10}{16}$, donc $\dfrac{1}{16} + \dfrac{10}{16} = \dfrac{11}{16}$ (figure).
2. **La course** : $1 - \dfrac{11}{16} = \dfrac{16}{16} - \dfrac{11}{16} = \dfrac{5}{16}$.
3. **En kilomètres** : $32 \div 16 = 2$ km pour un seizième : nage $2$ km, vélo $10 \times 2 = 20$ km, course $5 \times 2 = 10$ km ; $2 + 20 + 10 = 32$ km.

::: resultat
Vraies : nage et vélo, $\dfrac{11}{16}$ du parcours ; course, $\dfrac{5}{16}$ du parcours ; vélo, $20$ km.
:::

::: attention Erreur fréquente
Prendre le numérateur pour une distance ($5$ km) : $\dfrac{5}{16}$ de $32$ km, c’est $5 \times 2 = 10$ km.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Même dénominateur, dénominateur multiple",
        "intro": "Additionner et soustraire des fractions de même dénominateur, avec un entier, puis quand un dénominateur est multiple de l’autre.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Simplifier, contrôler, partager",
        "intro": "Simplifier et contrôler un résultat, calculer une part restante et passer aux quantités.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
