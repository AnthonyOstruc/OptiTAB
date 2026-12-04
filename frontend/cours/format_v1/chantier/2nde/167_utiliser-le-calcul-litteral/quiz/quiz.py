# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Utiliser le calcul littéral » (mathématiques Seconde, notion 167).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (calculs pas à pas, tableaux de contrôle, parabole et ses trois formes, droite des
solutions, trapèze, tableau de signes). Vérifications : verif_quiz.py (sympy). Parties = sections I à VII du cours
(cours_213.txt) ; 7 parties → quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche : 7⁴ × 7⁻⁹ / 7⁻⁶, (4 × 10⁻³)(5 × 10⁷), √98 − √32,
√((−6)²), √(25/49), 6/√3, √6 × √24, égalités piégées, 3/x − 1/(x − 2), (3/4)/(9/8), (3x − 2)² − (x + 4)(x − 4),
(3x − 1)² − 16, f(x) = (x + 2)² − 9, 4x² = 9, −4x ≤ 12, trapèze, (x − 1)(x + 4), réflexes ; épreuve : un bassin
carré entouré d'une allée de 3 m.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_167", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 167,
    "titre": "Utiliser le calcul littéral",
    "parties": [
        "Puissances entières relatives",
        "Racines carrées",
        "Fractions et expressions fractionnaires",
        "Développer, factoriser, choisir la forme",
        "Équations",
        "Inéquations, signe et comparaison",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : puissances et racines carrées
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Simplifier un quotient de puissances",
        "partie": _P[0],
        "enonce": r"Quelle est l'écriture simplifiée de $\dfrac{7^{4} \times 7^{-9}}{7^{-6}}$ ?",
        "choix": [r"$7$", r"$7^{-11}$", r"$7^{19}$", r"$7^{216}$"],
        "bonne": 0,
        "explication": r"""1. **Produit** : on additionne les exposants : $7^{4} \times 7^{-9} = 7^{4 + (-9)} = 7^{-5}$.
2. **Quotient** : on soustrait l'exposant du dénominateur : $\dfrac{7^{-5}}{7^{-6}} = 7^{-5 - (-6)} = 7^{1}$ (figure).
3. **Résultat** : $7^{1} = 7$.

::: resultat
$\dfrac{7^{4} \times 7^{-9}}{7^{-6}} = 7$.
:::

::: attention Erreur fréquente
Mal gérer le signe en soustrayant un exposant négatif : $-5 - (-6) = -5 + 6 = 1$, et non $-11$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un produit en écriture scientifique",
        "partie": _P[0],
        "enonce": r"$(4 \times 10^{-3}) \times (5 \times 10^{7}) = 2 \times 10^{5}$.",
        "reponse": True,
        "explication": r"""1. **Regrouper** : $(4 \times 5) \times (10^{-3} \times 10^{7}) = 20 \times 10^{4}$.
2. **Écriture scientifique** : $20 = 2 \times 10^{1}$, donc $20 \times 10^{4} = 2 \times 10^{1 + 4} = 2 \times 10^{5}$ (figure).
3. **Contrôle** : $0{,}004 \times 50\,000\,000 = 200\,000 = 2 \times 10^{5}$.

::: resultat
Vrai : le produit vaut $2 \times 10^{5}$.
:::

::: attention Erreur fréquente
S'arrêter à $20 \times 10^{4}$ : c'est juste, mais ce n'est pas une écriture scientifique, car $20$ n'est pas compris entre $1$ et $10$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Réduire une différence de racines",
        "partie": _P[1],
        "enonce": r"On écrit $\sqrt{98} - \sqrt{32}$ sous la forme $a\sqrt{2}$, avec $a$ entier. Quelle est la valeur de $a$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["11", "66", "7", "4"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de a",
        "explication": r"""1. **Faire apparaître un carré** : $98 = 49 \times 2$, donc $\sqrt{98} = \sqrt{49} \times \sqrt{2} = 7\sqrt{2}$.
2. **De même** : $32 = 16 \times 2$, donc $\sqrt{32} = 4\sqrt{2}$ (figure).
3. **Réduire** : $7\sqrt{2} - 4\sqrt{2} = 3\sqrt{2}$.

::: resultat
$\sqrt{98} - \sqrt{32} = 3\sqrt{2}$ : $a = 3$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{98} - \sqrt{32} = \sqrt{66}$ : la racine d'une différence n'est pas la différence des racines ; $\sqrt{66} \approx 8{,}1$ alors que $3\sqrt{2} \approx 4{,}2$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer avec des racines",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à sa valeur.",
        "gauche": [r"$\sqrt{(-6)^{2}}$", r"$\sqrt{\dfrac{25}{49}}$", r"$\dfrac{6}{\sqrt{3}}$", r"$\sqrt{6} \times \sqrt{24}$"],
        "droite": [r"$6$", r"$\dfrac{5}{7}$", r"$2\sqrt{3}$", r"$12$"],
        "explication": r"""1. **Racine d'un carré** : $\sqrt{(-6)^{2}} = \sqrt{36} = 6 = |-6|$ : une racine carrée est toujours positive.
2. **Quotient** : $\sqrt{\dfrac{25}{49}} = \dfrac{\sqrt{25}}{\sqrt{49}} = \dfrac{5}{7}$.
3. **Dénominateur sans racine** : $\dfrac{6}{\sqrt{3}} = \dfrac{6\sqrt{3}}{\sqrt{3} \times \sqrt{3}} = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}$ (figure).
4. **Produit** : $\sqrt{6} \times \sqrt{24} = \sqrt{144} = 12$.

