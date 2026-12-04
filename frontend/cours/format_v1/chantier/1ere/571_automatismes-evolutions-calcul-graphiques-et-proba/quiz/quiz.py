# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Automatismes : évolutions, calcul, graphiques et probabilités » (mathématiques Première, notion 571).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (arbres : outils/quiz_arbres.py). Vérifications : verif_quiz.py (fractions exactes, sympy).
Parties = sections I à VII du cours (cours_573.txt). Esprit « sans calculatrice » de l'épreuve anticipée.
Données différentes du cours (80 € + 15 %, 60 €/−20 %, 250 → 270, × 0,975, ±10 %, 1,05², +25 %, (2x − 3)², x² − 6x,
9x² − 4, (2x − 6)(x + 4), x² = 5x, −2x + 6, (x − 1)(x + 3), x² − 2x − 3, y = −2x/3 + 2, A(2 ; 1) B(4 ; 5), boîte 4/8/11/14/19,
notes 10/8/16, lycée 200 élèves, arbre 0,4/0,3/0,5, 30 % de 40 %), des exercices (120 € + 15 %, 84 €/−30 %, 640 → 672,
+20 % +10 %, +60 %, (3x − 6)(x + 5), x² = 7x, −3x + 12, (x − 2)(x + 1), 4x² − 25, x² − 8x + 16, A(−1 ; 4) B(3 ; −4),
livres de 30 élèves, 400 élèves M/S, machines 25 %/60 %/20 %, 40 % d'internes, streaming, sommeil, DS) et de la fiche :
casque audio 45 € + 12 % ; −40 % puis +40 % ; trottinette 255 € après −15 % ; x² − 49, x² + 14x + 49, x² − 7x, 4x² − 28x + 49 ;
(x + 2)(5 − x), x² = 9x, −4x + 8, (x − 1)(x − 6), −(x + 3)(x − 2) ; g(x) = x² + 2x − 1 ; A(−2 ; 7) B(4 ; −2) ;
trajets 5/12/20/28/45 ; 5 notes de moyenne 11 + 17 ; zoo 250 visiteurs ; arbre 0,8/0,35/0,1 ; vélo 60 % × 35 % ;
2 × (+10 %) puis −20 % ; résultats à rejeter ; épreuve : salle d'escalade.
"""

_CHAPITRE = {
    "notion": 571,
    "titre": "Automatismes : évolutions, calcul, graphiques et probabilités",
    "parties": [
        "Évolutions et taux",
        "Calcul numérique et algébrique",
        "Fonctions et représentations graphiques",
        "Statistiques",
        "Probabilités conditionnelles",
        "Les automatismes de Seconde à entretenir",
        "Réussir les questions à réponses courtes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : évolutions et calcul
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Appliquer une hausse",
        "partie": _P[0],
        "enonce": r"Un casque audio à $45$ € augmente de $12\,\%$. Son nouveau prix est :",
        "choix": [r"$50{,}40$ €", r"$57$ €", r"$5{,}40$ €", r"$39{,}60$ €"],
        "bonne": 0,
        "explication": r"""1. **Coefficient** : une hausse de $12\,\%$ correspond à $c = 1 + \dfrac{12}{100} = 1{,}12$.
2. **Valeur finale** : $45 \times 1{,}12 = 45 + 45 \times 0{,}12 = 45 + 5{,}40 = 50{,}40$ € (figure).
3. **Les autres réponses** : $57$ € ajoute $12$ € au lieu de $12\,\%$ ; $5{,}40$ € n'est que le montant de la hausse ; $39{,}60$ € correspond à une baisse de $12\,\%$.

::: resultat
Le nouveau prix est $50{,}40$ €.
:::

::: attention Erreur fréquente
Ajouter le pourcentage comme un nombre d'euros ($45 + 12$) : $12\,\%$ de $45$ €, c'est $0{,}12 \times 45 = 5{,}40$ €.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Évolutions successives",
        "partie": _P[0],
        "enonce": r"Une baisse de $40\,\%$ suivie d'une hausse de $40\,\%$ ramène un prix à sa valeur de départ.",
        "reponse": False,
        "explication": r"""1. **Coefficients** : baisse de $40\,\%$ : $\times 0{,}6$ ; hausse de $40\,\%$ : $\times 1{,}4$.
2. **Évolution globale** : $0{,}6 \times 1{,}4 = 0{,}84$ : le prix est multiplié par $0{,}84$, c'est une baisse de $16\,\%$.
3. **Sur $100$ €** (figure) : $100 \to 60 \to 84$ € ; la hausse de $40\,\%$ porte sur $60$ €, une base plus petite : elle ne compense pas la baisse.

::: resultat
Faux : globalement, le prix baisse de $16\,\%$, car $0{,}6 \times 1{,}4 = 0{,}84$.
:::

::: attention Erreur fréquente
Ajouter les taux ($-40\,\% + 40\,\% = 0$) : les taux successifs ne s'ajoutent pas, on **multiplie** les coefficients.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver une valeur initiale",
        "partie": _P[0],
        "enonce": r"Après une baisse de $15\,\%$, une trottinette coûte $255$ €. Quel était son prix avant la baisse ?",
        "nature": "nombre",
        "reponses": ["300"],
        "placeholder": "un prix",
        "unite": "€",
        "acceptees": ["300", "255/0,85"],
        "refusees": ["293,25", "216,75", "270", "240"],
        "explication": r"""1. **Coefficient** : une baisse de $15\,\%$ correspond à $c = 1 - 0{,}15 = 0{,}85$ : prix de départ $\times 0{,}85 = 255$.
2. **Valeur initiale** : on **divise** par le coefficient : $\dfrac{255}{0{,}85} = \dfrac{25\,500}{85} = 300$ €.
3. **Contrôle** (figure) : $300 \times 0{,}85 = 255$ : on retrouve bien le prix après la baisse.

::: resultat
La trottinette coûtait $300$ € avant la baisse.
:::

::: attention Erreur fréquente
Augmenter $255$ € de $15\,\%$ ($255 \times 1{,}15 = 293{,}25$ €) : les $15\,\%$ portent sur le prix de départ, pas sur le prix final ; on divise par $0{,}85$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Factoriser",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à son écriture factorisée.",
        "gauche": [r"$x^2 - 49$", r"$x^2 + 14x + 49$", r"$x^2 - 7x$", r"$4x^2 - 28x + 49$"],
        "droite": [r"$(x - 7)(x + 7)$", r"$(x + 7)^2$", r"$x(x - 7)$", r"$(2x - 7)^2$"],
        "explication": r"""1. **Différence de deux carrés** : $x^2 - 49 = x^2 - 7^2 = (x - 7)(x + 7)$.
2. **Carré d'une somme** : $x^2 + 14x + 49 = x^2 + 2 \times x \times 7 + 7^2 = (x + 7)^2$ ; la figure découpe un carré de côté $x + 7$ en $x^2$, deux rectangles $7x$ et un carré $49$.
3. **Facteur commun** : $x^2 - 7x = x \times x - 7 \times x = x(x - 7)$.
4. **Carré d'une différence** : $4x^2 - 28x + 49 = (2x)^2 - 2 \times 2x \times 7 + 7^2 = (2x - 7)^2$.

::: resultat
$x^2 - 49 = (x - 7)(x + 7)$ ; $x^2 + 14x + 49 = (x + 7)^2$ ; $x^2 - 7x = x(x - 7)$ ; $4x^2 - 28x + 49 = (2x - 7)^2$.
:::

::: attention Erreur fréquente
Oublier le double produit : $(x + 7)^2 = x^2 + 14x + 49$, et non $x^2 + 49$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Produit nul et signes",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes ($x$ désigne un réel).",
        "choix": [
            r"L'équation $(x + 2)(5 - x) = 0$ a pour solutions $-2$ et $5$",
            r"L'équation $x^2 = 9x$ a pour seule solution $9$",
            r"$-4x + 8$ est strictement positif pour $x \lt 2$",
            r"$(x - 1)(x - 6)$ est strictement négatif pour $x \in {]1\,;6[}$",
            r"$-(x + 3)(x - 2)$ est strictement positif à l'extérieur de $-3$ et $2$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Produit nul** : $(x + 2)(5 - x) = 0 \iff x + 2 = 0$ ou $5 - x = 0 \iff x = -2$ ou $x = 5$ : juste.
2. **Ne pas diviser par $x$** : $x^2 = 9x \iff x(x - 9) = 0 \iff x = 0$ ou $x = 9$ : « seule solution $9$ » est faux.
3. **Premier degré** : $-4x + 8$ s'annule en $2$ et $a = -4 \lt 0$ : il est négatif à droite de $2$, positif à gauche : juste.
4. **Second degré factorisé** : $(x - 1)(x - 6)$ a le signe de $a = 1$ à l'extérieur des racines et le signe contraire entre elles : négatif sur ${]1\,;6[}$ (tableau de la figure) : juste.
5. **Le signe de $a$** : pour $-(x + 3)(x - 2)$, $a = -1$ : l'expression est **négative** à l'extérieur de $-3$ et $2$ : faux.

::: resultat
Justes : les solutions $-2$ et $5$ ; $-4x + 8 \gt 0$ pour $x \lt 2$ ; $(x - 1)(x - 6) \lt 0$ sur ${]1\,;6[}$.
:::

::: attention Erreur fréquente
Diviser les deux membres de $x^2 = 9x$ par $x$ : on perd la solution $x = 0$ ; on factorise, puis on applique la règle du produit nul.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : graphiques et statistiques
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Résoudre graphiquement",
        "partie": _P[2],
        "enonce": r"La courbe ci-dessous représente une fonction $g$ définie sur $[-4\,;2]$. Les solutions de l'équation $g(x) = 2$ sont :",
        "figure": "b1_enonce",
        "choix": [r"$-3$ et $1$", r"$-1$", r"$2$", r"$-2$ et $7$"],
        "bonne": 0,
        "explication": r"""1. **La droite d'équation $y = 2$** : on trace cette droite horizontale (figure).
2. **Points d'intersection** avec la courbe : $(-3\,;2)$ et $(1\,;2)$.
3. **Solutions** : ce sont les **abscisses** de ces points : $-3$ et $1$.

::: resultat
$\mathcal{S} = \{-3\,;1\}$.
:::

::: attention Erreur fréquente
Répondre par une ordonnée (« $2$ ») ou par l'abscisse du point le plus bas : les solutions de $g(x) = k$ sont les **abscisses** des points de la courbe situés sur la droite $y = k$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Signe et variations",
        "partie": _P[2],
        "enonce": r"On reprend la fonction $g$ de la question 1 (même courbe). Sur l'intervalle $[-1\,;0]$, $g$ est croissante **et** $g(x)$ est négatif.",
        "figure": "b1_enonce",
        "reponse": True,
        "explication": r"""1. **Variations** : de $x = -1$ à $x = 0$, la courbe monte, de $-2$ à $-1$ : $g$ est croissante sur $[-1\,;0]$.
2. **Signe** : sur cet intervalle, la courbe est **au-dessous** de l'axe des abscisses : $g(x)$ est négatif (figure).
3. **Les deux à la fois** : le signe se lit par rapport à l'axe des abscisses, les variations en parcourant la courbe de gauche à droite ; une fonction peut être croissante et négative.

::: resultat
Vrai : sur $[-1\,;0]$, $g$ croît de $-2$ à $-1$ en restant négative.
:::

::: attention Erreur fréquente
Croire qu'une fonction croissante est forcément positive : ici la courbe monte, mais elle reste sous l'axe des abscisses.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Coefficient directeur",
        "partie": _P[2],
        "enonce": r"Calculer le coefficient directeur de la droite passant par $A(-2\,;7)$ et $B(4\,;-2)$.",
        "nature": "nombre",
        "reponses": ["-1,5"],
        "placeholder": "un nombre",
        "acceptees": ["-1,5", "-3/2", "-9/6"],
        "refusees": ["1,5", "-2/3", "5/2", "-9"],
        "explication": r"""1. **Formule** : $m = \dfrac{y_B - y_A}{x_B - x_A}$.
2. **Calcul** : $m = \dfrac{-2 - 7}{4 - (-2)} = \dfrac{-9}{6} = -\dfrac{3}{2} = -1{,}5$.
3. **Lecture** (figure) : de $A$ à $B$, on avance de $6$ et on descend de $9$ ; la droite descend, donc $m$ est négatif.

::: resultat
$m = -\dfrac{3}{2} = -1{,}5$.
:::

::: attention Erreur fréquente
Inverser le quotient ($\dfrac{6}{-9} = -\dfrac{2}{3}$) : en haut, la différence des **ordonnées** ; en bas, celle des **abscisses**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Lire un diagramme en boîte",
        "partie": _P[3],
        "enonce": r"Le diagramme en boîte ci-dessous résume les temps de trajet, en minutes, des $80$ salariés d'une entreprise. Cocher les affirmations justes.",
        "figure": "b4_enonce",
        "choix": [
            r"La médiane vaut $20$ minutes",
            r"L'écart interquartile vaut $16$ minutes",
            r"Au moins $75\,\%$ des salariés mettent au plus $28$ minutes",
            r"L'étendue vaut $45$ minutes",
            r"Un quart des salariés mettent plus de $45$ minutes",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lecture** (figure) : minimum $5$ ; $Q_1 = 12$ ; médiane $20$ ; $Q_3 = 28$ ; maximum $45$.
2. **Médiane** : $20$ minutes : juste.
3. **Écart interquartile** : $Q_3 - Q_1 = 28 - 12 = 16$ minutes : juste.
4. **Troisième quartile** : au moins $75\,\%$ des valeurs sont inférieures ou égales à $Q_3 = 28$ : juste.
5. **Étendue et maximum** : l'étendue vaut $45 - 5 = 40$ minutes, et non $45$ : faux ; $45$ est le maximum, personne ne met plus de $45$ minutes : faux.

::: resultat
Justes : la médiane vaut $20$ ; l'écart interquartile vaut $16$ ; au moins $75\,\%$ des salariés mettent au plus $28$ minutes.
:::

::: attention Erreur fréquente
Prendre le maximum pour l'étendue : l'étendue est l'écart maximum $-$ minimum.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Moyenne",
        "partie": _P[3],
        "enonce": r"La moyenne de $5$ notes vaut $11$. On ajoute une sixième note, $17$. Quelle est la nouvelle moyenne ?",
        "nature": "nombre",
        "reponses": ["12"],
        "placeholder": "un nombre",
        "acceptees": ["12", "72/6"],
        "refusees": ["14", "11", "28", "13"],
        "explication": r"""1. **Somme des $5$ notes** : moyenne $\times$ effectif $= 11 \times 5 = 55$.
2. **Nouvelle somme** : $55 + 17 = 72$, pour $6$ notes.
3. **Nouvelle moyenne** : $\dfrac{72}{6} = 12$. Sur la figure, l'excédent $17 - 11 = 6$ se répartit sur les $6$ notes : $+1$ chacune.

::: resultat
La nouvelle moyenne vaut $12$.
:::

::: attention Erreur fréquente
Faire la moyenne de $11$ et $17$ ($14$) : la note $17$ ne compte que pour une note sur six, pas pour la moitié.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : probabilités, Seconde, réponses courtes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Tableau croisé",
        "partie": _P[4],
        "enonce": r"""Un zoo interroge $250$ visiteurs : abonnés ($A$) ou non, venus en train ($T$) ou non.

| | $T$ | $\overline{T}$ | Total |
|---|---|---|---|
| $A$ | $30$ | $70$ | $100$ |
| $\overline{A}$ | $20$ | $130$ | $150$ |
| Total | $50$ | $200$ | $250$ |

On choisit un visiteur au hasard. La probabilité qu'un visiteur **venu en train** soit abonné vaut :""",
        "choix": [r"$0{,}6$", r"$0{,}3$", r"$0{,}12$", r"$0{,}2$"],
        "bonne": 0,
        "explication": r"""1. **La condition** : « parmi les visiteurs venus en train » : on se place dans la colonne $T$, soit $50$ visiteurs (figure).
2. **Calcul** : $P_T(A) = \dfrac{30}{50} = 0{,}6$.
3. **Les pièges** : $\dfrac{30}{100} = 0{,}3$ est $P_A(T)$ (parmi les abonnés) ; $\dfrac{30}{250} = 0{,}12$ est $P(A \cap T)$ ; $\dfrac{50}{250} = 0{,}2$ est $P(T)$.

::: resultat
$P_T(A) = \dfrac{30}{50} = 0{,}6$.
:::

::: attention Erreur fréquente
Diviser par l'effectif total ou par celui de $A$ : pour $P_T(A)$, on divise par l'effectif de la condition $T$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arbre pondéré",
        "partie": _P[4],
        "enonce": r"À l'aide de l'arbre pondéré ci-dessous, calculer $P(B)$.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["0,3"],
        "placeholder": "un nombre décimal",
        "acceptees": ["0,3", "0.3", "0,8*0,35+0,2*0,1"],
        "refusees": ["0,45", "0,28", "0,225", "0,02"],
        "explication": r"""1. **Chemins qui mènent à $B$** : $A$ puis $B$, et $\overline{A}$ puis $B$ (figure).
2. **Produits le long des chemins** : $P(A \cap B) = 0{,}8 \times 0{,}35 = 0{,}28$ et $P(\overline{A} \cap B) = 0{,}2 \times 0{,}1 = 0{,}02$.
3. **Somme** : $P(B) = 0{,}28 + 0{,}02 = 0{,}3$.

::: resultat
$P(B) = 0{,}3$.
:::

::: attention Erreur fréquente
Ajouter les probabilités conditionnelles ($0{,}35 + 0{,}1 = 0{,}45$) : on additionne les probabilités des **chemins**, chacune obtenue par un produit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Proportion de proportion",
        "partie": _P[5],
        "enonce": r"Dans une ville, $60\,\%$ des habitants possèdent un vélo et, parmi eux, $35\,\%$ l'utilisent pour aller travailler. Quelle proportion des habitants va travailler à vélo ?",
        "choix": [r"$21\,\%$", r"$95\,\%$", r"$25\,\%$", r"$58{,}3\,\%$"],
        "bonne": 0,
        "explication": r"""1. **Proportion de proportion** : $35\,\%$ de $60\,\%$ des habitants, c'est $0{,}35 \times 0{,}6$.
2. **Calcul** : $0{,}35 \times 0{,}6 = 0{,}21$, soit $21\,\%$ des habitants (figure : $35\,\%$ de la bande des $60\,\%$).
3. **Contrôle** : le résultat est plus petit que $35\,\%$ et que $60\,\%$, ce qui est logique pour une partie d'une partie.

::: resultat
$21\,\%$ des habitants vont travailler à vélo.
:::

::: attention Erreur fréquente
Ajouter ($95\,\%$) ou soustraire ($25\,\%$) les pourcentages, ou les diviser ($58{,}3\,\%$) : une proportion d'une proportion se calcule par un **produit**.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Une question à réponse courte",
        "partie": _P[6],
        "enonce": r"Question à réponse courte : « Un prix augmente deux fois de $10\,\%$, puis baisse de $20\,\%$. Donner l'évolution globale en pourcentage. » Remettre la démarche dans l'ordre.",
        "etapes": [
            r"Repérer la forme attendue : un pourcentage d'évolution",
            r"Traduire chaque évolution par un coefficient : $1{,}1$ ; $1{,}1$ ; $0{,}8$",
            r"Multiplier : $1{,}1 \times 1{,}1 \times 0{,}8 = 1{,}21 \times 0{,}8 = 0{,}968$",
            r"Contrôler : $0{,}968 \lt 1$, le prix a baissé, d'un peu plus de $3\,\%$",
            r"Écrire le résultat : baisse de $3{,}2\,\%$",
        ],
        "explication": r"""1. **Lire** : on attend un pourcentage, avec son sens (hausse ou baisse).
2. **Coefficients** : $+10\,\%$ : $\times 1{,}1$ ; $-20\,\%$ : $\times 0{,}8$.
3. **Produit** : $1{,}1^2 = 1{,}21$, puis $1{,}21 \times 0{,}8 = 0{,}968$ ; sur $100$ € : $100 \to 110 \to 121 \to 96{,}8$ (figure).
4. **Contrôle et réponse** : $0{,}968 - 1 = -0{,}032$ : c'est une baisse de $3{,}2\,\%$.

::: resultat
Forme attendue, puis coefficients, puis produit $0{,}968$, puis contrôle, puis réponse : baisse de $3{,}2\,\%$.
:::

::: attention Erreur fréquente
Ajouter les taux ($10 + 10 - 20 = 0$) et conclure que le prix n'a pas changé.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler un résultat",
        "partie": _P[6],
        "enonce": r"Un élève a rendu ces résultats. Cocher ceux qu'un simple contrôle (bornes, signe, sens) permet de **rejeter** sans refaire le calcul.",
        "choix": [
            r"Une probabilité égale à $1{,}3$",
            r"Un prix de $50$ € qui vaut $65$ € après une baisse de $30\,\%$",
            r"La moyenne des notes $8$, $11$ et $14$ égale à $11$",
            r"Un coefficient directeur égal à $1$ pour la droite passant par $(0\,;5)$ et $(3\,;2)$",
            r"$-4$ est une solution de l'équation $x^2 = 16$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Bornes** : une probabilité est toujours comprise entre $0$ et $1$ : $1{,}3$ est impossible.
2. **Sens d'une évolution** : après une baisse, le prix diminue ; $65$ € est impossible (le bon résultat est $50 \times 0{,}7 = 35$ €).
3. **Sens d'une droite** : de $(0\,;5)$ à $(3\,;2)$, la droite descend (figure), donc $m \lt 0$ ; $m = 1$ est impossible (en fait $m = \dfrac{2 - 5}{3 - 0} = -1$).
4. **Les deux autres résultats sont justes** : $\dfrac{8 + 11 + 14}{3} = \dfrac{33}{3} = 11$ ; $(-4)^2 = 16$.

::: resultat
À rejeter : la probabilité $1{,}3$ ; le prix de $65$ € après une baisse ; le coefficient directeur $1$.
:::

::: attention Erreur fréquente
Rendre un résultat sans le relire : un contrôle de bornes, de signe ou de sens prend quelques secondes et évite les erreurs grossières.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_571", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Évolutions et calcul",
        "intro": "Appliquer une hausse, évolutions successives, retrouver une valeur initiale, factoriser, produit nul et signes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Graphiques et statistiques",
        "intro": "Résoudre graphiquement, signe et variations, coefficient directeur, diagramme en boîte, moyenne.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Probabilités, Seconde et réponses courtes",
        "intro": "Tableau croisé, arbre pondéré, proportion de proportion, démarche d'une question à réponse courte, contrôler un résultat.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
