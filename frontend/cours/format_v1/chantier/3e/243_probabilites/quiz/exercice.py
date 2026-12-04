# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Probabilités » (3e, notion 243).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La roue de la fête : 10 secteurs égaux, 1 rouge (R), 4 jaunes (J), 5 bleus (B) ; P(R) = 0,1, P(J) = 0,4, P(B) = 0,5 ;
deux tours : même couleur 0,01 + 0,16 + 0,25 = 0,42 ; exactement un rouge 0,09 + 0,09 = 0,18 ; aucun rouge 0,81,
au moins un rouge 0,19 ; 600 tours → environ 60 rouges ; 200 tours relevés : 24 R, 78 J, 98 B.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Vocabulaire des probabilités",
    "Calculer une probabilité",
    "Expériences à deux épreuves",
    "Fréquence et probabilité",
]
_VOC, _CAL, _DEUX, _FREQ = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la roue de la fête",
    "intro": "Une épreuve en 8 questions : vocabulaire, calcul de probabilités, arbre de deux tours de roue et fréquences observées.",
    "duree": 25,
    "parties": [_VOC, _CAL, _DEUX, _FREQ],
    "contexte": r"""À la fête du collège, un stand propose de faire tourner une roue équilibrée partagée en $10$ secteurs de même taille : $1$ secteur rouge ($R$), $4$ secteurs jaunes ($J$) et $5$ secteurs bleus ($B$). La flèche désigne toujours un secteur.

Un joueur fait tourner la roue **deux fois de suite** et note les deux couleurs obtenues.""",
    "contexte_figure": "x_roue",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Rouge et bleu",
            "partie": _VOC,
            "enonce": r"Pour un seul tour de roue, les événements « obtenir rouge » et « obtenir bleu » sont :",
            "choix": [
                r"incompatibles, mais pas contraires.",
                r"contraires.",
                r"ni incompatibles, ni contraires.",
                r"tous les deux certains.",
            ],
            "bonne": 0,
            "explication": r"""1. **Incompatibles ?** Un secteur est rouge ou bleu, jamais les deux : aucune issue commune, les deux événements sont incompatibles (figure).
2. **Contraires ?** Le contraire de « obtenir rouge » est « obtenir jaune ou bleu » : il contient aussi les $4$ secteurs jaunes, ce n'est pas « obtenir bleu ».
3. **Conclure** : incompatibles, mais pas contraires ; deux événements contraires sont toujours incompatibles, l'inverse est faux.

::: resultat
« Obtenir rouge » et « obtenir bleu » sont incompatibles, mais pas contraires.
:::

::: attention Erreur fréquente
Croire que deux événements incompatibles sont contraires : il faut en plus qu'ils regroupent, à eux deux, toutes les issues.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Probabilité du jaune",
            "partie": _CAL,
            "enonce": r"Affirmation : « En un tour, la probabilité d'obtenir jaune est $\dfrac{1}{3}$, car la roue a trois couleurs. »",
            "reponse": False,
            "explication": r"""1. **Les issues équiprobables** : ce sont les $10$ secteurs de même taille, pas les $3$ couleurs (figure).
2. **Compter** : $4$ secteurs jaunes sur $10$.
3. **Calculer** : $P(J) = \dfrac{4}{10} = 0{,}4$, et non $\dfrac{1}{3}$ ; l'affirmation est fausse.

::: resultat
Faux : $P(J) = \dfrac{4}{10} = 0{,}4$.
:::

