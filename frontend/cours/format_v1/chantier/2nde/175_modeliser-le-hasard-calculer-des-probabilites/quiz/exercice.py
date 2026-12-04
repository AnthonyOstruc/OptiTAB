# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Modéliser le hasard, calculer des probabilités » (notion 175).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le jeu de la kermesse : une roue équilibrée à 5 secteurs égaux (2 rouges, 3 bleus) ; sur rouge, tirage dans
l'urne R (3 boules gagnantes, 1 perdante), sinon dans l'urne B (1 gagnante, 3 perdantes). P(R) = 0,4 ;
P_R(G) = 0,75 ; P_B(G) = 0,25 ; chemins 0,3 ; 0,1 ; 0,15 ; 0,45 ; P(G) = 0,45 ; P_G(R) = 2/3 ; 96 parties
gagnées sur 200 ; deux tours de roue : P(au moins un rouge) = 16/25 ; bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Expérience aléatoire, univers, événements",
    "Opérations sur les événements",
    "Loi de probabilité",
    "Calculer avec le contraire, la réunion et l’intersection",
    "Expériences à deux ou trois épreuves",
    "Modèle et réalité",
    "Probabilités conditionnelles",
    "Arbres pondérés",
    "Tests de dépistage",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII, _IX, _X = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jeu de la kermesse",
    "intro": "Une épreuve en 8 questions : loi équiprobable, arbre pondéré, probabilités des chemins, événement contraire, modèle et fréquence observée, probabilité conditionnelle, deux épreuves, bilan.",
    "duree": 30,
    "parties": [_III, _IV, _V, _VI, _VII, _VIII, _X],
    "contexte": r"""À une kermesse, un jeu se joue en deux temps (figure). On fait d'abord tourner une roue équilibrée partagée en $5$ secteurs de même taille : $2$ rouges et $3$ bleus. Si la roue s'arrête sur un secteur rouge, on tire au hasard une boule dans l'urne R, qui contient $3$ boules gagnantes et $1$ perdante ; sinon, on tire au hasard une boule dans l'urne B, qui contient $1$ boule gagnante et $3$ perdantes. On note $R$ « la roue s'arrête sur rouge », $\overline{R}$ son contraire et $G$ « la boule tirée est gagnante ».""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une situation d'équiprobabilité",
            "partie": _III,
            "enonce": r"Quelle est la probabilité $P(R)$ que la roue s'arrête sur rouge ?",
            "choix": [r"$0{,}4$", r"$0{,}5$", r"$\dfrac{2}{3}$", r"$0{,}2$"],
            "bonne": 0,
            "explication": r"""1. **Équiprobabilité** : la roue est équilibrée et ses $5$ secteurs ont la même taille ; chaque secteur a la probabilité $\dfrac{1}{5}$.
2. **Issues favorables** : $2$ secteurs sur $5$ sont rouges (figure).
3. **Le calcul** : $P(R) = \dfrac{2}{5} = 0{,}4$.

::: resultat
$P(R) = 0{,}4$.
:::

::: attention Erreur fréquente
Répondre $0{,}5$ parce qu'il y a deux couleurs : les couleurs ne sont pas équiprobables, ce sont les secteurs qui le sont.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le poids d'une branche",
            "partie": _VIII,
            "enonce": r"Sur l'arbre pondéré de ce jeu, la branche qui va de $R$ à $G$ porte la probabilité $0{,}75$.",
            "reponse": True,
            "explication": r"""1. **Ce que porte la branche** : au second niveau, la branche de $R$ vers $G$ porte la probabilité conditionnelle $P_R(G)$.
2. **Sachant $R$** : on tire dans l'urne R, où $3$ boules sur $4$ sont gagnantes, donc $P_R(G) = \dfrac{3}{4} = 0{,}75$.
3. **Contrôle** : la branche de $R$ vers $\overline{G}$ porte $0{,}25$ et $0{,}75 + 0{,}25 = 1$ (figure).

::: resultat
Vrai : la branche de $R$ vers $G$ porte $P_R(G) = 0{,}75$.
:::

::: attention Erreur fréquente
Écrire sur cette branche $P(R \cap G)$, le produit $0{,}4 \times 0{,}75$ : un poids du second niveau est une probabilité **sachant** le premier événement.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Les quatre chemins",
            "partie": _VIII,
            "enonce": r"Associer chaque événement à sa probabilité.",
            "gauche": [r"$R \cap G$", r"$R \cap \overline{G}$", r"$\overline{R} \cap G$", r"$\overline{R} \cap \overline{G}$"],
            "droite": [r"$0{,}3$", r"$0{,}1$", r"$0{,}15$", r"$0{,}45$"],
            "explication": r"""1. **Les poids** : $P(R) = 0{,}4$, $P(\overline{R}) = 0{,}6$ ; $P_R(G) = 0{,}75$, $P_R(\overline{G}) = 0{,}25$ ; $P_{\overline{R}}(G) = 0{,}25$, $P_{\overline{R}}(\overline{G}) = 0{,}75$.
