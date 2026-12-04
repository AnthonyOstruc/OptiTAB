# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Équations » (3e, notion 237).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (solution, premier degré), _P[2:3] (produit nul, x² = a),
_P[3:5] (mise en équation, lecture graphique).
Données différentes du cours, des exercices et de la fiche : 3x + 7 = 5x − 9 ; 7 − 2x = 15 ; 4(x − 3) = x + 9 ;
x − 9 = −3, −4x = 10, 3x + 4 = x, x/6 = 7 ; 7x − 4 = 3x + 8 ; (3x − 12)(x + 5) = 0 ; x² = −25 ; 4x² = 100 ;
9x² − 16 = 0 ; x² = 30, x² = 0, x² = 9x, (x − 1)(x + 6) = 0, x(x − 7) = 8 ; corde de 50 m ; trois entiers
consécutifs de somme 75 ; entrées du zoo (43 €) ; droites y = 2x + 1 et y = −x + 7 ; f(x) = (x − 1)(x − 5)
et g(x) = 2x − 7.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_237", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 237,
    "titre": "Équations",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solutions et premier degré
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trouver la solution",
        "partie": _P[0],
        "enonce": r"Quel nombre est solution de l'équation $3x + 7 = 5x - 9$ ?",
        "choix": [r"$8$", r"$-8$", r"$1$", r"$16$"],
        "bonne": 0,
        "explication": r"""1. **Tester $8$ dans chaque membre** : à gauche $3 \times 8 + 7 = 31$ ; à droite $5 \times 8 - 9 = 31$ (figure).
2. **Comparer** : les deux membres sont égaux, donc $8$ est solution.
3. **Confirmer par le calcul** : $3x + 7 = 5x - 9$ donne $7 + 9 = 5x - 3x$, soit $16 = 2x$, donc $x = 8$.

::: resultat
La solution de $3x + 7 = 5x - 9$ est $8$.
:::

::: attention Erreur fréquente
S'arrêter à $2x = 16$ et répondre $16$ : il reste à diviser par $2$. Et pour tester un nombre, on calcule les deux membres séparément.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un coefficient négatif",
        "partie": _P[1],
        "enonce": r"L'équation $7 - 2x = 15$ a pour solution $-4$.",
        "reponse": True,
        "explication": r"""1. **Retrancher $7$ aux deux membres** : $-2x = 15 - 7 = 8$ (figure).
2. **Diviser les deux membres par $-2$** : $x = \dfrac{8}{-2} = -4$.
3. **Vérifier** : $7 - 2 \times (-4) = 7 + 8 = 15$ ; l'affirmation est vraie.

::: resultat
Vrai : la solution de $7 - 2x = 15$ est $-4$.
:::

::: attention Erreur fréquente
Diviser par $2$ au lieu de $-2$ et trouver $4$ : on divise par le coefficient de $x$ avec son signe.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une équation avec des parenthèses",
        "partie": _P[1],
        "enonce": r"Résoudre l'équation $4(x - 3) = x + 9$. Quelle est sa solution ?",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["4", "-1", "21"],
        "unite": "",
        "placeholder": "solution",
        "explication": r"""1. **Développer** : $4(x - 3) = 4x - 12$, donc l'équation devient $4x - 12 = x + 9$ (figure).
2. **Regrouper** : on retranche $x$ et on ajoute $12$ aux deux membres : $3x = 21$, puis $x = \dfrac{21}{3} = 7$.
3. **Vérifier** : $4 \times (7 - 3) = 16$ et $7 + 9 = 16$.

::: resultat
La solution de $4(x - 3) = x + 9$ est $7$.
:::

::: attention Erreur fréquente
Ne multiplier que $x$ par $4$ ($4x - 3$, on trouve $4$) : le facteur $4$ multiplie chaque terme de la parenthèse.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une équation, une solution",
        "partie": _P[1],
        "enonce": r"Associer chaque équation à sa solution.",
        "gauche": [r"$x - 9 = -3$", r"$-4x = 10$", r"$3x + 4 = x$", r"$\dfrac{x}{6} = 7$"],
        "droite": [r"$6$", r"$-\dfrac{5}{2}$", r"$-2$", r"$42$"],
        "explication": r"""1. **Opération inverse d'une addition ou d'une soustraction** : $x - 9 = -3$ donne $x = -3 + 9 = 6$ (figure).
