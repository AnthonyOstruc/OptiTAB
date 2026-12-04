# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Probabilités conditionnelles et indépendance » (notion 183).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Vélos : P(E) = 0,4 ; P_E(R) = 0,15 ; P_Ē(R) = 0,05 → P(E ∩ R) = 0,06 ; P(Ē ∩ R) = 0,03 ; P(R) = 0,09 ;
P_R(E) = 2/3 ; P(E) × P(R) = 0,036 ≠ 0,06 ; simulation : else → random() < 0.05 ;
trois vélos électriques : au moins un retour = 1 − 0,85³ = 0,385875 ≈ 0,386.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les vélos à l'atelier",
    "intro": "Une épreuve en 8 questions : traduire, arbre, probabilités totales, inversion, indépendance, simulation et répétition d'épreuves.",
    "duree": 30,
    "parties": [
        "Probabilité conditionnelle",
        "Arbres pondérés",
        "Partition et probabilités totales",
        "Inverser un conditionnement : les tests",
        "Indépendance de deux événements",
        "Simulation en Python",
        "Répétition d’épreuves de Bernoulli",
    ],
    "contexte": r"""Un magasin vend des vélos électriques et des vélos classiques : $40\,\%$ des vélos vendus sont électriques. Parmi les vélos électriques, $15\,\%$ reviennent à l'atelier pour une réparation dans l'année ; parmi les vélos classiques, $5\,\%$.

On choisit au hasard un vélo vendu. On note $E$ : « le vélo est électrique » et $R$ : « le vélo revient à l'atelier dans l'année ». La figure donne la forme de l'arbre pondéré, à compléter.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Traduire l'énoncé",
            "partie": "Probabilité conditionnelle",
            "enonce": r"Le nombre $0{,}15$ de l'énoncé est égal à :",
            "choix": [r"$P_E(R)$", r"$P(E \cap R)$", r"$P_R(E)$", r"$P(R)$"],
            "bonne": 0,
            "explication": r"""1. **La phrase** : « **parmi** les vélos électriques, $15\,\%$ reviennent à l'atelier ».
2. **La condition** : ce qui suit « parmi » : le vélo est électrique ($E$) ; on mesure le retour à l'atelier ($R$).
3. **Notation** : $P_E(R) = 0{,}15$, poids de la branche qui va de $E$ à $R$ (figure).

::: resultat
$0{,}15 = P_E(R)$.
:::

::: attention Erreur fréquente
Écrire $P(E \cap R) = 0{,}15$ : ce serait la proportion, parmi **tous** les vélos, de ceux qui sont électriques et reviennent ; elle vaut $0{,}4 \times 0{,}15 = 0{,}06$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Probabilité d'un chemin",
            "partie": "Arbres pondérés",
            "enonce": r"Calculer $P(E \cap R)$.",
            "nature": "nombre",
            "reponses": ["0,06"],
            "placeholder": "un nombre",
            "acceptees": ["0,06", "0.06", "0,4*0,15"],
            "refusees": ["0,15", "0,4", "0,55", "0,02"],
            "explication": r"""1. **Le chemin** : $E \cap R$ correspond au chemin $E \to R$ de l'arbre (figure).
2. **Produit** : $P(E \cap R) = P(E) \times P_E(R) = 0{,}4 \times 0{,}15 = 0{,}06$.
3. **Interprétation** : $6\,\%$ des vélos vendus sont des vélos électriques qui reviennent à l'atelier.

::: resultat
$P(E \cap R) = 0{,}06$.
:::

::: attention Erreur fréquente
Ajouter les poids des branches ($0{,}4 + 0{,}15 = 0{,}55$) : la probabilité d'un chemin est le **produit** des probabilités de ses branches.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Probabilités totales",
            "partie": "Partition et probabilités totales",
            "enonce": r"La probabilité qu'un vélo vendu revienne à l'atelier dans l'année est :",
            "choix": [r"$0{,}09$", r"$0{,}2$", r"$0{,}06$", r"$0{,}1$"],
            "bonne": 0,
            "explication": r"""1. **Partition** : un vélo est électrique ou classique : $E$ et $\overline{E}$ forment une partition.
2. **Les deux chemins vers $R$** : $P(E \cap R) = 0{,}06$ et $P(\overline{E} \cap R) = 0{,}6 \times 0{,}05 = 0{,}03$ (figure).
3. **Probabilités totales** : $P(R) = 0{,}06 + 0{,}03 = 0{,}09$.

::: resultat
$P(R) = 0{,}09$ : $9\,\%$ des vélos vendus reviennent à l'atelier.
:::

::: attention Erreur fréquente
Ajouter les deux taux ($0{,}15 + 0{,}05 = 0{,}2$) ou en faire la moyenne ($0{,}1$) : il y a moins de vélos électriques ($40\,\%$) que de classiques ($60\,\%$) ; chaque taux est pondéré par sa part.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Inverser le conditionnement",
            "partie": "Inverser un conditionnement : les tests",
            "enonce": r"Un vélo revient à l'atelier. Quelle est la probabilité que ce soit un vélo électrique ? Donner la valeur exacte.",
            "nature": "nombre",
            "reponses": ["2/3"],
            "placeholder": "un nombre",
            "acceptees": ["2/3", "6/9", "0,06/0,09"],
            "refusees": ["0,15", "0,4", "0,06", "0,67"],
            "explication": r"""1. **Ce que l'on cherche** : on **sait** que le vélo revient : c'est $P_R(E)$.
2. **Formule** : $P_R(E) = \dfrac{P(E \cap R)}{P(R)} = \dfrac{0{,}06}{0{,}09}$.
3. **Valeur exacte** : $\dfrac{0{,}06}{0{,}09} = \dfrac{6}{9} = \dfrac{2}{3}$. Sur $100$ vélos vendus, $9$ reviennent à l'atelier, dont $6$ électriques (figure).

::: resultat
$P_R(E) = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Répondre $0{,}15$, c'est-à-dire $P_E(R)$ : on inverse le conditionnement ; ici, la condition est « le vélo revient », donc on divise par $P(R)$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Indépendance",
            "partie": "Indépendance de deux événements",
            "enonce": r"Les événements $E$ et $R$ sont indépendants.",
            "reponse": False,
            "explication": r"""1. **Le produit** : $P(E) \times P(R) = 0{,}4 \times 0{,}09 = 0{,}036$.
