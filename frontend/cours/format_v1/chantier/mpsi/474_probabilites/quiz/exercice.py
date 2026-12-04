# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Probabilités » (MPSI, 474).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une roue équilibrée à 5 secteurs : issues de deux lancers, passage au contraire, probabilité conditionnelle,
loi du plus grand numéro, indépendance de (S = 6) et de (X₁ = 1), espérances (transfert, linéarité,
indépendance), variance de la somme de 100 lancers, inégalités de concentration et loi faible des grands nombres.
Une question par partie du cours (I à VIII). Données différentes du cours et des exercices. Tous les calculs sont
refaits par verif_quiz.py.
"""
PARTIES = [
    "Univers, événements, variables aléatoires",
    "Espaces probabilisés finis",
    "Probabilités conditionnelles",
    "Loi d’une variable aléatoire",
    "Indépendance",
    "Espérance",
    "Variance, écart type, covariance",
    "Inégalités de concentration et loi faible des grands nombres",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la roue à cinq secteurs",
    "intro": "Une épreuve en 8 questions, une par partie du cours : issues et événements, passage au contraire, probabilité conditionnelle, loi du plus grand numéro, indépendance, espérances, variance d'une somme, inégalités de concentration et loi faible des grands nombres.",
    "duree": 30,
    "parties": PARTIES,
    "contexte": r"""Une roue équilibrée est partagée en $5$ secteurs de même taille, numérotés de $1$ à $5$. À chaque lancer, le numéro obtenu suit la loi uniforme sur $\{1, 2, 3, 4, 5\}$, et les lancers successifs sont indépendants.

Pour deux lancers, on note $X_1$ et $X_2$ les numéros obtenus, $\Omega = \{1, \dots, 5\}^2$ l'univers, muni de la probabilité uniforme, $S = X_1 + X_2$ et $M = \max(X_1, X_2)$. Les questions sur $T$ portent sur $100$ lancers.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Événements",
            "partie": _I,
            "enonce": r"Combien d'issues de $\Omega$ réalisent l'événement $(S = 6)$ ?",
            "choix": [r"$5$", r"$3$", r"$4$", r"$6$"],
            "bonne": 0,
            "explication": r"""1. **Décrire l'événement** : $(S = 6)$ est la partie de $\Omega$ formée des couples $(a, b)$ tels que $a + b = 6$.
2. **Lister les couples** : $(1, 5)$, $(2, 4)$, $(3, 3)$, $(4, 2)$, $(5, 1)$ ; chaque valeur de $a$ convient, et $b = 6 - a$ est alors imposé (figure).
3. **Compter** : $5$ issues ; $(1, 5)$ et $(5, 1)$ sont deux issues distinctes, car le premier lancer n'est pas le second.

::: resultat
$5$ issues réalisent l'événement $(S = 6)$.
:::

::: attention Erreur fréquente
Compter les paires $\{1, 5\}$, $\{2, 4\}$, $\{3, 3\}$ et trouver $3$ : les issues sont des couples ordonnés, et $(1, 5) \ne (5, 1)$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Passer au contraire",
            "partie": _II,
            "enonce": r"La probabilité d'obtenir au moins un $5$ en deux lancers vaut $\dfrac{2}{5}$.",
            "reponse": False,
            "explication": r"""1. **Passer au contraire** : « aucun $5$ » signifie $X_1 \le 4$ et $X_2 \le 4$, soit $4^2 = 16$ issues sur $25$ (figure).
2. **Probabilité uniforme** : $P(\text{aucun } 5) = \dfrac{16}{25}$.
3. **Conclure** : $P(\text{au moins un } 5) = 1 - \dfrac{16}{25} = \dfrac{9}{25}$, alors que $\dfrac{2}{5} = \dfrac{10}{25}$.

::: resultat
Faux : la probabilité d'obtenir au moins un $5$ vaut $\dfrac{9}{25}$.
:::

