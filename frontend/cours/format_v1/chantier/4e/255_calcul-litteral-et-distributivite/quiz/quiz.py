# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calcul littéral et distributivité » (4e, notion 255).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (expressions, réduire), _P[2:4] (développer, factoriser),
_P[4:6] (double distributivité, programmes et preuves).
Données différentes du cours, des exercices et de la fiche : 2(x + 9) ; 3x² − 4x pour x = −5 ; 4x + 3x, 4x × 3x,
4x × 7, 4x + 7 ; 3x² − 5x + 2 pour x = −4 ; 3x² − 7x + 5 + x² + 2x − 9 ; 6(2x − 5) ; −4(x − 7) ; 24x − 36 ;
15x² − 10x ; 2 − 4(3x − 1) + 6x ; (x + 5)(x + 2) ; 3x + 1 = 4x ; (2x − 3)(x + 4) ; programme ×5, +20, ÷5, −x ;
somme de trois multiples de 5 consécutifs.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_255", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 255,
    "titre": "Calcul littéral et distributivité",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : expressions et réduction
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire une phrase",
        "partie": _P[0],
        "enonce": r"Quelle expression traduit « le double de la somme de $x$ et de $9$ » ?",
        "choix": [
            r"$2(x + 9)$",
            r"$2x + 9$",
            r"$x + 18$",
            r"$2 \times x \times 9$",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer la dernière opération** : on prend « le double » de quelque chose : l'expression est un produit par $2$ (figure).
2. **Ce que l'on double** : la somme de $x$ et de $9$, soit $x + 9$, qu'il faut mettre entre parenthèses.
3. **Écrire** : $2 \times (x + 9) = 2(x + 9)$.

::: resultat
« Le double de la somme de $x$ et de $9$ » s'écrit $2(x + 9)$.
:::

::: attention Erreur fréquente
Écrire $2x + 9$ : c'est « le double de $x$, augmenté de $9$ » ; sans parenthèses, le $2$ ne multiplie que $x$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Valeur pour un nombre négatif",
        "partie": _P[0],
        "enonce": r"Pour $x = -5$, l'expression $3x^2 - 4x$ vaut $95$.",
        "reponse": True,
        "explication": r"""1. **Remplacer avec des parenthèses** : $3 \times (-5)^2 - 4 \times (-5)$ (figure).
2. **La puissance d'abord** : $(-5)^2 = 25$, donc $3 \times 25 = 75$ ; puis $4 \times (-5) = -20$.
3. **Finir** : $75 - (-20) = 75 + 20 = 95$. L'affirmation est vraie.

::: resultat
Vrai : pour $x = -5$, $3x^2 - 4x = 95$.
:::

::: attention Erreur fréquente
Écrire $-5^2 = -25$ sans parenthèses : on trouverait $-75 + 20 = -55$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Somme ou produit",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à sa forme réduite.",
        "gauche": [
            r"$4x + 3x$",
            r"$4x \times 3x$",
            r"$4x \times 7$",
            r"$4x + 7$",
        ],
        "droite": [r"$7x$", r"$12x^2$", r"$28x$", r"ne se réduit pas"],
        "explication": r"""1. **Une somme de termes en $x$** : $4x + 3x = 7x$ ; on additionne les nombres devant $x$ (figure).
2. **Des produits** : on multiplie les nombres entre eux puis les lettres : $4x \times 3x = 12x^2$ et $4x \times 7 = 28x$.
3. **Des termes de nature différente** : $4x + 7$ ne se réduit pas, $4x$ et $7$ ne sont pas de même nature.

::: resultat
$4x + 3x = 7x$ ; $4x \times 3x = 12x^2$ ; $4x \times 7 = 28x$ ; $4x + 7$ ne se réduit pas.
:::

::: attention Erreur fréquente
Écrire $4x + 7 = 11x$ : on ne peut pas ajouter un nombre et un terme en $x$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une valeur",
        "partie": _P[0],
        "enonce": r"Calculer la valeur de $B = 3x^2 - 5x + 2$ pour $x = -4$.",
        "nature": "nombre",
        "reponses": ["70"],
        "acceptees": ["70", "70,0"],
        "refusees": ["-26", "30", "166"],
        "unite": "",
        "placeholder": "un nombre",
        "explication": r"""1. **Remplacer $x$ par $(-4)$** : $B = 3 \times (-4)^2 - 5 \times (-4) + 2$ (figure).
2. **Puissance, puis produits** : $(-4)^2 = 16$, $3 \times 16 = 48$ et $-5 \times (-4) = +20$.
3. **Additionner** : $B = 48 + 20 + 2 = 70$.

::: resultat
Pour $x = -4$, $B = 70$.
:::

::: attention Erreur fréquente
Calculer $3x^2$ comme $(3x)^2 = 144$ : le carré ne porte que sur $x$, on calcule $x^2$ avant de multiplier par $3$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Réduire une somme",
        "partie": _P[1],
        "enonce": r"On considère $C = 3x^2 - 7x + 5 + x^2 + 2x - 9$. Cocher les affirmations vraies.",
        "choix": [
            r"Les termes en $x^2$ de $C$ sont $3x^2$ et $x^2$.",
            r"$3x^2 + x^2 = 3x^4$.",
            r"$C = 4x^2 - 5x - 4$.",
            r"$4x^2 - 5x - 4$ se réduit encore en $-5x$.",
            r"Pour $x = 1$, $C = -5$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Repérer les termes de même nature** : en $x^2$ : $3x^2$ et $x^2$ ; en $x$ : $-7x$ et $2x$ ; les nombres : $5$ et $-9$ (figure).
2. **Regrouper** : $3x^2 + x^2 = 4x^2$ (et non $3x^4$), $-7x + 2x = -5x$, $5 - 9 = -4$, d'où $C = 4x^2 - 5x - 4$, qui ne se réduit plus.
3. **Contrôler pour $x = 1$** : $3 - 7 + 5 + 1 + 2 - 9 = -5$ et $4 - 5 - 4 = -5$.

::: resultat
Vraies : les termes en $x^2$ sont $3x^2$ et $x^2$ ; $C = 4x^2 - 5x - 4$ ; pour $x = 1$, $C = -5$.
:::

::: attention Erreur fréquente
Additionner les exposants : $3x^2 + x^2 = 4x^2$ ; on ajoute les nombres devant $x^2$, l'exposant ne change pas.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : développer et factoriser
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Simple distributivité",
        "partie": _P[2],
        "enonce": r"Développer $6(2x - 5)$.",
        "choix": [
            r"$12x - 30$",
            r"$12x - 5$",
            r"$8x - 11$",
            r"$12x + 30$",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : $k(a - b) = ka - kb$, avec $k = 6$ (figure).
2. **Multiplier chaque terme** : $6 \times 2x = 12x$ et $6 \times 5 = 30$.
3. **Garder le signe** : la parenthèse contient une différence, donc $6(2x - 5) = 12x - 30$.

::: resultat
$6(2x - 5) = 12x - 30$.
:::

::: attention Erreur fréquente
Oublier de multiplier le second terme : $12x - 5$ ; le facteur $6$ multiplie chaque terme de la parenthèse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un facteur négatif",
        "partie": _P[2],
        "enonce": r"$-4(x - 7) = -4x - 28$.",
        "reponse": False,
        "explication": r"""1. **Multiplier chaque terme par $-4$** : $-4 \times x = -4x$ et $-4 \times (-7)$ (figure).
2. **La règle des signes** : $(-4) \times (-7) = +28$, produit de deux nombres négatifs.
3. **Conclure** : $-4(x - 7) = -4x + 28$, et non $-4x - 28$. L'affirmation est fausse.

::: resultat
Faux : $-4(x - 7) = -4x + 28$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » du $7$ : on multiplie $-4$ par $-7$, ce qui donne un nombre positif.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le plus grand facteur commun",
        "partie": _P[3],
        "enonce": r"On factorise $24x - 36$ par le plus grand nombre entier possible. Quel est ce facteur commun ?",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["2", "4", "6"],
        "unite": "",
        "placeholder": "facteur commun",
        "explication": r"""1. **Les diviseurs communs de $24$ et $36$** : $1$, $2$, $3$, $4$, $6$ et $12$ (figure).
2. **Prendre le plus grand** : $24x = 12 \times 2x$ et $36 = 12 \times 3$, donc $24x - 36 = 12(2x - 3)$.
3. **Contrôler** : $12(2x - 3) = 24x - 36$, et dans $2x - 3$ il n'y a plus de facteur commun.

::: resultat
Le plus grand facteur commun est $12$ : $24x - 36 = 12(2x - 3)$.
:::

::: attention Erreur fréquente
S'arrêter à $6(4x - 6)$ ou $4(6x - 9)$ : c'est juste, mais on peut encore factoriser.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Factoriser par 5x",
        "partie": _P[3],
        "enonce": r"Ranger dans l'ordre les étapes de la factorisation de $15x^2 - 10x$.",
        "etapes": [
            r"$15x^2 = 5x \times 3x$ et $10x = 5x \times 2$",
            r"Le facteur commun est $5x$.",
            r"$15x^2 - 10x = 5x(3x - 2)$",
            r"Contrôle : $5x(3x - 2) = 15x^2 - 10x$",
        ],
        "explication": r"""1. **Écrire chaque terme comme un produit** : $15x^2 = 5x \times 3x$ et $10x = 5x \times 2$ (figure).
2. **Repérer le facteur commun et factoriser** : $5x$ est commun, donc $15x^2 - 10x = 5x(3x - 2)$.
3. **Contrôler en redéveloppant** : $5x \times 3x - 5x \times 2 = 15x^2 - 10x$.

::: resultat
$15x^2 - 10x = 5x(3x - 2)$.
:::

::: attention Erreur fréquente
Ne factoriser que par $5$ ($5(3x^2 - 2x)$) ou que par $x$ : c'est juste, mais le plus grand facteur commun est $5x$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Développer, réduire, factoriser",
        "partie": _P[2],
        "enonce": r"On considère $B = 2 - 4(3x - 1) + 6x$. Cocher les affirmations vraies.",
        "choix": [
            r"$-4(3x - 1) = -12x + 4$.",
            r"$B = 2 - 12x - 4 + 6x$.",
            r"$B = -6x + 6$.",
            r"$B = -2(3x - 1) + 6x$.",
            r"$B = -6(x - 1)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Développer avec le signe** : $-4 \times 3x = -12x$ et $-4 \times (-1) = +4$, donc $B = 2 - 12x + 4 + 6x$ (figure).
2. **Réduire** : $-12x + 6x = -6x$ et $2 + 4 = 6$, d'où $B = -6x + 6$.
3. **Factoriser** : $-6x + 6 = -6 \times x - 6 \times (-1) = -6(x - 1)$ ; contrôle pour $x = 0$ : $2 + 4 = 6$ et $-6 \times (-1) = 6$.

::: resultat
Vraies : $-4(3x - 1) = -12x + 4$ ; $B = -6x + 6$ ; $B = -6(x - 1)$.
:::

::: attention Erreur fréquente
Calculer $2 - 4 = -2$ avant de développer : la multiplication par $4$ est prioritaire sur la soustraction.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : double distributivité et preuves
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Quatre produits",
        "partie": _P[4],
        "enonce": r"Développer et réduire $(x + 5)(x + 2)$.",
        "choix": [
            r"$x^2 + 7x + 10$",
            r"$x^2 + 10$",
            r"$x^2 + 7x + 7$",
            r"$2x + 7$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les quatre produits** : $x \times x = x^2$ ; $x \times 2 = 2x$ ; $5 \times x = 5x$ ; $5 \times 2 = 10$ (figure).
2. **Additionner** : $x^2 + 2x + 5x + 10$.
3. **Réduire** : $2x + 5x = 7x$, d'où $x^2 + 7x + 10$ ; contrôle pour $x = 1$ : $6 \times 3 = 18$ et $1 + 7 + 10 = 18$.

::: resultat
$(x + 5)(x + 2) = x^2 + 7x + 10$.
:::

::: attention Erreur fréquente
Oublier les deux produits « croisés » : $x^2 + 10$ ; il y a toujours quatre produits.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un exemple ne prouve rien",
        "partie": _P[5],
        "enonce": r"Pour $x = 1$, on a $3x + 1 = 4$ et $4x = 4$. Donc l'égalité $3x + 1 = 4x$ est vraie pour tout nombre $x$.",
        "reponse": False,
        "explication": r"""1. **Un exemple ne suffit pas** : pour affirmer « pour tout $x$ », il faut une preuve (figure).
2. **Chercher un contre-exemple** : pour $x = 2$, $3 \times 2 + 1 = 7$ et $4 \times 2 = 8$ : $7 \neq 8$.
3. **Conclure** : l'égalité est fausse en général ; elle n'est vraie que pour $x = 1$. L'affirmation est fausse.

::: resultat
Faux : pour $x = 2$, $3x + 1 = 7$ et $4x = 8$.
:::

::: attention Erreur fréquente
Conclure à partir d'un seul exemple : un exemple peut montrer qu'une égalité est fausse, jamais qu'elle est toujours vraie.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le terme en x",
        "partie": _P[4],
        "enonce": r"On développe et on réduit $(2x - 3)(x + 4)$ : on obtient $2x^2 + bx - 12$. Quelle est la valeur de $b$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5", "+5"],
        "refusees": ["11", "-5", "8"],
        "unite": "",
        "placeholder": "valeur de b",
        "explication": r"""1. **Les quatre produits** : $2x \times x = 2x^2$ ; $2x \times 4 = 8x$ ; $-3 \times x = -3x$ ; $-3 \times 4 = -12$ (figure).
2. **Réduire les termes en $x$** : $8x - 3x = 5x$.
3. **Conclure** : $(2x - 3)(x + 4) = 2x^2 + 5x - 12$, donc $b = 5$ ; contrôle pour $x = 1$ : $(-1) \times 5 = -5$ et $2 + 5 - 12 = -5$.

::: resultat
$b = 5$ : $(2x - 3)(x + 4) = 2x^2 + 5x - 12$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » devant $3$ : on trouverait $8x + 3x = 11x$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Un programme de calcul",
        "partie": _P[5],
        "enonce": r"« Choisir un nombre. Le multiplier par $5$. Ajouter $20$. Diviser le résultat par $5$. Soustraire le nombre de départ. » Que peut-on dire du résultat ?",
        "choix": [
            r"Il vaut toujours $4$.",
            r"Il vaut toujours $20$.",
            r"Il est égal au nombre de départ augmenté de $4$.",
            r"Il dépend du nombre choisi.",
        ],
        "bonne": 0,
        "explication": r"""1. **Traduire avec $x$** : $5x$, puis $5x + 20$, puis $(5x + 20) \div 5$ (figure).
2. **Simplifier** : $5x + 20 = 5(x + 4)$, donc $(5x + 20) \div 5 = x + 4$.
3. **Dernière étape** : $x + 4 - x = 4$, quel que soit le nombre $x$ choisi.

::: resultat
Le résultat vaut toujours $4$.
:::

::: attention Erreur fréquente
Diviser seulement $20$ par $5$ et oublier de diviser $5x$ : on divise tout le résultat précédent, d'où les parenthèses.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois multiples de 5 consécutifs",
        "partie": _P[5],
        "enonce": r"On veut prouver que la somme de trois multiples de $5$ consécutifs, comme $15 + 20 + 25$, est un multiple de $15$. Cocher les affirmations vraies ($n$ désigne un entier).",
        "choix": [
            r"Trois multiples de $5$ consécutifs s'écrivent $5n$, $5n + 5$ et $5n + 10$.",
            r"Leur somme est $15n + 5$.",
            r"Leur somme est $15n + 15 = 15(n + 1)$.",
            r"Vérifier $15 + 20 + 25 = 60$ suffit à le prouver.",
            r"La somme est toujours égale à $3$ fois le multiple du milieu.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Écrire les nombres** : un multiple de $5$ s'écrit $5n$ ; les suivants s'obtiennent en ajoutant $5$ : $5n + 5$ et $5n + 10$ (figure).
2. **Réduire la somme** : $5n + 5n + 5 + 5n + 10 = 15n + 15 = 15(n + 1)$ : c'est un multiple de $15$.
3. **Interpréter** : $15(n + 1) = 3 \times 5(n + 1)$, et $5(n + 1) = 5n + 5$ est le multiple du milieu ; un exemple comme $60$ ne prouve rien.

::: resultat
Vraies : les nombres s'écrivent $5n$, $5n + 5$ et $5n + 10$ ; leur somme est $15(n + 1)$ ; c'est $3$ fois le multiple du milieu.
:::

::: attention Erreur fréquente
Croire qu'un exemple suffit à prouver une propriété générale : il faut calculer avec la lettre $n$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Expressions et réduction",
        "intro": "Traduire une phrase, calculer la valeur d'une expression et réduire une somme ou un produit.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Développer et factoriser",
        "intro": "Développer avec la simple distributivité, supprimer des parenthèses et factoriser par le plus grand facteur commun.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Double distributivité et preuves",
        "intro": "Développer un produit de deux sommes, traduire un programme de calcul et prouver qu'une égalité est vraie ou fausse.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
