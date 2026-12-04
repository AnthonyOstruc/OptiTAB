# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Automatismes » (notion 571).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Salle d'escalade : séance 12 € → 15 € (+25 %), retour à 12 € : −20 % ; 2 500 grimpeurs, +8 % par an pendant 2 ans → 2 916 ;
50 grimpeurs interrogés, séances 1 à 5 d'effectifs 6/10/14/12/8 (médiane 3, moyenne 3,12, au moins 4 séances : 40 %) ;
P(C) = 0,4 ; P_C(S) = 0,6 ; P_C̄(S) = 0,1 → P(S) = 0,3 ; P_S(C) = 0,8 ; bénéfice B(x) = −(x − 8)(x − 20).
Vérifications : verif_quiz.py.
"""

_EV = "Évolutions et taux"
_CA = "Calcul numérique et algébrique"
_ST = "Statistiques"
_PR = "Probabilités conditionnelles"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la salle d'escalade",
    "intro": "Une épreuve en 8 questions, sans calculatrice : évolutions, taux réciproque, diagramme en barres, arbre pondéré et signe d'un produit.",
    "duree": 30,
    "parties": [_EV, _CA, _ST, _PR],
    "contexte": r"""Une salle d'escalade fait le point sur son activité.

- Le prix d'une séance est passé de $12$ € à $15$ €.
- La salle a accueilli $2\,500$ grimpeurs en 2026.
- On a demandé à $50$ grimpeurs combien de séances ils ont faites en janvier : le diagramme en barres (figure) donne les réponses.
- Parmi tous les grimpeurs, $40\,\%$ ont la carte annuelle ; $60\,\%$ des titulaires de la carte viennent plus d'une fois par semaine, contre $10\,\%$ des autres.

On choisit un grimpeur au hasard ; on note $C$ : « il a la carte annuelle » et $S$ : « il vient plus d'une fois par semaine ».""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Taux d'évolution",
            "partie": _EV,
            "enonce": r"Le prix de la séance est passé de $12$ € à $15$ €. Son taux d'évolution est :",
            "choix": [r"$+25\,\%$", r"$+3\,\%$", r"$+20\,\%$", r"$+15\,\%$"],
            "bonne": 0,
            "explication": r"""1. **Formule** : $t = \dfrac{V_1 - V_0}{V_0} = \dfrac{15 - 12}{12} = \dfrac{3}{12} = 0{,}25$.
2. **Coefficient** : $\dfrac{15}{12} = 1{,}25 = 1 + 0{,}25$ : c'est une hausse de $25\,\%$ (figure).
3. **Les pièges** : $+3\,\%$ confond la hausse en euros et le pourcentage ; $\dfrac{3}{15} = 20\,\%$ divise par la valeur d'arrivée.

::: resultat
Le prix a augmenté de $25\,\%$.
:::

::: attention Erreur fréquente
Diviser par la nouvelle valeur ($15$) : un taux d'évolution se calcule toujours par rapport à la valeur de **départ**.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Taux réciproque",
            "partie": _EV,
            "enonce": r"De quel pourcentage faudrait-il baisser le prix de $15$ € pour revenir à $12$ € ?",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "un pourcentage",
            "unite": "%",
            "acceptees": ["20", "100-80"],
            "refusees": ["25", "3", "80"],
            "explication": r"""1. **Coefficient nécessaire** : $\dfrac{12}{15} = 0{,}8$, c'est aussi $\dfrac{1}{1{,}25}$.
2. **Taux réciproque** : $t' = 0{,}8 - 1 = -0{,}2$.
3. **Conclusion** : une baisse de $20\,\%$ ramène à $12$ € ; contrôle : $15 \times 0{,}8 = 12$ (figure).

::: resultat
Il faudrait une baisse de $20\,\%$.
:::

::: attention Erreur fréquente
Répondre $25\,\%$ : la baisse porte sur $15$ €, une base plus grande que $12$ € ; le taux réciproque de $+25\,\%$ est $-20\,\%$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Deux hausses successives",
            "partie": _EV,
            "enonce": r"Si la fréquentation augmente de $8\,\%$ par an pendant deux ans, combien de grimpeurs la salle accueillera-t-elle en 2028 ?",
            "nature": "nombre",
            "reponses": ["2916"],
            "placeholder": "un nombre entier",
            "unite": "grimpeurs",
            "acceptees": ["2916", "2500*1,08^2"],
            "refusees": ["2900", "2700", "2908"],
            "explication": r"""1. **Coefficients** : chaque année, $\times 1{,}08$ ; sur deux ans, $\times 1{,}08^2 = 1{,}1664$.
2. **Calcul** : $2\,500 \times 1{,}1664 = 2\,916$.
3. **Pas à pas** (figure) : $2\,500 \times 1{,}08 = 2\,700$, puis $2\,700 \times 1{,}08 = 2\,916$.

::: resultat
La salle accueillera $2\,916$ grimpeurs en 2028.
:::

::: attention Erreur fréquente
Ajouter les taux ($+16\,\%$, soit $2\,900$) : la seconde hausse porte sur $2\,700$, pas sur $2\,500$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Médiane",
            "partie": _ST,
            "enonce": r"D'après le diagramme en barres de l'énoncé, la médiane du nombre de séances des $50$ grimpeurs interrogés est :",
            "choix": [r"$3$", r"$3{,}12$", r"$14$", r"$2{,}5$"],
            "bonne": 0,
            "explication": r"""1. **Effectif** : $6 + 10 + 14 + 12 + 8 = 50$, pair : la médiane est la moyenne de la $25^{\mathrm{e}}$ et de la $26^{\mathrm{e}}$ valeur de la série rangée.
