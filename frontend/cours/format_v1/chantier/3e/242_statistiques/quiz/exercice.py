# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Statistiques » (3e, notion 242).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Saut en longueur, 20 sauteurs : 3,5 m (2), 3,8 m (5), 4,0 m (7), 4,3 m (4), 4,6 m (2) ; somme 80,4 m, moyenne 4,02 m ;
médiane 4,0 m (10e et 11e valeurs) ; étendue 1,1 m ; fréquence de 3,8 m : 0,25 → secteur de 90° ;
=MOYENNE(A2:A6) donne 4,04 (faux : effectifs oubliés). Autre club : 10 sauteurs, moyenne 4,38 m, médiane 4,4 m,
étendue 0,5 m ; moyenne des 30 sauteurs : 124,2 ÷ 30 = 4,14 m (et non 4,2 m).
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Effectifs et fréquences",
    "La moyenne",
    "La médiane et l'étendue",
    "Représenter une série",
    "Tableur et comparaison de séries",
]
_EFF, _MOY, _MED, _REP, _TAB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le concours de saut en longueur",
    "intro": "Une épreuve en 8 questions : fréquences, moyenne pondérée, médiane, étendue, diagramme circulaire, tableur et comparaison de deux clubs.",
    "duree": 25,
    "parties": [_EFF, _MOY, _MED, _REP, _TAB],
    "contexte": r"""Lors d'un concours de saut en longueur, on a relevé le meilleur saut de chacun des $20$ sauteurs d'un club, arrondi au décimètre :

| Longueur (m) | $3{,}5$ | $3{,}8$ | $4{,}0$ | $4{,}3$ | $4{,}6$ |
|---|---|---|---|---|---|
| Effectif | $2$ | $5$ | $7$ | $4$ | $2$ |""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une fréquence",
            "partie": _EFF,
            "enonce": r"Quelle est la fréquence des sauts de $3{,}8$ m ?",
            "choix": [r"$0{,}25$, soit $25\,\%$", r"$5\,\%$", r"$0{,}05$", r"$\dfrac{5}{4}$"],
            "bonne": 0,
            "explication": r"""1. **L'effectif total** : $N = 2 + 5 + 7 + 4 + 2 = 20$ sauteurs (figure).
2. **La fréquence** : effectif de la valeur divisé par l'effectif total : $\dfrac{5}{20} = 0{,}25$.
3. **En pourcentage** : $0{,}25 = \dfrac{25}{100} = 25\,\%$ ; un sauteur sur quatre a sauté $3{,}8$ m.

::: resultat
La fréquence des sauts de $3{,}8$ m est $0{,}25$, soit $25\,\%$.
:::

::: attention Erreur fréquente
Prendre l'effectif ($5$) pour un pourcentage : il faut d'abord diviser par l'effectif total, ici $20$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le diagramme circulaire",
            "partie": _REP,
            "enonce": r"On représente la série par un diagramme circulaire. Affirmation : « Le secteur des sauts de $3{,}8$ m mesure $25^\circ$. »",
            "reponse": False,
            "explication": r"""1. **La règle** : l'angle d'un secteur est proportionnel à l'effectif : angle $= 360^\circ \times$ fréquence (figure).
2. **Calculer** : $360^\circ \times 0{,}25 = 90^\circ$, un quart de disque.
3. **Contrôler** : les angles des cinq secteurs, $36^\circ$, $90^\circ$, $126^\circ$, $72^\circ$ et $36^\circ$, ont pour somme $360^\circ$.

::: resultat
Faux : le secteur des sauts de $3{,}8$ m mesure $90^\circ$.
:::

::: attention Erreur fréquente
Écrire le pourcentage comme un angle ($25\,\% \to 25^\circ$) : un disque complet fait $360^\circ$, pas $100^\circ$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur moyenne",
            "partie": _MOY,
            "enonce": r"Calculer la longueur moyenne des sauts de ce club, en m.",
            "nature": "nombre",
            "reponses": ["4,02"],
            "acceptees": ["4,02"],
            "refusees": ["4,04", "16,08", "80,4"],
            "unite": "m",
            "placeholder": "moyenne",
            "explication": r"""1. **Multiplier chaque valeur par son effectif** : $3{,}5 \times 2 = 7$ ; $3{,}8 \times 5 = 19$ ; $4 \times 7 = 28$ ; $4{,}3 \times 4 = 17{,}2$ ; $4{,}6 \times 2 = 9{,}2$ (figure).