::: attention Erreur fréquente
Additionner $\dfrac{1}{5} + \dfrac{1}{5}$ : les événements $(X_1 = 5)$ et $(X_2 = 5)$ ne sont pas incompatibles, l'issue $(5, 5)$ serait comptée deux fois.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Probabilité conditionnelle",
            "partie": _III,
            "enonce": r"Sachant que la somme $S$ est paire, quelle est la probabilité que les deux numéros soient impairs ? Donner une fraction irréductible.",
            "nature": "nombre",
            "reponses": ["9/13"],
            "acceptees": ["9/13", "18/26"],
            "refusees": ["9/25", "3/5", "13/25"],
            "placeholder": "fraction",
            "explication": r"""1. **L'événement connu** : $S$ est paire si les deux numéros sont impairs ($3 \times 3 = 9$ issues) ou tous deux pairs ($2 \times 2 = 4$ issues), d'où $P(S \text{ paire}) = \dfrac{13}{25}$ (figure).
2. **L'intersection** : « deux numéros impairs » entraîne « $S$ paire », donc l'intersection compte $9$ issues, de probabilité $\dfrac{9}{25}$.
3. **Définition** : $P(\text{deux impairs} \mid S \text{ paire}) = \dfrac{9/25}{13/25} = \dfrac{9}{13}$.

::: resultat
La probabilité cherchée vaut $\dfrac{9}{13}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{9}{25}$, probabilité de l'intersection : sachant $S$ paire, on ne garde que les $13$ issues où $S$ est paire, et l'on divise par $\dfrac{13}{25}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Loi du plus grand numéro",
            "partie": _IV,
            "enonce": r"Associer chaque événement à sa probabilité.",
            "gauche": [r"$(M = 2)$", r"$(M = 3)$", r"$(M = 4)$", r"$(M = 5)$"],
            "droite": [r"$\dfrac{3}{25}$", r"$\dfrac{1}{5}$", r"$\dfrac{7}{25}$", r"$\dfrac{9}{25}$"],
            "explication": r"""1. **Passer par $(M \le k)$** : $M \le k$ équivaut à $X_1 \le k$ et $X_2 \le k$, d'où $k^2$ issues et $P(M \le k) = \dfrac{k^2}{25}$.
2. **Différence** : $(M = k)$ est $(M \le k)$ privé de $(M \le k - 1)$, donc $P(M = k) = \dfrac{k^2 - (k - 1)^2}{25} = \dfrac{2k - 1}{25}$ (figure).
3. **Valeurs** : $\dfrac{3}{25}$, $\dfrac{5}{25} = \dfrac{1}{5}$, $\dfrac{7}{25}$ et $\dfrac{9}{25}$ pour $k = 2, 3, 4, 5$ ; avec $P(M = 1) = \dfrac{1}{25}$, la somme vaut bien $1$.

::: resultat
$P(M = 2) = \dfrac{3}{25}$ ; $P(M = 3) = \dfrac{1}{5}$ ; $P(M = 4) = \dfrac{7}{25}$ ; $P(M = 5) = \dfrac{9}{25}$.
:::

::: attention Erreur fréquente
Croire que $M$ suit la loi uniforme : le plus grand de deux numéros favorise les grandes valeurs ; $(M = 5)$ compte $9$ issues, $(M = 1)$ une seule.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Événements indépendants",
            "partie": _V,
            "enonce": r"Lequel de ces événements est indépendant de l'événement $A = (X_1 = 1)$ ?",
            "choix": [r"$(S = 6)$", r"$(S = 5)$", r"$(M = 5)$", r"$(S \le 3)$"],
            "bonne": 0,
            "explication": r"""1. **Le critère** : $B$ est indépendant de $A$ si $P(A \cap B) = P(A)\,P(B)$, avec ici $P(A) = \dfrac{1}{5}$.
2. **L'événement $(S = 6)$** : $P(S = 6) = \dfrac{5}{25} = \dfrac{1}{5}$ et $A \cap (S = 6) = \{(1, 5)\}$, de probabilité $\dfrac{1}{25} = \dfrac{1}{5} \times \dfrac{1}{5}$ (figure) ; quel que soit $X_1$, un seul numéro $X_2$ complète la somme $6$.
3. **Les autres** : $P\big(A \cap (S = 5)\big) = \dfrac{1}{25} \ne \dfrac{1}{5} \times \dfrac{4}{25}$ ; $P\big(A \cap (M = 5)\big) = \dfrac{1}{25} \ne \dfrac{1}{5} \times \dfrac{9}{25}$ ; $P\big(A \cap (S \le 3)\big) = \dfrac{2}{25} \ne \dfrac{1}{5} \times \dfrac{3}{25}$.

::: resultat
Seul l'événement $(S = 6)$ est indépendant de $(X_1 = 1)$.
:::

::: attention Erreur fréquente
Croire que $S$, qui « dépend » de $X_1$, ne peut donner aucun événement indépendant de $A$ : l'indépendance est une égalité de probabilités, qui se vérifie par le calcul.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Calculs d'espérances",
            "partie": _VI,
            "enonce": r"Cocher les égalités vraies.",
            "choix": [
                r"$\mathrm{E}(M) = \dfrac{19}{5}$",
                r"$\mathrm{E}\left(X_1^2\right) = \mathrm{E}(X_1)^2 = 9$",
                r"$\mathrm{E}\big(\min(X_1, X_2)\big) = \dfrac{11}{5}$",
                r"$\mathrm{E}(X_1 X_2) = 9$",
                r"$\mathrm{E}\left(\dfrac{1}{X_1}\right) = \dfrac{1}{3}$",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Espérance de $M$** : avec la loi de $M$, $\mathrm{E}(M) = \dfrac{1 \times 1 + 2 \times 3 + 3 \times 5 + 4 \times 7 + 5 \times 9}{25} = \dfrac{95}{25} = \dfrac{19}{5}$ (figure).
2. **Linéarité** : $\min(X_1, X_2) + \max(X_1, X_2) = X_1 + X_2$, donc $\mathrm{E}\big(\min(X_1, X_2)\big) = 3 + 3 - \dfrac{19}{5} = \dfrac{11}{5}$, sans chercher la loi du minimum.
3. **Indépendance et transfert** : $X_1$ et $X_2$ sont indépendantes, d'où $\mathrm{E}(X_1X_2) = 3 \times 3 = 9$ ; en revanche $\mathrm{E}\left(X_1^2\right) = \dfrac{1 + 4 + 9 + 16 + 25}{5} = 11$ et $\mathrm{E}\left(\dfrac{1}{X_1}\right) = \dfrac{1}{5}\left(1 + \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4} + \dfrac{1}{5}\right) = \dfrac{137}{300}$.

::: resultat
Justes : $\mathrm{E}(M) = \dfrac{19}{5}$, $\mathrm{E}\big(\min(X_1, X_2)\big) = \dfrac{11}{5}$ et $\mathrm{E}(X_1X_2) = 9$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{E}\big(f(X)\big) = f\big(\mathrm{E}(X)\big)$ : c'est faux pour le carré ($11 \ne 9$) comme pour l'inverse ($\dfrac{137}{300} \ne \dfrac{1}{3}$).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Variance d'une somme",
            "partie": _VII,
            "enonce": r"On lance la roue $100$ fois ; $X_i$ est le numéro obtenu au lancer $i$ et $T = X_1 + X_2 + \cdots + X_{100}$. Calculer $\mathrm{V}(T)$.",
            "nature": "nombre",
            "reponses": ["200"],
            "acceptees": ["200"],
            "refusees": ["1100", "20000", "2"],
            "tolerance": 0,
            "placeholder": "valeur",
            "explication": r"""1. **Variance d'un lancer** : par la formule de König-Huygens, $\mathrm{V}(X_1) = \mathrm{E}\left(X_1^2\right) - \mathrm{E}(X_1)^2 = 11 - 9 = 2$ (figure).
