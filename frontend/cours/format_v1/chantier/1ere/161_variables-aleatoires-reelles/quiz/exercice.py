# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Variables aléatoires réelles » (notion 161).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Roue de kermesse à 10 secteurs identiques : 1 secteur « 20 € », 2 secteurs « 5 € », 7 secteurs « 0 € » ; mise 4 €.
Gain net N : 16 (0,1), 1 (0,2), −4 (0,7). P(N ≥ 1) = 0,3 ; E(N) = −1 ; E(N²) = 37, V(N) = 36, σ(N) = 6 ;
E(G) = 3 donc mise équitable 3 € ; finale N' = 2G − 6 : E = 0, V = 144, σ = 12 ; n = 400 : 2σ/√n = 0,6,
moyenne le plus souvent dans [−1,6 ; −0,4]. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la roue de la kermesse",
    "intro": "Une épreuve en 8 questions : valeurs et loi d'un gain net, probabilité, espérance et interprétation, écart type, mise équitable, transformation affine et simulation.",
    "duree": 30,
    "parties": [
        "Variable aléatoire réelle",
        "Loi de probabilité",
        "Espérance",
        "Variance et écart type",
        "Transformation affine et jeu équitable",
        "Simulation et moyenne d’un échantillon",
    ],
    "contexte": r"""À la kermesse du collège, une roue est partagée en $10$ secteurs identiques (figure) : un secteur « $20$ € », deux secteurs « $5$ € » et sept secteurs « $0$ € ». Le joueur paie une mise de $4$ €, puis lance la roue : il reçoit la somme inscrite sur le secteur qui s'arrête sous le repère. Chaque secteur a la même probabilité d'être désigné.

On note $N$ le **gain net** du joueur, en euros : somme reçue moins la mise.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Valeurs du gain net",
            "partie": "Variable aléatoire réelle",
            "enonce": r"Quelles sont les valeurs prises par la variable aléatoire $N$ ?",
            "choix": [r"$-4$ ; $1$ ; $16$", r"$0$ ; $5$ ; $20$", r"$-4$ ; $1$ ; $16$ ; $20$", r"$4$ ; $1$ ; $16$"],
            "bonne": 0,
            "explication": r"""1. **Définition** : $N$ associe à chaque secteur la somme reçue moins la mise de $4$ €.
2. **Secteur « $20$ € »** : $N = 20 - 4 = 16$.
3. **Secteurs « $5$ € »** : $N = 5 - 4 = 1$.
4. **Secteurs « $0$ € »** : $N = 0 - 4 = -4$ : le joueur perd sa mise (figure).

::: resultat
$N$ prend les valeurs $-4$, $1$ et $16$.
:::

::: attention Erreur fréquente
Donner les sommes reçues ($0$, $5$, $20$) : c'est le gain **brut**. Le gain net retranche la mise, et une perte est un gain négatif.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Probabilité de gagner de l'argent",
            "partie": "Loi de probabilité",
            "enonce": r"Calculer $P(N \geqslant 1)$, la probabilité que le joueur gagne de l'argent.",
            "nature": "nombre",
            "reponses": ["0,3"],
            "placeholder": "un nombre",
            "acceptees": ["0,3", "0.3", "3/10", "0,30"],
            "refusees": ["0,1", "0,2", "0,7", "3"],
            "explication": r"""1. **Loi de $N$** (secteurs équiprobables) : $P(N = 16) = \dfrac{1}{10} = 0{,}1$ ; $P(N = 1) = \dfrac{2}{10} = 0{,}2$ ; $P(N = -4) = \dfrac{7}{10} = 0{,}7$. Contrôle : $0{,}1 + 0{,}2 + 0{,}7 = 1$.
2. **Événement** : $\{N \geqslant 1\} = \{N = 1\} \cup \{N = 16\}$.
3. **Probabilité** : $P(N \geqslant 1) = 0{,}2 + 0{,}1 = 0{,}3$ (figure).

::: resultat
$P(N \geqslant 1) = 0{,}3$.
:::

::: attention Erreur fréquente
Ne garder que le gros lot ($0{,}1$) : les secteurs « $5$ € » font aussi gagner de l'argent ($1$ € net).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Espérance du gain net",
            "partie": "Espérance",
            "enonce": r"Calculer l'espérance $E(N)$, en euros.",
            "nature": "nombre",
            "reponses": ["-1"],
            "placeholder": "un nombre",
            "unite": "€",
            "acceptees": ["-1", "−1", "-1,0"],
            "refusees": ["3", "1", "4,33", "-4", "13"],
            "explication": r"""1. **Formule** : $E(N) = \sum p_in_i$.
