# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Se constituer un répertoire de fonctions de référence » (mathématiques Seconde, notion 171).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes de référence tracées point par point dans un repère quadrillé, droites
y = k, ensembles de solutions surlignés, droites graduées, tableaux). Vérifications : verif_quiz.py.
Parties = sections I à X du cours (cours_217.txt) ; 10 parties → quiz _P[0:3], _P[3:6], _P[6:10].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : f(x) = −3x + 5 lue,
(−1,7)² et (−1,3)², 1/x = −0,8, x² = 0,81, 1/x > 5, |x| = 3,2, √x = 3,5, |x − 9| ≤ 2,4, x³ > −1,331,
√x < 0,8, x = 0,6, −2,6 et −2,4, balayage de √11, √7,1 / 1/0,7 / (−1,8)² / (−0,7)³ ; épreuve : des boîtes cubiques.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_171", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 171,
    "titre": "Se constituer un répertoire de fonctions de référence",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : affine, carré, inverse
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire l'expression d'une fonction affine",
        "partie": _P[0],
        "enonce": r"La droite tracée (figure) représente une fonction affine $f$. Quelle est son expression ?",
        "figure": "a1_enonce",
        "choix": [r"$f(x) = -3x + 5$", r"$f(x) = 5x - 3$", r"$f(x) = 3x + 5$", r"$f(x) = -\dfrac{1}{3}x + 5$"],
        "bonne": 0,
        "explication": r"""1. **Ordonnée à l'origine** : la droite coupe l'axe des ordonnées au point $(0\,;5)$, donc $p = 5$.
2. **Coefficient directeur** : de $(0\,;5)$ à $(2\,;-1)$, on avance de $2$ et on descend de $6$ : $m = \dfrac{-1 - 5}{2 - 0} = \dfrac{-6}{2} = -3$.
3. **Contrôle** : $f(2) = -3 \times 2 + 5 = -1$ ; et $m \lt 0$ : la droite descend (figure).

::: resultat
$f(x) = -3x + 5$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{\Delta x}{\Delta y}$ au lieu de $\dfrac{\Delta y}{\Delta x}$ (on trouverait $-\dfrac{1}{3}$), ou oublier le signe : une droite qui descend a un coefficient directeur négatif.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux carrés de nombres négatifs",
        "partie": _P[1],
        "enonce": r"$(-1{,}7)^2 \lt (-1{,}3)^2$.",
        "reponse": False,
        "explication": r"""1. **Intervalle** : $-1{,}7$ et $-1{,}3$ sont dans ${]{-\infty}\,;0]}$, où la fonction carré est décroissante.
2. **Ordre inversé** : $-1{,}7 \lt -1{,}3$, donc $(-1{,}7)^2 \gt (-1{,}3)^2$.
3. **Contrôle** : $(-1{,}7)^2 = 2{,}89$ et $(-1{,}3)^2 = 1{,}69$ (figure).

::: resultat
Faux : $(-1{,}7)^2 \gt (-1{,}3)^2$.
:::

