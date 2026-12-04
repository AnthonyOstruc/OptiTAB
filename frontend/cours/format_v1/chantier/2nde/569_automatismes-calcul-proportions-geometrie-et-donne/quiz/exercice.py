# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Automatismes : calcul, proportions, géométrie et données » (notion 569).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La course solidaire : parcours en triangle ABC rectangle en B (AB = 400 m, BC = 750 m), 300 inscrits en 2025,
360 en 2026 dont 144 élèves de Seconde, droit d'inscription 8 €.
Pythagore, longueur d'un tour, vitesse moyenne (durée en heures décimales), pourcentages et évolutions, lecture
d'antécédents sur le profil du parcours, écart interquartile, équation du premier degré (ordre), bilan des réflexes.
Tous les nombres sont recalculés par verif_quiz.py (valeurs exactes, fractions).
"""
PARTIES = [
    "Calcul numérique",
    "Calcul littéral",
    "Proportions et pourcentages",
    "Conversions d’unités",
    "Géométrie",
    "Fonctions et lecture graphique",
    "Statistiques et probabilités",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII, _VIII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la course solidaire",
    "intro": "Une épreuve en 8 questions sans calculatrice : Pythagore, longueur d'un tour, vitesse, pourcentages, profil du parcours, quartiles, équation, bilan des réflexes.",
    "duree": 30,
    "parties": [_II, _III, _IV, _V, _VI, _VII, _VIII],
    "contexte": r"""Un lycée organise une course solidaire sur un parcours en forme de triangle $ABC$ rectangle en $B$, avec $AB = 400$ m et $BC = 750$ m (figure). Un tour du parcours suit les côtés $[AB]$, $[BC]$ et $[CA]$.

La course comptait $300$ inscrits en 2025 ; elle en compte $360$ en 2026, dont $144$ élèves de Seconde. Le droit d'inscription est de $8$ €.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Théorème de Pythagore",
            "partie": _V,
            "enonce": r"Quelle est la longueur du côté $[AC]$ ?",
            "choix": [r"$850$ m", r"$1\,150$ m", r"$634$ m environ", r"$575$ m"],
            "bonne": 0,
            "explication": r"""1. **L'outil** : le triangle $ABC$ est rectangle en $B$ ; on connaît les deux côtés de l'angle droit, on cherche l'hypoténuse $[AC]$ : c'est le théorème de Pythagore (figure).
2. **Le calcul** : $AC^2 = AB^2 + BC^2 = 400^2 + 750^2 = 160\,000 + 562\,500 = 722\,500$.
3. **La racine** : $AC = \sqrt{722\,500} = 850$ m, car $850^2 = 722\,500$ ; c'est bien plus que $750$ m, comme il se doit pour l'hypoténuse.

::: resultat
$AC = 850$ m.
:::

::: attention Erreur fréquente
Additionner les longueurs ($400 + 750 = 1\,150$ m) ou soustraire les carrés ($\sqrt{750^2 - 400^2} \approx 634$ m) : on additionne les **carrés** des deux côtés de l'angle droit.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Longueur d'un tour",
            "partie": _IV,
            "enonce": r"Un tour du parcours mesure $2$ km.",
            "reponse": True,
            "explication": r"""1. **Le périmètre** : un tour suit les trois côtés, $AB + BC + CA = 400 + 750 + 850$ (figure).
2. **Le calcul** : $400 + 750 + 850 = 2\,000$ m.
3. **La conversion** : $1$ km $= 1\,000$ m, donc $2\,000$ m $= 2$ km.

::: resultat
Vrai : un tour mesure $2\,000$ m, soit $2$ km.
:::