2. **Règle du chemin** : on multiplie les poids rencontrés : $0{,}4 \times 0{,}75 = 0{,}3$ et $0{,}4 \times 0{,}25 = 0{,}1$ (figure).
3. **Les deux autres chemins** : $0{,}6 \times 0{,}25 = 0{,}15$ et $0{,}6 \times 0{,}75 = 0{,}45$ ; contrôle : $0{,}3 + 0{,}1 + 0{,}15 + 0{,}45 = 1$.

::: resultat
$R \cap G$ : $0{,}3$ ; $R \cap \overline{G}$ : $0{,}1$ ; $\overline{R} \cap G$ : $0{,}15$ ; $\overline{R} \cap \overline{G}$ : $0{,}45$.
:::

::: attention Erreur fréquente
Additionner les poids le long d'un chemin ($0{,}4 + 0{,}75 = 1{,}15$, plus que $1$) : sur un chemin, on **multiplie**.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La probabilité de perdre",
            "partie": _IV,
            "enonce": r"Quelle est la probabilité de perdre, c'est-à-dire $P(\overline{G})$ ?",
            "nature": "nombre",
            "reponses": ["0,55"],
            "acceptees": ["0,55", "1-0,45", "0,1+0,45"],
            "refusees": ["0,45", "0,5", "0,25", "0,75"],
            "tolerance": 0,
            "placeholder": "probabilité",
            "explication": r"""1. **Gagner** : $G$ est formé de deux chemins, $P(G) = 0{,}3 + 0{,}15 = 0{,}45$.
2. **Le contraire** : $P(\overline{G}) = 1 - P(G) = 1 - 0{,}45 = 0{,}55$.
3. **Contrôle par les chemins perdants** : $0{,}1 + 0{,}45 = 0{,}55$ (figure).

::: resultat
$P(\overline{G}) = 0{,}55$.
:::

::: attention Erreur fréquente
Répondre $0{,}5$ en faisant la moyenne des deux urnes : on ne choisit pas les urnes avec la même probabilité ($0{,}4$ et $0{,}6$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Fréquence observée et modèle",
            "partie": _VI,
            "enonce": r"Pendant la kermesse, $200$ parties ont été jouées et $96$ ont été gagnées. Que peut-on en dire ?",
            "choix": [
                r"La fréquence observée, $0{,}48$, est proche de la probabilité $0{,}45$ : un tel écart est normal",
                r"Le modèle est faux, car $0{,}48 \ne 0{,}45$",
                r"Il aurait fallu exactement $90$ parties gagnées",
                r"Désormais, la probabilité de gagner vaut $0{,}48$",
            ],
            "bonne": 0,
            "explication": r"""1. **La fréquence observée** : $\dfrac{96}{200} = 0{,}48$.
2. **Le modèle** : $P(G) = 0{,}45$, soit en moyenne $0{,}45 \times 200 = 90$ parties gagnées (figure).
3. **Modèle et réalité** : une fréquence varie d'une série de parties à l'autre ; un écart de $0{,}03$ sur $200$ parties ne remet pas en cause le modèle et ne change pas la probabilité.

::: resultat
La fréquence $0{,}48$ est proche de $0{,}45$ : l'écart est dû au hasard de l'échantillon.
:::

