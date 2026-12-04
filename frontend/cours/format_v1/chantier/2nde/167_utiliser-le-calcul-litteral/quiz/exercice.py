# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Utiliser le calcul littéral » (notion 167).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un bassin carré de côté x m entouré d'une allée de 3 m : aire de l'allée 12x + 36, équation 12x + 36 = 156,
côté 4√5 pour 80 m², volume 1,2 × 10⁵ L, rapport 12/x + 36/x², budget 25(12x + 36) ≤ 3 000, raisonnements à
trier, (x + 6)² = 196. Vérifications : verif_quiz.py.
"""

_I = "Puissances entières relatives"
_II = "Racines carrées"
_III = "Fractions et expressions fractionnaires"
_IV = "Développer, factoriser, choisir la forme"
_V = "Équations"
_VI = "Inéquations, signe et comparaison"
_VII = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bassin et son allée",
    "intro": "Une épreuve en 8 questions : développer, équations, racines, puissances de 10, fractions, inéquation, raisonnements.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Un bassin carré de côté $x$ mètres ($x \gt 0$) est entouré d'une allée de $3$ m de large, comme sur la figure. L'ensemble forme un grand carré de côté $x + 6$ mètres.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'aire de l'allée",
            "partie": _IV,
            "enonce": r"Quelle expression donne l'aire de l'allée, en m² ?",
            "choix": [r"$12x + 36$", r"$36$", r"$x^{2} + 36$", r"$12x + 6$"],
            "bonne": 0,
            "explication": r"""1. **Différence d'aires** : aire de l'allée $=$ aire du grand carré $-$ aire du bassin $= (x + 6)^{2} - x^{2}$.
2. **Développer** : $(x + 6)^{2} = x^{2} + 12x + 36$, donc $(x + 6)^{2} - x^{2} = 12x + 36$.
3. **Contrôle géométrique** : l'allée se découpe en $4$ rectangles de $3$ m sur $x$ m ($4 \times 3x = 12x$) et $4$ carrés de $3$ m de côté ($4 \times 9 = 36$) (figure).

::: resultat
Aire de l'allée : $12x + 36$ m².
:::

::: attention Erreur fréquente
Écrire $(x + 6)^{2} = x^{2} + 36$ : on oublie le double produit $2 \times x \times 6 = 12x$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une allée de 156 m²",
            "partie": _V,
            "enonce": r"Si l'allée a une aire de $156$ m², alors le bassin a pour côté $x = 10$ m.",
            "reponse": True,
            "explication": r"""1. **Équation** : $12x + 36 = 156$.
2. **Résolution** : $12x = 120$, donc $x = 10$ (figure).
3. **Contrôle** : $12 \times 10 + 36 = 156$.

::: resultat
Vrai : $x = 10$ m.
:::

::: attention Erreur fréquente
Diviser $156$ par $12$ sans avoir d'abord retranché $36$ : on trouverait $13$, qui ne vérifie pas l'équation.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Un bassin de 80 m²",
            "partie": _II,
            "enonce": r"Dans un autre projet, le bassin a une aire de $80$ m². Son côté $x$ s'écrit $a\sqrt{5}$ avec $a$ entier. Quelle est la valeur de $a$ ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["16", "40", "2", "20"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "valeur de a",
            "explication": r"""1. **Équation** : $x^{2} = 80$ avec $x \gt 0$, donc $x = \sqrt{80}$ (la solution $-\sqrt{80}$ ne convient pas pour une longueur).
2. **Simplifier** : $80 = 16 \times 5$, donc $\sqrt{80} = \sqrt{16} \times \sqrt{5} = 4\sqrt{5}$ (figure).
3. **Ordre de grandeur** : $4\sqrt{5} \approx 8{,}94$ m, et $8{,}94^{2} \approx 80$.

::: resultat
$x = 4\sqrt{5}$ m : $a = 4$.
:::

::: attention Erreur fréquente
Garder $16$ sous la forme $16\sqrt{5}$ : c'est la racine de $16$, soit $4$, qui sort de la racine.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le volume d'eau",
            "partie": _I,
            "enonce": r"Ce bassin de $80$ m² est rempli sur $1{,}5$ m de profondeur. Sachant que $1$ m³ $= 10^{3}$ L, quelle est l'écriture scientifique du volume d'eau, en litres ?",
            "choix": [r"$1{,}2 \times 10^{5}$", r"$1{,}2 \times 10^{4}$", r"$12 \times 10^{4}$", r"$1{,}2 \times 10^{6}$"],
            "bonne": 0,
            "explication": r"""1. **Volume** : $80 \times 1{,}5 = 120$ m³.
2. **Conversion** : $120$ m³ $= 120 \times 10^{3}$ L $= 1{,}2 \times 10^{2} \times 10^{3}$ L (figure).
3. **Écriture scientifique** : $1{,}2 \times 10^{5}$ L, avec $1 \le 1{,}2 \lt 10$.

::: resultat
Le bassin contient $1{,}2 \times 10^{5}$ L d'eau.
:::

::: attention Erreur fréquente
Choisir $12 \times 10^{4}$ : la valeur est juste, mais ce n'est pas une écriture scientifique, car $12 \geq 10$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Comparer l'allée au bassin",
            "partie": _III,
            "enonce": r"Pour $x \gt 0$, le rapport $\dfrac{\text{aire de l'allée}}{\text{aire du bassin}}$ vaut $\dfrac{12x + 36}{x^{2}}$. À quelle expression est-il égal ?",
            "choix": [r"$\dfrac{12}{x} + \dfrac{36}{x^{2}}$", r"$12 + \dfrac{36}{x^{2}}$", r"$\dfrac{48}{x}$", r"$\dfrac{48}{x^{2}}$"],
            "bonne": 0,
            "explication": r"""1. **Couper la fraction** : $\dfrac{12x + 36}{x^{2}} = \dfrac{12x}{x^{2}} + \dfrac{36}{x^{2}}$ (on divise chaque terme du numérateur).
