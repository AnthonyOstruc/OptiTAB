# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Manipuler les nombres réels » (notion 165).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La chambre froide : température conforme si |θ + 18| ≤ 2,5 ; six relevés (−19,6 ; −17,2 ; −20,8 ; −15,5 ; −16,9 ;
−21,0). Intervalle [−20,5 ; −15,5], borne incluse, nombre de relevés conformes (4), distance à −18, nature de
−53/3, arrondi au dixième, intersection avec θ ≤ −17, programme Python avec < au lieu de <=.
Vérifications : verif_quiz.py.
"""

_I = "Les ensembles de nombres"
_II = "Les intervalles"
_III = "Valeur absolue et distance"
_IV = "Encadrer et arrondir"
_V = "Méthodes et erreurs fréquentes"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la chambre froide",
    "intro": "Une épreuve en 8 questions : valeur absolue et intervalle, bornes, distance, nature d'un nombre, arrondi, intersection, programme Python.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Une chambre froide doit être maintenue à $-18$ °C, à $2{,}5$ °C près : la température $\theta$, en degrés Celsius, est **conforme** si $|\theta + 18| \le 2{,}5$. Un capteur relève la température toutes les heures pendant la nuit ; la figure donne les six relevés.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'intervalle des températures conformes",
            "partie": _III,
            "enonce": r"Quel intervalle décrit les températures conformes ?",
            "choix": [
                r"$[-20{,}5\,;-15{,}5]$",
                r"$[15{,}5\,;20{,}5]$",
                r"$[-18\,;2{,}5]$",
                r"${]{-20{,}5}\,;-15{,}5[}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Distance** : $|\theta + 18| = |\theta - (-18)|$ est la distance entre $\theta$ et $-18$.
2. **Intervalle centré** : distance au plus $2{,}5$ : centre $-18$, rayon $2{,}5$ ; $-18 - 2{,}5 = -20{,}5$ et $-18 + 2{,}5 = -15{,}5$ (figure).
3. **Crochets** : l'inégalité est large ($\le$) : les bornes sont incluses.

::: resultat
$\theta \in [-20{,}5\,;-15{,}5]$.
:::

::: attention Erreur fréquente
Prendre $18$ pour centre (on obtient $[15{,}5\,;20{,}5]$) : $\theta + 18 = \theta - (-18)$, le centre est $-18$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le relevé de 4 h",
            "partie": _II,
            "enonce": r"Le relevé de $4$ h, $-15{,}5$ °C, est conforme.",
            "reponse": True,
            "explication": r"""1. **Calcul** : $|-15{,}5 + 18| = |2{,}5| = 2{,}5$.
2. **Comparaison** : $2{,}5 \le 2{,}5$ est vrai : l'inégalité large accepte l'égalité.
3. **Sur la droite** : $-15{,}5$ est la borne de droite de $[-20{,}5\,;-15{,}5]$, crochet fermé : elle appartient à l'intervalle (figure).

::: resultat
Vrai : $-15{,}5$ °C est conforme (borne incluse).
:::

::: attention Erreur fréquente
Exclure une borne d'un intervalle fermé : avec $\le$, la valeur limite est conforme.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les relevés conformes",
            "partie": _II,
            "enonce": r"Combien des six relevés de la nuit sont conformes ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["3", "5", "6", "2"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "nombre de relevés",
            "explication": r"""1. **Critère** : un relevé est conforme s'il est dans $[-20{,}5\,;-15{,}5]$.
2. **Un par un** : $-19{,}6$, $-17{,}2$, $-15{,}5$ (borne incluse) et $-16{,}9$ sont dans l'intervalle ; $-20{,}8$ et $-21{,}0$ sont plus froids que $-20{,}5$ (figure).
3. **Total** : $4$ relevés conformes sur $6$.

::: resultat
$4$ relevés conformes.
:::

::: attention Erreur fréquente
Comparer les nombres négatifs comme s'ils étaient positifs : $-20{,}8 \lt -20{,}5$, ce relevé est en dehors de l'intervalle.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le relevé de 3 h",
            "partie": _III,
            "enonce": r"Pour le relevé de $3$ h, $-20{,}8$ °C, que vaut l'écart à $-18$ °C et que conclure ?",
            "choix": [
                r"L'écart vaut $2{,}8$ °C : non conforme",
                r"L'écart vaut $-2{,}8$ °C : conforme, car $-2{,}8 \le 2{,}5$",
                r"L'écart vaut $38{,}8$ °C : non conforme",
                r"L'écart vaut $2{,}8$ °C : conforme",
            ],
            "bonne": 0,
            "explication": r"""1. **Écart** : $|-20{,}8 + 18| = |-2{,}8| = 2{,}8$ °C : c'est la distance entre $-20{,}8$ et $-18$ (figure).
2. **Comparaison** : $2{,}8 \gt 2{,}5$ : le relevé s'écarte trop de $-18$ °C.
3. **Conclusion** : non conforme.

::: resultat
Écart de $2{,}8$ °C : relevé non conforme.
:::