::: attention Erreur fréquente
Confondre fréquence et probabilité : la fréquence est une observation qui change à chaque série, la probabilité est une valeur fixe du modèle.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Une probabilité conditionnelle inversée",
            "partie": _VII,
            "enonce": r"Un joueur vient de gagner. Remettre dans l'ordre le calcul de la probabilité que la roue se soit arrêtée sur rouge.",
            "etapes": [
                r"On cherche $P_G(R)$, la probabilité de $R$ sachant $G$",
                r"$P(R \cap G) = 0{,}4 \times 0{,}75 = 0{,}3$",
                r"$P(G) = 0{,}3 + 0{,}15 = 0{,}45$",
                r"$P_G(R) = \dfrac{P(R \cap G)}{P(G)} = \dfrac{0{,}3}{0{,}45}$",
                r"$P_G(R) = \dfrac{2}{3} \approx 0{,}67$",
            ],
            "explication": r"""1. **L'événement connu** : « le joueur a gagné » ; la population de référence est $G$, on cherche $P_G(R)$.
2. **Les deux ingrédients** : $P(R \cap G) = 0{,}3$ (chemin vert) et $P(G) = 0{,}3 + 0{,}15 = 0{,}45$ (les deux chemins gagnants, figure).
3. **La formule** : $P_G(R) = \dfrac{0{,}3}{0{,}45} = \dfrac{2}{3} \approx 0{,}67$ : deux gagnants sur trois sont passés par le rouge.

::: resultat
$P_G(R) = \dfrac{2}{3} \approx 0{,}67$.
:::

::: attention Erreur fréquente
Répondre $P_R(G) = 0{,}75$ : c'est la probabilité de gagner **sachant** rouge, pas celle d'avoir eu rouge sachant qu'on a gagné.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Deux tours de roue",
            "partie": _V,
            "enonce": r"Pour une variante du jeu, on fait tourner la roue deux fois de suite et on note les deux secteurs obtenus. Quelle est la probabilité d'obtenir au moins une fois rouge ?",
            "nature": "nombre",
            "reponses": ["0,64"],
            "acceptees": ["0,64", "16/25", "1-9/25"],
            "refusees": ["0,4", "0,8", "0,16", "0,36", "0,6"],
            "tolerance": 0,
            "placeholder": "probabilité",
            "explication": r"""1. **Les issues** : un tableau à double entrée $5 \times 5$ (premier secteur, second secteur) donne $25$ issues équiprobables (figure).
2. **Le contraire** : « au moins une fois rouge » a pour contraire « bleu les deux fois », soit $3 \times 3 = 9$ issues.
3. **Le calcul** : $1 - \dfrac{9}{25} = \dfrac{16}{25} = 0{,}64$.

::: resultat
$P(\text{« au moins une fois rouge »}) = \dfrac{16}{25} = 0{,}64$.
:::

::: attention Erreur fréquente
Additionner $0{,}4 + 0{,}4 = 0{,}8$ : l'issue « rouge les deux fois » est alors comptée deux fois.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur le jeu",
            "partie": _X,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$P_R(G) = 0{,}75$ mais $P_G(R) \approx 0{,}67$ : ces deux probabilités sont différentes",
                r"La probabilité de gagner est la moyenne de $0{,}75$ et $0{,}25$, soit $0{,}5$",
                r"Si l'urne B contenait $2$ boules gagnantes et $2$ perdantes, la probabilité de gagner deviendrait $0{,}6$",
                r"Les événements $R$ et $G$ sont incompatibles",
                r"Sur $1\,000$ parties, on peut s'attendre à environ $450$ parties gagnées",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Conditionnement** : $P_R(G) = 0{,}75$ et $P_G(R) = \dfrac{2}{3}$ : on ne peut pas inverser le conditionnement : vrai ; $P(G) = 0{,}45$, pas $0{,}5$ : faux.
2. **Autre urne B** : $P(G) = 0{,}4 \times 0{,}75 + 0{,}6 \times 0{,}5 = 0{,}3 + 0{,}3 = 0{,}6$ : vrai (figure).
3. **Incompatibles ?** $P(R \cap G) = 0{,}3 \ne 0$ : on peut avoir rouge et gagner : faux ; sur $1\,000$ parties, $0{,}45 \times 1\,000 = 450$ gains en moyenne : vrai.

::: resultat
Vraies : $P_R(G) \ne P_G(R)$ ; avec $2$ boules gagnantes dans B, $P(G) = 0{,}6$ ; environ $450$ gains sur $1\,000$ parties.
:::

::: attention Erreur fréquente
Faire la moyenne des deux urnes : chaque urne compte avec la probabilité d'y tirer, $0{,}4$ ou $0{,}6$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