::: attention Erreur fréquente
Compter les couleurs au lieu des secteurs : les couleurs n'occupent pas la même place sur la roue, elles ne sont pas équiprobables.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Ne pas obtenir jaune",
            "partie": _CAL,
            "enonce": r"En un tour, quelle est la probabilité de **ne pas** obtenir jaune ? Donner l'écriture décimale.",
            "nature": "nombre",
            "reponses": ["0,6"],
            "acceptees": ["0,6", "6/10", "3/5", "1-0,4"],
            "refusees": ["0,4", "6", "0,5"],
            "placeholder": "un nombre",
            "explication": r"""1. **L'événement contraire** : « ne pas obtenir jaune » est le contraire de « obtenir jaune » (figure).
2. **La formule** : $P(\text{non } J) = 1 - P(J) = 1 - 0{,}4 = 0{,}6$.
3. **Contrôler en comptant** : les secteurs non jaunes sont $1$ rouge et $5$ bleus, soit $6$ sur $10$, et $\dfrac{6}{10} = 0{,}6$.

::: resultat
$P(\text{non } J) = 0{,}6$.
:::

::: attention Erreur fréquente
Répondre $0{,}5$, la probabilité du bleu : « ne pas obtenir jaune », c'est obtenir rouge **ou** bleu.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Deux fois la même couleur",
            "partie": _DEUX,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de la probabilité d'obtenir deux fois la même couleur.",
            "etapes": [
                r"La roue ne change pas : à chaque tour, $P(R) = 0{,}1$, $P(J) = 0{,}4$ et $P(B) = 0{,}5$.",
                r"Dans l'arbre des deux tours, les chemins « même couleur » sont $RR$, $JJ$ et $BB$.",
                r"On multiplie le long de chaque chemin : $0{,}01$ ; $0{,}16$ ; $0{,}25$.",
                r"On additionne les trois chemins : $0{,}01 + 0{,}16 + 0{,}25 = 0{,}42$.",
                r"La probabilité d'obtenir deux fois la même couleur est $0{,}42$.",
            ],
            "explication": r"""1. **Les branches** : les deux tours se font sur la même roue, les probabilités sont les mêmes aux deux étages de l'arbre (figure).
2. **Un chemin = un produit** : $P(RR) = 0{,}1 \times 0{,}1 = 0{,}01$ ; $P(JJ) = 0{,}4 \times 0{,}4 = 0{,}16$ ; $P(BB) = 0{,}5 \times 0{,}5 = 0{,}25$.
3. **Un événement = une somme** : on additionne les chemins qui le réalisent : $0{,}01 + 0{,}16 + 0{,}25 = 0{,}42$.

::: resultat
Probabilités du tour → chemins $RR$, $JJ$, $BB$ → produits → somme → $0{,}42$.
:::

::: attention Erreur fréquente
Additionner le long d'un chemin ($0{,}5 + 0{,}5 = 1$ pour $BB$) : on **multiplie** le long d'un chemin et on **additionne** les chemins.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Exactement un rouge",
            "partie": _DEUX,
            "enonce": r"Quelle est la probabilité d'obtenir **exactement un** rouge en deux tours ?",
            "choix": [r"$0{,}18$", r"$0{,}09$", r"$0{,}2$", r"$0{,}01$"],
            "bonne": 0,
            "explication": r"""1. **Simplifier l'arbre** : à chaque tour, « rouge » ($0{,}1$) ou « pas rouge » ($0{,}9$) (figure).
2. **Les chemins favorables** : rouge puis pas rouge, $0{,}1 \times 0{,}9 = 0{,}09$ ; pas rouge puis rouge, $0{,}9 \times 0{,}1 = 0{,}09$.
3. **Additionner** : $0{,}09 + 0{,}09 = 0{,}18$ ; le chemin $RR$ ($0{,}01$) a deux rouges, il ne compte pas.

::: resultat
La probabilité d'obtenir exactement un rouge est $0{,}18$.
:::

::: attention Erreur fréquente
Oublier un des deux ordres ($0{,}09$) : le rouge peut sortir au premier **ou** au second tour.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Au moins un rouge",
            "partie": _DEUX,
            "enonce": r"On s'intéresse aux deux tours de roue. Cocher les affirmations vraies.",
            "choix": [
                r"La probabilité de n'obtenir aucun rouge est $0{,}81$.",
                r"La probabilité d'obtenir au moins un rouge est $0{,}19$.",
                r"La probabilité d'obtenir au moins un rouge est $0{,}1 + 0{,}1 = 0{,}2$.",
                r"La somme des probabilités des neuf chemins de l'arbre vaut $1$.",
                r"La probabilité d'obtenir deux bleus est $0{,}5 + 0{,}5 = 1$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Aucun rouge** : pas rouge puis pas rouge, $0{,}9 \times 0{,}9 = 0{,}81$ (vrai) (figure).
2. **Au moins un rouge** : c'est le contraire de « aucun rouge », donc $1 - 0{,}81 = 0{,}19$ (vrai) ; $0{,}1 + 0{,}1 = 0{,}2$ compte deux fois le chemin $RR$, car « rouge au 1er tour » et « rouge au 2e tour » ne sont pas incompatibles (faux).
3. **Contrôles** : les extrémités de l'arbre ont pour somme $1$ (vrai) ; deux bleus : $0{,}5 \times 0{,}5 = 0{,}25$, on multiplie le long du chemin (faux).

::: resultat
Vraies : aucun rouge $0{,}81$ ; au moins un rouge $0{,}19$ ; la somme des probabilités des neuf chemins vaut $1$.
:::

::: attention Erreur fréquente
Additionner les probabilités d'événements qui ne sont pas incompatibles : pour « au moins un », on passe par le contraire « aucun ».
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Sur une journée",
            "partie": _FREQ,
            "enonce": r"Au cours de la journée, la roue est tournée $600$ fois. Environ combien de fois peut-on s'attendre à obtenir rouge ?",
            "nature": "nombre",
            "reponses": ["60"],
            "acceptees": ["60"],
            "refusees": ["10", "0,1", "1"],
            "unite": "fois",
            "placeholder": "nombre de fois",
            "explication": r"""1. **Le lien** : sur un grand nombre de tours, la fréquence du rouge se rapproche de sa probabilité, $0{,}1$ (figure).
