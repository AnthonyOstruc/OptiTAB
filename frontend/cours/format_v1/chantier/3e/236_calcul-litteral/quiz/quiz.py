# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calcul littéral » (3e, notion 236).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (expressions, développer), _P[2:4] (factoriser, identités
remarquables), _P[4:5] (démontrer).
Données différentes du cours, des exercices et de la fiche : 4x² + 3x pour x = −4 ; −(3x − 8) ;
5x² − 2x + 9 − 3x² + 8x − 4 ; 4(2x − 7), −5(x − 4), x(x − 5), (x + 3)(x − 6) ; (4x − 1)(x + 3) ; 15x² + 10x ;
(x − 10)² ; (x + 4)(2x − 1) − (x + 4)(x − 6) ; 49x² − 36 ; (4x − 3)², (x + 11)², (x + 12)(x − 12), 51² ;
programme « × 4, + 6, ÷ 2, − 2x » ; (n + 1)² − n² ; (n + 4)² − (n − 4)² ; n(n + 2) + 1 ; 3a + 3b + 3c.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_236", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 236,
    "titre": "Calcul littéral",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : expressions et développement
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La valeur d'une expression",
        "partie": _P[0],
        "enonce": r"Quelle est la valeur de $4x^2 + 3x$ pour $x = -4$ ?",
        "choix": [r"$52$", r"$-76$", r"$244$", r"$76$"],
        "bonne": 0,
        "explication": r"""1. **Remplacer entre parenthèses** : $4 \times (-4)^2 + 3 \times (-4)$ (figure).
2. **La puissance d'abord** : $(-4)^2 = 16$, donc $4 \times 16 = 64$ ; puis $3 \times (-4) = -12$.
3. **La somme** : $64 - 12 = 52$.

::: resultat
Pour $x = -4$ : $4x^2 + 3x = 52$.
:::

::: attention Erreur fréquente
Écrire $-4^2 = -16$ (on trouve $-76$) ou calculer $(4 \times (-4))^2 = 256$ (on trouve $244$) : seul $x$ est élevé au carré, et il est écrit entre parenthèses.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un signe moins devant une parenthèse",
        "partie": _P[1],
        "enonce": r"Pour tout nombre $x$ : $-(3x - 8) = -3x + 8$.",
        "reponse": True,
        "explication": r"""1. **Le signe « $-$ » devant une parenthèse** : il revient à multiplier par $-1$ (figure).
2. **Chaque terme change de signe** : $-1 \times 3x = -3x$ et $-1 \times (-8) = +8$.
3. **Conclure** : $-(3x - 8) = -3x + 8$ ; l'affirmation est vraie.

::: resultat
Vrai : $-(3x - 8) = -3x + 8$.
:::

::: attention Erreur fréquente
Ne changer que le premier signe ($-3x - 8$) : le « $-$ » s'applique à tous les termes de la parenthèse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Réduire une expression",
        "partie": _P[0],
        "enonce": r"On réduit l'expression $5x^2 - 2x + 9 - 3x^2 + 8x - 4$. Quel est le coefficient de $x$ dans le résultat ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["10", "-10", "8"],
        "unite": "",
        "placeholder": "coefficient",
        "explication": r"""1. **Trier les termes** : en $x^2$ : $5x^2$ et $-3x^2$ ; en $x$ : $-2x$ et $+8x$ ; nombres : $9$ et $-4$ (figure).
2. **Regrouper chaque type** : $5x^2 - 3x^2 = 2x^2$ ; $-2x + 8x = 6x$ ; $9 - 4 = 5$.
3. **Écrire le résultat** : $2x^2 + 6x + 5$ ; le coefficient de $x$ est $6$.

::: resultat
$5x^2 - 2x + 9 - 3x^2 + 8x - 4 = 2x^2 + 6x + 5$ : le coefficient de $x$ est $6$.
:::

::: attention Erreur fréquente
Oublier le signe de $-2x$ (on trouve $10$) ou ajouter des termes en $x^2$ avec des termes en $x$ : on ne regroupe que des termes de même type.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Développer et réduire",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à sa forme développée et réduite.",
        "gauche": [r"$4(2x - 7)$", r"$-5(x - 4)$", r"$x(x - 5)$", r"$(x + 3)(x - 6)$"],
        "droite": [r"$8x - 28$", r"$-5x + 20$", r"$x^2 - 5x$", r"$x^2 - 3x - 18$"],
        "explication": r"""1. **Simple distributivité** : $4(2x - 7) = 8x - 28$ ; $-5(x - 4) = -5x + 20$, car $-5 \times (-4) = +20$ (figure).