2. **L'intersection** : $P(E \cap R) = 0{,}06$ (question 2).
3. **Conclusion** : $0{,}06 \neq 0{,}036$ : $E$ et $R$ ne sont pas indépendants. Autre lecture : $P_E(R) = 0{,}15$ est différent de $P(R) = 0{,}09$ ; les vélos électriques reviennent plus souvent (figure).

::: resultat
Faux : $P(E \cap R) = 0{,}06 \neq P(E) \times P(R) = 0{,}036$.
:::

::: attention Erreur fréquente
Conclure « indépendants » parce que les deux événements peuvent se produire ensemble : il faut comparer $P(E \cap R)$ et $P(E) \times P(R)$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Compléter une simulation",
            "partie": "Simulation en Python",
            "enonce": r"""On veut simuler le choix d'un vélo vendu :

```python
from random import random

def velo():
    e = random() < 0.4
    if e:
        r = random() < 0.15
    else:
        r = random() < ...
    return e, r
```

Par quel nombre faut-il remplacer les points de suspension ?""",
            "choix": ["`0.05`", "`0.95`", "`0.6`", "`0.85`"],
            "bonne": 0,
            "explication": r"""1. **Premier niveau** : `e = random() < 0.4` est vrai avec la probabilité $0{,}4 = P(E)$.
2. **Branche $E$** : `r = random() < 0.15` simule $P_E(R) = 0{,}15$.
3. **Branche $\overline{E}$** : le vélo est classique ; il revient avec la probabilité $P_{\overline{E}}(R) = 0{,}05$, d'où `random() < 0.05`. Sur $100\,000$ vélos simulés, la fréquence des retours est proche de $0{,}09$.

::: resultat
Il faut écrire `r = random() < 0.05`.
:::

::: attention Erreur fréquente
Écrire `0.95`, la probabilité qu'un vélo classique **ne** revienne **pas** : le test `random() < p` est vrai avec la probabilité $p$ ; il faut donc la probabilité du retour.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Au moins un retour",
            "partie": "Répétition d’épreuves de Bernoulli",
            "enonce": r"Un client achète $3$ vélos électriques ; chacun revient à l'atelier avec la probabilité $0{,}15$, indépendamment des autres. Quelle est la probabilité qu'au moins un des trois revienne à l'atelier ? Arrondir au millième.",
            "nature": "nombre",
            "reponses": ["0,386"],
            "placeholder": "un nombre",
            "tolerance": 0.0005,
            "acceptees": ["0,386", "0.386", "1-0,85^3"],
            "refusees": ["0,45", "0,614", "0,003", "0,325"],
            "explication": r"""1. **Bernoulli** : pour chaque vélo, succès « il revient » de probabilité $0{,}15$ ; $3$ répétitions indépendantes.
2. **Événement contraire** : « au moins un revient » a pour contraire « aucun ne revient », de probabilité $0{,}85^3 = 0{,}614125$ (figure).
3. **Conclusion** : $1 - 0{,}85^3 = 0{,}385875 \approx 0{,}386$.

::: resultat
La probabilité vaut $1 - 0{,}85^3 \approx 0{,}386$.
:::

::: attention Erreur fréquente
Calculer $3 \times 0{,}15 = 0{,}45$ : on compterait plusieurs fois les cas où deux ou trois vélos reviennent ; on passe par l'événement contraire.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Interpréter les résultats",
            "partie": "Inverser un conditionnement : les tests",
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                "Parmi les vélos qui reviennent à l'atelier, deux sur trois sont électriques",
                "Un vélo électrique a deux chances sur trois de revenir à l'atelier",
                r"Savoir qu'un vélo revient rend plus probable qu'il soit électrique : $P_R(E) > P(E)$",
                r"$P(\overline{E} \cap R) = 0{,}03$",
                r"Les vélos électriques représentent $15\,\%$ des retours à l'atelier",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Parmi les retours** : $P_R(E) = \dfrac{2}{3}$ (question 4) : deux retours sur trois concernent un vélo électrique : juste ; ils ne représentent donc pas $15\,\%$ des retours : faux.
2. **Parmi les électriques** : $P_E(R) = 0{,}15$, et non $\dfrac{2}{3}$ : faux.
3. **Comparaison** : $P_R(E) \approx 0{,}667 > P(E) = 0{,}4$ : le retour à l'atelier rend le vélo électrique plus probable (figure) : juste.
4. **Chemin** : $P(\overline{E} \cap R) = 0{,}6 \times 0{,}05 = 0{,}03$ : juste.

::: resultat
Affirmations justes : deux retours sur trois sont électriques ; $P_R(E) > P(E)$ ; $P(\overline{E} \cap R) = 0{,}03$.
:::

::: attention Erreur fréquente
Confondre $P_R(E) = \dfrac{2}{3}$ (parmi les retours) et $P_E(R) = 0{,}15$ (parmi les vélos électriques) : la condition change le groupe dans lequel on compte.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
