# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Développer, réduire et démontrer » (5e, notion 269).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (tableau des natures, modèles d'aire, barres à réduire, tableaux de tests, programme
démontré, tableaux « preuve ou contre-exemple »).
Vérifications : verif_quiz.py (natures recalculées, expressions comparées avec sympy, valeurs recalculées ;
égalités des corrigés et des figures recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à V du cours (cours_264.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_269", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 269,
    "titre": "Développer, réduire et démontrer",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : somme ou produit, distributivité
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "La nature d’une expression",
        "partie": _P[0],
        "enonce": r"Associer chaque expression à sa nature.",
        "gauche": [r"$7 + 2x$", r"$7(2 + x)$", r"$7x - 2$", r"$(7 + x) \div 2$"],
        "droite": [r"Une somme", r"Un produit", r"Une différence", r"Un quotient"],
        "explication": r"""1. **La méthode** : on cherche la dernière opération effectuée, en respectant les priorités (figure).
2. **Sans parenthèses** : dans $7 + 2x$, on calcule $2x$ puis on ajoute : une somme ; dans $7x - 2$, on calcule $7x$ puis on soustrait : une différence.
3. **Avec parenthèses** : dans $7(2 + x)$, la parenthèse d’abord puis la multiplication : un produit ; dans $(7 + x) \div 2$, la parenthèse puis la division : un quotient.

::: resultat
$7 + 2x$ : une somme ; $7(2 + x)$ : un produit ; $7x - 2$ : une différence ; $(7 + x) \div 2$ : un quotient.
:::

::: attention Erreur fréquente
Regarder la première opération écrite : dans $7(2 + x)$, le $+$ est dans la parenthèse, il est calculé en premier.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La distributivité avec des nombres",
        "partie": _P[1],
        "enonce": r"$3 \times (20 + 7) = 3 \times 20 + 3 \times 7$",
        "reponse": True,
        "explication": r"""1. **En entier** : $3 \times (20 + 7) = 3 \times 27 = 81$ (figure).
2. **Morceau par morceau** : $3 \times 20 + 3 \times 7 = 60 + 21 = 81$.
3. **Conclure** : les deux membres valent $81$ : c’est la distributivité, $k \times (a + b) = k \times a + k \times b$ ; l’égalité est vraie.

::: resultat
Vrai : les deux membres valent $81$.
:::

::: attention Erreur fréquente
Écrire $3 \times 20 + 7$ : le facteur $3$ multiplie aussi le $7$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Factoriser",
        "partie": _P[1],
        "enonce": r"Quelle est l’écriture factorisée de $7x + 21$ ?",
        "choix": [r"$7(x + 3)$", r"$7(x + 21)$", r"$7 \times 3x$", r"$3(7x + 1)$"],
        "bonne": 0,
        "explication": r"""1. **Le facteur commun** : $7x = 7 \times x$ et $21 = 7 \times 3$ : le facteur commun est $7$ (figure).
2. **Factoriser** : $7 \times x + 7 \times 3 = 7(x + 3)$ : dans la parenthèse, ce qui reste de chaque terme.
3. **Le contrôle** : en développant, $7(x + 3) = 7x + 21$.

::: resultat
$7x + 21 = 7(x + 3)$
:::

::: attention Erreur fréquente
Laisser $21$ dans la parenthèse : en développant $7(x + 21)$, on trouverait $7x + 147$ et non $7x + 21$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer mentalement",
        "partie": _P[1],
        "enonce": r"Calculer mentalement $16 \times 98$ en écrivant $98 = 100 - 2$.",
        "nature": "nombre",
        "reponses": ["1568"],
        "placeholder": "un nombre",
        "acceptees": ["1568", "1 568"],
        "refusees": ["1598", "1632", "1600"],
        "explication": r"""1. **Décomposer** : $16 \times 98 = 16 \times (100 - 2)$ (figure).
2. **Développer** : $16 \times 100 - 16 \times 2 = 1\,600 - 32$.
3. **Calculer** : $1\,600 - 32 = 1\,568$.

::: resultat
$16 \times 98 = 1\,568$
:::

::: attention Erreur fréquente
Retirer seulement $2$ ($1\,600 - 2 = 1\,598$) : il faut retirer $16$ fois $2$, soit $32$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’aire d’un rectangle découpé",
        "partie": _P[1],
        "enonce": r"Ce rectangle a une hauteur de $8$ et il est partagé en deux rectangles de largeurs $x$ et $5$ (figure). Cocher toutes les expressions égales à son aire.",
        "figure": "a5_enonce",
        "choix": [r"$8(x + 5)$", r"$8x + 40$", r"$8x + 5$", r"$8 \times x + 8 \times 5$", r"$8 + x + 5$"],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **En entier** : hauteur $8$, largeur $x + 5$ : l’aire vaut $8(x + 5)$ (figure).
2. **Morceau par morceau** : $8 \times x + 8 \times 5$, c’est-à-dire $8x + 40$.
3. **Les écritures fausses** : $8x + 5$ oublie de multiplier $5$ par $8$ ; $8 + x + 5$ additionne des longueurs au lieu de multiplier.

::: resultat
Vraies : $8(x + 5)$ ; $8x + 40$ ; $8 \times x + 8 \times 5$.
:::

::: attention Erreur fréquente
Écrire $8x + 5$ : le petit rectangle de droite a pour aire $8 \times 5 = 40$, pas $5$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : réduire, tester, démontrer
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Réduire une somme",
        "partie": _P[2],
        "enonce": r"Réduire $6y + 4 + 2y - 1$.",
        "choix": [r"$8y + 3$", r"$11y$", r"$8y + 5$", r"$4y + 3$"],
        "bonne": 0,
        "explication": r"""1. **Regrouper** : les termes en $y$ d’un côté, les nombres de l’autre : $6y + 2y + 4 - 1$ (figure).
2. **Les termes en $y$** : $6y + 2y = (6 + 2)y = 8y$.
3. **Les nombres** : $4 - 1 = 3$, d’où $8y + 3$, qui ne se réduit plus.

::: resultat
$6y + 4 + 2y - 1 = 8y + 3$
:::

::: attention Erreur fréquente
Tout additionner ($11y$) : un nombre et un terme en $y$ ne se regroupent pas.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retirer un terme",
        "partie": _P[2],
        "enonce": r"$7a - a = 6a$",
        "reponse": True,
        "explication": r"""1. **Écrire le coefficient caché** : $a = 1a$ (figure).
2. **Regrouper** : $7a - 1a = (7 - 1)a$.
3. **Conclure** : $(7 - 1)a = 6a$ : l’égalité est vraie pour tout nombre $a$.

::: resultat
Vrai : $7a - a = 6a$.
:::

::: attention Erreur fréquente
Retirer la lettre et garder $7$ : on enlève une fois $a$, il reste six fois $a$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Pour quelle valeur ?",
        "partie": _P[3],
        "enonce": r"Pour quelle valeur de $x$ l’égalité $3x + 8 = 7x$ est-elle vraie ?",
        "choix": [r"$2$", r"$1$", r"$4$", r"$8$"],
        "bonne": 0,
        "explication": r"""1. **Tester chaque valeur** : on remplace $x$ et on calcule séparément les deux membres (figure).
2. **Pour $x = 2$** : $3 \times 2 + 8 = 14$ et $7 \times 2 = 14$ : les deux membres sont égaux.
3. **Les autres valeurs** : pour $1$, on trouve $11 \neq 7$ ; pour $4$, on trouve $20 \neq 28$ ; pour $8$, on trouve $32 \neq 56$.

::: resultat
$x = 2$
:::

::: attention Erreur fréquente
Répondre $4$ en calculant $7 - 3$ : on teste l’égalité en remplaçant $x$ dans les deux membres.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démontrer avec une lettre",
        "partie": _P[4],
        "enonce": r"On applique ce programme à un nombre $x$ (figure). Remettre dans l’ordre les étapes qui démontrent qu’il donne toujours le triple du nombre choisi.",
        "figure": "b4_enonce",
        "etapes": [
            r"Traduire le programme : $4(x + 3) - x - 12.$",
            r"Développer : $4x + 12 - x - 12.$",
            r"Regrouper : $4x - x + 12 - 12.$",
            r"Réduire : $3x.$",
        ],
        "explication": r"""1. **Traduire** : $x$, puis $x + 3$, puis $4(x + 3)$ ; on soustrait $x$, puis $12$ : $4(x + 3) - x - 12$ (figure).
2. **Développer** : $4(x + 3) = 4x + 12$, donc l’expression vaut $4x + 12 - x - 12$.
3. **Réduire** : $4x - x = 3x$ et $12 - 12 = 0$ : le résultat est $3x$, le triple de $x$, quel que soit le nombre choisi.

::: resultat
$4(x + 3) - x - 12 = 3x$ : le programme donne toujours le triple.
:::

::: attention Erreur fréquente
Conclure après quelques essais (avec $2$, on trouve $6$) : seul le calcul avec la lettre $x$ démontre que c’est vrai pour tous les nombres.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Preuve ou contre-exemple",
        "partie": _P[4],
        "enonce": r"Cocher toutes les affirmations vraies.",
        "choix": [
            r"La somme de deux multiples de $5$ est un multiple de $5$.",
            r"La somme de deux nombres impairs est impaire.",
            r"Pour tout nombre $x$, $4(x + 1) = 4x + 4$.",
            r"Pour tout nombre $x$, $x + x = x^2$.",
            r"Le triple d’un nombre pair est pair.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les preuves avec des lettres** : $5p + 5q = 5(p + q)$ est un multiple de $5$ ; $4(x + 1) = 4x + 4 \times 1 = 4x + 4$ ; $3 \times 2n = 2 \times 3n$ est pair (figure).
2. **Un contre-exemple pour les impairs** : $3 + 5 = 8$, qui est pair.
3. **Un contre-exemple pour $x + x$** : pour $x = 3$, on obtient $3 + 3 = 6$ alors que $3^2 = 9$ ; en fait $x + x = 2x$.

::: resultat
Vraies : la somme de deux multiples de $5$ ; $4(x + 1) = 4x + 4$ ; le triple d’un nombre pair.
:::

::: attention Erreur fréquente
Se fier à un seul essai : pour $x = 2$, $x + x$ et $x^2$ valent tous deux $4$, et pourtant l’égalité est fausse en général.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Somme ou produit, distributivité",
        "intro": "Reconnaître une somme ou un produit, développer, factoriser, calculer mentalement.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Réduire, tester, démontrer",
        "intro": "Réduire une expression, tester une égalité, démontrer avec une lettre ou trouver un contre-exemple.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