2. **Avec $x$ en facteur** : $x(x - 5) = x \times x - x \times 5 = x^2 - 5x$.
3. **Double distributivité** : $(x + 3)(x - 6) = x^2 - 6x + 3x - 18 = x^2 - 3x - 18$.

::: resultat
$4(2x - 7) = 8x - 28$ ; $-5(x - 4) = -5x + 20$ ; $x(x - 5) = x^2 - 5x$ ; $(x + 3)(x - 6) = x^2 - 3x - 18$.
:::

::: attention Erreur fréquente
Oublier la règle des signes : $-5 \times (-4) = +20$, et non $-20$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La double distributivité",
        "partie": _P[1],
        "enonce": r"On développe $(4x - 1)(x + 3)$. Cocher les affirmations vraies.",
        "choix": [
            r"Les quatre produits sont $4x^2$, $12x$, $-x$ et $-3$.",
            r"$(4x - 1)(x + 3) = 4x^2 - 3$",
            r"$(4x - 1)(x + 3) = 4x^2 + 11x - 3$",
            r"Pour $x = 1$, les deux formes valent $12$.",
            r"$(4x - 1)(x + 3) = 4x^2 + 13x - 3$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les quatre produits** : $4x \times x = 4x^2$ ; $4x \times 3 = 12x$ ; $-1 \times x = -x$ ; $-1 \times 3 = -3$ (vrai) (figure).
2. **Réduire** : $12x - x = 11x$, donc $4x^2 + 11x - 3$ (vrai) ; $13x$ vient d'une erreur de signe et $4x^2 - 3$ oublie deux produits (faux).
3. **Contrôler** : pour $x = 1$ : $3 \times 4 = 12$ et $4 + 11 - 3 = 12$ (vrai).

::: resultat
Vraies : les quatre produits sont $4x^2$, $12x$, $-x$ et $-3$ ; $(4x - 1)(x + 3) = 4x^2 + 11x - 3$ ; pour $x = 1$, les deux formes valent $12$.
:::

::: attention Erreur fréquente
Écrire $12x + x = 13x$ : le produit $-1 \times x$ vaut $-x$, il se retranche.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : factorisation et identités remarquables
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un facteur commun",
        "partie": _P[2],
        "enonce": r"Quelle est une factorisation de $15x^2 + 10x$ ?",
        "choix": [r"$5x(3x + 2)$", r"$5x(3x + 10)$", r"$15x(x + 10)$", r"$5x(3x^2 + 2x)$"],
        "bonne": 0,
        "explication": r"""1. **Repérer le facteur commun** : $15x^2 = 5x \times 3x$ et $10x = 5x \times 2$ (figure).
2. **Factoriser** : $15x^2 + 10x = 5x(3x + 2)$.
3. **Contrôler en redéveloppant** : $5x \times 3x + 5x \times 2 = 15x^2 + 10x$ ; les autres choix redonnent $15x^2 + 50x$, $15x^2 + 150x$ et $15x^3 + 10x^2$.

::: resultat
$15x^2 + 10x = 5x(3x + 2)$.
:::

::: attention Erreur fréquente
Recopier le terme entier dans la parenthèse ($3x + 10$) : on écrit ce qui reste de chaque terme une fois $5x$ retiré.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le carré d'une différence",
        "partie": _P[3],
        "enonce": r"Pour tout nombre $x$ : $(x - 10)^2 = x^2 - 100$.",
        "reponse": False,
        "explication": r"""1. **L'identité** : $(a - b)^2 = a^2 - 2ab + b^2$, donc $(x - 10)^2 = x^2 - 20x + 100$ (figure).
2. **Un contre-exemple** : pour $x = 0$ : $(0 - 10)^2 = 100$, alors que $0^2 - 100 = -100$.
3. **Conclure** : l'égalité est fausse ; un seul contre-exemple suffit.

::: resultat
Faux : $(x - 10)^2 = x^2 - 20x + 100$.
:::

::: attention Erreur fréquente
Élever chaque terme au carré : $(a - b)^2 \neq a^2 - b^2$ ; il manque le double produit $-20x$, et le dernier terme est $+100$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une parenthèse en facteur",
        "partie": _P[2],
        "enonce": r"On factorise $E = (x + 4)(2x - 1) - (x + 4)(x - 6)$ sous la forme $(x + 4)(x + b)$. Quelle est la valeur de $b$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["-7", "-5", "7"],
        "unite": "",
        "placeholder": "valeur de b",
        "explication": r"""1. **Le facteur commun** : la parenthèse $(x + 4)$ apparaît dans les deux termes (figure).
2. **Écrire ce qui reste** : $E = (x + 4)\big[(2x - 1) - (x - 6)\big]$.
3. **Réduire le crochet** : $2x - 1 - x + 6 = x + 5$, donc $E = (x + 4)(x + 5)$ et $b = 5$.

::: resultat
$E = (x + 4)(x + 5)$ : $b = 5$.
:::

::: attention Erreur fréquente
Oublier que le « $-$ » change les signes de $(x - 6)$ : $-(x - 6) = -x + 6$ ; sinon on trouve $x - 7$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une différence de deux carrés",
        "partie": _P[3],
        "enonce": r"Ranger dans l'ordre les étapes de la factorisation de $49x^2 - 36$.",
        "etapes": [
            r"$49x^2 = (7x)^2$ et $36 = 6^2$.",
            r"$49x^2 - 36$ est donc une différence de deux carrés : $(7x)^2 - 6^2$.",
            r"On applique $a^2 - b^2 = (a - b)(a + b)$ avec $a = 7x$ et $b = 6$.",
            r"$49x^2 - 36 = (7x - 6)(7x + 6)$.",
            r"Contrôle : $(7x - 6)(7x + 6) = 49x^2 + 42x - 42x - 36 = 49x^2 - 36$.",
        ],
        "explication": r"""1. **Écrire deux carrés** : $49x^2 = (7x)^2$ et $36 = 6^2$ (figure).
2. **Appliquer l'identité** : $a^2 - b^2 = (a - b)(a + b)$ avec $a = 7x$ et $b = 6$ : $(7x - 6)(7x + 6)$.
3. **Contrôler** : $(7x - 6)(7x + 6) = 49x^2 + 42x - 42x - 36 = 49x^2 - 36$.

::: resultat
Deux carrés → différence de deux carrés → identité → $(7x - 6)(7x + 6)$ → contrôle.
:::

::: attention Erreur fréquente
Écrire $(49x - 36)(49x + 36)$ ou $(7x - 6)^2$ : on prend les nombres $a$ et $b$ dont les carrés sont $49x^2$ et $36$, puis le produit de $a - b$ par $a + b$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les trois identités",
        "partie": _P[3],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$(4x - 3)^2 = 16x^2 - 9$ pour tout $x$",
            r"$(4x - 3)^2 = 16x^2 - 24x + 9$ pour tout $x$",
            r"$(x + 11)^2 = x^2 + 22x + 121$ pour tout $x$",
            r"$(x + 12)(x - 12) = x^2 - 24x - 144$ pour tout $x$",
            r"$51^2 = (50 + 1)^2 = 2\,601$",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **$(a - b)^2$** : $(4x - 3)^2 = (4x)^2 - 2 \times 4x \times 3 + 3^2 = 16x^2 - 24x + 9$ (vrai) ; $16x^2 - 9$ oublie le double produit (faux) (figure).
2. **$(a + b)^2$ et $(a + b)(a - b)$** : $(x + 11)^2 = x^2 + 22x + 121$ (vrai) ; $(x + 12)(x - 12) = x^2 - 144$, sans terme en $x$ (faux).
3. **Calcul astucieux** : $51^2 = 50^2 + 2 \times 50 \times 1 + 1^2 = 2\,500 + 100 + 1 = 2\,601$ (vrai).

::: resultat
Vraies : $(4x - 3)^2 = 16x^2 - 24x + 9$ ; $(x + 11)^2 = x^2 + 22x + 121$ ; $51^2 = 2\,601$.
:::

::: attention Erreur fréquente
Oublier d'élever le coefficient au carré : $(4x)^2 = 16x^2$, et non $4x^2$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : démontrer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un programme surprenant",
        "partie": _P[4],
        "enonce": r"Programme : choisir un nombre ; le multiplier par $4$ ; ajouter $6$ ; diviser le résultat par $2$ ; soustraire le double du nombre de départ. Quel résultat obtient-on, quel que soit le nombre choisi ?",
        "choix": [r"$3$", r"$6$", r"$2x + 3$", r"$x + 3$"],
        "bonne": 0,
        "explication": r"""1. **Nommer et traduire** : avec $x$ : $4x$, puis $4x + 6$, puis $(4x + 6) \div 2 = 2x + 3$ (figure).
2. **Soustraire le double** : $2x + 3 - 2x = 3$.
3. **Conclure** : le résultat vaut $3$ pour tout nombre ; avec $10$ : $40$, $46$, $23$, puis $23 - 20 = 3$.

::: resultat
On obtient toujours $3$.
:::

::: attention Erreur fréquente
Diviser seulement $4x$ par $2$ (on obtient $2x + 6$, puis $6$) : on divise toute la somme, $(4x + 6) \div 2 = 2x + 3$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux carrés consécutifs",
        "partie": _P[4],
        "enonce": r"Pour tout nombre entier $n$, la différence $(n + 1)^2 - n^2$ est un nombre impair.",
        "reponse": True,
        "explication": r"""1. **Développer** : $(n + 1)^2 = n^2 + 2n + 1$ (figure).
2. **Réduire** : $(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1$.
3. **Conclure** : $2n + 1$ est l'écriture d'un nombre impair ; l'affirmation est vraie (par exemple $8^2 - 7^2 = 15$).

::: resultat
Vrai : $(n + 1)^2 - n^2 = 2n + 1$, toujours impair.
:::

::: attention Erreur fréquente
Écrire $(n + 1)^2 - n^2 = 1$ en oubliant le double produit $2n$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une différence qui se simplifie",
        "partie": _P[4],
        "enonce": r"Pour tout nombre $n$ : $(n + 4)^2 - (n - 4)^2 = kn$. Quelle est la valeur du nombre $k$ ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16"],
        "refusees": ["0", "8", "32"],
        "unite": "",
        "placeholder": "valeur de k",
        "explication": r"""1. **Développer chaque carré** : $(n + 4)^2 = n^2 + 8n + 16$ et $(n - 4)^2 = n^2 - 8n + 16$ (figure).
2. **Soustraire en changeant les signes** : $n^2 + 8n + 16 - n^2 + 8n - 16 = 16n$.
3. **Contrôler avec $n = 1$** : $5^2 - (-3)^2 = 25 - 9 = 16$ et $16 \times 1 = 16$.

::: resultat
$(n + 4)^2 - (n - 4)^2 = 16n$ : $k = 16$.
:::

::: attention Erreur fréquente
Oublier les parenthèses en soustrayant $(n - 4)^2$ : $-(n^2 - 8n + 16) = -n^2 + 8n - 16$ ; sinon les termes en $n$ s'annulent et l'on trouve $0$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un produit qui devient un carré",
        "partie": _P[4],
        "enonce": r"On veut démontrer que le produit de deux entiers qui diffèrent de $2$, augmenté de $1$, est toujours un carré. Ranger dans l'ordre les étapes de la démonstration.",
        "etapes": [
            r"On note $n$ le plus petit des deux entiers ; l'autre est $n + 2$.",
            r"On traduit l'énoncé : $n(n + 2) + 1$.",
            r"On développe : $n(n + 2) + 1 = n^2 + 2n + 1$.",
            r"On reconnaît une identité : $n^2 + 2n + 1 = (n + 1)^2$.",
            r"Conclusion : le résultat est le carré de l'entier $n + 1$.",
        ],
        "explication": r"""1. **Nommer** : les deux entiers sont $n$ et $n + 2$ (figure).
2. **Traduire et développer** : $n(n + 2) + 1 = n^2 + 2n + 1$.
3. **Factoriser avec une identité** : $n^2 + 2 \times n \times 1 + 1^2 = (n + 1)^2$ ; par exemple $5 \times 7 + 1 = 36 = 6^2$.

::: resultat
Nommer → traduire → développer → reconnaître $(n + 1)^2$ → conclure.
:::

::: attention Erreur fréquente
Vérifier que $5 \times 7 + 1 = 36$ et s'arrêter là : un exemple ne démontre pas la propriété pour tous les entiers.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Prouver ou réfuter",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"L'égalité $(x + 1)^2 = x^2 + 1$ est fausse : pour $x = 1$, on obtient $4$ d'un côté et $2$ de l'autre.",
            r"Vérifier une propriété sur dix exemples suffit à la démontrer.",
            r"Pour tout entier $n$, le nombre $n + n + 1$ est pair.",
            r"$3a + 3b + 3c = 3(a + b + c)$ : la somme de trois multiples de $3$ est un multiple de $3$.",
            r"Un nombre impair s'écrit $n + 1$, avec $n$ entier.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Un contre-exemple suffit** : avec $x = 1$, $(1 + 1)^2 = 4$ et $1^2 + 1 = 2$ : l'égalité est fausse (vrai) ; dix exemples ne prouvent rien (faux) (figure).
2. **Les écritures des entiers** : $n + n + 1 = 2n + 1$ est impair (faux) ; $n + 1$ est pair quand $n$ est impair, un impair s'écrit $2n + 1$ (faux).
3. **Une vraie démonstration** : trois multiples de $3$ s'écrivent $3a$, $3b$ et $3c$ (avec $a$, $b$, $c$ entiers) ; $3a + 3b + 3c = 3(a + b + c)$, et $a + b + c$ est entier (vrai).

::: resultat
Vraies : un contre-exemple prouve que $(x + 1)^2 = x^2 + 1$ est fausse ; $3a + 3b + 3c = 3(a + b + c)$, donc la somme de trois multiples de $3$ est un multiple de $3$.
:::

::: attention Erreur fréquente
Confondre « vérifier » et « démontrer » : des exemples font deviner une propriété, seul le calcul avec une lettre la prouve pour tous les nombres.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Expressions et développement",
        "intro": "Calculer la valeur d'une expression, réduire, puis développer avec la simple et la double distributivité.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Factorisation et identités remarquables",
        "intro": "Factoriser avec un facteur commun ou avec a² − b², développer les carrés et calculer astucieusement.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Démontrer avec le calcul littéral",
        "intro": "Traduire un programme ou une propriété avec une lettre, transformer l'expression et conclure pour tous les nombres.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
