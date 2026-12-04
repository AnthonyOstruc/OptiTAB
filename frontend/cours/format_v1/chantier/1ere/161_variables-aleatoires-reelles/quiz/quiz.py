# -*- coding: utf-8 -*-
"""Quiz du chapitre « Variables aléatoires réelles » (mathématiques Première, notion 161).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (diagrammes en bâtons, arbre pondéré, roue, simulation à graine fixe).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_162.txt, fichier du chapitre 161).
Données différentes du cours (dé −2/1/5, urne 3R 2B, jeux ±1 et ±3, forain 6 €/3 €), des exercices (tombola,
urnes, dés, tirage de 1 à 10, jeux A et B, tickets, jetons) et de la fiche : « au plus 3 € », loi −3/0/2/6,
pièce truquée à 0,6, nombres de bonnes réponses, loi 1 à 5 lue sur un diagramme ; −10/30 à 0,75/0,25,
−2/3/8, 0/2/4, E = 3 et E(X²) = 25, jeux R = 2S ; V(X + 5), Y = −2X + 7, 3X + 1, gain() à 7 € et −1 €,
échantillons avec E = 2 et σ = 5 ; épreuve : roue de kermesse à 10 secteurs (20 €, 5 €, 0 €) et mise de 4 €.
"""

_CHAPITRE = {
    "notion": 161,
    "titre": "Variables aléatoires réelles",
    "parties": [
        "Variable aléatoire réelle",
        "Loi de probabilité",
        "Espérance",
        "Variance et écart type",
        "Transformation affine et jeu équitable",
        "Simulation et moyenne d’un échantillon",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : variable aléatoire et loi
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des mots aux notations",
        "partie": _P[0],
        "enonce": r"$X$ est le gain, en euros, d'un joueur. L'événement « le joueur gagne au plus $3$ € » s'écrit $\{X \geqslant 3\}$.",
        "reponse": False,
        "explication": r"""1. **Sens de « au plus »** : gagner au plus $3$ €, c'est gagner $3$ € **ou moins**.
2. **Notation** : les issues pour lesquelles $X$ prend une valeur inférieure ou égale à $3$ forment l'événement $\{X \leqslant 3\}$.
3. **L'autre événement** : $\{X \geqslant 3\}$ signifie « le joueur gagne **au moins** $3$ € » (figure).

::: resultat
Faux : « au plus $3$ € » s'écrit $\{X \leqslant 3\}$.
:::

::: attention Erreur fréquente
Confondre « au plus » ($\leqslant$, c'est un maximum) et « au moins » ($\geqslant$, c'est un minimum).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compléter une loi",
        "partie": _P[1],
        "enonce": r"""Une variable aléatoire $X$ a la loi suivante. Quelle est la valeur de $p$ ?

| $x_i$ | $-3$ | $0$ | $2$ | $6$ |
|---|---|---|---|---|
| $P(X = x_i)$ | $0{,}15$ | $0{,}4$ | $p$ | $0{,}1$ |""",
        "nature": "nombre",
        "reponses": ["0,35"],
        "placeholder": "un nombre",
        "acceptees": ["0,35", "0.35", "35/100", "7/20"],
        "refusees": ["0,65", "0,25", "0,45", "1"],
        "explication": r"""1. **Propriété** : les probabilités d'une loi sont positives et leur somme vaut $1$.
2. **Équation** : $0{,}15 + 0{,}4 + p + 0{,}1 = 1$, soit $0{,}65 + p = 1$.
3. **Résolution** : $p = 1 - 0{,}65 = 0{,}35$, qui est bien compris entre $0$ et $1$ (figure).

::: resultat
$p = 0{,}35$.
:::

::: attention Erreur fréquente
Répondre $0{,}65$ : c'est la somme des probabilités connues ; il faut la retrancher de $1$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Loi avec un arbre",
        "partie": _P[1],
        "enonce": r"On lance deux fois de suite une pièce truquée pour laquelle la probabilité d'obtenir pile ($P$) vaut $0{,}6$. On note $X$ le nombre de piles obtenus. Que vaut $P(X = 1)$ ?",
        "figure": "a3_enonce",
        "choix": [r"$0{,}48$", r"$0{,}24$", r"$0{,}5$", r"$0{,}36$"],
        "bonne": 0,
        "explication": r"""1. **Arbre** : chaque lancer donne $P$ avec la probabilité $0{,}6$ et $F$ avec la probabilité $0{,}4$ ; on multiplie le long de chaque chemin.
2. **Issues qui donnent $X = 1$** : il y en a **deux**, $PF$ et $FP$.
3. **Calcul** : $P(X = 1) = 0{,}6 \times 0{,}4 + 0{,}4 \times 0{,}6 = 0{,}24 + 0{,}24 = 0{,}48$.
4. **Contrôle** : $P(X = 0) = 0{,}16$ et $P(X = 2) = 0{,}36$, et $0{,}16 + 0{,}48 + 0{,}36 = 1$ (figure).

::: resultat
$P(X = 1) = 0{,}48$.
:::

::: attention Erreur fréquente
Ne compter qu'un seul chemin ($0{,}24$) : il faut regrouper toutes les issues qui donnent la même valeur de $X$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire les inégalités",
        "partie": _P[0],
        "enonce": r"$X$ est le nombre de bonnes réponses d'un élève à un questionnaire de $5$ questions. Associer chaque phrase à l'événement correspondant.",
        "gauche": [
            r"L'élève a au moins $3$ bonnes réponses",
            r"L'élève a au plus $3$ bonnes réponses",
            r"L'élève a plus de $3$ bonnes réponses",
            r"L'élève a moins de $3$ bonnes réponses",
        ],
        "droite": [r"$\{X \geqslant 3\}$", r"$\{X \leqslant 3\}$", r"$\{X \gt 3\}$", r"$\{X \lt 3\}$"],
        "explication": r"""1. **« Au moins $3$ »** : $3$ ou plus, donc $\{X \geqslant 3\} = \{X = 3\} \cup \{X = 4\} \cup \{X = 5\}$.
2. **« Au plus $3$ »** : $3$ ou moins, donc $\{X \leqslant 3\}$ (valeurs $0$, $1$, $2$, $3$).
3. **« Plus de $3$ »** : strictement plus, donc $\{X \gt 3\}$ (valeurs $4$ et $5$).
4. **« Moins de $3$ »** : strictement moins, donc $\{X \lt 3\}$ (valeurs $0$, $1$, $2$).

::: resultat
Au moins : $\{X \geqslant 3\}$ ; au plus : $\{X \leqslant 3\}$ ; plus de : $\{X \gt 3\}$ ; moins de : $\{X \lt 3\}$.
:::

::: attention Erreur fréquente
Oublier que « au moins » et « au plus » **incluent** la valeur $3$, alors que « plus de » et « moins de » l'**excluent**.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une loi sur un diagramme",
        "partie": _P[1],
        "enonce": r"Le diagramme en bâtons représente la loi d'une variable aléatoire $X$. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"$P(X = 3) = 0{,}25$",
            r"$P(X \leqslant 2) = 0{,}4$",
            r"$P(X \gt 3) = 0{,}35$",
            r"$P(X \geqslant 4) = 0{,}2$",
            r"La valeur la plus probable de $X$ est $5$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lecture** : $P(X = 1) = 0{,}1$, $P(X = 2) = 0{,}3$, $P(X = 3) = 0{,}25$, $P(X = 4) = 0{,}2$, $P(X = 5) = 0{,}15$ ; la somme vaut bien $1$.
2. **$\{X \leqslant 2\}$** : $P(X = 1) + P(X = 2) = 0{,}1 + 0{,}3 = 0{,}4$.
3. **$\{X \gt 3\}$ et $\{X \geqslant 4\}$** : c'est le même événement ($X$ vaut $4$ ou $5$), de probabilité $0{,}2 + 0{,}15 = 0{,}35$, et non $0{,}2$.
4. **Valeur la plus probable** : c'est $2$ (bâton le plus haut), pas $5$ (figure).

::: resultat
Justes : $P(X = 3) = 0{,}25$, $P(X \leqslant 2) = 0{,}4$ et $P(X \gt 3) = 0{,}35$.
:::

::: attention Erreur fréquente
Ne garder que le bâton de la borne ($P(X = 4) = 0{,}2$) : $\{X \geqslant 4\}$ regroupe toutes les valeurs supérieures ou égales à $4$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : espérance, variance et écart type
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Espérance et moyenne des valeurs",
        "partie": _P[2],
        "enonce": r"Une variable aléatoire $X$ prend la valeur $-10$ avec la probabilité $0{,}75$ et la valeur $30$ avec la probabilité $0{,}25$. Alors $E(X) = 10$.",
        "reponse": False,
        "explication": r"""1. **Formule** : $E(X) = \sum p_ix_i$, moyenne des valeurs **pondérées par leurs probabilités**.
2. **Calcul** : $E(X) = 0{,}75 \times (-10) + 0{,}25 \times 30 = -7{,}5 + 7{,}5 = 0$.
3. **D'où vient $10$ ?** C'est la moyenne simple $\dfrac{-10 + 30}{2}$, qui ne tient pas compte des probabilités (figure).

::: resultat
Faux : $E(X) = 0$.
:::

::: attention Erreur fréquente
Faire la moyenne des valeurs sans les pondérer : la valeur $-10$, trois fois plus probable que $30$, pèse trois fois plus.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une espérance",
        "partie": _P[2],
        "enonce": r"""Calculer l'espérance de la variable aléatoire $X$ dont la loi est :

| $x_i$ | $-2$ | $3$ | $8$ |
|---|---|---|---|
| $P(X = x_i)$ | $0{,}5$ | $0{,}3$ | $0{,}2$ |""",
        "nature": "nombre",
        "reponses": ["1,5"],
        "placeholder": "un nombre",
        "acceptees": ["1,5", "1.5", "3/2"],
        "refusees": ["3", "-1", "2,5", "3,5"],
        "explication": r"""1. **Formule** : $E(X) = p_1x_1 + p_2x_2 + p_3x_3$.
2. **Produits** : $0{,}5 \times (-2) = -1$ ; $0{,}3 \times 3 = 0{,}9$ ; $0{,}2 \times 8 = 1{,}6$.
3. **Somme** : $E(X) = -1 + 0{,}9 + 1{,}6 = 1{,}5$ (figure).

::: resultat
$E(X) = 1{,}5$.
:::

::: attention Erreur fréquente
Calculer la moyenne simple des valeurs, $\dfrac{-2 + 3 + 8}{3} = 3$, ou oublier le signe moins de $-2$ (on trouverait $1 + 0{,}9 + 1{,}6 = 3{,}5$).
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Formule de König-Huygens",
        "partie": _P[3],
        "enonce": r"$X$ prend les valeurs $0$, $2$ et $4$ avec les probabilités respectives $0{,}25$ ; $0{,}5$ et $0{,}25$. Remettre dans l'ordre les étapes du calcul de $\sigma(X)$.",
        "etapes": [
            r"Calculer $E(X) = 0{,}25 \times 0 + 0{,}5 \times 2 + 0{,}25 \times 4 = 2$",
            r"Calculer $E(X^2) = 0{,}25 \times 0^2 + 0{,}5 \times 2^2 + 0{,}25 \times 4^2 = 6$",
            r"Appliquer la formule de König-Huygens : $V(X) = 6 - 2^2 = 2$",
            r"Conclure : $\sigma(X) = \sqrt{2} \approx 1{,}41$",
        ],
        "explication": r"""1. **Espérance** : $E(X) = 0 + 1 + 1 = 2$.
2. **Moyenne des carrés** : on élève les **valeurs** au carré : $E(X^2) = 0 + 0{,}5 \times 4 + 0{,}25 \times 16 = 2 + 4 = 6$.
3. **Variance** : $V(X) = E(X^2) - \big(E(X)\big)^2 = 6 - 4 = 2$.
4. **Écart type** : $\sigma(X) = \sqrt{V(X)} = \sqrt{2} \approx 1{,}41$ (figure).

::: resultat
Espérance, moyenne des carrés, variance, écart type : $\sigma(X) = \sqrt{2} \approx 1{,}41$.
:::

::: attention Erreur fréquente
Calculer $\big(E(X)\big)^2 = 4$ à la place de $E(X^2) = 6$, ou s'arrêter à la variance sans prendre la racine carrée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Écart type sans la loi",
        "partie": _P[3],
        "enonce": r"Une variable aléatoire $X$ vérifie $E(X) = 3$ et $E(X^2) = 25$. Que vaut $\sigma(X)$ ?",
        "choix": [r"$4$", r"$16$", r"$\sqrt{22}$", r"$5$"],
        "bonne": 0,
        "explication": r"""1. **Formule de König-Huygens** : $V(X) = E(X^2) - \big(E(X)\big)^2$.
2. **Variance** : $V(X) = 25 - 3^2 = 25 - 9 = 16$.
3. **Écart type** : $\sigma(X) = \sqrt{16} = 4$.

::: resultat
$\sigma(X) = 4$.
:::

::: attention Erreur fréquente
Donner la variance ($16$) au lieu de l'écart type, ou oublier d'élever $E(X)$ au carré ($25 - 3 = 22$).
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Même espérance, risques différents",
        "partie": _P[3],
        "enonce": r"Deux jeux ont pour gains algébriques $R$ et $S$ (en euros) : $R$ vaut $-3$ ou $9$, $S$ vaut $-1$ ou $3$, avec les probabilités respectives $\dfrac{3}{4}$ et $\dfrac{1}{4}$ (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Les deux jeux sont équitables",
            r"$\sigma(R) = 3\,\sigma(S)$",
            r"Le jeu $S$ est le moins risqué",
            r"Le jeu $R$ est favorable au joueur, car on peut y gagner $9$ €",
            r"$V(R) = 3\,V(S)$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Espérances** : $E(R) = \dfrac{3}{4} \times (-3) + \dfrac{1}{4} \times 9 = 0$ et $E(S) = \dfrac{3}{4} \times (-1) + \dfrac{1}{4} \times 3 = 0$ : les deux jeux sont équitables.
2. **Variances** (König-Huygens) : $E(R^2) = \dfrac{3}{4} \times 9 + \dfrac{1}{4} \times 81 = 27$, donc $V(R) = 27$ ; $E(S^2) = \dfrac{3}{4} \times 1 + \dfrac{1}{4} \times 9 = 3$, donc $V(S) = 3$.
3. **Écarts types** : $\sigma(R) = \sqrt{27} = 3\sqrt{3}$ et $\sigma(S) = \sqrt{3}$, donc $\sigma(R) = 3\,\sigma(S)$ ; en revanche $V(R) = 9\,V(S)$ (en effet $R = 3S$ et $V(3S) = 3^2\,V(S)$).
4. **Risque** : à espérance égale, le jeu le moins risqué est celui dont l'écart type est le plus petit : $S$ (figure).

::: resultat
Justes : les deux jeux sont équitables, $\sigma(R) = 3\,\sigma(S)$, $S$ est le moins risqué.
:::

::: attention Erreur fréquente
Juger un jeu sur son plus gros gain : c'est l'espérance qui dit si un jeu est favorable, et l'écart type qui mesure le risque. Autre piège : la variance est multipliée par $3^2 = 9$, pas par $3$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : transformation affine et simulation
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ajouter une constante",
        "partie": _P[4],
        "enonce": r"Si $V(X) = 9$, alors $V(X + 5) = 14$.",
        "reponse": False,
        "explication": r"""1. **Propriété** : $V(aX + b) = a^2V(X)$ ; ici $a = 1$ et $b = 5$.
2. **Calcul** : $V(X + 5) = 1^2 \times V(X) = 9$.
3. **Interprétation** : ajouter $5$ décale toutes les valeurs de $5$ sans changer leurs écarts à l'espérance (figure).

::: resultat
Faux : $V(X + 5) = V(X) = 9$.
:::

::: attention Erreur fréquente
Ajouter la constante à la variance : une constante change l'espérance ($E(X + 5) = E(X) + 5$), pas la dispersion.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Variance de aX + b",
        "partie": _P[4],
        "enonce": r"Une variable aléatoire $X$ vérifie $E(X) = 4$ et $\sigma(X) = 3$. On pose $Y = -2X + 7$. Calculer $V(Y)$.",
        "nature": "nombre",
        "reponses": ["36"],
        "placeholder": "un nombre",
        "acceptees": ["36", "36,0", "6²"],
        "refusees": ["-11", "18", "-18", "6", "12"],
        "explication": r"""1. **Variance de $X$** : $V(X) = \sigma(X)^2 = 3^2 = 9$.
2. **Propriété** : $V(aX + b) = a^2V(X)$, avec $a = -2$ et $b = 7$.
3. **Calcul** : $V(Y) = (-2)^2 \times 9 = 4 \times 9 = 36$ ; la constante $7$ n'intervient pas.
4. **Contrôle** : $\sigma(Y) = |-2| \times 3 = 6$ et $6^2 = 36$.

::: resultat
$V(Y) = 36$.
:::

::: attention Erreur fréquente
Écrire $V(Y) = -2V(X) + 7 = -11$ : une variance n'est jamais négative ; le coefficient est **au carré** et la constante disparaît.
:::""",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Changer les règles d'un jeu",
        "partie": _P[4],
        "enonce": r"Le gain $X$ d'un jeu, en euros, vérifie $E(X) = -0{,}5$ et $\sigma(X) = 2$. L'organisateur triple tous les gains, puis offre un bonus de $1$ € à chaque partie : le nouveau gain est $Y = 3X + 1$. Quelle affirmation est juste ?",
        "choix": [
            r"$E(Y) = -0{,}5$ et $\sigma(Y) = 6$",
            r"$E(Y) = -1{,}5$ et $\sigma(Y) = 6$",
            r"$E(Y) = -0{,}5$ et $\sigma(Y) = 7$",
            r"$E(Y) = 0{,}5$ et $\sigma(Y) = 18$",
        ],
        "bonne": 0,
        "explication": r"""1. **Espérance** : $E(3X + 1) = 3E(X) + 1 = 3 \times (-0{,}5) + 1 = -0{,}5$.
2. **Écart type** : $\sigma(3X + 1) = |3| \times \sigma(X) = 6$ ; le bonus de $1$ € ne change pas la dispersion.
3. **Conclusion** : $E(Y) \lt 0$, le jeu reste défavorable au joueur, mais il devient plus risqué (figure).

::: resultat
$E(Y) = -0{,}5$ et $\sigma(Y) = 6$ : le jeu reste défavorable.
:::

::: attention Erreur fréquente
Oublier le bonus dans l'espérance ($-1{,}5$), ou l'ajouter à l'écart type ($7$) : la constante agit sur $E$, pas sur $\sigma$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Simulation et espérance",
        "partie": _P[5],
        "enonce": r"""La fonction `gain` simule une partie d'un jeu ; la fonction `moyenne(n)` renvoie la moyenne des gains de $n$ parties.

```python
from random import randint

def gain():
    if randint(1, 5) == 1:
        return 7
    else:
        return -1

def moyenne(n):
    s = 0
    for k in range(n):
        s = s + gain()
    return s / n
```

Autour de quelle valeur `moyenne(10000)` devrait-elle se trouver ?""",
        "nature": "nombre",
        "reponses": ["0,6"],
        "placeholder": "un nombre",
        "acceptees": ["0,6", "0.6", "3/5"],
        "refusees": ["3", "1,4", "7", "-0,6", "6"],
        "explication": r"""1. **Loi simulée** : `randint(1, 5)` renvoie un entier entre $1$ et $5$ au hasard ; le gain vaut $7$ avec la probabilité $\dfrac{1}{5}$ et $-1$ avec la probabilité $\dfrac{4}{5}$.
2. **Espérance** : $E = \dfrac{1}{5} \times 7 + \dfrac{4}{5} \times (-1) = 1{,}4 - 0{,}8 = 0{,}6$.
3. **Loi des grands nombres** : pour un grand échantillon ($10\,000$ parties), la moyenne observée est le plus souvent proche de l'espérance (figure).

::: resultat
`moyenne(10000)` est proche de $0{,}6$.
:::

::: attention Erreur fréquente
Faire la moyenne des deux valeurs, $\dfrac{7 + (-1)}{2} = 3$, sans tenir compte de leurs probabilités : le gain $-1$ sort quatre fois plus souvent.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fluctuation des moyennes d'échantillons",
        "partie": _P[5],
        "enonce": r"Une variable aléatoire $X$ a pour espérance $\mu = 2$ et pour écart type $\sigma = 5$. On simule des échantillons de taille $n$ et on calcule leur moyenne $m$. Cocher les affirmations justes.",
        "choix": [
            r"Pour $n = 100$, $\dfrac{2\sigma}{\sqrt{n}} = 1$",
            r"Environ $95\,\%$ des échantillons de taille $100$ ont une moyenne dans $[1\,;3]$",
            r"Pour $n = 400$, l'écart $\dfrac{2\sigma}{\sqrt{n}}$ est deux fois plus petit que pour $n = 100$",
            r"La moyenne d'un échantillon de taille $100$ vaut toujours exactement $2$",
            r"Pour diviser l'écart $\dfrac{2\sigma}{\sqrt{n}}$ par $2$, il suffit de doubler $n$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Pour $n = 100$** : $\dfrac{2\sigma}{\sqrt{n}} = \dfrac{2 \times 5}{10} = 1$ ; l'intervalle $[\mu - 1\,;\mu + 1] = [1\,;3]$ contient le plus souvent (environ $95\,\%$ des cas) la moyenne $m$.
2. **Pour $n = 400$** : $\dfrac{10}{\sqrt{400}} = \dfrac{10}{20} = 0{,}5$, deux fois plus petit.
3. **Il faut quadrupler $n$** : $\sqrt{4n} = 2\sqrt{n}$ ; doubler $n$ ne divise l'écart que par $\sqrt{2}$.
4. **Fluctuation** : la moyenne $m$ varie d'un échantillon à l'autre ; elle n'est pas toujours égale à $\mu$ (figure).

::: resultat
Justes : écart $1$ pour $n = 100$, environ $95\,\%$ des moyennes dans $[1\,;3]$, écart divisé par $2$ pour $n = 400$.
:::

::: attention Erreur fréquente
Croire que doubler la taille de l'échantillon divise l'écart par $2$ : à cause de la racine carrée, il faut multiplier $n$ par $4$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_161", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Variable aléatoire et loi de probabilité",
        "intro": "Des mots aux notations, compléter une loi, loi avec un arbre, lire les inégalités, lire une loi sur un diagramme.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Espérance, variance et écart type",
        "intro": "Espérance pondérée, calcul d'une espérance, formule de König-Huygens, écart type, comparer deux jeux selon le risque.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Transformation affine et simulation",
        "intro": "Variance de X + b et de aX + b, changer les règles d'un jeu, simulation en Python, fluctuation des moyennes d'échantillons.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
