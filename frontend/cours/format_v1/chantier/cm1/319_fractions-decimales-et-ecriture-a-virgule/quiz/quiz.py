# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fractions décimales et écriture à virgule » (CM1, notion 319).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (grilles de cent cases, bande en dixièmes, tableaux de rangs, tableaux d'écritures,
zoom gradué en centièmes, compteur).
Vérifications : verif_quiz.py (cases recomptées, échanges dixièmes-centièmes, fractions et écritures à virgule
recalculées, valeur des chiffres relue dans les rangs, étapes enchaînées, graduations et compteur recalculés,
données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Dixièmes et centièmes",
    "Plus grand que 1",
    "La virgule et les rangs",
    "Passer d'une écriture à l'autre",
    "Repérer et compter",
]

_CHAPITRE = {
    "notion": 319,
    "titre": "Fractions décimales et écriture à virgule",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : dixièmes, centièmes, rangs
    {
        "id": "k1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des centièmes sur la grille",
        "partie": _P[0],
        "enonce": r"La grille entière est l'unité ; elle compte $100$ cases égales (figure). Quelle quantité est coloriée ?",
        "figure": "k1_enonce",
        "choix": [r"$0{,}73$", r"$7{,}3$", r"$73$", r"$0{,}37$"],
        "bonne": 0,
        "explication": r"""1. **Compter les colonnes pleines** : $7$ colonnes de $10$ cases, soit $70$ cases (figure).
2. **Ajouter les cases seules** : $70 + 3 = 73$ cases sur $100$ : $\dfrac{73}{100}$ de l'unité.
3. **Écrire avec une virgule** : moins d'une grille, donc $0$ unité ; $7$ dixièmes et $3$ centièmes : $\dfrac{73}{100} = 0{,}73$.

::: resultat
La quantité coloriée est $0{,}73$, soit $\dfrac{73}{100}$ de la grille.
:::

::: attention Erreur fréquente
Écrire $7{,}3$ : ce nombre dépasse $7$ unités, alors que la grille n'est même pas remplie.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dixièmes et centièmes",
        "partie": _P[0],
        "enonce": r"$\dfrac{8}{10} = \dfrac{80}{100}$.",
        "reponse": True,
        "explication": r"""1. **Un dixième en centièmes** : une colonne de la grille vaut un dixième et contient $10$ cases, soit $10$ centièmes (figure).
2. **Huit dixièmes** : $8$ colonnes contiennent $8 \times 10 = 80$ cases.
3. **Conclure** : $\dfrac{8}{10}$ et $\dfrac{80}{100}$ couvrent la même partie de l'unité : $\dfrac{8}{10} = \dfrac{80}{100} = 0{,}8$.

::: resultat
Vrai : $\dfrac{8}{10} = \dfrac{80}{100}$.
:::

::: attention Erreur fréquente
Croire que $\dfrac{80}{100}$ est plus grand parce que ses nombres sont plus grands : ses parts sont dix fois plus petites.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Plus grand que 1",
        "partie": _P[1],
        "enonce": r"Associer chaque fraction décimale à son écriture à virgule.",
        "gauche": [r"$\dfrac{48}{10}$", r"$\dfrac{152}{100}$", r"$\dfrac{409}{100}$", r"$\dfrac{490}{100}$"],
        "droite": [r"$4{,}8$", r"$1{,}52$", r"$4{,}09$", r"$4{,}9$"],
        "explication": r"""1. **Sortir les unités** : $\dfrac{48}{10} = 4 + \dfrac{8}{10}$ ; $\dfrac{152}{100} = 1 + \dfrac{52}{100}$ (figure).
2. **Les zéros** : $\dfrac{409}{100} = 4 + \dfrac{9}{100}$ : aucun dixième, donc $4{,}09$ ; $\dfrac{490}{100} = 4 + \dfrac{90}{100} = 4 + \dfrac{9}{10}$, donc $4{,}9$.
3. **Écrire avec la virgule** : $4{,}8$ ; $1{,}52$ ; $4{,}09$ ; $4{,}9$.

::: resultat
$\dfrac{48}{10} = 4{,}8$ ; $\dfrac{152}{100} = 1{,}52$ ; $\dfrac{409}{100} = 4{,}09$ ; $\dfrac{490}{100} = 4{,}9$.
:::

::: attention Erreur fréquente
Confondre $\dfrac{409}{100}$ et $\dfrac{490}{100}$ : $4{,}09$ a $9$ centièmes, $4{,}9$ a $9$ dixièmes.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La valeur d'un chiffre",
        "partie": _P[2],
        "enonce": r"Dans $52{,}84$, le chiffre $8$ vaut $\dfrac{8}{100}$.",
        "reponse": False,
        "explication": r"""1. **Repérer la virgule** : elle suit le chiffre des unités, $2$ ; la partie entière est $52$ (figure).
2. **Le rang du $8$** : c'est le premier chiffre après la virgule, au rang des dixièmes : il vaut $\dfrac{8}{10}$.
3. **Le rang du $4$** : il est au rang des centièmes : $52{,}84 = 52 + \dfrac{8}{10} + \dfrac{4}{100}$.

::: resultat
Faux : dans $52{,}84$, le $8$ vaut $\dfrac{8}{10}$ ; c'est le $4$ qui vaut $\dfrac{4}{100}$.
:::

::: attention Erreur fréquente
Compter les rangs depuis la droite du nombre : on part de la virgule, dixièmes d'abord, puis centièmes.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plusieurs écritures d'un nombre",
        "partie": _P[2],
        "enonce": r"Cocher les écritures égales à $7{,}06$.",
        "choix": [r"$7 + \dfrac{6}{100}$", r"$7 + \dfrac{6}{10}$", r"$\dfrac{706}{100}$", r"$7{,}60$",
                  r"$\dfrac{70}{10} + \dfrac{6}{100}$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Décomposer $7{,}06$** : $7$ unités, $0$ dixième et $6$ centièmes : $7{,}06 = 7 + \dfrac{6}{100}$ (figure).
2. **En centièmes** : $7$ unités font $700$ centièmes ; $700 + 6 = 706$, donc $7{,}06 = \dfrac{706}{100}$ ; et $\dfrac{70}{10} = 7$.
3. **Les écritures écartées** : $7 + \dfrac{6}{10} = 7{,}6$ et $7{,}60 = 7{,}6$ : six dixièmes, pas six centièmes.

::: resultat
Justes : $7 + \dfrac{6}{100}$ ; $\dfrac{706}{100}$ ; $\dfrac{70}{10} + \dfrac{6}{100}$.
:::

::: attention Erreur fréquente
Oublier le zéro des dixièmes : $7{,}6$ et $7{,}06$ sont deux nombres différents.
:::""",
        "figure_corrige": "k5_corrige",
    },
    # ================================================================ quiz 2 : changer d'écriture, repérer, compter
    {
        "id": "l1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "De la virgule à la fraction",
        "partie": _P[3],
        "enonce": r"$5{,}3 = \dfrac{53}{100}$.",
        "reponse": False,
        "explication": r"""1. **Lire les rangs** : $5{,}3$, c'est $5$ unités et $3$ dixièmes : $5{,}3 = 5 + \dfrac{3}{10}$ (figure).
2. **Une seule fraction** : $5$ unités font $50$ dixièmes ; $50 + 3 = 53$, donc $5{,}3 = \dfrac{53}{10} = \dfrac{530}{100}$.
3. **Contrôler** : $\dfrac{53}{100} = 0{,}53$, moins d'une unité, alors que $5{,}3$ dépasse $5$.

::: resultat
Faux : $5{,}3 = \dfrac{53}{10}$, et $\dfrac{53}{100} = 0{,}53$.
:::

::: attention Erreur fréquente
Choisir le dénominateur au hasard : le dernier chiffre, $3$, est au rang des dixièmes, donc le dénominateur est $10$.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des euros et des centimes",
        "partie": _P[3],
        "enonce": r"Comment écrit-on $7$ euros et $4$ centimes avec une virgule ?",
        "choix": [r"$7{,}04$ euros", r"$7{,}4$ euros", r"$7{,}40$ euros", r"$0{,}74$ euro"],
        "bonne": 0,
        "explication": r"""1. **Un centime** : un euro vaut $100$ centimes, donc un centime, c'est $\dfrac{1}{100}$ d'euro (figure).
2. **Les rangs** : $7$ euros entiers ; aucun dixième d'euro ; $4$ centimes au rang des centièmes.
3. **Écrire** : un $0$ garde le rang des dixièmes : $7 + \dfrac{4}{100} = 7{,}04$.

::: resultat
$7$ euros et $4$ centimes s'écrivent $7{,}04$ euros.
:::

::: attention Erreur fréquente
Écrire $7{,}4$ euros : c'est $7$ euros et $40$ centimes ; le $4$ doit être au rang des centièmes.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "De la fraction à la virgule",
        "partie": _P[3],
        "enonce": r"On veut écrire $\dfrac{247}{100}$ avec une virgule. Ranger les étapes dans l'ordre.",
        "etapes": [r"Décomposer le numérateur : $247 = 200 + 40 + 7.$",
                   r"Séparer la fraction : $\dfrac{247}{100} = \dfrac{200}{100} + \dfrac{40}{100} + \dfrac{7}{100}.$",
                   r"Simplifier : $\dfrac{200}{100} = 2$ et $\dfrac{40}{100} = \dfrac{4}{10}.$",
                   r"Regrouper par rangs : $\dfrac{247}{100} = 2 + \dfrac{4}{10} + \dfrac{7}{100}.$",
                   r"Écrire avec une virgule : $\dfrac{247}{100} = 2{,}47.$"],
        "explication": r"""1. **Décomposer puis séparer** : $247 = 200 + 40 + 7$ permet de couper la fraction en trois morceaux (figure).
2. **Simplifier** : $200$ centièmes font $2$ unités et $40$ centièmes font $4$ dixièmes.
3. **Regrouper et écrire** : $2 + \dfrac{4}{10} + \dfrac{7}{100} = 2{,}47$ ; chaque étape utilise le résultat de la précédente.

::: resultat
Décomposer le numérateur ; séparer la fraction ; simplifier ; regrouper par rangs ; écrire avec une virgule : $\dfrac{247}{100} = 2{,}47$.
:::

::: attention Erreur fréquente
Écrire $24{,}7$ : le dernier chiffre doit être au rang des centièmes, puisque le dénominateur est $100$.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un zoom en centièmes",
        "partie": _P[4],
        "enonce": r"Sur ce zoom, l'intervalle de $4{,}3$ à $4{,}4$ est partagé en parts égales (figure). L'abscisse du point $M$ est $4{,}37$.",
        "figure": "l4_enonce",
        "reponse": True,
        "explication": r"""1. **La valeur d'un pas** : de $4{,}3$ à $4{,}4$, il y a $0{,}1$, partagé en $10$ pas : un pas vaut $0{,}01$ (figure).
2. **Compter les pas** : $M$ est $7$ pas après $4{,}3$ : $4{,}3 + 7 \times 0{,}01 = 4{,}37$.
3. **Contrôler** : $4{,}37$ est bien entre $4{,}3$ et $4{,}4$, car $4{,}3 = 4{,}30$ et $4{,}4 = 4{,}40$.

::: resultat
Vrai : $M$ a pour abscisse $4{,}37$.
:::

::: attention Erreur fréquente
Prendre chaque pas pour un dixième : on trouverait $5$, en dehors du zoom ; ici, un pas vaut un centième.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un compteur qui passe l'unité",
        "partie": _P[4],
        "enonce": r"Un compteur affiche $8{,}97$. Il avance d'un centième à chaque pas. Quel nombre affiche-t-il après $5$ pas ?",
        "nature": "nombre",
        "reponses": ["9.02"],
        "acceptees": ["9,02", "9.02"],
        "refusees": ["8,102", "9,2", "8,92"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Avancer jusqu'à l'unité** : $8{,}98$ ; $8{,}99$ ; puis $8{,}99 + 0{,}01 = 9{,}00$ : cent centièmes font une unité (figure).
2. **Continuer** : $9{,}01$ ; $9{,}02$ : cela fait $5$ pas en tout.
3. **Contrôler** : $8{,}97 + 5 \times 0{,}01 = 8{,}97 + 0{,}05 = 9{,}02$.

::: resultat
Après $5$ pas, le compteur affiche $9{,}02$.
:::

::: attention Erreur fréquente
Écrire $8{,}102$ en ajoutant $97 + 5$ : après $8{,}99$, on passe à $9{,}00$, l'unité suivante.
:::""",
        "figure_corrige": "l5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Dixièmes, centièmes et rangs",
        "intro": "Compter des dixièmes et des centièmes, dépasser l'unité, lire la valeur d'un chiffre.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
    {
        "titre": "Changer d'écriture, repérer, compter",
        "intro": "Passer d'une fraction décimale à la virgule, écrire des euros, lire un zoom gradué, faire avancer un compteur.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
]}
