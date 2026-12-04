# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Représenter algébriquement et graphiquement les fonctions » (mathématiques Seconde, notion 172).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes tracées point par point dans un repère quadrillé, droites y = k, tableaux de
signes, droites des réels, tableaux). Vérifications : verif_quiz.py.
Parties = sections I à VIII du cours (cours_218.txt) ; 8 parties → quiz _P[0:3], _P[3:5], _P[5:8].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : f(x) = 2x² − 5x + 1,
5/(2x − 7), g(x) = x² + 4x − 1, la courbe f(x) = (x − 1)(x + 2)(x − 4)/4 et la droite y = −x/2 − 1,
f(x) = x² − 6x + 5, x⁴ − 3x², −2x + 6, (x + 4)(x − 1), (3x − 6)(x + 5), x³ − 4x, (x − 6)/(x + 2), la piscine,
(2x + 7)/(x − 1) = 3, (x − 4)/(x + 3), x² > 9 ; épreuve : l'atelier de bougies.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_172", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 172,
    "titre": "Représenter algébriquement et graphiquement les fonctions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : image, antécédent, courbe, lecture graphique
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une image",
        "partie": _P[0],
        "enonce": r"Soit $f(x) = 2x^2 - 5x + 1$. Quelle est l'image de $-2$ par $f$ ?",
        "choix": [r"$19$", r"$-1$", r"$27$", r"$3$"],
        "bonne": 0,
        "explication": r"""1. **Remplacer** : $f(-2) = 2 \times (-2)^2 - 5 \times (-2) + 1$, avec des parenthèses autour de $-2$.
2. **Calculer** : $(-2)^2 = 4$, donc $2 \times 4 = 8$ ; et $-5 \times (-2) = +10$.
3. **Conclure** : $f(-2) = 8 + 10 + 1 = 19$ (figure).

::: resultat
$f(-2) = 19$.
:::

::: attention Erreur fréquente
Écrire $-2^2 = -4$ sans parenthèses (on trouverait $3$), ou oublier que $-5 \times (-2) = +10$ (on trouverait $-1$).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une valeur interdite",
        "partie": _P[0],
        "enonce": r"La fonction $x \mapsto \dfrac{5}{2x - 7}$ est définie sur $\mathbb{R} \setminus \{3{,}5\}$.",
        "reponse": True,
        "explication": r"""1. **Dénominateur** : la seule valeur interdite est celle qui annule $2x - 7$.
2. **Résolution** : $2x - 7 = 0 \iff 2x = 7 \iff x = 3{,}5$.
3. **Conclusion** : on peut calculer l'image de tout réel sauf $3{,}5$ (figure).

::: resultat
Vrai : la fonction est définie sur $\mathbb{R} \setminus \{3{,}5\}$.
:::