::: attention Erreur fréquente
Garder l'ordre de $-1{,}7 \lt -1{,}3$ : sur les nombres négatifs, la fonction carré renverse l'ordre (le nombre le plus éloigné de $0$ a le plus grand carré).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un point de l'hyperbole",
        "partie": _P[2],
        "enonce": r"Le point $M$ de l'hyperbole d'équation $y = \dfrac{1}{x}$ a pour ordonnée $-0{,}8$. Quelle est son abscisse ?",
        "nature": "nombre",
        "reponses": ["-1,25"],
        "acceptees": ["-1,25", "-5/4"],
        "refusees": ["1,25", "-0,8", "0,8", "-1,2"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "abscisse de M",
        "explication": r"""1. **Équation** : l'abscisse $x$ de $M$ vérifie $\dfrac{1}{x} = -0{,}8$, avec $x \neq 0$.
2. **Résolution** : $-0{,}8 \neq 0$, donc une seule solution : $x = \dfrac{1}{-0{,}8} = -\dfrac{10}{8} = -1{,}25$.
3. **Contrôle** : $\dfrac{1}{-1{,}25} = -0{,}8$ ; $x$ et $\dfrac{1}{x}$ ont le même signe, $M$ est sur la branche de gauche (figure).

::: resultat
$x = -1{,}25$ : $M(-1{,}25\,;-0{,}8)$.
:::

::: attention Erreur fréquente
Oublier le signe et répondre $1{,}25$ : $\dfrac{1}{x}$ a toujours le signe de $x$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Équations et inéquations avec un carré",
        "partie": _P[1],
        "enonce": r"Associer chaque équation ou inéquation à son ensemble de solutions.",
        "gauche": [r"$x^2 = 0{,}81$", r"$x^2 = -0{,}81$", r"$x^2 \le 0{,}81$", r"$x^2 \gt 0{,}81$"],
        "droite": [r"$-0{,}9$ et $0{,}9$", "aucune solution", r"$[-0{,}9\,;0{,}9]$",
                   r"${]{-\infty}\,;-0{,}9[} \cup {]0{,}9\,;+\infty[}$"],
        "explication": r"""1. **Racine** : $0{,}81 = 0{,}9^2$, donc $\sqrt{0{,}81} = 0{,}9$ (et non $0{,}09$).
2. **Équations** : $x^2 = 0{,}81$ a deux solutions opposées, $-0{,}9$ et $0{,}9$ ; $x^2 = -0{,}81$ n'en a aucune, car un carré n'est jamais négatif.
3. **Inéquations** : on compare la parabole à la droite $y = 0{,}81$ : elle est sous la droite (ou la touche) pour $-0{,}9 \le x \le 0{,}9$, strictement au-dessus pour $x \lt -0{,}9$ ou $x \gt 0{,}9$ (figure).

::: resultat
$x^2 = 0{,}81 \to -0{,}9$ et $0{,}9$ ; $x^2 = -0{,}81 \to$ aucune solution ; $x^2 \le 0{,}81 \to [-0{,}9\,;0{,}9]$ ; $x^2 \gt 0{,}81 \to {]{-\infty}\,;-0{,}9[} \cup {]0{,}9\,;+\infty[}$.
:::

::: attention Erreur fréquente
Écrire $x^2 \le 0{,}81 \iff x \le 0{,}9$ : $x = -2$ vérifie $x \le 0{,}9$, mais $(-2)^2 = 4 \gt 0{,}81$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La fonction inverse : variations et inéquations",
        "partie": _P[2],
        "enonce": r"On considère la fonction inverse $f : x \mapsto \dfrac{1}{x}$. Cocher les affirmations vraies.",
        "choix": [
            r"$\dfrac{1}{x} \gt 5 \iff 0 \lt x \lt 0{,}2$",
            r"$\dfrac{1}{-5} \lt \dfrac{1}{-2}$",
            r"L'équation $\dfrac{1}{x} = 0$ a pour solution $x = 0$",
            r"La courbe de $f$ est symétrique par rapport à l'origine du repère",
            r"$\dfrac{1}{x} \le -2 \iff x \ge -0{,}5$",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Inéquation** : si $x \lt 0$, $\dfrac{1}{x} \lt 0 \lt 5$ : aucun réel négatif ne convient ; si $x \gt 0$, $\dfrac{1}{x} \gt 5 = \dfrac{1}{0{,}2}$ et $f$ est décroissante sur ${]0\,;+\infty[}$, donc $x \lt 0{,}2$ : vrai (figure).
2. **Comparaison** : $-5 \lt -2$ dans ${]{-\infty}\,;0[}$ où $f$ décroît, donc $\dfrac{1}{-5} \gt \dfrac{1}{-2}$ ($-0{,}2 \gt -0{,}5$) : faux.
3. **Équation** : un quotient de numérateur $1$ n'est jamais nul, et $0$ n'a pas d'inverse : faux.
4. **Symétrie** : $\dfrac{1}{-x} = -\dfrac{1}{x}$, la courbe est symétrique par rapport à $O$ : vrai.
5. **Dernière inéquation** : $\dfrac{1}{x} \le -2$ impose $x \lt 0$, puis $x \ge -0{,}5$ ; l'ensemble est $[-0{,}5\,;0[$ et $x = 1$ ne convient pas : faux.

::: resultat
Vraies : $\dfrac{1}{x} \gt 5 \iff 0 \lt x \lt 0{,}2$ ; la courbe est symétrique par rapport à $O$.
:::

::: attention Erreur fréquente
Résoudre une inéquation avec $\dfrac{1}{x}$ sans séparer les deux branches : le signe de $x$ change tout.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : valeur absolue, racine carrée, cube
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une équation avec une valeur absolue",
        "partie": _P[3],
        "enonce": r"Quelles sont les solutions de l'équation $\lvert x \rvert = 3{,}2$ ?",
        "choix": [r"$-3{,}2$ et $3{,}2$", r"$3{,}2$ seulement", r"$-3{,}2$ seulement", "aucune solution"],
        "bonne": 0,
        "explication": r"""1. **Distance** : $\lvert x \rvert$ est la distance de $x$ à $0$ sur une droite graduée.
2. **Deux nombres** : $3{,}2 \gt 0$, et deux réels sont à la distance $3{,}2$ de $0$ : $-3{,}2$ et $3{,}2$.
3. **Graphiquement** : la droite $y = 3{,}2$ coupe le « V » en deux points d'abscisses $-3{,}2$ et $3{,}2$ (figure).

::: resultat
Deux solutions : $-3{,}2$ et $3{,}2$.
:::

::: attention Erreur fréquente
Oublier la solution négative : $\lvert -3{,}2 \rvert = 3{,}2$ aussi.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une équation avec une racine carrée",
        "partie": _P[4],
        "enonce": r"L'équation $\sqrt{x} = 3{,}5$ a pour solution $x = 12{,}25$.",
        "reponse": True,
        "explication": r"""1. **Propriété** : si $k \ge 0$, l'équation $\sqrt{x} = k$ a une seule solution, $x = k^2$.
2. **Calcul** : $3{,}5^2 = 12{,}25$.
3. **Contrôle** : $\sqrt{12{,}25} = 3{,}5$, car $3{,}5 \ge 0$ et $3{,}5^2 = 12{,}25$ (figure).

::: resultat
Vrai : $x = 12{,}25$.
:::

::: attention Erreur fréquente
Prendre la racine de $3{,}5$ ($\approx 1{,}87$) ou la moitié ($1{,}75$) : on cherche le nombre dont la racine vaut $3{,}5$, c'est son carré.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Distance entre deux réels",
        "partie": _P[3],
        "enonce": r"L'inéquation $\lvert x - 9 \rvert \le 2{,}4$ équivaut à $a \le x \le b$. Quelle est la valeur de $b$ ?",
        "nature": "nombre",
        "reponses": ["11,4"],
        "acceptees": ["11,4"],
        "refusees": ["6,6", "2,4", "9", "-6,6"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de b",
        "explication": r"""1. **Distance** : $\lvert x - 9 \rvert$ est la distance entre $x$ et $9$ sur une droite graduée.
2. **Intervalle** : être à distance au plus $2{,}4$ de $9$, c'est être entre $9 - 2{,}4 = 6{,}6$ et $9 + 2{,}4 = 11{,}4$.
3. **Conclusion** : $\lvert x - 9 \rvert \le 2{,}4 \iff 6{,}6 \le x \le 11{,}4$ (figure).

::: resultat
$b = 11{,}4$ (et $a = 6{,}6$).
:::

::: attention Erreur fréquente
Répondre $2{,}4$ : c'est le rayon de l'intervalle, pas sa borne ; le centre de l'intervalle est $9$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une inéquation avec un cube",
        "partie": _P[5],
        "enonce": r"On résout l'inéquation $x^3 \gt -1{,}331$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"On remarque que $(-1{,}1)^3 = -1{,}331$",
            r"L'inéquation s'écrit $x^3 \gt (-1{,}1)^3$",
            r"La fonction cube est croissante sur $\mathbb{R}$ : elle conserve l'ordre",
            r"Donc $x^3 \gt (-1{,}1)^3 \iff x \gt -1{,}1$",
            r"$S = {]{-1{,}1}\,;+\infty[}$",
        ],
        "explication": r"""1. **Écrire $-1{,}331$ comme un cube** : $1{,}1^3 = 1{,}331$, donc $(-1{,}1)^3 = -1{,}331$ (le cube d'un nombre négatif est négatif).
2. **Sens de variation** : la fonction cube est croissante sur $\mathbb{R}$ ; deux nombres et leurs cubes sont rangés dans le même ordre.
3. **Conclusion** : $x^3 \gt (-1{,}1)^3 \iff x \gt -1{,}1$ (figure).

::: resultat
$S = {]{-1{,}1}\,;+\infty[}$.
:::

::: attention Erreur fréquente
Écrire $x \lt -1{,}1$ en « inversant » à cause du signe moins : la fonction cube est croissante, l'ordre est conservé.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La fonction racine carrée",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$\sqrt{x} \lt 0{,}8 \iff 0 \le x \lt 0{,}64$",
            r"$\sqrt{5{,}02} \lt \sqrt{5{,}2}$",
            r"L'équation $\sqrt{x} = -0{,}8$ a pour solution $x = 0{,}64$",
            r"Pour tout réel $x \ge 0$, $\sqrt{x} \le x$",
            r"La fonction racine carrée est définie sur $\mathbb{R}$",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Inéquation** : la fonction racine carrée est croissante sur $[0\,;+\infty[$ et $0{,}8 = \sqrt{0{,}64}$ ; avec la condition $x \ge 0$, $\sqrt{x} \lt 0{,}8 \iff 0 \le x \lt 0{,}64$ : vrai (figure).
2. **Comparaison** : $0 \le 5{,}02 \lt 5{,}2$ et la fonction est croissante, donc $\sqrt{5{,}02} \lt \sqrt{5{,}2}$ : vrai.
3. **Racine négative** : une racine carrée n'est jamais négative, $\sqrt{x} = -0{,}8$ n'a aucune solution : faux.
4. **Racine et nombre** : pour $x = 0{,}16$, $\sqrt{0{,}16} = 0{,}4 \gt 0{,}16$ : faux.
5. **Ensemble de définition** : $\sqrt{x}$ n'existe que pour $x \ge 0$ : faux.

::: resultat
Vraies : $\sqrt{x} \lt 0{,}8 \iff 0 \le x \lt 0{,}64$ ; $\sqrt{5{,}02} \lt \sqrt{5{,}2}$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{x} \lt 0{,}8 \iff x \lt 0{,}64$ sans la condition $x \ge 0$ : $x = -1$ n'a pas de racine carrée.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : comparer, résoudre, balayage, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ranger x, x² et x³",
        "partie": _P[7],
        "enonce": r"Pour $x = 0{,}6$, comment sont rangés $x$, $x^2$ et $x^3$ ?",
        "choix": [r"$x^3 \lt x^2 \lt x$", r"$x \lt x^2 \lt x^3$", r"$x^2 \lt x \lt x^3$", r"$x \lt x^3 \lt x^2$"],
        "bonne": 0,
        "explication": r"""1. **Position** : $0 \le 0{,}6 \le 1$ ; sur $[0\,;1]$, on sait que $x^3 \le x^2 \le x$.
2. **Calcul** : $0{,}6^2 = 0{,}36$ et $0{,}6^3 = 0{,}216$, donc $0{,}216 \lt 0{,}36 \lt 0{,}6$.
3. **Lecture** : sur la verticale d'abscisse $0{,}6$, la courbe de $x^3$ est la plus basse et la droite $y = x$ la plus haute (figure).

::: resultat
$x^3 \lt x^2 \lt x$.
:::

::: attention Erreur fréquente
Croire qu'élever à une puissance fait toujours grandir : entre $0$ et $1$, c'est l'inverse.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer deux inverses",
        "partie": _P[6],
        "enonce": r"Comme $-2{,}6 \lt -2{,}4$, on a $\dfrac{1}{-2{,}6} \lt \dfrac{1}{-2{,}4}$.",
        "reponse": False,
        "explication": r"""1. **Intervalle** : $-2{,}6$ et $-2{,}4$ sont dans ${]{-\infty}\,;0[}$, où la fonction inverse est décroissante.
2. **Ordre inversé** : $-2{,}6 \lt -2{,}4$, donc $\dfrac{1}{-2{,}6} \gt \dfrac{1}{-2{,}4}$.
3. **Contrôle** : $\dfrac{1}{-2{,}6} \approx -0{,}385$ et $\dfrac{1}{-2{,}4} \approx -0{,}417$ (figure).

::: resultat
Faux : $\dfrac{1}{-2{,}6} \gt \dfrac{1}{-2{,}4}$.
:::

::: attention Erreur fréquente
Garder l'ordre : une fonction décroissante renverse l'ordre, même entre deux nombres négatifs.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un balayage pour encadrer une racine",
        "partie": _P[8],
        "enonce": r"""On adapte le balayage du cours pour encadrer $\sqrt{11}$ :

```python
x = 3
while x**2 < 11:
    x = x + 0.1
```

Quelle est la valeur de `x` à la fin de la boucle (arrondie au dixième) ?""",
        "nature": "nombre",
        "reponses": ["3,4"],
        "acceptees": ["3,4"],
        "refusees": ["3,3", "3,5", "11", "3,32"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur de x",
        "explication": r"""1. **Départ** : $3^2 = 9 \lt 11$, la boucle tourne ; $x$ prend les valeurs $3{,}1$ ; $3{,}2$ ; $3{,}3$…
2. **Dernier tour** : $3{,}3^2 = 10{,}89 \lt 11$, donc on ajoute encore le pas : $x = 3{,}4$.
3. **Arrêt** : $3{,}4^2 = 11{,}56 \ge 11$, la boucle s'arrête ; d'où $3{,}3 \lt \sqrt{11} \lt 3{,}4$ (figure).

::: resultat
$x = 3{,}4$ ; encadrement $3{,}3 \lt \sqrt{11} \lt 3{,}4$.
:::

::: attention Erreur fréquente
Répondre $3{,}3$, dernière valeur pour laquelle $x^2 \lt 11$ : la boucle ajoute encore le pas avant de tester à nouveau.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Justifier une comparaison",
        "partie": _P[6],
        "enonce": r"Associer chaque comparaison, qui est juste, à la propriété qui la justifie.",
        "gauche": [r"$\sqrt{7{,}1} \lt \sqrt{7{,}3}$", r"$\dfrac{1}{0{,}7} \gt \dfrac{1}{0{,}9}$",
                   r"$(-1{,}8)^2 \gt (-1{,}6)^2$", r"$(-0{,}7)^3 \lt (-0{,}6)^3$"],
        "droite": [r"racine carrée croissante sur $[0\,;+\infty[$", r"inverse décroissante sur ${]0\,;+\infty[}$",
                   r"carré décroissante sur ${]{-\infty}\,;0]}$", r"cube croissante sur $\mathbb{R}$"],
        "explication": r"""1. **Méthode** : $a$ et $b$ sont dans un même intervalle où $f$ est monotone ; croissante : même ordre ; décroissante : ordre inversé.
2. **Ordre conservé** : $7{,}1 \lt 7{,}3$ donne $\sqrt{7{,}1} \lt \sqrt{7{,}3}$ ; $-0{,}7 \lt -0{,}6$ donne $(-0{,}7)^3 \lt (-0{,}6)^3$ (fonctions croissantes).
3. **Ordre inversé** : $0{,}7 \lt 0{,}9$ donne $\dfrac{1}{0{,}7} \gt \dfrac{1}{0{,}9}$ ; $-1{,}8 \lt -1{,}6 \le 0$ donne $(-1{,}8)^2 \gt (-1{,}6)^2$ (figure).

::: resultat
$\sqrt{7{,}1} \lt \sqrt{7{,}3}$ : racine carrée croissante ; $\dfrac{1}{0{,}7} \gt \dfrac{1}{0{,}9}$ : inverse décroissante ; $(-1{,}8)^2 \gt (-1{,}6)^2$ : carré décroissante sur ${]{-\infty}\,;0]}$ ; $(-0{,}7)^3 \lt (-0{,}6)^3$ : cube croissante.
:::

::: attention Erreur fréquente
Justifier $(-1{,}8)^2 \gt (-1{,}6)^2$ par « la fonction carré est croissante » : elle ne l'est que sur $[0\,;+\infty[$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[9],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$x^2 \ge 12{,}25 \iff x \ge 3{,}5$",
            r"$\lvert x \rvert \lt 6 \iff -6 \lt x \lt 6$",
            r"Si $0 \lt a \lt b$, alors $a^3 \lt b^3$",
            r"$\dfrac{1}{x} \ge 4 \iff x \le 0{,}25$",
            r"Pour tout réel $x$ de $[0\,;1]$, $x^2 \ge x$",
        ],
        "bonnes": [1, 2],
        "explication": r"""1. **Carré** : $x^2 \ge 12{,}25 \iff x \le -3{,}5$ ou $x \ge 3{,}5$ ; $x = -4$ convient aussi : faux.
2. **Valeur absolue** : les réels à distance de $0$ strictement inférieure à $6$ forment ${]{-6}\,;6[}$ : vrai.
3. **Cube** : la fonction cube est croissante, l'ordre est conservé : vrai.
4. **Inverse** : $\dfrac{1}{x} \ge 4$ impose $x \gt 0$, puis $x \le 0{,}25$, d'où ${]0\,;0{,}25]}$ ; $x = -1$ vérifie $x \le 0{,}25$ mais pas l'inéquation : faux.
5. **Puissances** : sur $[0\,;1]$, $x^2 \le x$ (par exemple $0{,}3^2 = 0{,}09 \lt 0{,}3$) : faux (figure).

::: resultat
Vraies : $\lvert x \rvert \lt 6 \iff -6 \lt x \lt 6$ ; si $0 \lt a \lt b$, alors $a^3 \lt b^3$.
:::

::: attention Erreur fréquente
Résoudre $x^2 \ge k$ comme une inéquation du premier degré : la solution a deux morceaux, de part et d'autre de $0$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fonctions affines, carré et inverse",
        "intro": "Lire une fonction affine, comparer des carrés, résoudre avec le carré et l'inverse.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Valeur absolue, racine carrée et cube",
        "intro": "Équations et inéquations avec une valeur absolue, une racine carrée et un cube.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Comparer, encadrer et les réflexes",
        "intro": "Ranger x, x² et x³, comparer des images, un balayage, les réflexes du chapitre.",
        "duree": 8,
        "parties": _P[6:10],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