::: attention Erreur fréquente
Oublier le côté $[CA]$, obtenu à la question précédente : $400 + 750 = 1\,150$ m ne compte que deux côtés sur trois.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Vitesse moyenne",
            "partie": _IV,
            "enonce": r"Léa fait $6$ tours du parcours en $1$ h $12$ min. Quelle est sa vitesse moyenne, en km/h ?",
            "nature": "nombre",
            "reponses": ["10"],
            "acceptees": ["10"],
            "refusees": ["10,7", "12", "2,8", "6"],
            "tolerance": 0,
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **La distance** : $6$ tours de $2$ km, soit $d = 12$ km.
2. **La durée en heures** : $12$ min $= \dfrac{12}{60}$ h $= 0{,}2$ h, donc $t = 1{,}2$ h (figure).
3. **La vitesse** : $v = \dfrac{d}{t} = \dfrac{12}{1{,}2} = 10$ km/h.

::: resultat
Léa court à $10$ km/h en moyenne.
:::

::: attention Erreur fréquente
Écrire $1$ h $12$ min $= 1{,}12$ h : on trouverait environ $10{,}7$ km/h. Les minutes se convertissent en divisant par $60$, pas par $100$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Pourcentages et évolutions",
            "partie": _III,
            "enonce": r"Associer chaque grandeur à sa valeur (les élèves bénéficient d'une réduction de $25\,\%$ sur le droit d'inscription).",
            "gauche": [
                r"Taux d'évolution des inscrits de 2025 à 2026",
                r"Part des élèves de Seconde parmi les inscrits de 2026",
                r"Droit d'inscription d'un élève",
                r"Inscrits en 2027 si la hausse de 2026 se répète",
            ],
            "droite": [r"$+20\,\%$", r"$40\,\%$", r"$6$ €", r"$432$"],
            "explication": r"""1. **Évolution** : $\dfrac{360 - 300}{300} = \dfrac{60}{300} = 0{,}2$, soit $+20\,\%$ ; la même hausse en 2027 donne $360 \times 1{,}2 = 432$ inscrits (figure).
2. **Proportion** : $\dfrac{144}{360} = 0{,}4$, soit $40\,\%$ des inscrits.
3. **Réduction** : baisser de $25\,\%$, c'est multiplier par $0{,}75$ : $8 \times 0{,}75 = 6$ €.

::: resultat
Taux d'évolution : $+20\,\%$ ; part des Secondes : $40\,\%$ ; droit d'un élève : $6$ € ; inscrits en 2027 : $432$.
:::

::: attention Erreur fréquente
Calculer le taux d'évolution en divisant par la valeur d'arrivée : $\dfrac{60}{360} \approx 16{,}7\,\%$. On divise toujours par la valeur de **départ**.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire des antécédents",
            "partie": _VI,
            "enonce": r"La figure donne l'altitude (en m) en fonction de la distance parcourue depuis le départ (en km), sur un tour. À quelles distances du départ l'altitude vaut-elle $40$ m ?",
            "figure": "x5_enonce",
            "choix": [r"À $0{,}25$ km et à $1$ km", r"À $1$ km seulement", r"À $0{,}5$ km", r"À $30$ m et à $50$ m"],
            "bonne": 0,
            "explication": r"""1. **Ce que l'on cherche** : les antécédents de $40$ par la fonction « altitude » : on part de $40$ sur l'axe **vertical**.
2. **La droite horizontale** : on trace la droite d'équation $y = 40$ ; elle coupe le profil en deux points (figure).
3. **La lecture** : leurs abscisses sont $0{,}25$ et $1$ ; entre $1{,}5$ et $2$ km, le profil reste sous $40$ m.

::: resultat
L'altitude vaut $40$ m à $0{,}25$ km et à $1$ km du départ.
:::