::: resultat
$6$ ; $\dfrac{5}{7}$ ; $2\sqrt{3}$ ; $12$.
:::

::: attention Erreur fréquente
Répondre $-6$ pour $\sqrt{(-6)^{2}}$ : $\sqrt{a^{2}} = |a|$, jamais un nombre négatif.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des égalités piégées",
        "partie": _P[0],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$2^{10} \times 5^{10} = 10^{10}$",
            r"$2^{3} + 2^{3} = 2^{4}$",
            r"$\sqrt{36 + 64} = 14$",
            r"$(5x)^{2} = 5x^{2}$ pour tout réel $x$",
            r"$\dfrac{2}{\sqrt{2}} = \sqrt{2}$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Puissance d'un produit** : $2^{10} \times 5^{10} = (2 \times 5)^{10} = 10^{10}$ : vrai.
2. **Somme de deux puissances égales** : $2^{3} + 2^{3} = 2 \times 2^{3} = 2^{4}$ : vrai, car on ajoute deux fois **le même** nombre (figure).
3. **Racine d'une somme** : $\sqrt{36 + 64} = \sqrt{100} = 10$, et non $6 + 8 = 14$ : faux.
4. **Carré d'un produit** : $(5x)^{2} = 25x^{2}$ : faux dès que $x \neq 0$.
5. **Quotient** : $\dfrac{2}{\sqrt{2}} = \dfrac{\sqrt{2} \times \sqrt{2}}{\sqrt{2}} = \sqrt{2}$ : vrai.

::: resultat
Vraies : $2^{10} \times 5^{10} = 10^{10}$, $2^{3} + 2^{3} = 2^{4}$ et $\dfrac{2}{\sqrt{2}} = \sqrt{2}$.
:::

