# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Étudier les variations et les extremums d'une fonction » (mathématiques Seconde, notion 173).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes tracées point par point dans un repère quadrillé, tableaux de variations,
cordes d'une courbe, patron de la boîte, tableaux). Vérifications : verif_quiz.py.
Parties = sections I à VIII du cours (cours_225.txt) ; 8 parties → quiz _P[0:3], _P[3:5], _P[5:8].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : f croissante sur [−4 ; 6],
g(x) = 7 − 0,5x, le tableau (−4 ; 1) (−1 ; 5) (3 ; −3) (6 ; 2), la courbe par (−3 ; 1) (−1 ; 4) (2 ; −2) (4 ; 3) (5 ; 2),
h(x) = −4x + 9, le balayage de −x² + 6x − 4, g(x) = 2x² − 7, le rectangle de périmètre 28, x² − 3 et 0,5x² (cordes),
3 − (x + 2)², (x − 1)² − 6, 2x + 1, 5 + (x − 4)² ; épreuve : la boîte sans couvercle.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_173", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 173,
    "titre": "Étudier les variations et les extremums d'une fonction",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : sens de variation, tableau, fonctions affines
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une fonction croissante",
        "partie": _P[0],
        "enonce": r"Une fonction $f$ est croissante sur $[-4\,;6]$. Que peut-on affirmer ?",
        "choix": [r"$f(-1) \le f(3)$", r"$f(-1) \ge f(3)$", r"$f(-1) = f(3)$", r"On ne peut pas comparer $f(-1)$ et $f(3)$"],
        "bonne": 0,
        "explication": r"""1. **Les nombres** : $-1$ et $3$ sont dans $[-4\,;6]$, avec $-1 \lt 3$.
2. **La définition** : $f$ croissante sur $[-4\,;6]$ signifie que, pour $u \lt v$ dans cet intervalle, $f(u) \le f(v)$.
3. **Application** : avec $u = -1$ et $v = 3$, on obtient $f(-1) \le f(3)$ : l'ordre est conservé (figure).

::: resultat
$f(-1) \le f(3)$.
:::

::: attention Erreur fréquente
Choisir « on ne peut pas comparer » : sans connaître $f$, la croissance sur un intervalle qui contient $-1$ et $3$ suffit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le signe du coefficient directeur",
        "partie": _P[2],
        "enonce": r"La fonction $g(x) = 7 - 0{,}5x$ est strictement croissante sur $\mathbb{R}$.",
        "reponse": False,
        "explication": r"""1. **Forme affine** : $g(x) = -0{,}5x + 7$, de coefficient directeur $m = -0{,}5$.
2. **Propriété** : $m \lt 0$, donc $g$ est strictement décroissante sur $\mathbb{R}$.
3. **Contrôle** : $2 \lt 8$ mais $g(2) = 6 \gt g(8) = 3$ (figure).

::: resultat
Faux : $g$ est strictement décroissante sur $\mathbb{R}$, car $m = -0{,}5 \lt 0$.
:::

::: attention Erreur fréquente
Lire le signe du nombre $7$ au lieu de celui du coefficient de $x$ : c'est $m$, ici $-0{,}5$, qui donne le sens de variation.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un extremum sur un intervalle",
        "partie": _P[1],
        "enonce": r"Voici le tableau de variations d'une fonction $f$ définie sur $[-4\,;6]$ (figure). Quel est le maximum de $f$ sur l'intervalle $[3\,;6]$ ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["5", "6", "-3", "3"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "maximum",
        "explication": r"""1. **Le bon morceau du tableau** : sur $[3\,;6]$, la flèche monte de $f(3) = -3$ à $f(6) = 2$ : $f$ est croissante.
2. **Où est le maximum** : une fonction croissante est la plus grande à la borne de droite, en $x = 6$ (figure).
3. **Valeur** : le maximum est $f(6) = 2$.

::: resultat
Sur $[3\,;6]$, le maximum de $f$ est $2$, atteint en $x = 6$.
:::

::: attention Erreur fréquente
Répondre $5$, le maximum sur tout $[-4\,;6]$, ou $6$, l'endroit où le maximum est atteint : le maximum est une valeur de $f(x)$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire des extremums sur une courbe",
        "partie": _P[1],
        "enonce": r"On a tracé la courbe d'une fonction $f$ définie sur $[-3\,;5]$ (figure). Associer chaque extremum à sa valeur et à l'endroit où il est atteint.",
        "figure": "a4_enonce",
        "gauche": [r"Maximum de $f$ sur $[-3\,;5]$", r"Minimum de $f$ sur $[-3\,;5]$", r"Maximum de $f$ sur $[2\,;5]$", r"Minimum de $f$ sur $[-3\,;0]$"],
        "droite": [r"$4$, atteint en $-1$", r"$-2$, atteint en $2$", r"$3$, atteint en $4$", r"$1$, atteint en $-3$"],
        "explication": r"""1. **Sur $[-3\,;5]$** : le point le plus haut de la courbe est $(-1\,;4)$, le plus bas est $(2\,;-2)$.
