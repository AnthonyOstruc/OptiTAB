# -*- coding: utf-8 -*-
"""Quiz du chapitre « Équations, fonctions polynômes du second degré » (mathématiques Première, notion 154).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (paraboles calculées point par point, quatre inéquations, cadre photo, enclos).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_154.txt).
Données différentes du cours (2x² + 4x − 6, x² − 6x + 9, x² + x + 1, 3x² − 5x + 2, somme 7 produit 12, racines 1 et 4
avec f(0) = 8, balle, allée, x⁴ − 5x² + 4, x² + mx + 4) et des exercices : −3(x + 2)² + 5, 2x² − 12x + 13,
−(x − 1)² + 4, x² − 8x + 13 et quatre autres équations, x² − 6x + 4, 2x² − 10x + 12, 5x² − 13x + 6, racines −1 et 5
avec f(0) = 10, x² − 16 / −x² + 16 / x² + 4 / (x − 4)², 2x² + 3x ≤ x² + 10, 4x² − 9x + 5, −2(x − 4)² + 2,
cadre photo 20 × 30 et 816 cm², −0,5x² + 2x − 4, (3 − x)(2x + 5) ≥ 0 ; épreuve sur un enclos contre un mur (40 m).
"""

_CHAPITRE = {
    "notion": 154,
    "titre": "Équations, fonctions polynômes du second degré",
    "parties": [
        "Fonctions polynômes du second degré",
        "Équation du second degré",
        "Factorisation, somme et produit des racines",
        "Signe d’un trinôme et inéquations",
        "Choisir la bonne forme pour résoudre un problème",
        "Automatismes et méthodes rapides",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : formes, sommet, équation
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sommet et forme canonique",
        "partie": "Fonctions polynômes du second degré",
        "enonce": r"La parabole qui représente la fonction $f(x) = -3(x + 2)^2 + 5$ a pour sommet $S(2\,;5)$.",
        "reponse": False,
        "explication": r"""1. **Forme canonique** : $f(x) = a(x - \alpha)^2 + \beta$. Ici $x + 2 = x - (-2)$, donc $\alpha = -2$ et $\beta = 5$.
2. **Sommet** : $S(\alpha\,;\beta) = S(-2\,;5)$, et non $S(2\,;5)$.
3. **Contrôle** : $f(-2) = -3 \times 0^2 + 5 = 5$, alors que $f(2) = -3 \times 16 + 5 = -43$.
4. **Compléments** : l'axe de symétrie est la droite $x = -2$ ; comme $a = -3 \lt 0$, $5$ est le maximum de $f$ (figure).

::: resultat
Faux : le sommet est $S(-2\,;5)$.
:::

::: attention Erreur fréquente
Lire $\alpha = 2$ dans $(x + 2)^2$. La forme canonique s'écrit avec un signe moins, $(x - \alpha)^2$ : $(x + 2)^2 = \big(x - (-2)\big)^2$, donc $\alpha = -2$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Extremum d'un trinôme",
        "partie": "Fonctions polynômes du second degré",
        "enonce": r"On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = 2x^2 - 12x + 13$. Quelle est la valeur minimale de $f$ ?",
        "nature": "nombre",
        "reponses": ["-5"],
        "placeholder": "valeur du minimum",
        "tolerance": 0,
        "acceptees": ["-5", "−5", "-5,0"],
        "refusees": ["3", "13", "67", "5"],
        "explication": r"""1. **Abscisse du sommet** : $\alpha = -\dfrac{b}{2a} = -\dfrac{-12}{2 \times 2} = 3$.
2. **Ordonnée du sommet** : $\beta = f(3) = 2 \times 9 - 12 \times 3 + 13 = 18 - 36 + 13 = -5$.
3. **Nature de l'extremum** : $a = 2 \gt 0$, la parabole est tournée vers le haut : $\beta$ est un minimum.
4. **Contrôle** : $f(x) = 2(x - 3)^2 - 5$ ; en développant, $2(x^2 - 6x + 9) - 5 = 2x^2 - 12x + 13$ (figure).

::: resultat
Le minimum de $f$ vaut $-5$ ; il est atteint en $x = 3$.
:::

::: attention Erreur fréquente
Répondre $3$, l'abscisse du sommet, au lieu de la valeur du minimum $\beta = f(3)$. Autre piège : oublier le $2$ de $2a$ et prendre $\alpha = 6$, ce qui donne $f(6) = 13$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire une parabole",
        "partie": "Fonctions polynômes du second degré",
        "enonce": r"La parabole ci-dessous représente une fonction polynôme du second degré $f$ (figure). Quelle est l'expression de $f(x)$ ?",
        "figure": "a3_enonce",
        "choix": [
            r"$f(x) = -(x - 1)^2 + 4$",
            r"$f(x) = (x - 1)^2 + 4$",
            r"$f(x) = -(x + 1)^2 + 4$",
            r"$f(x) = -2(x - 1)^2 + 4$",
        ],
        "bonne": 0,
        "explication": r"""1. **Sommet** : on lit $S(1\,;4)$, donc $f(x) = a(x - 1)^2 + 4$. Cela élimine $-(x + 1)^2 + 4$, dont le sommet est $(-1\,;4)$.
2. **Signe de $a$** : la parabole est tournée vers le bas, donc $a \lt 0$. Cela élimine $(x - 1)^2 + 4$.
3. **Valeur de $a$** : la courbe passe par $(0\,;3)$ : $f(0) = a \times (0 - 1)^2 + 4 = a + 4 = 3$, donc $a = -1$. L'expression $-2(x - 1)^2 + 4$ donnerait $f(0) = 2$.
4. **Contrôle** : $f(-1) = -4 + 4 = 0$ et $f(3) = -4 + 4 = 0$ : la courbe coupe bien l'axe des abscisses en $-1$ et en $3$ (figure).

::: resultat
$f(x) = -(x - 1)^2 + 4$.
:::

::: attention Erreur fréquente
S'arrêter au sommet : $-(x - 1)^2 + 4$ et $-2(x - 1)^2 + 4$ ont le même sommet $S(1\,;4)$. Il faut un autre point de la courbe, ici $(0\,;3)$, pour trouver $a$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Nombre de solutions",
        "partie": "Équation du second degré",
        "enonce": r"Parmi les équations suivantes, lesquelles ont exactement deux solutions réelles ?",
        "choix": [
            r"$x^2 - 8x + 13 = 0$",
            r"$4x^2 + 4x + 1 = 0$",
            r"$2x^2 - 3x + 5 = 0$",
            r"$-x^2 + 3x + 7 = 0$",
            r"$x^2 + 5 = 0$",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **$x^2 - 8x + 13 = 0$** : $\Delta = (-8)^2 - 4 \times 1 \times 13 = 64 - 52 = 12 \gt 0$ : deux solutions.
2. **$4x^2 + 4x + 1 = 0$** : $\Delta = 16 - 16 = 0$ : une seule solution, $x_0 = -\dfrac{1}{2}$ (le trinôme est $(2x + 1)^2$).
3. **$2x^2 - 3x + 5 = 0$** : $\Delta = 9 - 40 = -31 \lt 0$ : aucune solution réelle.
4. **$-x^2 + 3x + 7 = 0$** : $\Delta = 9 - 4 \times (-1) \times 7 = 9 + 28 = 37 \gt 0$ : deux solutions.
5. **$x^2 + 5 = 0$** : $x^2 = -5$ est impossible, car un carré est positif ($\Delta = -20 \lt 0$) : aucune solution.

::: resultat
Deux solutions : $x^2 - 8x + 13 = 0$ et $-x^2 + 3x + 7 = 0$.
:::

::: attention Erreur fréquente
Oublier le signe de $a$ dans $-4ac$ : pour $-x^2 + 3x + 7$, $-4ac = -4 \times (-1) \times 7 = +28$. Quand $a$ et $c$ sont de signes contraires, $\Delta$ est toujours strictement positif.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Solutions exactes",
        "partie": "Équation du second degré",
        "enonce": r"Résoudre l'équation $x^2 - 6x + 4 = 0$. Donner la plus petite solution, en valeur exacte.",
        "nature": "nombre",
        "reponses": ["3-sqrt(5)"],
        "placeholder": "ex. : 2+√7",
        "acceptees": ["3-sqrt(5)", "3-√5", "(6-sqrt(20))/2", "-sqrt(5)+3"],
        "refusees": ["3+sqrt(5)", "6-sqrt(20)", "3-sqrt(20)", "0,76", "-3-sqrt(5)"],
        "explication": r"""1. **Discriminant** : $a = 1$, $b = -6$, $c = 4$ : $\Delta = (-6)^2 - 4 \times 1 \times 4 = 36 - 16 = 20 \gt 0$.
2. **Racine du discriminant** : $\sqrt{20} = \sqrt{4 \times 5} = 2\sqrt{5}$.
3. **Solutions** : $x = \dfrac{6 \pm 2\sqrt{5}}{2} = 3 \pm \sqrt{5}$.
4. **La plus petite** : $3 - \sqrt{5} \approx 0{,}76$ ; l'autre vaut $3 + \sqrt{5} \approx 5{,}24$ (figure).

::: resultat
La plus petite solution est $3 - \sqrt{5}$.
:::

::: attention Erreur fréquente
Diviser par $a$ au lieu de $2a$ (on obtient $6 - \sqrt{20}$), ou ne diviser que le premier terme par $2$ ($3 - \sqrt{20}$) : c'est tout le numérateur $6 \pm 2\sqrt{5}$ qui est divisé par $2$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : factorisation, signe, inéquations
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Forme factorisée",
        "partie": "Factorisation, somme et produit des racines",
        "enonce": r"Le trinôme $f(x) = 2x^2 - 10x + 12$, dont les racines sont $2$ et $3$, s'écrit $f(x) = (x - 2)(x - 3)$.",
        "reponse": False,
        "explication": r"""1. **Racines** : $f(2) = 8 - 20 + 12 = 0$ et $f(3) = 18 - 30 + 12 = 0$ : $2$ et $3$ sont bien les racines.
2. **Forme factorisée** : $f(x) = a(x - x_1)(x - x_2)$ avec $a = 2$, donc $f(x) = 2(x - 2)(x - 3)$.
3. **Contrôle** : $(x - 2)(x - 3) = x^2 - 5x + 6$, c'est la moitié de $f(x)$ : en $x = 0$, on trouve $6$ au lieu de $f(0) = 12$.

::: resultat
Faux : $f(x) = 2(x - 2)(x - 3)$.
:::

::: attention Erreur fréquente
Oublier le coefficient $a$ dans la forme factorisée. Deux trinômes qui ont les mêmes racines ne sont pas forcément égaux : ils diffèrent par le coefficient $a$.
:::""",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Racine évidente et produit",
        "partie": "Factorisation, somme et produit des racines",
        "enonce": r"Vérifier que $2$ est solution de l'équation $5x^2 - 13x + 6 = 0$, puis donner l'autre solution.",
        "nature": "nombre",
        "reponses": ["3/5"],
        "placeholder": "autre solution",
        "acceptees": ["0,6", "3/5", "0.6"],
        "refusees": ["1,2", "-0,6", "3", "2,6"],
        "explication": r"""1. **Racine évidente** : $5 \times 2^2 - 13 \times 2 + 6 = 20 - 26 + 6 = 0$ : $2$ est bien solution.
2. **Produit des racines** : $x_1 x_2 = \dfrac{c}{a} = \dfrac{6}{5}$, donc $2 \times x_2 = \dfrac{6}{5}$.
3. **Autre racine** : $x_2 = \dfrac{6}{5} \div 2 = \dfrac{3}{5} = 0{,}6$.
4. **Contrôle par la somme** : $x_1 + x_2 = 2 + 0{,}6 = 2{,}6 = \dfrac{13}{5}$, qui est bien égal à $-\dfrac{b}{a}$.

::: resultat
L'autre solution est $\dfrac{3}{5} = 0{,}6$.
:::

::: attention Erreur fréquente
Prendre $\dfrac{c}{a} = 1{,}2$ pour l'autre racine : $\dfrac{c}{a}$ est le **produit** des deux racines ; il faut encore le diviser par la racine connue.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Trinôme de racines données",
        "partie": "Factorisation, somme et produit des racines",
        "enonce": r"Quel trinôme s'annule en $-1$ et en $5$ et vérifie $f(0) = 10$ ?",
        "choix": [
            r"$f(x) = -2x^2 + 8x + 10$",
            r"$f(x) = 2x^2 - 8x - 10$",
            r"$f(x) = x^2 - 4x - 5$",
            r"$f(x) = -2x^2 - 8x + 10$",
        ],
        "bonne": 0,
        "explication": r"""1. **Forme factorisée** : un trinôme qui s'annule en $-1$ et en $5$ s'écrit $f(x) = a(x + 1)(x - 5)$, avec $a \neq 0$.
2. **Condition $f(0) = 10$** : $f(0) = a \times 1 \times (-5) = -5a = 10$, donc $a = -2$.
3. **Forme développée** : $f(x) = -2(x + 1)(x - 5) = -2(x^2 - 4x - 5) = -2x^2 + 8x + 10$.
4. **Contrôle** : $f(-1) = -2 - 8 + 10 = 0$, $f(5) = -50 + 40 + 10 = 0$ et $f(0) = 10$ (figure).

::: resultat
$f(x) = -2x^2 + 8x + 10$.
:::

::: attention Erreur fréquente
Écrire $(x - 1)(x + 5)$ pour des racines $-1$ et $5$, ou oublier de chercher $a$ : $x^2 - 4x - 5$ a les bonnes racines mais vaut $-5$ en $0$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ensembles de solutions",
        "partie": "Signe d’un trinôme et inéquations",
        "enonce": r"Associer chaque inéquation à son ensemble de solutions dans $\mathbb{R}$.",
        "gauche": [
            r"$x^2 - 16 \lt 0$",
            r"$-x^2 + 16 \le 0$",
            r"$x^2 + 4 \gt 0$",
            r"$(x - 4)^2 \le 0$",
        ],
        "droite": [
            r"${]-4\,;4[}$",
            r"${]-\infty\,;-4]} \cup {[4\,;+\infty[}$",
            r"$\mathbb{R}$",
            r"$\{4\}$",
        ],
        "explication": r"""1. **$x^2 - 16 \lt 0$** : racines $-4$ et $4$, $a = 1 \gt 0$ : le trinôme est négatif entre les racines, bornes exclues : ${]-4\,;4[}$.
2. **$-x^2 + 16 \le 0$** : mêmes racines, mais $a = -1 \lt 0$ : le trinôme est négatif ou nul à l'extérieur des racines, bornes incluses : ${]-\infty\,;-4]} \cup {[4\,;+\infty[}$.
3. **$x^2 + 4 \gt 0$** : $\Delta = -16 \lt 0$, le trinôme a le signe de $a = 1$ partout : il est toujours positif, $S = \mathbb{R}$.
4. **$(x - 4)^2 \le 0$** : un carré est toujours positif ou nul, et il n'est nul que pour $x = 4$ : $S = \{4\}$ (figure).

::: resultat
$x^2 - 16 \lt 0$ : ${]-4\,;4[}$ ; $-x^2 + 16 \le 0$ : ${]-\infty\,;-4]} \cup {[4\,;+\infty[}$ ; $x^2 + 4 \gt 0$ : $\mathbb{R}$ ; $(x - 4)^2 \le 0$ : $\{4\}$.
:::

::: attention Erreur fréquente
Conclure « pas de solution » dès que $\Delta \lt 0$ ou $\Delta = 0$ : $x^2 + 4 \gt 0$ est vraie pour tout réel, et $(x - 4)^2 \le 0$ a exactement une solution.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Résoudre une inéquation",
        "partie": "Signe d’un trinôme et inéquations",
        "enonce": r"Résoudre dans $\mathbb{R}$ l'inéquation $2x^2 + 3x \le x^2 + 10$.",
        "choix": [
            r"$S = [-5\,;2]$",
            r"$S = {]-\infty\,;-5]} \cup {[2\,;+\infty[}$",
            r"$S = [-2\,;5]$",
            r"$S = {]-5\,;2[}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Tout dans un membre** : $2x^2 + 3x - x^2 - 10 \le 0$, soit $x^2 + 3x - 10 \le 0$.
2. **Racines** : $\Delta = 9 + 40 = 49$ et $\sqrt{\Delta} = 7$ : $x_1 = \dfrac{-3 - 7}{2} = -5$ et $x_2 = \dfrac{-3 + 7}{2} = 2$.
3. **Signe** : $a = 1 \gt 0$ : le trinôme est négatif entre les racines et nul en $-5$ et en $2$.
4. **Solutions** : $S = [-5\,;2]$, avec des crochets fermés car l'inégalité est large (figure).

::: resultat
$S = [-5\,;2]$.
:::

::: attention Erreur fréquente
Étudier le signe avant d'avoir tout ramené dans un membre, ou se tromper de crochets : l'inégalité $\le$ inclut les racines. Avec $a \gt 0$, la partie négative est **entre** les racines.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : choisir la forme, automatismes, méthodes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Racine évidente",
        "partie": "Automatismes et méthodes rapides",
        "enonce": r"Le trinôme $4x^2 - 9x + 5$ admet $1$ pour racine.",
        "reponse": True,
        "explication": r"""1. **Test rapide** : $a + b + c = 4 - 9 + 5 = 0$, donc $1$ est racine.
2. **Vérification** : $4 \times 1^2 - 9 \times 1 + 5 = 0$.
3. **Autre racine** : le produit des racines vaut $\dfrac{c}{a} = \dfrac{5}{4}$, donc l'autre racine est $\dfrac{5}{4}$.
4. **Factorisation** : $4x^2 - 9x + 5 = 4(x - 1)\left(x - \dfrac{5}{4}\right) = (x - 1)(4x - 5)$.

::: resultat
Vrai : $1$ est racine, car $a + b + c = 0$ ; l'autre racine est $\dfrac{5}{4}$.
:::

::: attention Erreur fréquente
Calculer $\Delta$ par réflexe alors qu'une racine évidente se voit : $a + b + c = 0$ donne la racine $1$, $a - b + c = 0$ la racine $-1$.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Choisir la bonne forme",
        "partie": "Choisir la bonne forme pour résoudre un problème",
        "enonce": r"Une fonction $f$ est donnée sous trois formes : $f(x) = -2x^2 + 16x - 30 = -2(x - 4)^2 + 2 = -2(x - 3)(x - 5)$. Quel est l'extremum de $f$, et quelle forme le donne directement ?",
        "choix": [
            r"La forme canonique : maximum $2$, atteint en $x = 4$",
            r"La forme développée : maximum $-30$, atteint en $x = 0$",
            r"La forme factorisée : maximum $0$, atteint en $x = 3$ et en $x = 5$",
            r"La forme canonique : minimum $2$, atteint en $x = 4$",
        ],
        "bonne": 0,
        "explication": r"""1. **Forme adaptée** : pour un extremum, on lit la forme canonique $a(x - \alpha)^2 + \beta$ : ici $\alpha = 4$ et $\beta = 2$.
2. **Maximum ou minimum** : $a = -2 \lt 0$, la parabole est tournée vers le bas : $\beta = 2$ est un **maximum**.
3. **Justification** : $(x - 4)^2 \ge 0$, donc $-2(x - 4)^2 \le 0$ et $f(x) \le 2$, avec égalité pour $x = 4$.
4. **Les autres formes** : la forme factorisée donne les racines $3$ et $5$, où $f$ s'annule ; la forme développée donne $f(0) = -30$. Ce ne sont pas des extremums (figure).

::: resultat
Maximum $2$, atteint en $x = 4$, lu sur la forme canonique.
:::

::: attention Erreur fréquente
Prendre le terme constant $-30$ ou les racines pour un extremum, ou parler de minimum alors que $a \lt 0$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mettre un problème en équation",
        "partie": "Méthodes et erreurs fréquentes",
        "enonce": r"Une photo de $20\ \mathrm{cm}$ sur $30\ \mathrm{cm}$ est entourée d'une bordure de largeur constante $x$ ; l'ensemble a une aire de $816\ \mathrm{cm^2}$. Remettre dans l'ordre les étapes de la résolution.",
        "etapes": [
            r"Choisir l'inconnue : $x$, la largeur de la bordure en centimètres, avec $x \gt 0$",
            r"Exprimer les dimensions de l'ensemble : $20 + 2x$ et $30 + 2x$",
            r"Traduire l'énoncé : $(20 + 2x)(30 + 2x) = 816$, soit $x^2 + 25x - 54 = 0$",
            r"Résoudre : $\Delta = 841$, d'où $x = 2$ ou $x = -27$",
            r"Trier et conclure : $x \gt 0$, donc la bordure mesure $2\ \mathrm{cm}$",
        ],
        "explication": r"""1. **Inconnue** : on nomme $x$ et on précise ses valeurs possibles : une largeur est strictement positive.
2. **Dimensions** : la bordure s'ajoute des deux côtés : $20 + 2x$ et $30 + 2x$.
3. **Équation** : $(20 + 2x)(30 + 2x) = 4x^2 + 100x + 600 = 816$, soit $4x^2 + 100x - 216 = 0$ ; en divisant par $4$ : $x^2 + 25x - 54 = 0$.
4. **Résolution** : $\Delta = 25^2 + 4 \times 54 = 841 = 29^2$, d'où $x = \dfrac{-25 + 29}{2} = 2$ ou $x = \dfrac{-25 - 29}{2} = -27$.
5. **Tri et conclusion** : on rejette $-27$ ; la bordure mesure $2\ \mathrm{cm}$, et l'ensemble $24\ \mathrm{cm}$ sur $34\ \mathrm{cm}$ (figure).

::: resultat
Inconnue, dimensions, équation, résolution, tri : la bordure mesure $2\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Oublier que la bordure est des deux côtés ($20 + x$ au lieu de $20 + 2x$), ou garder les deux solutions sans les trier : une largeur ne peut pas valoir $-27$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Lire un trinôme sur sa parabole",
        "partie": "Automatismes et méthodes rapides",
        "enonce": r"La parabole ci-dessous représente une fonction $f(x) = ax^2 + bx + c$ (figure). Cocher les affirmations exactes.",
        "figure": "c4_enonce",
        "choix": [
            r"$a \lt 0$",
            r"$\Delta \gt 0$",
            r"$c \lt 0$",
            r"$f(x) \lt 0$ pour tout réel $x$",
            r"Le maximum de $f$ est atteint en $x = -2$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Signe de $a$** : la parabole est tournée vers le bas, donc $a \lt 0$ : exact.
2. **Signe de $\Delta$** : la parabole ne rencontre pas l'axe des abscisses ; l'équation $f(x) = 0$ n'a pas de solution, donc $\Delta \lt 0$. L'affirmation $\Delta \gt 0$ est fausse.
3. **Signe de $c$** : $c = f(0)$ est l'ordonnée du point où la parabole coupe l'axe des ordonnées : $c = -4 \lt 0$, exact.
4. **Signe de $f(x)$** : comme $\Delta \lt 0$, $f(x)$ a le signe de $a$ pour tout réel : $f(x) \lt 0$, exact (le maximum vaut $-2$).
5. **Sommet** : on lit $S(2\,;-2)$ ; le maximum $-2$ est atteint en $x = 2$, et non en $-2$. Affirmation fausse (figure).

::: resultat
Sont exactes : $a \lt 0$ ; $c \lt 0$ ; $f(x) \lt 0$ pour tout réel $x$.
:::

::: attention Erreur fréquente
Confondre les coordonnées du sommet : ici $\alpha = 2$ est l'abscisse du sommet, $\beta = -2$ son ordonnée, c'est-à-dire la valeur du maximum.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Signe d'une expression factorisée",
        "partie": "Automatismes et méthodes rapides",
        "enonce": r"Combien de nombres entiers sont solutions de l'inéquation $(3 - x)(2x + 5) \ge 0$ ?",
        "nature": "nombre",
        "reponses": ["6"],
        "placeholder": "nombre d'entiers",
        "tolerance": 0,
        "acceptees": ["6"],
        "refusees": ["5", "4", "7", "0"],
        "explication": r"""1. **Racines** : $3 - x = 0 \iff x = 3$ et $2x + 5 = 0 \iff x = -\dfrac{5}{2} = -2{,}5$.
2. **Coefficient $a$** : en développant, le terme en $x^2$ vaut $-x \times 2x = -2x^2$, donc $a = -2 \lt 0$.
3. **Signe** : le trinôme a le signe de $a$ à l'extérieur des racines ; il est donc positif ou nul **entre** les racines : $S = \left[-\dfrac{5}{2}\,;3\right]$.
4. **Entiers** : $-2$, $-1$, $0$, $1$, $2$ et $3$, soit $6$ entiers ; $3$ est inclus car l'inégalité est large (figure).

::: resultat
$6$ entiers.
:::

::: attention Erreur fréquente
Croire que le trinôme est positif à l'extérieur des racines sans regarder le signe de $a$ : à cause du facteur $3 - x$, $a$ est négatif. Autre piège : exclure $3$, alors que $\ge$ inclut les racines.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_154", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Formes d'un trinôme et équations",
        "intro": "Sommet et forme canonique, minimum d'un trinôme, lecture d'une parabole, nombre de solutions et solutions exactes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Factorisation, signe et inéquations",
        "intro": "Forme factorisée, racine évidente et produit des racines, trinôme de racines données, ensembles de solutions, inéquation.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Choisir la forme, automatismes et méthodes",
        "intro": "Racine évidente, forme adaptée à un extremum, mise en équation d'un problème, lecture d'une parabole, signe d'un produit.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