::: attention Erreur fréquente
Exclure $7$ (le nombre lu dans l'expression) ou $0$ : on résout « dénominateur $= 0$ ».
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un point d'une parabole",
        "partie": _P[1],
        "enonce": r"Le point $A(-3\,;k)$ appartient à la courbe de $g(x) = x^2 + 4x - 1$. Quelle est la valeur de $k$ ?",
        "nature": "nombre",
        "reponses": ["-4"],
        "acceptees": ["-4"],
        "refusees": ["20", "-22", "4", "-3"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de k",
        "explication": r"""1. **Critère** : $A(-3\,;k)$ est sur la courbe de $g$ si et seulement si $k = g(-3)$.
2. **Calcul** : $g(-3) = (-3)^2 + 4 \times (-3) - 1 = 9 - 12 - 1 = -4$.
3. **Conclusion** : $k = -4$ ; le point $A(-3\,;-4)$ est sur la parabole (figure).

::: resultat
$k = -4$.
:::

::: attention Erreur fréquente
Calculer $-3^2 = -9$ (on trouverait $-22$) ou $4 \times (-3) = +12$ (on trouverait $20$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Résoudre graphiquement",
        "partie": _P[2],
        "enonce": r"On a tracé la courbe d'une fonction $f$ définie sur $[-3\,;4]$ et la droite $d$ qui représente $g(x) = -\dfrac{1}{2}x - 1$ (figure). Associer chaque équation ou inéquation à son ensemble de solutions, lu sur la figure.",
        "figure": "a4_enonce",
        "gauche": [r"$f(x) = g(x)$", r"$f(x) \gt g(x)$", r"$f(x) = 0$", r"$f(x) \le 0$"],
        "droite": [r"$\{-2\,;2\,;3\}$", r"${]{-2}\,;2[} \cup {]3\,;4]}$", r"$\{-2\,;1\,;4\}$", r"$[-3\,;-2] \cup [1\,;4]$"],
        "explication": r"""1. **$f(x) = g(x)$** : on lit les abscisses des points communs à la courbe et à la droite $d$ : $-2$, $2$ et $3$.
2. **$f(x) \gt g(x)$** : la courbe est strictement au-dessus de $d$ entre $-2$ et $2$, puis entre $3$ et $4$ ($4$ compris : c'est la borne du domaine).
3. **Avec l'axe des abscisses** : $f(x) = 0$ en $-2$, $1$ et $4$ ; $f(x) \le 0$ là où la courbe est sous l'axe ou dessus, sur $[-3\,;-2]$ et sur $[1\,;4]$ (figure).

::: resultat
$f(x) = g(x) \to \{-2\,;2\,;3\}$ ; $f(x) \gt g(x) \to {]{-2}\,;2[} \cup {]3\,;4]}$ ; $f(x) = 0 \to \{-2\,;1\,;4\}$ ; $f(x) \le 0 \to [-3\,;-2] \cup [1\,;4]$.
:::

::: attention Erreur fréquente
Donner les ordonnées des points d'intersection ($0$ ; $-2$ ; $-2{,}5$) : les solutions sont des valeurs de $x$, lues sur l'axe des abscisses.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Images, antécédents et ensemble de définition",
        "partie": _P[0],
        "enonce": r"Soit $f(x) = x^2 - 6x + 5$, définie sur $\mathbb{R}$. Cocher les affirmations vraies.",
        "choix": [
            r"$0$ a deux antécédents par $f$ : $1$ et $5$",
            r"Le point $(6\,;11)$ appartient à la courbe de $f$",
            r"$-5$ a au moins un antécédent par $f$",
            r"Le nombre $2$ a deux images par $f$",
            r"La fonction $x \mapsto \dfrac{1}{f(x)}$ est définie sur $\mathbb{R} \setminus \{1\,;5\}$",
        ],
        "bonnes": [0, 4],
        "explication": r"""1. **Antécédents de $0$** : $f(x) = (x - 1)(x - 5)$ est nul pour $x = 1$ ou $x = 5$ : vrai.
2. **Point** : $f(6) = 36 - 36 + 5 = 5 \neq 11$ : faux.
3. **Antécédents de $-5$** : $f(x) = (x - 3)^2 - 4 \ge -4$, donc $f(x)$ ne vaut jamais $-5$ : faux (figure).
4. **Image** : un nombre n'a qu'une image, $f(2) = 4 - 12 + 5 = -3$ : faux.
5. **Ensemble de définition** : $\dfrac{1}{f(x)}$ est interdit quand $f(x) = 0$, c'est-à-dire en $1$ et en $5$ : vrai.

::: resultat
Vraies : $0$ a pour antécédents $1$ et $5$ ; $x \mapsto \dfrac{1}{f(x)}$ est définie sur $\mathbb{R} \setminus \{1\,;5\}$.
:::

::: attention Erreur fréquente
Confondre image et antécédent : un nombre peut avoir plusieurs antécédents (ou aucun), mais il a toujours une seule image.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : parité, tableau de signes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une fonction paire",
        "partie": _P[3],
        "enonce": r"Laquelle de ces fonctions, définies sur $\mathbb{R}$, est paire ?",
        "choix": [r"$x \mapsto x^4 - 3x^2$", r"$x \mapsto x^3 + 3x^2$", r"$x \mapsto 2x - 1$", r"$x \mapsto x^2 + x$"],
        "bonne": 0,
        "explication": r"""1. **Critère** : $f$ est paire si $f(-x) = f(x)$ pour tout réel $x$.
2. **Calcul** : $(-x)^4 - 3(-x)^2 = x^4 - 3x^2$ : la première fonction est paire.
3. **Contre-exemples** : pour $x^3 + 3x^2$, $1 \mapsto 4$ mais $-1 \mapsto 2$ ; pour $2x - 1$, $1 \mapsto 1$ mais $-1 \mapsto -3$ ; pour $x^2 + x$, $1 \mapsto 2$ mais $-1 \mapsto 0$ (figure).

::: resultat
$x \mapsto x^4 - 3x^2$ est paire : sa courbe est symétrique par rapport à l'axe des ordonnées.
:::

::: attention Erreur fréquente
Croire qu'une fonction est paire dès qu'elle contient un carré : $x^2 + x$ ne l'est pas, à cause du terme $x$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le signe d'une expression affine",
        "partie": _P[4],
        "enonce": r"$-2x + 6 \gt 0 \iff x \gt 3$.",
        "reponse": False,
        "explication": r"""1. **Valeur d'annulation** : $-2x + 6 = 0 \iff x = 3$.
2. **Signe** : le coefficient $a = -2$ est négatif, donc $-2x + 6$ est négatif à droite de $3$ et positif à gauche.
3. **Conclusion** : $-2x + 6 \gt 0 \iff x \lt 3$ (figure).

::: resultat
Faux : $-2x + 6 \gt 0 \iff x \lt 3$.
:::

::: attention Erreur fréquente
Diviser par $-2$ sans changer le sens de l'inégalité : $-2x \gt -6 \iff x \lt 3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une inéquation produit",
        "partie": _P[4],
        "enonce": r"L'inéquation $(x + 4)(x - 1) \le 0$ a pour ensemble de solutions un intervalle $[a\,;b]$. Quelle est la valeur de $a$ ?",
        "nature": "nombre",
        "reponses": ["-4"],
        "acceptees": ["-4"],
        "refusees": ["4", "1", "-1", "0"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de a",
        "explication": r"""1. **Valeurs d'annulation** : $x + 4 = 0 \iff x = -4$ et $x - 1 = 0 \iff x = 1$.
2. **Tableau de signes** : les deux facteurs ont un coefficient $a = 1 \gt 0$ ; le produit est négatif entre $-4$ et $1$ (figure).
3. **Bornes** : l'inégalité est large et le produit s'annule en $-4$ et en $1$ : les bornes sont comprises.

::: resultat
$S = [-4\,;1]$, donc $a = -4$.
:::

::: attention Erreur fréquente
Répondre $4$ : le facteur $x + 4$ s'annule en $-4$, pas en $4$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre avec un tableau de signes",
        "partie": _P[4],
        "enonce": r"On résout $(3x - 6)(x + 5) \lt 0$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"On cherche où chaque facteur s'annule : $3x - 6 = 0 \iff x = 2$ et $x + 5 = 0 \iff x = -5$",
            r"On range ces valeurs dans la première ligne du tableau : $-5$ puis $2$",
            r"Chaque facteur a le signe de son coefficient $a$ à droite de sa valeur d'annulation",
            r"La règle des signes donne un produit négatif entre $-5$ et $2$",
            r"$S = {]{-5}\,;2[}$",
        ],
        "explication": r"""1. **Annulation** : $3x - 6$ s'annule en $2$ et $x + 5$ en $-5$ ; on les range dans l'ordre croissant.
2. **Signes** : $3x - 6$ ($a = 3 \gt 0$) et $x + 5$ ($a = 1 \gt 0$) sont négatifs à gauche de leur valeur, positifs à droite.
3. **Règle des signes** : le produit est négatif sur ${]{-5}\,;2[}$ ; l'inégalité est stricte, les bornes sont exclues (figure).

::: resultat
$S = {]{-5}\,;2[}$.
:::

::: attention Erreur fréquente
Fermer les crochets : en $-5$ et en $2$, le produit vaut $0$, qui n'est pas strictement négatif.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fonctions paires et impaires",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"La fonction $x \mapsto x^3 - 4x$ est impaire",
            r"La courbe d'une fonction paire est symétrique par rapport à l'origine du repère",
            r"$f(x) = x^2 + 2x$ n'est pas paire, car $f(1) = 3$ et $f(-1) = -1$",
            r"La fonction $x \mapsto \dfrac{1}{x^2}$, définie sur $\mathbb{R} \setminus \{0\}$, est impaire",
            r"Si $f$ est impaire et définie en $0$, alors $f(0) = 0$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Impaire** : $(-x)^3 - 4(-x) = -x^3 + 4x = -(x^3 - 4x)$ : vrai (figure).
2. **Symétrie** : une fonction paire a une courbe symétrique par rapport à l'axe des ordonnées ; la symétrie par rapport à l'origine est celle d'une fonction impaire : faux.
3. **Contre-exemple** : $f(-1) = 1 - 2 = -1 \neq 3 = f(1)$ ; un seul contre-exemple suffit : vrai.
4. **Inverse du carré** : $\dfrac{1}{(-x)^2} = \dfrac{1}{x^2}$ : la fonction est paire ; elle n'est pas impaire, car $\dfrac{1}{x^2} \gt 0$ : faux.
5. **En $0$** : $f(-0) = -f(0)$ s'écrit $f(0) = -f(0)$, donc $2f(0) = 0$ : vrai.

::: resultat
Vraies : $x \mapsto x^3 - 4x$ est impaire ; le contre-exemple montre que $x^2 + 2x$ n'est pas paire ; $f(0) = 0$ pour une fonction impaire.
:::

::: attention Erreur fréquente
Confondre les deux symétries : paire ↔ axe des ordonnées, impaire ↔ origine du repère.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : quotients, modéliser, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un quotient nul",
        "partie": _P[5],
        "enonce": r"Quel est l'ensemble des solutions de l'équation $\dfrac{x - 6}{x + 2} = 0$ ?",
        "choix": [r"$\{6\}$", r"$\{-2\}$", r"$\{-2\,;6\}$", "aucune solution"],
        "bonne": 0,
        "explication": r"""1. **Valeur interdite** : $x + 2 = 0 \iff x = -2$.