2. **Additionner** : $7 + 19 + 28 + 17{,}2 + 9{,}2 = 80{,}4$ m pour les $20$ sauts.
3. **Diviser par l'effectif total** : $\dfrac{80{,}4}{20} = 4{,}02$ m, une valeur comprise entre $3{,}5$ et $4{,}6$.

::: resultat
La longueur moyenne des sauts est $4{,}02$ m.
:::

::: attention Erreur fréquente
Faire la moyenne des cinq longueurs sans les effectifs ($20{,}2 \div 5 = 4{,}04$), ou diviser par $5$ au lieu de $20$ ($80{,}4 \div 5 = 16{,}08$) : on divise par le nombre de **sauteurs**.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La longueur médiane",
            "partie": _MED,
            "enonce": r"Ranger dans l'ordre les étapes de la recherche de la médiane de la série.",
            "etapes": [
                r"L'effectif total est $N = 20$, un nombre pair.",
                r"La médiane est la moyenne des valeurs de rangs $10$ et $11$.",
                r"Effectifs cumulés : $2$ ; $7$ ; $14$ ; $18$ ; $20$.",
                r"Les sauts de rangs $8$ à $14$ mesurent $4{,}0$ m, donc les 10ᵉ et 11ᵉ aussi.",
                r"La médiane vaut $4{,}0$ m.",
            ],
            "explication": r"""1. **Les rangs** : $N = 20$ est pair, on cherche les valeurs de rangs $\dfrac{20}{2} = 10$ et $11$ (figure).
2. **Les effectifs cumulés** : $2$, puis $2 + 5 = 7$, puis $7 + 7 = 14$ ; les sauts rangés de $8$ à $14$ mesurent $4{,}0$ m.
3. **Conclure** : les 10ᵉ et 11ᵉ valeurs valent toutes deux $4{,}0$ m ; leur moyenne, la médiane, vaut $4{,}0$ m.

::: resultat
$N = 20$ → rangs $10$ et $11$ → effectifs cumulés → 10ᵉ et 11ᵉ valeurs $= 4{,}0$ m → médiane $4{,}0$ m.
:::

::: attention Erreur fréquente
Chercher la valeur de rang $\dfrac{20 + 1}{2} = 10{,}5$ : ce n'est pas un rang. Pour un effectif pair, on fait la moyenne des valeurs de rangs $\dfrac{N}{2}$ et $\dfrac{N}{2} + 1$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'étendue",
            "partie": _MED,
            "enonce": r"Quelle est l'étendue de la série ?",
            "choix": [r"$1{,}1$ m", r"$5$", r"$4{,}6$ m", r"$8{,}1$ m"],
            "bonne": 0,
            "explication": r"""1. **Les valeurs extrêmes** : le plus petit saut mesure $3{,}5$ m, le plus grand $4{,}6$ m (figure).
2. **La différence** : $4{,}6 - 3{,}5 = 1{,}1$ m.
3. **Interpréter** : tous les sauts tiennent dans un intervalle de $1{,}1$ m ; l'étendue mesure la dispersion de la série.

::: resultat
L'étendue de la série est $1{,}1$ m.
:::