::: attention Erreur fréquente
S'arrêter au premier point trouvé, ou lire une ordonnée ($30$ m, $50$ m) : un antécédent se lit sur l'axe des **abscisses**, et il peut y en avoir plusieurs.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Quartiles",
            "partie": _VII,
            "enonce": r"Dix coureurs ont noté leur temps (en min) pour un tour : $14$, $9$, $23$, $12$, $8$, $17$, $11$, $19$, $12$, $15$. Calculer l'écart interquartile $Q_3 - Q_1$ de cette série.",
            "nature": "nombre",
            "reponses": ["6"],
            "acceptees": ["6"],
            "refusees": ["15", "13", "8", "4"],
            "tolerance": 0,
            "placeholder": "écart en min",
            "explication": r"""1. **Ranger la série** : $8$, $9$, $11$, $12$, $12$, $14$, $15$, $17$, $19$, $23$ ($n = 10$ valeurs).
2. **Les rangs** : $10 \times 0{,}25 = 2{,}5$, arrondi au rang $3$, donc $Q_1 = 11$ ; $10 \times 0{,}75 = 7{,}5$, arrondi au rang $8$, donc $Q_3 = 17$ (figure).
3. **L'écart** : $Q_3 - Q_1 = 17 - 11 = 6$ min.

::: resultat
L'écart interquartile vaut $6$ min.
:::

::: attention Erreur fréquente
Chercher les quartiles sans ranger la série, ou confondre avec l'étendue ($23 - 8 = 15$ min) : les quartiles se lisent sur la série **rangée**.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Mettre en équation",
            "partie": _II,
            "enonce": r"En 2027, les organisateurs reverseront $5$ € par inscrit à une association, en plus d'un don fixe de $400$ € de la mairie. On cherche le nombre d'inscrits nécessaire pour reverser $2\,600$ € en tout. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"On note $n$ le nombre d'inscrits : la somme reversée est $5n + 400$",
                r"On écrit l'équation $5n + 400 = 2\,600$",
                r"On soustrait $400$ aux deux membres : $5n = 2\,200$",
                r"On divise les deux membres par $5$ : $n = 440$",
                r"Contrôle : $5 \times 440 + 400 = 2\,600$ ; il faut $440$ inscrits",
            ],
            "explication": r"""1. **Choisir l'inconnue** : on nomme $n$ le nombre d'inscrits et l'on traduit la somme reversée, $5n + 400$.
2. **Mettre en équation, puis résoudre** : $5n + 400 = 2\,600$ ; on isole $5n$ en soustrayant $400$, puis on divise par $5$ (figure).
3. **Contrôler et conclure** : $5 \times 440 + 400 = 2\,200 + 400 = 2\,600$ : il faut $440$ inscrits.

::: resultat
Ordre : inconnue ; équation ; soustraire $400$ ; diviser par $5$ ; contrôler et conclure ($440$ inscrits).
:::

::: attention Erreur fréquente
Diviser par $5$ avant d'avoir soustrait $400$ : $\dfrac{2\,600}{5} - 400 = 120$, ce qui est faux, car $5 \times 120 + 400 = 1\,000$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan des réflexes",
            "partie": _VIII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Une hausse de $20\,\%$ des $360$ inscrits, suivie d'une baisse de $20\,\%$, ramènerait à $360$ inscrits",
                r"Léa court à $10$ km/h, soit moins de $3$ m/s",
                r"La médiane des dix temps de la question 6 vaut $12$ min",
                r"Le côté $[AC]$, le plus long du parcours, est l'hypoténuse du triangle $ABC$",
                r"$1$ h $12$ min $= 1{,}2$ h",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Évolutions successives** : $360 \times 1{,}2 \times 0{,}8 = 360 \times 0{,}96 = 345{,}6$ : on ne revient pas à $360$ (faux). **Vitesse** : $10 \div 3{,}6 \approx 2{,}8$ m/s, moins de $3$ m/s (vrai).
2. **Médiane** : avec $10$ valeurs rangées, c'est la moyenne des $5^\text{e}$ et $6^\text{e}$, $\dfrac{12 + 14}{2} = 13$ min (faux ; figure).
3. **Hypoténuse et durée** : l'hypoténuse est le côté opposé à l'angle droit, le plus long (vrai) ; $12$ min $= 0{,}2$ h, donc $1$ h $12$ min $= 1{,}2$ h (vrai).

::: resultat
Vraies : $10$ km/h, soit moins de $3$ m/s ; $[AC]$ est l'hypoténuse ; $1$ h $12$ min $= 1{,}2$ h.
:::

::: attention Erreur fréquente
Additionner les pourcentages ($+20\,\% - 20\,\% = 0$) : on **multiplie** les coefficients, $1{,}2 \times 0{,}8 = 0{,}96$, soit une baisse de $4\,\%$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