2. **Simplifier** : $\dfrac{12x}{x^{2}} = \dfrac{12}{x}$, car $x \neq 0$ (figure).
3. **Contrôle** avec $x = 6$ : $\dfrac{108}{36} = 3$ et $\dfrac{12}{6} + \dfrac{36}{36} = 2 + 1 = 3$.

::: resultat
$\dfrac{12x + 36}{x^{2}} = \dfrac{12}{x} + \dfrac{36}{x^{2}}$.
:::

::: attention Erreur fréquente
Simplifier un seul terme (« barrer » $x$ dans $12x$ sans diviser $36$) ou additionner $12x + 36$ en $48x$ : $12x$ et $36$ ne sont pas des termes semblables.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le budget du carrelage",
            "partie": _VI,
            "enonce": r"Le carrelage de l'allée coûte $25$ € le m², et le budget est de $3\,000$ €. Pour quelles valeurs de $x$ le budget est-il respecté ?",
            "choix": [r"$0 \lt x \le 7$", r"$x \geq 7$", r"$0 \lt x \le 247$", r"$0 \lt x \le 10$"],
            "bonne": 0,
            "explication": r"""1. **Inéquation** : coût $= 25(12x + 36)$, donc $25(12x + 36) \le 3\,000$.
2. **Diviser par $25 \gt 0$** (le sens est conservé) : $12x + 36 \le 120$, puis $12x \le 84$ et $x \le 7$ (figure).
3. **Contexte** : $x$ est une longueur, donc $0 \lt x \le 7$.

::: resultat
Le budget est respecté pour $0 \lt x \le 7$ (côté en mètres).
:::

::: attention Erreur fréquente
Oublier le prix au m² ($12x + 36 \le 3\,000$ donne $x \le 247$) : on compare des euros à des euros.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Trier des raisonnements",
            "partie": _VII,
            "enonce": r"Des élèves ont rédigé ces étapes au sujet du bassin. Cocher celles qui sont correctes.",
            "choix": [
                r"$(x + 6)^{2} = x^{2} + 36$",
                r"$12x + 36 = 12(x + 3)$",
                r"$x^{2} = 80$ donne $x = 4\sqrt{5}$ ou $x = -4\sqrt{5}$ ; seule la valeur positive convient pour un côté",
                r"$12x \le 84 \iff x \le 7$, car on divise par $12 \gt 0$",
                r"$\sqrt{x^{2} + 36} = x + 6$",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **Identité remarquable** : $(x + 6)^{2} = x^{2} + 12x + 36$ : la première étape oublie le double produit.
2. **Factorisation** : $12(x + 3) = 12x + 36$ : correct (on vérifie en développant).
3. **Équation $x^{2} = 80$** : deux solutions, et le contexte élimine la négative : correct.
4. **Inégalité** : diviser par un positif conserve le sens : correct.
5. **Racine d'une somme** : avec $x = 8$, $\sqrt{64 + 36} = 10 \neq 14$ : faux (figure).

::: resultat
Correctes : $12x + 36 = 12(x + 3)$ ; la résolution de $x^{2} = 80$ ; $12x \le 84 \iff x \le 7$.
:::

::: attention Erreur fréquente
Traiter le carré d'une somme ou la racine d'une somme « terme à terme » : $(a + b)^{2} \neq a^{2} + b^{2}$ et $\sqrt{a + b} \neq \sqrt{a} + \sqrt{b}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une aire totale de 196 m²",
            "partie": _V,
            "enonce": r"L'aire totale (bassin et allée) vaut $196$ m². Quelle est la valeur de $x$ ?",
            "choix": [r"$x = 8$", r"$x = 8$ ou $x = -20$", r"$x = 14$", r"$x = \sqrt{160}$"],
            "bonne": 0,
            "explication": r"""1. **Équation** : $(x + 6)^{2} = 196$.
2. **Forme $X^{2} = a$** avec $X = x + 6$ et $a = 196 \gt 0$ : $x + 6 = 14$ ou $x + 6 = -14$, soit $x = 8$ ou $x = -20$.
3. **Contexte** : $x$ est une longueur positive : seule $x = 8$ convient ; contrôle : $14^{2} = 196$ (figure).

::: resultat
$x = 8$ m.
:::

::: attention Erreur fréquente
Garder $x = -20$ : c'est une solution de l'équation, mais pas du problème, car un côté est positif ; ou écrire $x^{2} + 36 = 196$ en oubliant le double produit, ce qui donne $\sqrt{160}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