::: attention Erreur fréquente
Calculer l'étendue avec les effectifs ($7 - 2 = 5$) : l'étendue se calcule sur les **valeurs** observées.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Réunir les deux clubs",
            "partie": _MOY,
            "enonce": r"Un second club compte $10$ sauteurs, dont la longueur moyenne est $4{,}38$ m. On réunit les $30$ sauteurs des deux clubs. Cocher les affirmations vraies.",
            "choix": [
                r"La moyenne des $30$ sauteurs est $4{,}2$ m.",
                r"La somme des sauts du second club vaut $43{,}8$ m.",
                r"La moyenne des $30$ sauteurs est $4{,}14$ m.",
                r"La moyenne des $30$ sauteurs est plus proche de $4{,}02$ m que de $4{,}38$ m, car le premier club est plus nombreux.",
                r"On ne peut pas calculer la moyenne des $30$ sauteurs sans connaître chacun de leurs sauts.",
            ],
            "bonnes": [1, 2, 3],
            "explication": r"""1. **Les deux sommes** : premier club $80{,}4$ m ; second club $10 \times 4{,}38 = 43{,}8$ m (vrai) (figure).
2. **La moyenne commune** : $\dfrac{80{,}4 + 43{,}8}{30} = \dfrac{124{,}2}{30} = 4{,}14$ m (vrai) ; les sommes suffisent, pas besoin de chaque saut (faux).
3. **Pas la moyenne des moyennes** : $\dfrac{4{,}02 + 4{,}38}{2} = 4{,}2$ m est faux, car les clubs n'ont pas le même effectif ; $4{,}14$ est plus proche de $4{,}02$ (écart $0{,}12$) que de $4{,}38$ (écart $0{,}24$), car le premier club pèse deux fois plus (vrai).

::: resultat
Vraies : la somme du second club vaut $43{,}8$ m ; la moyenne des $30$ sauteurs est $4{,}14$ m ; elle est plus proche de $4{,}02$ m, car le premier club est plus nombreux.
:::

::: attention Erreur fréquente
Faire la moyenne des deux moyennes : cela ne marche que si les deux groupes ont le même effectif.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une formule de tableur trompeuse",
            "partie": _TAB,
            "enonce": r"Dans un tableur, les longueurs sont en A2:A6 et les effectifs en B2:B6. Quel nombre affiche la formule `=MOYENNE(A2:A6)` ?",
            "nature": "nombre",
            "reponses": ["4,04"],
            "acceptees": ["4,04"],
            "refusees": ["4,02", "4", "20,2"],
            "unite": "",
            "placeholder": "résultat",
            "explication": r"""1. **Ce que fait la formule** : `=MOYENNE(A2:A6)` additionne les cinq nombres de A2 à A6 et divise par $5$, sans regarder la colonne B (figure).
2. **Calculer** : $\dfrac{3{,}5 + 3{,}8 + 4{,}0 + 4{,}3 + 4{,}6}{5} = \dfrac{20{,}2}{5} = 4{,}04$.
3. **Comparer** : la vraie moyenne vaut $4{,}02$ m ; il fallait `=SOMMEPROD(A2:A6;B2:B6)/SOMME(B2:B6)`, qui tient compte des effectifs.

::: resultat
La formule affiche $4{,}04$, qui n'est pas la moyenne des $20$ sauts ($4{,}02$ m).
:::

::: attention Erreur fréquente
Faire confiance au tableur sans vérifier la formule : `=MOYENNE` ignore les effectifs d'un tableau.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparer les deux clubs",
            "partie": _TAB,
            "enonce": r"Pour le second club, on sait aussi que la médiane vaut $4{,}4$ m et l'étendue $0{,}5$ m. Cocher les affirmations vraies.",
            "choix": [
                r"Les sauts du second club sont moins dispersés que ceux du premier club.",
                r"Au moins la moitié des sauteurs du second club ont sauté $4{,}4$ m ou plus.",
                r"Dans le premier club, au moins la moitié des sauteurs ont sauté $4{,}0$ m ou moins.",
                r"Le meilleur saut du second club dépasse forcément $4{,}6$ m.",
                r"Le premier club a de meilleurs résultats, car son étendue est plus grande.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Dispersion** : étendue $0{,}5$ m contre $1{,}1$ m : le second club est plus régulier (vrai) ; une grande étendue ne dit pas que les résultats sont meilleurs (faux) (figure).
2. **Médianes** : par définition, au moins la moitié des valeurs sont supérieures ou égales à la médiane ($4{,}4$ m pour le second club, vrai) et au moins la moitié lui sont inférieures ou égales ($4{,}0$ m pour le premier club, vrai).
3. **Le meilleur saut** : on sait seulement qu'il est au moins égal à $4{,}4$ m ; avec par exemple des sauts de $4{,}1$ m à $4{,}6$ m, il ne dépasse pas $4{,}6$ m (faux).

::: resultat
Vraies : le second club est moins dispersé ; au moins la moitié de ses sauteurs ont sauté $4{,}4$ m ou plus ; au moins la moitié des sauteurs du premier club ont sauté $4{,}0$ m ou moins.
:::

::: attention Erreur fréquente
Comparer deux séries avec un seul indicateur : on regarde la position (moyenne, médiane) **et** la dispersion (étendue).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