2. **Quotient nul** : le numérateur doit être nul, $x - 6 = 0 \iff x = 6$, et $6 \neq -2$.
3. **Conclusion** : $S = \{6\}$ (figure).

::: resultat
$S = \{6\}$.
:::

::: attention Erreur fréquente
Donner $-2$ : cette valeur annule le dénominateur, le quotient n'y existe pas.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le domaine d'étude d'une situation",
        "partie": _P[6],
        "enonce": r"Une piscine contient déjà $5$ m$^3$ d'eau ; on la remplit à raison de $12$ m$^3$ par heure jusqu'à ce qu'elle soit pleine, à $65$ m$^3$. Le volume au bout de $t$ heures est $V(t) = 12t + 5$, et le domaine d'étude est $[0\,;5]$.",
        "reponse": True,
        "explication": r"""1. **Début** : $t = 0$ au début du remplissage, et $V(0) = 5$.
2. **Fin** : $V(t) = 65 \iff 12t = 60 \iff t = 5$.
3. **Domaine** : la formule ne décrit la situation qu'entre le début et la fin du remplissage, pour $t \in [0\,;5]$ (figure).

::: resultat
Vrai : le domaine d'étude est $[0\,;5]$.
:::

::: attention Erreur fréquente
Garder $t \ge 0$ : au-delà de $5$ heures, la piscine déborde et la formule ne décrit plus la situation.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une équation quotient",
        "partie": _P[5],
        "enonce": r"Résoudre l'équation $\dfrac{2x + 7}{x - 1} = 3$. Quelle est sa solution ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["1", "-10", "8", "3"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "solution",
        "explication": r"""1. **Valeur interdite** : $x - 1 = 0 \iff x = 1$.