2. **Opération inverse d'une multiplication ou d'une division** : $-4x = 10$ donne $x = \dfrac{10}{-4} = -\dfrac{5}{2}$ ; $\dfrac{x}{6} = 7$ donne $x = 7 \times 6 = 42$.
3. **L'inconnue dans les deux membres** : $3x + 4 = x$ donne $2x = -4$, donc $x = -2$.

::: resultat
$x - 9 = -3$ : $6$ ; $-4x = 10$ : $-\dfrac{5}{2}$ ; $3x + 4 = x$ : $-2$ ; $\dfrac{x}{6} = 7$ : $42$.
:::

::: attention Erreur fréquente
Diviser par $6$ dans $\dfrac{x}{6} = 7$ : pour annuler une division par $6$, on multiplie par $6$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les étapes d'une résolution",
        "partie": _P[0],
        "enonce": r"On étudie l'équation $7x - 4 = 3x + 8$. Cocher les affirmations vraies.",
        "choix": [
            r"$3$ est solution de l'équation.",
            r"$0$ est solution de l'équation.",
            r"En retranchant $3x$ aux deux membres, on obtient $4x - 4 = 8$.",
            r"L'équation équivaut à $10x = 4$.",
            r"L'équation a une seule solution.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Tester** : pour $3$, $7 \times 3 - 4 = 17$ et $3 \times 3 + 8 = 17$ (vrai) ; pour $0$, on obtient $-4$ et $8$ (faux) (figure).
2. **Résoudre** : en retranchant $3x$, on obtient $4x - 4 = 8$ (vrai) ; puis $4x = 12$ et $x = 3$. L'équation $10x = 4$ vient d'un $3x$ ajouté au lieu d'être retranché, et d'un mauvais signe pour le $4$ (faux).
3. **Conclure** : après les étapes, il reste $4x = 12$, qui n'a qu'une solution (vrai).

::: resultat
Vraies : $3$ est solution de l'équation ; en retranchant $3x$ aux deux membres, on obtient $4x - 4 = 8$ ; l'équation a une seule solution.
:::

::: attention Erreur fréquente
Faire passer un terme d'un membre à l'autre sans changer son signe : on retranche $3x$ aux deux membres, et on ajoute $4$ aux deux membres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : produit nul et x² = a
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une équation produit nul",
        "partie": _P[2],
        "enonce": r"Quelles sont les solutions de l'équation $(3x - 12)(x + 5) = 0$ ?",
        "choix": [r"$4$ et $-5$", r"$-4$ et $5$", r"$12$ et $-5$", r"$4$ seulement"],
        "bonne": 0,
        "explication": r"""1. **La règle** : un produit est nul si et seulement si l'un au moins de ses facteurs est nul (figure).
2. **Résoudre chaque facteur** : $3x - 12 = 0$ donne $3x = 12$, donc $x = 4$ ; $x + 5 = 0$ donne $x = -5$.
3. **Conclure** : l'équation a deux solutions, $4$ et $-5$.

::: resultat
Les solutions de $(3x - 12)(x + 5) = 0$ sont $4$ et $-5$.
:::

::: attention Erreur fréquente
Lire les nombres « tels quels » dans les parenthèses ($12$ ou $5$) : on résout chaque facteur égal à $0$, ce qui change le signe et impose de diviser.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un carré égal à un nombre négatif",
        "partie": _P[2],
        "enonce": r"L'équation $x^2 = -25$ a deux solutions : $5$ et $-5$.",
        "reponse": False,
        "explication": r"""1. **Le signe d'un carré** : pour tout nombre $x$, $x^2 \geq 0$ ; un carré n'est jamais négatif (figure).
2. **Tester** : $5^2 = 25$ et $(-5)^2 = 25$ : ni l'un ni l'autre ne donne $-25$.
3. **Conclure** : l'équation $x^2 = -25$ n'a aucune solution ; l'affirmation est fausse.

::: resultat
Faux : $x^2 = -25$ n'a aucune solution, car un carré est toujours positif ou nul.
:::

::: attention Erreur fréquente
Confondre avec $x^2 = 25$, qui a bien deux solutions $5$ et $-5$ : il faut regarder le signe du nombre $a$ dans $x^2 = a$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Isoler le carré",
        "partie": _P[2],
        "enonce": r"L'équation $4x^2 = 100$ a deux solutions. Quelle est la solution positive ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["25", "10", "50"],
        "unite": "",
        "placeholder": "solution positive",
        "explication": r"""1. **Isoler $x^2$** : on divise les deux membres par $4$ : $x^2 = \dfrac{100}{4} = 25$ (figure).
2. **Appliquer la règle** : $25 > 0$, donc $x = \sqrt{25} = 5$ ou $x = -\sqrt{25} = -5$.
3. **Choisir et vérifier** : la solution positive est $5$ ; $4 \times 5^2 = 4 \times 25 = 100$.

::: resultat
La solution positive de $4x^2 = 100$ est $5$ (l'autre solution est $-5$).
:::

::: attention Erreur fréquente
Prendre la racine carrée de $100$ sans isoler $x^2$ (on trouve $10$), ou oublier la racine (on répond $25$) : d'abord $x^2 = 25$, puis $x = \pm 5$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Factoriser pour résoudre",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de la résolution de l'équation $9x^2 - 16 = 0$.",
        "etapes": [
            r"On reconnaît une différence de deux carrés : $9x^2 - 16 = (3x)^2 - 4^2$.",
            r"On factorise : l'équation devient $(3x - 4)(3x + 4) = 0$.",
            r"Un produit est nul si l'un de ses facteurs est nul : $3x - 4 = 0$ ou $3x + 4 = 0$.",
            r"On obtient $x = \dfrac{4}{3}$ ou $x = -\dfrac{4}{3}$.",
            r"Contrôle : $9 \times \left(\dfrac{4}{3}\right)^2 = 9 \times \dfrac{16}{9} = 16$, donc $9x^2 - 16 = 0$.",
        ],
        "explication": r"""1. **Factoriser** : $9x^2 - 16 = (3x)^2 - 4^2 = (3x - 4)(3x + 4)$ (figure).
2. **Produit nul** : $3x - 4 = 0$ donne $x = \dfrac{4}{3}$ ; $3x + 4 = 0$ donne $x = -\dfrac{4}{3}$.
3. **Contrôler** : $9 \times \dfrac{16}{9} - 16 = 0$, pour $\dfrac{4}{3}$ comme pour $-\dfrac{4}{3}$.

::: resultat
Différence de deux carrés → factorisation → produit nul → $x = \dfrac{4}{3}$ ou $x = -\dfrac{4}{3}$ → contrôle.
:::

::: attention Erreur fréquente
Écrire $(9x - 16)(9x + 16)$ : $9x^2$ est le carré de $3x$ et $16$ celui de $4$ ; on factorise avec $3x$ et $4$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir la bonne méthode",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Les solutions de $x^2 = 30$ sont $\sqrt{30}$ et $-\sqrt{30}$.",
            r"L'équation $x^2 = 0$ a deux solutions.",
            r"Pour résoudre $x^2 = 9x$, on peut diviser les deux membres par $x$.",
            r"Les équations $(x - 1)(x + 6) = 0$ et $x^2 + 5x - 6 = 0$ ont les mêmes solutions.",
            r"L'équation $x(x - 7) = 8$ donne $x = 8$ ou $x - 7 = 8$.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Équations $x^2 = a$** : $30 > 0$, donc $x = \sqrt{30}$ ou $x = -\sqrt{30}$ (vrai) ; $x^2 = 0$ n'a qu'une solution, $0$ (faux) (figure).
2. **Ne pas diviser par $x$** : $x^2 = 9x$ s'écrit $x(x - 9) = 0$, donc $x = 0$ ou $x = 9$ ; diviser par $x$ ferait perdre la solution $0$ (faux).
3. **Produit nul seulement avec $0$** : $(x - 1)(x + 6) = x^2 + 6x - x - 6 = x^2 + 5x - 6$, même équation (vrai) ; dans $x(x - 7) = 8$, le second membre n'est pas $0$ : $x = 15$ donnerait $15 \times 8 = 120$ (faux).

::: resultat
Vraies : les solutions de $x^2 = 30$ sont $\sqrt{30}$ et $-\sqrt{30}$ ; les équations $(x - 1)(x + 6) = 0$ et $x^2 + 5x - 6 = 0$ ont les mêmes solutions.
:::

::: attention Erreur fréquente
Appliquer la règle du produit nul quand le second membre vaut $8$ : on ramène d'abord tout dans un membre pour obtenir « produit $= 0$ ».
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mise en équation et lecture graphique
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire un énoncé",
        "partie": _P[3],
        "enonce": r"Une corde de $50$ m est coupée en deux morceaux. Le plus long mesure $8$ m de plus que le double du plus court. On note $x$ la longueur du plus court, en mètres. Quelle équation traduit l'énoncé ?",
        "choix": [r"$x + (2x + 8) = 50$", r"$2x + 8 = 50$", r"$x + 2(x + 8) = 50$", r"$x(2x + 8) = 50$"],
        "bonne": 0,
        "explication": r"""1. **Exprimer chaque morceau** : le plus court mesure $x$ ; le plus long, le double plus $8$, mesure $2x + 8$ (figure).
2. **Traduire** : les deux morceaux bout à bout font la corde : $x + (2x + 8) = 50$.
3. **Résoudre et contrôler** : $3x + 8 = 50$, $3x = 42$, $x = 14$ ; les morceaux mesurent $14$ m et $36$ m, et $14 + 36 = 50$.

::: resultat
L'équation est $x + (2x + 8) = 50$ : les morceaux mesurent $14$ m et $36$ m.
:::

::: attention Erreur fréquente
Oublier le morceau le plus court ($2x + 8 = 50$) ou écrire $2(x + 8)$ : « le double plus $8$ » se traduit par $2x + 8$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Trois entiers consécutifs",
        "partie": _P[3],
        "enonce": r"La somme de trois entiers consécutifs est $75$. Affirmation : « Le plus petit de ces trois entiers est $24$. »",
        "reponse": True,
        "explication": r"""1. **Choisir l'inconnue** : on note $n$ le plus petit ; les deux suivants sont $n + 1$ et $n + 2$ (figure).
2. **Mettre en équation et résoudre** : $n + (n + 1) + (n + 2) = 75$, soit $3n + 3 = 75$, donc $3n = 72$ et $n = 24$.
3. **Vérifier** : $24 + 25 + 26 = 75$ ; l'affirmation est vraie.

::: resultat
Vrai : les trois entiers sont $24$, $25$ et $26$.
:::

::: attention Erreur fréquente
Diviser $75$ par $3$ et répondre $25$ : $25$ est l'entier du milieu, pas le plus petit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le prix d'une entrée",
        "partie": _P[3],
        "enonce": r"Au zoo, l'entrée adulte coûte $4$ € de plus que l'entrée enfant. Une famille de $2$ adultes et $3$ enfants paie $43$ €. Quel est le prix d'une entrée enfant, en euros ?",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7"],
        "refusees": ["11", "8,6", "7,8"],
        "unite": "€",
        "placeholder": "prix",
        "explication": r"""1. **Choisir l'inconnue** : $x$ est le prix d'une entrée enfant ; une entrée adulte coûte $x + 4$ (figure).
2. **Mettre en équation et résoudre** : $2(x + 4) + 3x = 43$, soit $5x + 8 = 43$, donc $5x = 35$ et $x = 7$.
3. **Vérifier** : une entrée adulte coûte $11$ € ; $2 \times 11 + 3 \times 7 = 22 + 21 = 43$.

::: resultat
Une entrée enfant coûte $7$ € (et une entrée adulte $11$ €).
:::

::: attention Erreur fréquente
Écrire $2x + 4$ au lieu de $2(x + 4)$ : chacun des deux adultes paie $4$ € de plus, soit $8$ € de plus en tout.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre graphiquement",
        "partie": _P[4],
        "enonce": r"On veut résoudre l'équation $2x + 1 = -x + 7$ par lecture graphique, puis contrôler par le calcul. Ranger les étapes dans l'ordre.",
        "etapes": [
            r"On trace les droites d'équations $y = 2x + 1$ et $y = -x + 7$ dans un même repère.",
            r"On repère le point d'intersection des deux droites.",
            r"On lit l'abscisse de ce point : $x = 2$.",
            r"On contrôle par le calcul : $2 \times 2 + 1 = 5$ et $-2 + 7 = 5$.",
            r"On conclut : la solution de l'équation est $2$.",
        ],
        "explication": r"""1. **Tracer** : chaque membre de l'équation devient une droite, $y = 2x + 1$ et $y = -x + 7$ (figure).
2. **Lire** : les deux membres sont égaux au point d'intersection ; on lit son abscisse, $x = 2$.
3. **Contrôler puis conclure** : $2 \times 2 + 1 = 5$ et $-2 + 7 = 5$ ; la solution est $2$.

::: resultat
Tracer les deux droites → repérer l'intersection → lire l'abscisse $2$ → contrôler → conclure.
:::

::: attention Erreur fréquente
Donner l'ordonnée $5$ du point d'intersection : la solution d'une équation est une valeur de $x$, donc une abscisse.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire les solutions sur un graphique",
        "partie": _P[4],
        "enonce": r"Le graphique représente la fonction $f$ définie par $f(x) = (x - 1)(x - 5)$ (la parabole) et la fonction $g$ définie par $g(x) = 2x - 7$ (la droite). Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"Les solutions de $f(x) = 0$ sont $1$ et $5$.",
            r"Les solutions de $f(x) = g(x)$ sont $-3$ et $5$.",
            r"Les solutions de $f(x) = g(x)$ sont $2$ et $6$.",
            r"L'équation $f(x) = -4$ a deux solutions.",
            r"L'équation $f(x) = -5$ n'a aucune solution.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **$f(x) = 0$** : la parabole coupe l'axe des abscisses en $1$ et en $5$ (vrai) ; le calcul le confirme : $(x - 1)(x - 5) = 0$ donne $x = 1$ ou $x = 5$ (figure).
2. **$f(x) = g(x)$** : la parabole et la droite se coupent aux points $(2\,;\,-3)$ et $(6\,;\,5)$ ; les solutions sont les abscisses $2$ et $6$ (vrai), et non les ordonnées $-3$ et $5$ (faux). Contrôle : $f(2) = 1 \times (-3) = -3$ et $g(2) = 4 - 7 = -3$.
3. **$f(x) = k$** : la droite horizontale $y = -4$ ne touche la parabole qu'en son sommet $(3\,;\,-4)$, une seule solution (faux) ; la droite $y = -5$ passe sous la parabole, aucune solution (vrai).

::: resultat
Vraies : les solutions de $f(x) = 0$ sont $1$ et $5$ ; les solutions de $f(x) = g(x)$ sont $2$ et $6$ ; l'équation $f(x) = -5$ n'a aucune solution.
:::

::: attention Erreur fréquente
Lire les ordonnées des points d'intersection au lieu de leurs abscisses : les solutions sont des valeurs de $x$, lues sur l'axe horizontal.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solutions et équations du premier degré",
        "intro": "Tester si un nombre est solution, puis résoudre une équation du premier degré avec les règles de la balance.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Produit nul et équations x² = a",
        "intro": "Résoudre une équation produit nul, une équation x² = a, et factoriser pour se ramener à un produit nul.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Mise en équation et lecture graphique",
        "intro": "Traduire un problème par une équation, la résoudre et conclure, puis lire des solutions sur un graphique.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