2. **Calcul** : $E(N) = 0{,}7 \times (-4) + 0{,}2 \times 1 + 0{,}1 \times 16 = -2{,}8 + 0{,}2 + 1{,}6 = -1$.
3. **Contrôle** : le gain brut $G$ a pour espérance $E(G) = 0{,}1 \times 20 + 0{,}2 \times 5 = 3$, et $E(N) = E(G) - 4 = -1$ (figure).

::: resultat
$E(N) = -1$ €.
:::

::: attention Erreur fréquente
Calculer la moyenne simple des trois valeurs, $\dfrac{-4 + 1 + 16}{3} \approx 4{,}33$ : chaque valeur doit être pondérée par sa probabilité.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Interpréter l'espérance",
            "partie": "Espérance",
            "enonce": r"Comment interpréter le résultat $E(N) = -1$ ?",
            "choix": [
                r"Le jeu est défavorable au joueur : sur un grand nombre de parties, il perd en moyenne $1$ € par partie",
                r"Le joueur perd exactement $1$ € à chaque partie",
                r"Le jeu est favorable au joueur, car il peut gagner $16$ €",
                r"Le jeu est équitable, car $E(G) = 3$ est positif",
            ],
            "bonne": 0,
            "explication": r"""1. **Signe** : $E(N) \lt 0$, donc le jeu est **défavorable** au joueur (et favorable à la kermesse).
2. **Sens de l'espérance** : c'est la valeur moyenne de $N$ sur un très grand nombre de parties ; $-1$ n'est même pas une valeur prise par $N$.
3. **Pour l'organisateur** : sur $100$ parties, la kermesse gagne en moyenne environ $100$ €.

::: resultat
Le jeu est défavorable : le joueur perd en moyenne $1$ € par partie.
:::

::: attention Erreur fréquente
Juger le jeu sur le gain brut ($E(G) = 3 \gt 0$) : il faut retrancher la mise ; seul le signe de l'espérance du **gain net** compte.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Écart type du gain net",
            "partie": "Variance et écart type",
            "enonce": r"Calculer l'écart type $\sigma(N)$, en euros.",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un nombre",
            "unite": "€",
            "acceptees": ["6", "√36", "6,0"],
            "refusees": ["36", "37", "√37", "38"],
            "explication": r"""1. **Moyenne des carrés** : $E(N^2) = 0{,}7 \times (-4)^2 + 0{,}2 \times 1^2 + 0{,}1 \times 16^2 = 11{,}2 + 0{,}2 + 25{,}6 = 37$.
2. **Formule de König-Huygens** : $V(N) = E(N^2) - \big(E(N)\big)^2 = 37 - (-1)^2 = 36$.
3. **Écart type** : $\sigma(N) = \sqrt{36} = 6$ € (figure).

::: resultat
$\sigma(N) = 6$ €.
:::