::: attention Erreur fréquente
Oublier la valeur absolue et comparer $-2{,}8$ à $2{,}5$ : un écart est une distance, toujours positive.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "La température moyenne",
            "partie": _I,
            "enonce": r"La veille au soir, la moyenne de trois relevés valait $m' = -\dfrac{53}{3}$ °C. Cocher les affirmations justes.",
            "choix": [
                r"$m'$ est un nombre rationnel",
                r"$m'$ est un nombre décimal",
                r"$m'$ correspond à une température conforme",
                r"$m'$ appartient à $\mathbb{Z}$",
                r"L'écriture décimale de $m'$ est illimitée et périodique",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Rationnel** : $m' = -\dfrac{53}{3}$ est un quotient d'entiers : $m' \in \mathbb{Q}$.
2. **Pas décimal** : la fraction est irréductible ($53$ est premier) et son dénominateur $3$ n'est ni $2$ ni $5$ : $m' = -17{,}666\ldots$, écriture illimitée et périodique ; $m'$ n'est donc pas un entier non plus.
3. **Conformité** : $|-17{,}666\ldots + 18| = 0{,}333\ldots \le 2{,}5$ : la température $m'$ est conforme (figure).

::: resultat
Justes : $m'$ est rationnel, conforme, et son écriture décimale est illimitée et périodique.
:::

::: attention Erreur fréquente
Croire qu'un nombre affiché $-17{,}67$ par la calculatrice est décimal : c'est une valeur approchée de $-\dfrac{53}{3}$, qui n'est pas décimal.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Afficher la moyenne",
            "partie": _IV,
            "enonce": r"L'écran de la chambre froide affiche les températures arrondies au dixième. Qu'affiche-t-il pour $m' = -\dfrac{53}{3}$ ?",
            "choix": [r"$-17{,}6$", r"$-17{,}7$", r"$-17{,}67$", r"$-18$"],
            "bonne": 1,
            "explication": r"""1. **Écriture décimale** : $\dfrac{53}{3} = 17{,}666\ldots$, donc $m' = -17{,}666\ldots$
2. **Valeur la plus proche à un chiffre après la virgule** : $m'$ est entre $-17{,}7$ et $-17{,}6$ ; sa distance à $-17{,}7$ vaut $0{,}033\ldots$, sa distance à $-17{,}6$ vaut $0{,}066\ldots$ (figure).
3. **Conclusion** : l'arrondi au dixième est $-17{,}7$.

::: resultat
L'écran affiche $-17{,}7$ °C.
:::

::: attention Erreur fréquente
Couper après le premier chiffre ($-17{,}6$) : c'est une troncature, pas un arrondi ; la décimale suivante, $6$, fait passer au dixième voisin.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une consigne pour la nuit",
            "partie": _II,
            "enonce": r"La nuit, le gérant exige en plus que $\theta \le -17$. Quelles températures respectent à la fois la conformité et cette consigne ?",
            "choix": [
                r"$[-20{,}5\,;-17]$",
                r"$[-17\,;-15{,}5]$",
                r"${]{-\infty}\,;-15{,}5]}$",
                r"$[-20{,}5\,;-15{,}5]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Deux conditions** : « conforme **et** $\theta \le -17$ » : on cherche l'intersection $[-20{,}5\,;-15{,}5] \cap {]{-\infty}\,;-17]}$.
2. **Sur la droite** : la partie commune va de $-20{,}5$ à $-17$, les deux bornes étant incluses (figure).
3. **Résultat** : $[-20{,}5\,;-17]$.

::: resultat
$\theta \in [-20{,}5\,;-17]$.
:::

::: attention Erreur fréquente
Faire la réunion (${]{-\infty}\,;-15{,}5]}$) : « à la fois » correspond à l'intersection.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un programme qui se trompe",
            "partie": _V,
            "enonce": r"""Un technicien compte les relevés conformes avec ce programme.

```python
R = [-19.6, -17.2, -20.8,
     -15.5, -16.9, -21.0]
n = 0
for t in R:
    if abs(t + 18) < 2.5:
        n = n + 1
print(n)
```

Il affiche `3`. Pourquoi ne trouve-t-il pas le bon nombre ?""",
            "choix": [
                r"Il exclut $-15{,}5$, situé sur la borne : il faudrait `<=` au lieu de `<`",
                r"Il compte $-20{,}8$ par erreur",
                r"`abs` donne parfois un résultat négatif",
                r"Il faudrait écrire `abs(t - 18)`",
            ],
            "bonne": 0,
            "explication": r"""1. **Le test** : `abs(t + 18) < 2.5` traduit $|\theta + 18| \lt 2{,}5$, avec une inégalité **stricte**.
2. **Le relevé limite** : pour $-15{,}5$, `abs(t + 18)` vaut exactement $2{,}5$ : `2.5 < 2.5` est faux, ce relevé n'est pas compté (figure).
3. **Correction** : avec `<=`, le programme compte aussi $-15{,}5$ et affiche $4$.

::: resultat
Le test strict exclut la borne $-15{,}5$ : il faut écrire `abs(t + 18) <= 2.5`.
:::

::: attention Erreur fréquente
Négliger la différence entre $\lt$ et $\le$ : elle change le résultat dès qu'une valeur tombe exactement sur une borne.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