2. **Effectifs cumulés** (figure) : $6$, puis $16$, puis $30$ : les valeurs de rang $17$ à $30$ valent $3$, donc la $25^{\mathrm{e}}$ et la $26^{\mathrm{e}}$ aussi.
3. **Médiane** : $3$ séances. Les pièges : $3{,}12$ est la moyenne, $14$ est un effectif.

::: resultat
La médiane vaut $3$ séances.
:::

::: attention Erreur fréquente
Prendre la valeur de la plus haute barre ($14$ est un **effectif**, pas une valeur) ou confondre médiane et moyenne.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Fréquence",
            "partie": _ST,
            "enonce": r"Quelle proportion des $50$ grimpeurs interrogés a fait au moins $4$ séances en janvier ? Répondre en pourcentage.",
            "nature": "nombre",
            "reponses": ["40"],
            "placeholder": "un pourcentage",
            "unite": "%",
            "acceptees": ["40", "20/50*100"],
            "refusees": ["16", "24", "20", "8"],
            "explication": r"""1. **Au moins $4$** : $4$ ou $5$ séances, soit $12 + 8 = 20$ grimpeurs (barres vertes de la figure).
2. **Fréquence** : $\dfrac{20}{50} = 0{,}4$.
3. **Pourcentage** : $0{,}4 = 40\,\%$.

::: resultat
$40\,\%$ des grimpeurs interrogés ont fait au moins $4$ séances.
:::

::: attention Erreur fréquente
Ne compter que la barre « $4$ séances » : « au moins $4$ » signifie $4$ **ou plus**.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Probabilités totales",
            "partie": _PR,
            "enonce": r"La probabilité $P(S)$ qu'un grimpeur choisi au hasard vienne plus d'une fois par semaine vaut :",
            "choix": [r"$0{,}3$", r"$0{,}7$", r"$0{,}24$", r"$0{,}35$"],
            "bonne": 0,
            "explication": r"""1. **Arbre** (figure) : $P(C) = 0{,}4$, $P_C(S) = 0{,}6$ ; $P(\overline{C}) = 0{,}6$, $P_{\overline{C}}(S) = 0{,}1$.
2. **Chemins vers $S$** : $P(C \cap S) = 0{,}4 \times 0{,}6 = 0{,}24$ et $P(\overline{C} \cap S) = 0{,}6 \times 0{,}1 = 0{,}06$.
3. **Somme** : $P(S) = 0{,}24 + 0{,}06 = 0{,}3$.

::: resultat
$P(S) = 0{,}3$.
:::

::: attention Erreur fréquente
Ajouter $0{,}6 + 0{,}1 = 0{,}7$ : ce sont des probabilités conditionnelles ; on ajoute les probabilités des chemins.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Inverser le conditionnement",
            "partie": _PR,
            "enonce": r"On choisit un grimpeur qui vient plus d'une fois par semaine. Quelle est la probabilité qu'il ait la carte annuelle ?",
            "nature": "nombre",
            "reponses": ["0,8"],
            "placeholder": "un nombre décimal",
            "acceptees": ["0,8", "0.8", "4/5", "0,24/0,3"],
            "refusees": ["0,6", "0,24", "0,4", "0,3"],
            "explication": r"""1. **Ce que l'on cherche** : $P_S(C)$, la condition est $S$.
2. **Formule** : $P_S(C) = \dfrac{P(C \cap S)}{P(S)} = \dfrac{0{,}24}{0{,}3} = 0{,}8$.
3. **Sur $100$ grimpeurs** (figure) : $30$ viennent plus d'une fois par semaine, dont $24$ ont la carte : $\dfrac{24}{30} = 0{,}8$.

::: resultat
$P_S(C) = 0{,}8$.
:::

::: attention Erreur fréquente
Répondre $P_C(S) = 0{,}6$ : « parmi ceux qui viennent souvent » place la condition sur $S$, pas sur $C$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Signe d'un produit",
            "partie": _CA,
            "enonce": r"Le bénéfice mensuel de la salle, en centaines d'euros, dépend du prix $x$ d'une séance (en euros) : $B(x) = -(x - 8)(x - 20)$ pour $x \in [5\,;25]$. Cocher les affirmations justes.",
            "choix": [
                r"$B(x) = 0$ pour $x = 8$ ou $x = 20$",
                r"$B(x) \gt 0$ pour $x \in {]8\,;20[}$",
                r"$B(x) \gt 0$ pour $x \lt 8$",
                r"Sous forme développée, $B(x) = -x^2 + 28x - 160$",
                r"$B(12) = 48$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Produit nul** : $B(x) = 0 \iff x - 8 = 0$ ou $x - 20 = 0 \iff x = 8$ ou $x = 20$ : juste.
2. **Signe** : $a = -1 \lt 0$ : $B(x)$ est négatif à l'extérieur des racines et positif entre elles (figure) : $B(x) \gt 0$ sur ${]8\,;20[}$ est juste ; pour $x \lt 8$, $B(x) \lt 0$ : faux.
3. **Développer** : $(x - 8)(x - 20) = x^2 - 28x + 160$, donc $B(x) = -x^2 + 28x - 160$ : juste.
4. **Calculer** : $B(12) = -(12 - 8)(12 - 20) = -4 \times (-8) = 32$, et non $48$ : faux.

::: resultat
Justes : $B$ s'annule en $8$ et en $20$ ; $B(x) \gt 0$ sur ${]8\,;20[}$ ; $B(x) = -x^2 + 28x - 160$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » devant le produit : il change le signe de $B(x)$ sur chaque intervalle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
