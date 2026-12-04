# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Représenter et caractériser les droites du plan » (notion 170).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Sur le plan d'une ville (unité 100 m), une piste cyclable Δ relie la gare G(−4 ; −2) au musée M(4 ; 4) :
GM(8 ; 6), vecteur (−4 ; −3), pente 3/4 (et non 4/3), p = 1, équation 3x − 4y + 4 = 0, carrefour avec l'avenue
a : x + 2y − 22 = 0 en I(8 ; 7), parallèle par l'école E(4 ; −3) : p = −6, système sans solution, bilan.
Vérifications : verif_quiz.py.
"""

_I = "Vecteur directeur d'une droite"
_II = "Équation cartésienne"
_III = "Équation réduite et pente"
_IV = "Droites parallèles, points alignés"
_V = "Intersection de deux droites sécantes"
_VI = "Pour aller plus loin : systèmes de deux équations linéaires"
_VII = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la piste cyclable",
    "intro": "Une épreuve en 8 questions : vecteur directeur, pente, équations, carrefour, parallèle, système, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Sur le plan d'une ville, muni d'un repère orthonormé d'unité $100$ m, une piste cyclable rectiligne $\Delta$ relie la gare $G(-4\,;-2)$ au musée $M(4\,;4)$ (figure). L'avenue $a$ a pour équation $x + 2y - 22 = 0$ et l'école est au point $E(4\,;-3)$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La direction de la piste",
            "partie": _I,
            "enonce": r"Lequel de ces vecteurs est un vecteur directeur de la piste $\Delta$ ?",
            "choix": [r"$(-4\,;-3)$", r"$(3\,;4)$", r"$(6\,;8)$", r"$(8\,;-6)$"],
            "bonne": 0,
            "explication": r"""1. **Deux points de la piste** : $\overrightarrow{GM}\,(4 - (-4)\,;\,4 - (-2)) = (8\,;6)$ est un vecteur directeur de $\Delta$.
2. **Vecteurs colinéaires** : $(8\,;6) = -2 \times (-4\,;-3)$, donc $(-4\,;-3)$ est aussi un vecteur directeur ; un vecteur directeur peut être de sens contraire.
3. **Les autres** : $\det\big((8\,;6), (3\,;4)\big) = 32 - 18 = 14 \neq 0$, $\det\big((8\,;6), (6\,;8)\big) = 64 - 36 = 28 \neq 0$ et $\det\big((8\,;6), (8\,;-6)\big) = -48 - 48 \neq 0$ (figure).

::: resultat
$(-4\,;-3)$ dirige la piste.
:::

::: attention Erreur fréquente
Échanger les coordonnées : $(6\,;8)$ n'a pas la direction de $(8\,;6)$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La pente de la piste",
            "partie": _III,
            "enonce": r"La pente de la piste $\Delta$ est égale à $\dfrac{4}{3}$.",
            "reponse": False,
            "explication": r"""1. **Formule** : $m = \dfrac{y_M - y_G}{x_M - x_G}$.
2. **Calcul** : $m = \dfrac{4 - (-2)}{4 - (-4)} = \dfrac{6}{8} = \dfrac{3}{4}$.
3. **Lecture** : quand on avance de $4$ carreaux, on monte de $3$ (figure).

::: resultat
Faux : la pente vaut $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Diviser les abscisses par les ordonnées, ce qui donne $\dfrac{8}{6} = \dfrac{4}{3}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'ordonnée à l'origine",
            "partie": _III,
            "enonce": r"L'équation réduite de $\Delta$ s'écrit $y = \dfrac{3}{4}x + p$. Quelle est la valeur de $p$ ?",
            "nature": "nombre",
            "reponses": ["1"],
            "acceptees": ["1"],
            "refusees": ["-5", "-2", "7", "4"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "valeur de p",
            "explication": r"""1. **Un point** : $G(-4\,;-2)$ est sur $\Delta$, donc $-2 = \dfrac{3}{4} \times (-4) + p = -3 + p$.
2. **Calcul** : $p = -2 + 3 = 1$.
3. **Contrôle avec $M$** : $\dfrac{3}{4} \times 4 + 1 = 4$ ; la piste coupe l'axe des ordonnées en $(0\,;1)$ (figure).

::: resultat
$p = 1$ : $\Delta : y = \dfrac{3}{4}x + 1$.
:::

::: attention Erreur fréquente
Oublier le signe de $\dfrac{3}{4} \times (-4) = -3$ et trouver $p = -2 - 3 = -5$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une équation cartésienne",
            "partie": _II,
            "enonce": r"Laquelle de ces équations est une équation cartésienne de $\Delta$ ?",
            "choix": [r"$3x - 4y + 4 = 0$", r"$4x - 3y + 4 = 0$", r"$3x + 4y + 4 = 0$", r"$3x - 4y - 4 = 0$"],
            "bonne": 0,
            "explication": r"""1. **Depuis l'équation réduite** : $y = \dfrac{3}{4}x + 1 \iff 4y = 3x + 4 \iff 3x - 4y + 4 = 0$.
2. **Contrôle avec $G$ et $M$** : $3 \times (-4) - 4 \times (-2) + 4 = -12 + 8 + 4 = 0$ et $3 \times 4 - 4 \times 4 + 4 = 0$.
3. **Les autres** : pour $G$, $4x - 3y + 4$ vaut $-6$, $3x + 4y + 4$ vaut $-16$ et $3x - 4y - 4$ vaut $-8$ : ces droites ne passent pas par $G$ (figure).

::: resultat
$\Delta : 3x - 4y + 4 = 0$.
:::

::: attention Erreur fréquente
Garder le mauvais signe en faisant passer les termes d'un côté : on contrôle toujours avec un point connu de la droite.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le carrefour de la piste et de l'avenue",
            "partie": _V,
            "enonce": r"On cherche le carrefour $I$ de la piste $\Delta$ et de l'avenue $a : x + 2y - 22 = 0$. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"L'équation réduite de $a$ est $y = -\dfrac{1}{2}x + 11$",
                r"Les pentes $\dfrac{3}{4}$ et $-\dfrac{1}{2}$ sont différentes : $\Delta$ et $a$ sont sécantes",
                r"On résout $\dfrac{3}{4}x + 1 = -\dfrac{1}{2}x + 11$, d'où $x = 8$",
                r"Puis $y = \dfrac{3}{4} \times 8 + 1 = 7$",
                r"Contrôle dans $a$ : $8 + 2 \times 7 - 22 = 0$ ; le carrefour est $I(8\,;7)$",
            ],
            "explication": r"""1. **Pente de l'avenue** : $x + 2y - 22 = 0 \iff y = -\dfrac{1}{2}x + 11$ ; les pentes $\dfrac{3}{4}$ et $-\dfrac{1}{2}$ diffèrent, les droites sont sécantes.