2. **Sur $[2\,;5]$** : on ne garde que la partie de la courbe à droite de $x = 2$ ; son point le plus haut est $(4\,;3)$.
3. **Sur $[-3\,;0]$** : la courbe monte de $(-3\,;1)$ à $(-1\,;4)$ puis redescend jusqu'à environ $2{,}4$ en $0$ ; le point le plus bas est la borne $(-3\,;1)$ (figure).

::: resultat
Max sur $[-3\,;5]$ : $4$ en $-1$ ; min sur $[-3\,;5]$ : $-2$ en $2$ ; max sur $[2\,;5]$ : $3$ en $4$ ; min sur $[-3\,;0]$ : $1$ en $-3$.
:::

::: attention Erreur fréquente
Chercher les extremums seulement aux « sommets » de la courbe : sur $[-3\,;0]$, le minimum est atteint à une borne.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fonction affine sur un intervalle",
        "partie": _P[2],
        "enonce": r"Soit $h(x) = -4x + 9$, étudiée sur $[-1\,;3]$. Cocher les affirmations vraies.",
        "choix": [
            r"$h$ est strictement décroissante sur $[-1\,;3]$",
            r"Sur $[-1\,;3]$, le maximum de $h$ est $13$, atteint en $-1$",
            r"Sur $[-1\,;3]$, le minimum de $h$ est $3$, atteint en $-3$",
            r"Le taux d'accroissement de $h$ entre $0$ et $2$ vaut $4$",
            r"$h(0{,}5) \lt h(1{,}5)$",
        ],
        "bonnes": [0, 1],
        "explication": r"""1. **Sens de variation** : $m = -4 \lt 0$, donc $h$ est strictement décroissante : vrai ; d'où $h(0{,}5) \gt h(1{,}5)$ : faux.
2. **Extremums aux bornes** : décroissante, $h$ est maximale en $-1$, $h(-1) = 4 + 9 = 13$ : vrai ; minimale en $3$, $h(3) = -12 + 9 = -3$ : le minimum est $-3$, atteint en $3$ (pas l'inverse) : faux (figure).
3. **Taux d'accroissement** : $\dfrac{h(2) - h(0)}{2 - 0} = \dfrac{1 - 9}{2} = -4$, et non $4$ : faux.

::: resultat
Vraies : $h$ strictement décroissante ; maximum $13$ atteint en $-1$.
:::

::: attention Erreur fréquente
Échanger la valeur du minimum ($-3$) et l'endroit où il est atteint ($3$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fonctions de référence, Python
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fonctions de référence",
        "partie": _P[3],
        "enonce": r"Laquelle de ces fonctions est strictement décroissante sur ${]0\,;+\infty[}$ ?",
        "choix": [r"$x \mapsto \dfrac{1}{x}$", r"$x \mapsto x^2$", r"$x \mapsto \lvert x \rvert$", r"$x \mapsto 3x + 2$"],
        "bonne": 0,
        "explication": r"""1. **Inverse** : elle est strictement décroissante sur ${]0\,;+\infty[}$ : par exemple $0{,}5 \lt 2$ et $\dfrac{1}{0{,}5} = 2 \gt \dfrac{1}{2} = 0{,}5$ (figure).