::: attention Erreur fréquente
Appliquer les règles des puissances à une somme : $2^{3} + 2^{3} = 2^{4}$ est vrai, mais $2^{3} + 2^{4} \neq 2^{7}$ ; ici, seul le facteur $2$ commun permet de conclure.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fractions, développer, factoriser
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Différence de deux fractions",
        "partie": _P[2],
        "enonce": r"Pour $x \neq 0$ et $x \neq 2$, à quoi est égal $\dfrac{3}{x} - \dfrac{1}{x - 2}$ ?",
        "choix": [
            r"$\dfrac{2x - 6}{x(x - 2)}$",
            r"$\dfrac{2}{x(x - 2)}$",
            r"$\dfrac{2x - 2}{x(x - 2)}$",
            r"$\dfrac{4x - 6}{x(x - 2)}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Dénominateur commun** : $x(x - 2)$ ; on écrit $\dfrac{3}{x} = \dfrac{3(x - 2)}{x(x - 2)}$ et $\dfrac{1}{x - 2} = \dfrac{x}{x(x - 2)}$.
2. **Soustraire les numérateurs** : $3(x - 2) - x = 3x - 6 - x = 2x - 6$ (figure).
3. **Résultat** : $\dfrac{2x - 6}{x(x - 2)}$, pour $x \neq 0$ et $x \neq 2$.

::: resultat
$\dfrac{3}{x} - \dfrac{1}{x - 2} = \dfrac{2x - 6}{x(x - 2)}$.
:::

::: attention Erreur fréquente
Soustraire les numérateurs et multiplier les dénominateurs sans réduire au même dénominateur ($\dfrac{2}{x(x - 2)}$), ou oublier de distribuer : $3(x - 2) = 3x - 6$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diviser par une fraction",
        "partie": _P[2],
        "enonce": r"$\dfrac{3}{4} \div \dfrac{9}{8} = \dfrac{2}{3}$.",
        "reponse": True,
        "explication": r"""1. **Inverse** : diviser par $\dfrac{9}{8}$, c'est multiplier par $\dfrac{8}{9}$.
2. **Produit** : $\dfrac{3}{4} \times \dfrac{8}{9} = \dfrac{24}{36}$ (figure).
3. **Simplifier** : $\dfrac{24}{36} = \dfrac{2 \times 12}{3 \times 12} = \dfrac{2}{3}$.

::: resultat
Vrai : $\dfrac{3}{4} \div \dfrac{9}{8} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Inverser la mauvaise fraction ($\dfrac{4}{3} \times \dfrac{9}{8} = \dfrac{3}{2}$) : on garde la première fraction et on multiplie par l'inverse de la **seconde**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Développer et réduire",
        "partie": _P[3],
        "enonce": r"Développer et réduire $(3x - 2)^{2} - (x + 4)(x - 4)$.",
        "nature": "expression",
        "variable": "x",
        "reponses": ["8x^2-12x+20"],
        "acceptees": ["8x^2-12x+20", "8x²-12x+20", "20-12x+8x^2", "8*x^2-12*x+20"],
        "refusees": ["8x^2-12x-12", "10x^2-12x+20", "8x^2+20", "8x^2-12x+4", "8x^2-12x-20"],
        "placeholder": "une expression en x",
        "explication": r"""1. **Identité $(a - b)^{2}$** : $(3x - 2)^{2} = 9x^{2} - 12x + 4$.
2. **Identité $(a + b)(a - b)$** : $(x + 4)(x - 4) = x^{2} - 16$.
3. **Soustraire toute la parenthèse** : $9x^{2} - 12x + 4 - (x^{2} - 16) = 9x^{2} - 12x + 4 - x^{2} + 16 = 8x^{2} - 12x + 20$ (figure).

::: resultat
$(3x - 2)^{2} - (x + 4)(x - 4) = 8x^{2} - 12x + 20$.
:::

::: attention Erreur fréquente
Oublier que le signe moins porte sur toute la parenthèse : $-(x^{2} - 16) = -x^{2} + 16$ ; on obtiendrait $8x^{2} - 12x - 12$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Factoriser avec a² − b²",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes de la factorisation de $(3x - 1)^{2} - 16$.",
        "etapes": [
            r"Reconnaître $a^{2} - b^{2}$ avec $a = 3x - 1$ et $b = 4$",
            r"Écrire $\big((3x - 1) - 4\big)\big((3x - 1) + 4\big)$",
            r"Réduire chaque facteur : $(3x - 5)(3x + 3)$",
            r"Mettre $3$ en facteur dans $3x + 3$ : $3(3x - 5)(x + 1)$",
            r"Contrôler avec $x = 0$ : $(-1)^{2} - 16 = -15$ et $3 \times (-5) \times 1 = -15$",
        ],
        "explication": r"""1. **Repérer l'identité** : $16 = 4^{2}$, donc $(3x - 1)^{2} - 16 = a^{2} - b^{2}$ avec $a = 3x - 1$ et $b = 4$.
2. **Appliquer** $a^{2} - b^{2} = (a - b)(a + b)$ : $\big((3x - 1) - 4\big)\big((3x - 1) + 4\big) = (3x - 5)(3x + 3)$.
3. **Finir** : $3x + 3 = 3(x + 1)$, d'où $3(3x - 5)(x + 1)$.
4. **Contrôler** en remplaçant $x$ par des valeurs simples dans les deux écritures (figure).

::: resultat
$(3x - 1)^{2} - 16 = 3(3x - 5)(x + 1)$.
:::

::: attention Erreur fréquente
Écrire $(3x - 1 - 16)(3x - 1 + 16)$ : dans $a^{2} - b^{2}$, c'est $b = 4$ qui apparaît dans les facteurs, pas $b^{2} = 16$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois formes d'une même fonction",
        "partie": _P[3],
        "enonce": r"Pour tout réel $x$, $f(x) = (x + 2)^{2} - 9 = x^{2} + 4x - 5 = (x - 1)(x + 5)$. Cocher les affirmations justes.",
        "choix": [
            r"$f(0) = -5$",
            r"$f(x) = 0 \iff x = 1$ ou $x = -5$",
            r"Le minimum de $f$ vaut $-9$ ; il est atteint en $x = -2$",
            r"L'équation $f(x) = -5$ a pour seule solution $x = 0$",
            r"$f(x) \geq -5$ pour tout réel $x$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Forme développée** pour une image : $f(0) = 0 + 0 - 5 = -5$.
2. **Forme factorisée** pour $f(x) = 0$ : produit nul, $x - 1 = 0$ ou $x + 5 = 0$, soit $x = 1$ ou $x = -5$.
3. **Forme $(x + 2)^{2} - 9$** pour un extremum : $(x + 2)^{2} \geq 0$, donc $f(x) \geq -9$, avec égalité pour $x = -2$ (figure).
4. **Équation $f(x) = -5$** : $x^{2} + 4x = 0 \iff x(x + 4) = 0$ : deux solutions, $0$ et $-4$ ; et comme $f(-2) = -9 \lt -5$, l'inégalité $f(x) \geq -5$ est fausse.

::: resultat
Justes : $f(0) = -5$ ; $f(x) = 0 \iff x \in \{-5\,;1\}$ ; minimum $-9$ en $x = -2$.
:::

::: attention Erreur fréquente
Diviser par $x$ dans $x^{2} + 4x = 0$ : on perd la solution $x = 0$ ; on factorise et on applique la règle du produit nul.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : équations, inéquations, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une équation x² = a",
        "partie": _P[4],
        "enonce": r"Quelles sont les solutions de l'équation $4x^{2} = 9$ ?",
        "choix": [r"$-\dfrac{3}{2}$ et $\dfrac{3}{2}$", r"$\dfrac{3}{2}$ seulement", r"$-\dfrac{9}{4}$ et $\dfrac{9}{4}$", "Il n'y en a pas"],
        "bonne": 0,
        "explication": r"""1. **Se ramener à $x^{2} = a$** : $4x^{2} = 9 \iff x^{2} = \dfrac{9}{4}$.
2. **Cas $a \gt 0$** : deux solutions, $\sqrt{\dfrac{9}{4}} = \dfrac{3}{2}$ et $-\dfrac{3}{2}$.
3. **Lecture graphique** : la droite $y = 9$ coupe la parabole $y = 4x^{2}$ en deux points, d'abscisses $-1{,}5$ et $1{,}5$ (figure).

::: resultat
$S = \left\{-\dfrac{3}{2}\,;\dfrac{3}{2}\right\}$.
:::

::: attention Erreur fréquente
Oublier la solution négative : $\left(-\dfrac{3}{2}\right)^{2} = \dfrac{9}{4}$ aussi ; ou oublier de prendre la racine ($\dfrac{9}{4}$).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Diviser par un négatif",
        "partie": _P[5],
        "enonce": r"$-4x \le 12 \iff x \le -3$.",
        "reponse": False,
        "explication": r"""1. **Diviser par $-4$** : on divise les deux membres par un nombre **négatif** : le sens de l'inégalité change.
2. **Résultat** : $-4x \le 12 \iff x \geq -3$.
3. **Contrôle** : $x = 0$ vérifie $-4 \times 0 = 0 \le 12$, et pourtant $0 \gt -3$ (figure).

::: resultat
Faux : $-4x \le 12 \iff x \geq -3$.
:::

::: attention Erreur fréquente
Diviser par $-4$ sans changer le sens : multiplier ou diviser par un négatif inverse toujours l'ordre.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Isoler une variable",
        "partie": _P[4],
        "enonce": r"L'aire d'un trapèze de bases $B$ et $b$ et de hauteur $h$ vaut $A = \dfrac{(B + b)h}{2}$. Un trapèze a pour aire $A = 36$ cm², pour grande base $B = 7$ cm et pour hauteur $h = 6$ cm. Calculer sa petite base $b$, en cm.",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["-1", "12", "29", "17"],
        "tolerance": 0,
        "unite": "cm",
        "placeholder": "petite base b",
        "explication": r"""1. **Isoler $b$** : $2A = (B + b)h$, donc $B + b = \dfrac{2A}{h}$, puis $b = \dfrac{2A}{h} - B$.
2. **Remplacer** : $b = \dfrac{2 \times 36}{6} - 7 = 12 - 7 = 5$ (figure).
3. **Contrôle** : $\dfrac{(7 + 5) \times 6}{2} = 36$.

::: resultat
$b = 5$ cm.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ : $\dfrac{36}{6} - 7 = -1$, une longueur négative, signe d'une erreur.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Inéquations et tableaux de signes",
        "partie": _P[5],
        "enonce": r"Associer chaque inéquation à l'ensemble de ses solutions.",
        "gauche": [
            r"$(x - 1)(x + 4) \lt 0$",
            r"$(x - 1)(x + 4) \geq 0$",
            r"$\dfrac{x - 1}{x + 4} \geq 0$",
            r"$-3x + 3 \lt 0$",
        ],
        "droite": [
            r"${]{-4}\,;1[}$",
            r"${]{-\infty}\,;-4]} \cup {[1\,;+\infty[}$",
            r"${]{-\infty}\,;-4[} \cup {[1\,;+\infty[}$",
            r"${]1\,;+\infty[}$",
        ],
        "explication": r"""1. **Signes des facteurs** : $x - 1$ s'annule en $1$ et $x + 4$ en $-4$ ; tous deux sont négatifs à gauche de leur valeur, positifs à droite.
2. **Produit** : négatif entre $-4$ et $1$, positif à l'extérieur ; il est nul en $-4$ et en $1$ (figure).
3. **Quotient** : mêmes signes, mais $-4$ est une **valeur interdite** (double barre) : crochet ouvert en $-4$.
4. **Affine** : $-3x + 3 \lt 0 \iff -3x \lt -3 \iff x \gt 1$ (on divise par $-3$, le sens change).

::: resultat
Produit négatif : ${]{-4}\,;1[}$ ; produit positif ou nul : ${]{-\infty}\,;-4]} \cup {[1\,;+\infty[}$ ; quotient : ${]{-\infty}\,;-4[} \cup {[1\,;+\infty[}$ ; $-3x + 3 \lt 0$ : ${]1\,;+\infty[}$.
:::

::: attention Erreur fréquente
Garder la valeur interdite dans l'ensemble des solutions d'un quotient : en $x = -4$, $\dfrac{x - 1}{x + 4}$ n'existe pas.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $a \lt b$, alors $\dfrac{1}{a} \gt \dfrac{1}{b}$ (pour $a$ et $b$ non nuls)",
            r"Pour tout réel $x$, $\sqrt{x^{2}} = x$",
            r"Pour tout réel $x$, $(x - 3)^{2} \geq 0$",
            r"Si $0 \lt a \lt b$, alors $a^{2} \lt b^{2}$",
            r"Pour tout réel $x$, $\dfrac{x + 6}{2} = \dfrac{x}{2} + 3$",
        ],
        "bonnes": [2, 3, 4],
        "explication": r"""1. **Inverses** : avec $a = -1$ et $b = 2$, $a \lt b$ mais $\dfrac{1}{a} = -1 \lt \dfrac{1}{2}$ : faux ; la règle ne vaut que pour deux nombres de **même signe** (figure).
2. **Racine d'un carré** : $\sqrt{(-2)^{2}} = 2 \neq -2$ : faux ; en réalité $\sqrt{x^{2}} = |x|$.
3. **Un carré est positif** : $(x - 3)^{2} \geq 0$ : vrai.
4. **Carrés de positifs** : $b^{2} - a^{2} = (b - a)(b + a) \gt 0$, car $b - a \gt 0$ et $b + a \gt 0$ : vrai.
5. **Diviser une somme** : $\dfrac{x + 6}{2} = \dfrac{x}{2} + \dfrac{6}{2} = \dfrac{x}{2} + 3$ : vrai.

::: resultat
Vraies : $(x - 3)^{2} \geq 0$ ; $0 \lt a \lt b \Rightarrow a^{2} \lt b^{2}$ ; $\dfrac{x + 6}{2} = \dfrac{x}{2} + 3$.
:::

::: attention Erreur fréquente
Appliquer une règle hors de ses conditions : « l'inverse change l'ordre » et « le carré conserve l'ordre » ne valent que pour des nombres de même signe, positifs pour le carré.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Puissances et racines carrées",
        "intro": "Un quotient de puissances, une écriture scientifique, réduire des racines, quatre calculs avec racines, des égalités piégées.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fractions, développer, factoriser",
        "intro": "Différence de fractions, diviser par une fraction, développer, factoriser avec a² − b², trois formes d'une fonction.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations, inéquations et réflexes",
        "intro": "Une équation x² = a, diviser par un négatif, isoler une variable, tableaux de signes, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