::: attention Erreur fréquente
Écrire $V(N) = 37 + 1 = 38$ en se trompant de signe : $\big(E(N)\big)^2 = (-1)^2 = 1$ se **retranche**. Ou donner la variance $36$ au lieu de l'écart type.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Mise équitable",
            "partie": "Transformation affine et jeu équitable",
            "enonce": r"Les lots restent les mêmes. Quelle mise $m$, en euros, faudrait-il demander pour que le jeu soit équitable ?",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un nombre",
            "unite": "€",
            "acceptees": ["3", "3,0", "3,00"],
            "refusees": ["4", "5", "-1", "1"],
            "explication": r"""1. **Gain brut** : $E(G) = 0{,}1 \times 20 + 0{,}2 \times 5 + 0{,}7 \times 0 = 3$.
2. **Gain net avec une mise $m$** : $N = G - m$, donc $E(N) = E(G) - m = 3 - m$.
3. **Jeu équitable** : $E(N) = 0 \iff m = 3$ (figure).

::: resultat
Une mise de $3$ € rend le jeu équitable.
:::

::: attention Erreur fréquente
Répondre $5$ € pour « compenser » $E(N) = -1$ : en augmentant la mise, le joueur perdrait encore plus ($E(N) = 3 - 5 = -2$). La mise équitable est égale à l'espérance du gain **brut**, $E(G) = 3$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Transformation affine",
            "partie": "Transformation affine et jeu équitable",
            "enonce": r"Pour la finale, chaque lot est doublé et la mise passe à $6$ € : le nouveau gain net est $N' = 2G - 6$, où $G = N + 4$ est la somme reçue avec la roue initiale. Cocher les affirmations justes.",
            "choix": [
                r"$E(N') = 0$ : le jeu de la finale est équitable",
                r"$V(N') = 144$",
                r"$\sigma(N') = 12$",
                r"$V(N') = 66$",
                r"$\sigma(N') = 6$, car la mise ne change pas la dispersion",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Espérance** : $E(G) = E(N) + 4 = 3$, donc $E(2G - 6) = 2 \times 3 - 6 = 0$ : le jeu de la finale est équitable.
2. **Variance** : $G = N + 4$ a la même variance que $N$, soit $V(G) = 36$, donc $V(2G - 6) = 2^2 \times 36 = 144$.
3. **Écart type** : $\sigma(N') = |2| \times 6 = 12$ : la mise ne change pas la dispersion, mais le doublement des lots la double.
4. **Contrôle** : $N'$ vaut $34$, $4$ ou $-6$ avec les probabilités $0{,}1$ ; $0{,}2$ ; $0{,}7$, et $3{,}4 + 0{,}8 - 4{,}2 = 0$ (figure).

::: resultat
Justes : $E(N') = 0$, $V(N') = 144$ et $\sigma(N') = 12$.
:::

::: attention Erreur fréquente
Écrire $V(2G - 6) = 2V(G) - 6 = 66$ : le coefficient est au carré et la constante n'intervient pas dans la variance.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Simuler 400 parties",
            "partie": "Simulation et moyenne d’un échantillon",
            "enonce": r"On revient à la roue initiale (mise de $4$ €). On simule des échantillons de $400$ parties et on calcule la moyenne $m$ des gains nets de chaque échantillon. Dans quel intervalle se trouve $m$ pour environ $95\,\%$ des échantillons ?",
            "choix": [r"$[-1{,}6\,;-0{,}4]$", r"$[-1{,}3\,;-0{,}7]$", r"$[-13\,;11]$", r"$[2{,}4\,;3{,}6]$"],
            "bonne": 0,
            "explication": r"""1. **Repères** : $\mu = E(N) = -1$ et $\sigma = \sigma(N) = 6$.
2. **Demi-largeur** : $\dfrac{2\sigma}{\sqrt{n}} = \dfrac{2 \times 6}{\sqrt{400}} = \dfrac{12}{20} = 0{,}6$.
3. **Intervalle** : $[\mu - 0{,}6\,;\mu + 0{,}6] = [-1{,}6\,;-0{,}4]$ (figure).

::: resultat
$m \in [-1{,}6\,;-0{,}4]$ pour environ $95\,\%$ des échantillons de $400$ parties.
:::

::: attention Erreur fréquente
Oublier la racine carrée de $n$ ($[-13\,;11]$), prendre $\dfrac{\sigma}{\sqrt{n}}$ au lieu de $\dfrac{2\sigma}{\sqrt{n}}$ ($[-1{,}3\,;-0{,}7]$), ou centrer sur le gain brut $3$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