2. **Somme de variables indépendantes** : les covariances $\mathrm{Cov}(X_i, X_j)$, pour $i \ne j$, sont nulles, donc $\mathrm{V}(T) = \mathrm{V}(X_1) + \cdots + \mathrm{V}(X_{100})$.
3. **Calcul** : $\mathrm{V}(T) = 100 \times 2 = 200$ ; de même, $\mathrm{E}(T) = 100 \times 3 = 300$.

::: resultat
$\mathrm{V}(T) = 200$, et $\sigma(T) = 10\sqrt{2} \approx 14{,}1$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{V}(100X_1) = 100^2 \times 2 = 20\,000$ : $T$ est la somme de $100$ lancers indépendants, pas $100$ fois le même lancer.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Concentration et grands nombres",
            "partie": _VIII,
            "enonce": r"Toujours avec $T = X_1 + \cdots + X_{100}$, cocher les affirmations vraies.",
            "choix": [
                r"$P(|T - 300| \ge 40) \le \dfrac{1}{8}$",
                r"$P\left(\left|\dfrac{T}{100} - 3\right| \ge 0{,}1\right) \le \dfrac{1}{5}$",
                r"$P(T \ge 400) \le \dfrac{3}{4}$",
                r"$P(T = 300) \ge \dfrac{1}{10}$",
                r"Pour tout $\varepsilon \gt 0$, $P\left(\left|\dfrac{X_1 + \cdots + X_n}{n} - 3\right| \ge \varepsilon\right)$ tend vers $0$ quand $n \to +\infty$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Bienaymé-Tchebychev** : $P(|T - 300| \ge 40) \le \dfrac{\mathrm{V}(T)}{40^2} = \dfrac{200}{1600} = \dfrac{1}{8}$ (figure) ; pour $\dfrac{T}{100}$, de variance $\dfrac{200}{100^2} = 0{,}02$, la borne $\dfrac{0{,}02}{0{,}1^2} = 2$ n'apprend rien, et le calcul exact donne $P\left(\left|\dfrac{T}{100} - 3\right| \ge 0{,}1\right) \approx 0{,}50$.
2. **Markov** : $T$ est positive, donc $P(T \ge 400) \le \dfrac{\mathrm{E}(T)}{400} = \dfrac{300}{400} = \dfrac{3}{4}$ ; quant à $P(T = 300)$, la loi exacte de $T$ donne environ $0{,}028$.
3. **Loi faible des grands nombres** : les $X_i$ sont indépendantes, de même loi, d'espérance $3$ ; la moyenne des $n$ premiers numéros s'écarte de $3$ d'au moins $\varepsilon$ avec une probabilité qui tend vers $0$.

::: resultat
Justes : la borne $\dfrac{1}{8}$ de Bienaymé-Tchebychev, la borne $\dfrac{3}{4}$ de Markov et la loi faible des grands nombres.
:::

::: attention Erreur fréquente
Croire qu'une inégalité de concentration renseigne toujours : quand $\varepsilon^2$ est petit devant la variance, la borne $\dfrac{\mathrm{V}}{\varepsilon^2}$ dépasse $1$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