2. **Se ramener à une équation sans quotient** : pour $x \neq 1$, $2x + 7 = 3(x - 1) = 3x - 3$, donc $x = 10$.
3. **Contrôle** : $10 \neq 1$ et $\dfrac{2 \times 10 + 7}{10 - 1} = \dfrac{27}{9} = 3$ (figure).

::: resultat
$S = \{10\}$.
:::

::: attention Erreur fréquente
Oublier de distribuer le $3$ : $2x + 7 = 3x - 1$ donnerait $8$, qui ne vérifie pas l'équation.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quotient ou produit : les crochets",
        "partie": _P[5],
        "enonce": r"Associer chaque équation ou inéquation à son ensemble de solutions.",
        "gauche": [r"$\dfrac{x - 4}{x + 3} \ge 0$", r"$\dfrac{x - 4}{x + 3} \lt 0$", r"$\dfrac{x - 4}{x + 3} = 0$", r"$(x - 4)(x + 3) \le 0$"],
        "droite": [r"${]{-\infty}\,;-3[} \cup {[4\,;+\infty[}$", r"${]{-3}\,;4[}$", r"$\{4\}$", r"$[-3\,;4]$"],
        "explication": r"""1. **Valeurs** : $x - 4$ s'annule en $4$ ; $x + 3$ s'annule en $-3$, valeur interdite du quotient.
2. **Tableau de signes** : le quotient est positif sur ${]{-\infty}\,;-3[}$ et sur ${]4\,;+\infty[}$, négatif sur ${]{-3}\,;4[}$ ; double barre en $-3$ (figure).
3. **Crochets** : en $4$, le quotient vaut $0$ (compris pour $\ge$) ; $-3$ est toujours exclu pour le quotient, mais compris pour le produit, qui y vaut $0$.

::: resultat
$\ge 0 \to {]{-\infty}\,;-3[} \cup {[4\,;+\infty[}$ ; $\lt 0 \to {]{-3}\,;4[}$ ; $= 0 \to \{4\}$ ; produit $\le 0 \to [-3\,;4]$.
:::

::: attention Erreur fréquente
Fermer le crochet en $-3$ pour le quotient parce que l'inégalité est large : une valeur interdite n'est jamais solution.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[7],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour résoudre $f(x) \ge g(x)$, on lit les abscisses des points où $\mathcal{C}_f$ est au-dessus de $\mathcal{C}_g$ ou la coupe",
            r"Pour $\dfrac{x + 7}{x - 2} \ge 0$, on ferme le crochet en $2$, car l'inégalité est large",
            r"Une lecture graphique donne toujours la valeur exacte des solutions",
            r"Pour montrer qu'une fonction n'est pas paire, un seul contre-exemple suffit",
            r"$x^2 \gt 9 \iff x \gt 3$",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Lecture** : $f(x) \ge g(x)$ correspond aux points où $\mathcal{C}_f$ est au-dessus de $\mathcal{C}_g$, ou sur elle aux points d'intersection : vrai (figure).
2. **Valeur interdite** : $2$ annule le dénominateur ; il n'est jamais solution : faux.
3. **Précision** : une lecture graphique est approchée ; on la confirme par le calcul : faux.
4. **Contre-exemple** : il suffit d'un $x$ tel que $f(-x) \neq f(x)$ : vrai.
5. **Carré** : $x^2 - 9 = (x - 3)(x + 3) \gt 0 \iff x \lt -3$ ou $x \gt 3$ ; $x = -4$ convient aussi : faux.

::: resultat
Vraies : la lecture de $f(x) \ge g(x)$ ; un contre-exemple suffit pour montrer qu'une fonction n'est pas paire.
:::

::: attention Erreur fréquente
Résoudre $x^2 \gt 9$ comme une inéquation du premier degré : on factorise et l'on fait un tableau de signes.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Image, antécédent et lecture graphique",
        "intro": "Calculer une image, trouver une valeur interdite, un point d'une courbe, résoudre graphiquement.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Parité et tableaux de signes",
        "intro": "Reconnaître une fonction paire ou impaire, résoudre une inéquation produit avec un tableau de signes.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Quotients, modélisation et réflexes",
        "intro": "Équations et inéquations quotients, domaine d'une situation, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