2. **Carré et valeur absolue** : toutes deux sont strictement croissantes sur $[0\,;+\infty[$, donc sur ${]0\,;+\infty[}$.
3. **Affine** : $3x + 2$ a pour coefficient directeur $3 \gt 0$ : elle est croissante.

::: resultat
La fonction inverse $x \mapsto \dfrac{1}{x}$.
:::

::: attention Erreur fréquente
Penser que la fonction carré « descend » toujours : elle n'est décroissante que sur ${]-\infty\,;0]}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La valeur absolue",
        "partie": _P[3],
        "enonce": r"La fonction valeur absolue est croissante sur $[-3\,;4]$.",
        "reponse": False,
        "explication": r"""1. **Variations** : $\lvert x \rvert$ est décroissante sur ${]-\infty\,;0]}$ et croissante sur $[0\,;+\infty[$.
2. **Contre-exemple** : $-3 \lt 0$, mais $\lvert -3 \rvert = 3 \gt \lvert 0 \rvert = 0$ : l'ordre n'est pas conservé (figure).
3. **Conclusion** : elle est croissante seulement sur $[0\,;4]$, pas sur $[-3\,;4]$.

::: resultat
Faux : sur $[-3\,;4]$, la valeur absolue décroît sur $[-3\,;0]$ puis croît sur $[0\,;4]$.
:::

::: attention Erreur fréquente
Croire qu'une fonction croissante sur $[0\,;4]$ l'est sur tout intervalle qui contient $[0\,;4]$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un balayage en Python",
        "partie": _P[4],
        "enonce": r"""On considère ce programme :

```python
def f(x):
    return -x**2 + 6*x - 4

def maximum(a, b, n):
    h = (b - a) / n
    m = f(a)
    for k in range(1, n + 1):
        x = a + k * h
        if f(x) > m:
            m = f(x)
    return m
```

Quelle valeur renvoie l'appel `maximum(0, 5, 4)` ?""",
        "nature": "nombre",
        "reponses": ["4,75"],
        "acceptees": ["4,75"],
        "refusees": ["5", "2,5", "4,4375", "1"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "valeur renvoyée",
        "explication": r"""1. **Pas** : $h = \dfrac{5 - 0}{4} = 1{,}25$ ; on teste $x = 0$ ; $1{,}25$ ; $2{,}5$ ; $3{,}75$ ; $5$.
2. **Images** : $f(0) = -4$, $f(1{,}25) = 1{,}9375$, $f(2{,}5) = 4{,}75$, $f(3{,}75) = 4{,}4375$, $f(5) = 1$ ; la plus grande est $4{,}75$ (figure).
3. **Comparaison** : $f(x) = 5 - (x - 3)^2$, le vrai maximum est $5$, atteint en $3$, qui n'est pas testé.

::: resultat
L'appel renvoie $4{,}75$, une valeur approchée par défaut du maximum $5$.
:::

::: attention Erreur fréquente
Répondre $5$ : le programme ne connaît que les images des valeurs testées, et $3$ n'en fait pas partie avec $n = 4$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démontrer un sens de variation",
        "partie": _P[3],
        "enonce": r"On démontre que $g(x) = 2x^2 - 7$ est strictement croissante sur $[0\,;+\infty[$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Soient $u$ et $v$ deux réels quelconques avec $0 \le u \lt v$",
            r"$g(v) - g(u) = 2v^2 - 2u^2 = 2(v - u)(v + u)$",
            r"$v - u \gt 0$ et $v + u \gt 0$, car $v \gt 0$ et $u \ge 0$",
            r"Donc $g(v) - g(u) \gt 0$, c'est-à-dire $g(u) \lt g(v)$",
            r"$g$ est strictement croissante sur $[0\,;+\infty[$",
        ],
        "explication": r"""1. **Deux réels quelconques** : on prend $0 \le u \lt v$ sans leur donner de valeur, pour que la preuve vaille pour tous.
2. **Différence factorisée** : $g(v) - g(u) = 2(v^2 - u^2) = 2(v - u)(v + u)$, dont on étudie le signe.
3. **Signe et conclusion** : les deux facteurs sont strictement positifs, donc $g(u) \lt g(v)$ : l'ordre est conservé (figure).

::: resultat
Ordre : $0 \le u \lt v$ ; différence factorisée ; signe des facteurs ; $g(u) \lt g(v)$ ; $g$ strictement croissante.
:::

::: attention Erreur fréquente
Vérifier sur deux ou trois exemples ($g(1) \lt g(2)$…) : des exemples ne démontrent pas une propriété vraie pour tous les réels.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer avec les fonctions de référence",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $-4 \le u \lt v \le 0$, alors $u^2 \gt v^2$",
            r"La fonction inverse est décroissante sur ${]-\infty\,;0[} \cup {]0\,;+\infty[}$",
            r"Si $0 \lt u \lt v$, alors $\dfrac{1}{u} \gt \dfrac{1}{v}$",
            r"$\lvert -7 \rvert \lt \lvert 2 \rvert$, car $-7 \lt 2$",
            r"Pour tout $x \ge 3$, $x^2 \ge 9$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Carré** : décroissant sur ${]-\infty\,;0]}$, il inverse l'ordre : $u \lt v \le 0 \Rightarrow u^2 \gt v^2$ : vrai ; croissant sur $[0\,;+\infty[$ : $x \ge 3 \Rightarrow x^2 \ge 9$ : vrai (figure).
2. **Inverse** : décroissante sur chacun des deux intervalles : $0 \lt u \lt v \Rightarrow \dfrac{1}{u} \gt \dfrac{1}{v}$ : vrai ; mais pas sur leur réunion, car $-1 \lt 1$ et $\dfrac{1}{-1} \lt \dfrac{1}{1}$ : faux.
3. **Valeur absolue** : $\lvert -7 \rvert = 7 \gt 2$ ; $-7$ et $2$ ne sont pas dans un même intervalle où elle est monotone : faux.

::: resultat
Vraies : $u^2 \gt v^2$ pour $u \lt v \le 0$ ; $\dfrac{1}{u} \gt \dfrac{1}{v}$ pour $0 \lt u \lt v$ ; $x^2 \ge 9$ pour $x \ge 3$.
:::

::: attention Erreur fréquente
Appliquer un sens de variation à deux nombres qui ne sont pas dans un même intervalle où la fonction est monotone.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : optimisation, longueur d'une courbe, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une aire maximale",
        "partie": _P[5],
        "enonce": r"Un rectangle de périmètre $28$ cm a pour côtés $x$ et $14 - x$ (en cm, avec $0 \le x \le 14$). Son aire est $A(x) = x(14 - x) = 49 - (x - 7)^2$. Quelle est l'aire maximale ?",
        "choix": [r"$49$ cm$^2$", r"$7$ cm$^2$", r"$196$ cm$^2$", r"$14$ cm$^2$"],
        "bonne": 0,
        "explication": r"""1. **Forme utile** : $A(x) = 49 - (x - 7)^2$, et un carré est toujours positif ou nul.
2. **Majoration** : $(x - 7)^2 \ge 0$, donc $A(x) \le 49$, avec égalité seulement pour $x = 7$ (figure).
3. **Conclusion** : l'aire maximale est $A(7) = 7 \times 7 = 49$ ; le rectangle est alors un carré de côté $7$ cm.

::: resultat
L'aire maximale est $49$ cm$^2$, obtenue pour $x = 7$ (un carré de $7$ cm de côté).
:::

::: attention Erreur fréquente
Répondre $7$ : c'est la valeur de $x$ qui donne le maximum, pas l'aire maximale.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Longueur approchée d'une courbe",
        "partie": _P[6],
        "enonce": r"On approche la longueur de la courbe de $f(x) = x^2 - 3$ entre les abscisses $0$ et $3$ par $3$ segments dont les extrémités sont sur la courbe. La longueur obtenue est plus grande que celle de la courbe.",
        "reponse": False,
        "explication": r"""1. **Les segments** : ils relient les points d'abscisses $0$, $1$, $2$, $3$ de la courbe (figure).
2. **Comparaison** : chaque segment est le plus court chemin entre ses deux extrémités, donc plus court que l'arc de courbe qu'il remplace.
3. **Valeur** : $\sqrt{2} + \sqrt{10} + \sqrt{26} \approx 9{,}68$, une valeur approchée **par défaut** de la longueur.

::: resultat
Faux : la longueur obtenue est plus petite que celle de la courbe ; c'est une valeur approchée par défaut.
:::

::: attention Erreur fréquente
Croire que la ligne brisée « fait des détours » : c'est l'arc qui est plus long que la corde, jamais l'inverse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une longueur approchée",
        "partie": _P[6],
        "enonce": r"On approche la longueur de la courbe de $f(x) = 0{,}5x^2$ entre les abscisses $0$ et $4$ par $2$ segments, d'extrémités les points d'abscisses $0$, $2$ et $4$. Donner la longueur obtenue, arrondie au dixième.",
        "nature": "nombre",
        "reponses": ["9,2"],
        "acceptees": ["9,2"],
        "refusees": ["8,9", "8", "9,1", "12"],
        "tolerance": 0.05,
        "unite": "",
        "placeholder": "longueur",
        "explication": r"""1. **Les points** : $f(0) = 0$, $f(2) = 2$, $f(4) = 8$ ; les segments vont de $(0\,;0)$ à $(2\,;2)$, puis de $(2\,;2)$ à $(4\,;8)$.
2. **Pythagore** : premier segment $\sqrt{2^2 + 2^2} = \sqrt{8}$ ; second $\sqrt{2^2 + 6^2} = \sqrt{40}$ (figure).
3. **Somme** : $\sqrt{8} + \sqrt{40} \approx 2{,}828 + 6{,}325 = 9{,}153$, soit $9{,}2$ au dixième.

::: resultat
La longueur obtenue est environ $9{,}2$.
:::

::: attention Erreur fréquente
Additionner les côtés de l'angle droit ($2 + 2 + 2 + 6 = 12$) au lieu des hypoténuses.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir une méthode pour un extremum",
        "partie": _P[7],
        "enonce": r"Associer chaque fonction à son extremum.",
        "gauche": [r"$f(x) = 3 - (x + 2)^2$", r"$g(x) = (x - 1)^2 - 6$", r"$h(x) = 2x + 1$ sur $[-1\,;3]$", r"$k(x) = 5 + (x - 4)^2$"],
        "droite": [r"Maximum $3$, atteint en $-2$", r"Minimum $-6$, atteint en $1$", r"Maximum $7$, atteint en $3$", r"Minimum $5$, atteint en $4$"],
        "explication": r"""1. **Forme $k - (x - a)^2$** : $f(x) = 3 - (x + 2)^2 \le 3$, égalité pour $x = -2$ : maximum $3$ en $-2$.
2. **Forme $k + (x - a)^2$** : $g(x) = -6 + (x - 1)^2 \ge -6$ (minimum $-6$ en $1$) ; $k(x) \ge 5$ (minimum $5$ en $4$).
3. **Affine sur un intervalle** : $m = 2 \gt 0$, $h$ est croissante, maximale à la borne de droite : $h(3) = 7$ (figure).

::: resultat
$f$ : maximum $3$ en $-2$ ; $g$ : minimum $-6$ en $1$ ; $h$ : maximum $7$ en $3$ ; $k$ : minimum $5$ en $4$.
:::

::: attention Erreur fréquente
Lire $(x + 2)^2$ comme « atteint en $2$ » : $(x + 2)^2 = 0$ pour $x = -2$.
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
            r"Si $f(1) \lt f(4)$, alors $f$ est croissante sur $[1\,;4]$",
            r"Sur $[-2\,;3]$, le maximum de $x \mapsto x^2$ est $9$, atteint en $3$",
            r"Si $f$ est décroissante sur $[-1\,;2]$ et sur $[2\,;6]$, elle est décroissante sur $[-1\,;6]$",
            r"Un balayage donne toujours la valeur exacte du maximum",
            r"« Le maximum de $f$ est $9$, atteint en $3$ » signifie que $f(9) = 3$",
        ],
        "bonnes": [1, 2],
        "explication": r"""1. **Deux valeurs** ne suffisent pas : $f$ peut descendre puis remonter entre $1$ et $4$ : faux.
2. **Carré sur $[-2\,;3]$** : décroissant sur $[-2\,;0]$, croissant sur $[0\,;3]$ ; on compare les bornes : $(-2)^2 = 4 \lt 3^2 = 9$ : vrai (figure).
3. **Intervalles qui se touchent en $2$** : vrai ; **balayage** : valeur en général approchée par défaut : faux ; « maximum $9$ atteint en $3$ » signifie $f(3) = 9$ : faux.

::: resultat
Vraies : maximum $9$ de $x^2$ sur $[-2\,;3]$, atteint en $3$ ; décroissante sur $[-1\,;6]$.
:::

::: attention Erreur fréquente
Oublier de comparer les images des deux bornes : sur $[-2\,;3]$, le maximum est en $3$, pas en $-2$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Sens de variation, tableau et fonctions affines",
        "intro": "Utiliser la définition, lire un tableau de variations et une courbe, étudier une fonction affine.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fonctions de référence et balayage",
        "intro": "Variations du carré, de l'inverse et de la valeur absolue, une démonstration, un maximum approché en Python.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Optimisation, longueur d'une courbe et réflexes",
        "intro": "Trouver un extremum, approcher la longueur d'une courbe, choisir la bonne méthode.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