2. **Calculer** : $600 \times 0{,}1 = 60$.
3. **Interpréter** : c'est un ordre de grandeur ; on obtiendra par exemple $54$ ou $67$ rouges, rarement exactement $60$.

::: resultat
On peut s'attendre à environ $60$ rouges.
:::

::: attention Erreur fréquente
Répondre $10$ ou $1$ (un rouge sur dix tours) : il faut appliquer la proportion $0{,}1$ aux $600$ tours.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le bilan de la soirée",
            "partie": _FREQ,
            "enonce": r"Sur $200$ tours notés le soir, on a obtenu $24$ rouges, $78$ jaunes et $98$ bleus. Cocher les affirmations vraies.",
            "choix": [
                r"La fréquence du rouge est $0{,}12$.",
                r"La roue est forcément truquée, car $0{,}12$ est différent de $0{,}1$.",
                r"Les fréquences du jaune et du bleu, $0{,}39$ et $0{,}49$, sont proches des probabilités $0{,}4$ et $0{,}5$.",
                r"Sur $20\,000$ tours, la fréquence du rouge serait en général plus proche de $0{,}1$.",
                r"Après trois rouges de suite, le rouge a moins de chances de sortir au tour suivant.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Les fréquences** : rouge $\dfrac{24}{200} = 0{,}12$ (vrai) ; jaune $\dfrac{78}{200} = 0{,}39$ et bleu $\dfrac{98}{200} = 0{,}49$, proches de $0{,}4$ et $0{,}5$ (vrai) (figure).
2. **Fluctuation** : sur $200$ tours, un écart de $0{,}02$ entre fréquence et probabilité est normal ; il ne prouve pas que la roue est truquée (faux) ; avec $20\,000$ tours, l'écart devient en général plus petit (vrai).
3. **Pas de mémoire** : la roue ne se souvient pas des tours précédents ; à chaque tour, $P(R) = 0{,}1$ (faux).

::: resultat
Vraies : la fréquence du rouge est $0{,}12$ ; celles du jaune et du bleu sont proches de $0{,}4$ et $0{,}5$ ; sur $20\,000$ tours, la fréquence du rouge serait en général plus proche de $0{,}1$.
:::

::: attention Erreur fréquente
Confondre fréquence et probabilité : la fréquence change d'une série à l'autre, la probabilité est fixe.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