2. **Même ordonnée** : $\dfrac{3}{4}x + 1 = -\dfrac{1}{2}x + 11 \iff \dfrac{5}{4}x = 10 \iff x = 8$, puis $y = 6 + 1 = 7$.
3. **Contrôle** : $8 + 14 - 22 = 0$, donc $I(8\,;7)$ est aussi sur l'avenue (figure).

::: resultat
Le carrefour est $I(8\,;7)$, soit à $800$ m à l'est et $700$ m au nord de l'origine du plan.
:::

::: attention Erreur fréquente
S'arrêter à $x = 8$ : le point d'intersection est un couple, il faut aussi calculer $y$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une seconde piste parallèle",
            "partie": _IV,
            "enonce": r"Une seconde piste $\Delta'$, parallèle à $\Delta$, passe par l'école $E(4\,;-3)$. Son équation réduite s'écrit $y = mx + p'$. Quelle est la valeur de $p'$ ?",
            "nature": "nombre",
            "reponses": ["-6"],
            "acceptees": ["-6"],
            "refusees": ["1", "0", "-3", "6"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "valeur de p'",
            "explication": r"""1. **Parallèle** : $\Delta'$ a la même pente que $\Delta$, donc $m = \dfrac{3}{4}$.
2. **Avec l'école** : $-3 = \dfrac{3}{4} \times 4 + p' = 3 + p'$, d'où $p' = -6$.
3. **Équation** : $\Delta' : y = \dfrac{3}{4}x - 6$ ; contrôle : $\dfrac{3}{4} \times 4 - 6 = -3$ (figure).

::: resultat
$p' = -6$ : $\Delta' : y = \dfrac{3}{4}x - 6$.
:::

::: attention Erreur fréquente
Garder l'ordonnée à l'origine $1$ de $\Delta$ : on retrouverait $\Delta$, qui ne passe pas par l'école.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Un système sans solution",
            "partie": _VI,
            "enonce": r"Le système $\begin{cases} 3x - 4y = -4 \\ 6x - 8y = 5 \end{cases}$ a une unique solution.",
            "reponse": False,
            "explication": r"""1. **Critère** : $ab' - a'b = 3 \times (-8) - 6 \times (-4) = -24 + 24 = 0$ : le système n'a pas une unique solution.
2. **Interprétation** : la première équation est celle de $\Delta$ ; la seconde est celle d'une droite parallèle, car $(6\,;-8) = 2 \times (3\,;-4)$.
3. **Distinctes** : en multipliant la première par $2$, on obtient $6x - 8y = -8 \neq 5$ : aucun point ne vérifie les deux équations (figure).

::: resultat
Faux : le système n'a aucune solution (droites parallèles et distinctes).
:::

::: attention Erreur fréquente
Penser qu'un système de deux équations a toujours une solution : si $ab' - a'b = 0$, il en a zéro ou une infinité.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur la piste",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le point $B(12\,;10)$ est sur la piste $\Delta$",
                r"La gare $G$, le musée $M$ et le carrefour $I$ sont alignés",
                r"La droite d'équation $x = 4$, qui passe par le musée, a pour pente $4$",
                r"Le vecteur $(1\,;2)$ est un vecteur directeur de l'avenue $a$",
                r"Les pistes $\Delta$ et $\Delta'$ n'ont aucun point commun",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Appartenance** : $\dfrac{3}{4} \times 12 + 1 = 10$, donc $B \in \Delta$ : vrai.
2. **Alignement** : $\overrightarrow{GM}\,(8\,;6)$, $\overrightarrow{GI}\,(12\,;9)$ et $8 \times 9 - 6 \times 12 = 0$ : vrai.
3. **Droite verticale** : $x = 4$ n'a pas de pente : faux.
4. **Vecteur de $a$** : $(-b\,;a) = (-2\,;1)$, non colinéaire à $(1\,;2)$ : faux.
5. **Parallèles distinctes** : même pente $\dfrac{3}{4}$, ordonnées à l'origine $1$ et $-6$ différentes : aucun point commun, vrai (figure).

::: resultat
Vraies : $B$ est sur la piste ; $G$, $M$, $I$ alignés ; $\Delta$ et $\Delta'$ sans point commun.
:::

::: attention Erreur fréquente
Prendre $(a\,;b)$ pour vecteur directeur, ou donner une pente à une droite verticale.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
