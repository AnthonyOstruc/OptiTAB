# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Premier principe de la thermodynamique » (notion 450).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Casserole en inox (600 g, c = 500) contenant 2,0 L d'eau à 12 °C, sur une plaque électrique de 1 800 W, rendement 70 %.
Chauffage jusqu'à 100 °C : Q = (8 360 + 300) × 88 = 762 080 J ; puissance utile 1 260 W : Δt = 604,8 s ≈ 10,1 min.
Ébullition oubliée pendant 10 min : 1 260 × 600 = 756 000 J, soit 756 000 / 2 257 000 = 0,335 kg = 335 g vaporisés.
Refroidissement de 1,67 kg d'eau + casserole de 100 à 40 °C : Q = 7 280,6 × (−60) ≈ −4,37 × 10⁵ J.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la casserole oubliée sur le feu",
    "intro": "Une épreuve type bac en 8 questions : énergie interne, modes de transfert, démarche, capacité thermique, rendement, ébullition et refroidissement.",
    "duree": 25,
    "parties": [
        "L’énergie d’un système",
        "Le premier principe",
        "Système incompressible et capacité thermique",
    ],
    "contexte": r"""On pose sur une plaque électrique une casserole en inox de masse $m_{\mathrm{c}} = 600\ \mathrm{g}$ contenant $2{,}0\ \mathrm{L}$ d'eau à $12\ ^\circ\mathrm{C}$, sans couvercle (figure). La plaque reçoit une puissance électrique $P = 1\,800\ \mathrm{W}$ ; seuls $70\ \%$ de cette puissance chauffent la casserole et l'eau, le reste est perdu dans l'air de la cuisine.

- $c_{\text{eau}} = 4\,180\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; $c_{\text{inox}} = 500\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ ; $1\ \mathrm{L}$ d'eau a une masse de $1\ \mathrm{kg}$.
- Énergie massique de vaporisation de l'eau à $100\ ^\circ\mathrm{C}$ : $L_{\mathrm{v}} = 2\,257\ \mathrm{kJ\cdot kg^{-1}}$.
- L'eau et la casserole ont toujours la même température.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le chauffage vu par les molécules",
            "partie": "L’énergie d’un système",
            "enonce": r"Pendant que l'eau chauffe de $12$ à $100\ ^\circ\mathrm{C}$, que se passe-t-il à l'échelle microscopique ?",
            "choix": [
                r"L'agitation désordonnée des molécules d'eau augmente : l'énergie interne de l'eau augmente",
                r"L'énergie mécanique de l'eau augmente, car ses molécules vont plus vite",
                r"Les molécules d'eau grossissent sous l'effet de la chaleur",
                r"Le nombre de molécules d'eau augmente dans la casserole",
            ],
            "bonne": 0,
            "explication": r"""1. **Température** : elle traduit l'agitation thermique ; quand elle monte, les molécules s'agitent plus vite, de façon désordonnée.
2. **Énergie interne** : les énergies cinétiques microscopiques augmentent, donc $U$ augmente.
3. **Énergie mécanique** : l'eau reste immobile dans la casserole, posée au même endroit : son énergie mécanique (mouvement d'ensemble, position) ne change pas.

::: resultat
L'agitation des molécules augmente : c'est l'énergie interne de l'eau qui augmente.
:::

::: attention Erreur fréquente
Attribuer la vitesse des molécules à l'énergie mécanique : leur agitation désordonnée relève de l'énergie interne, pas du mouvement d'ensemble.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Mode de transfert reçu par la casserole",
            "partie": "Le premier principe",
            "enonce": r"Pendant le chauffage, le système {eau + casserole} reçoit un travail électrique de la part de la plaque.",
            "reponse": False,
            "explication": r"""1. **La plaque** : sa résistance est traversée par un courant ; c'est **elle** qui reçoit le travail électrique $W_{\mathrm{e}}$ et qui chauffe.
2. **Le système {eau + casserole}** : il est en contact avec la plaque, plus chaude ; il reçoit de l'énergie à l'échelle microscopique, par les chocs entre particules : c'est un **transfert thermique** $Q > 0$ (figure).
3. **Travail** : aucune force macroscopique ne déplace la casserole et aucun courant ne la traverse : $W = 0$.

::: resultat
Faux : le système {eau + casserole} reçoit un transfert thermique ($Q > 0$), pas un travail ; le travail électrique est reçu par la résistance de la plaque.
:::

::: attention Erreur fréquente
Attribuer au système le transfert reçu par un autre : on commence toujours par définir le système, puis on recense ce que **lui** échange.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démarche : durée du chauffage",
            "partie": "Le premier principe",
            "enonce": r"On cherche la durée nécessaire pour amener l'eau à $100\ ^\circ\mathrm{C}$. Remettre les étapes de la démarche dans l'ordre.",
            "etapes": [
                r"Choisir le système {eau + casserole} et recenser ses échanges : seulement un transfert thermique $Q$ reçu de la plaque",
                r"Écrire le premier principe pour ce système au repos : $W = 0$, donc $Q = \Delta U$",
                r"Exprimer $\Delta U = (m_{\mathrm{e}}\,c_{\mathrm{e}} + m_{\mathrm{c}}\,c_{\mathrm{c}})\,\Delta\theta$ et en déduire $Q$",
                r"Diviser $Q$ par le rendement pour obtenir l'énergie électrique $\dfrac{Q}{0{,}70}$ reçue par la plaque",
                r"Diviser cette énergie électrique par la puissance $P$ de la plaque",
            ],
            "explication": r"""1. **Système et échanges** : on définit d'abord le système, puis on recense ses transferts (méthode du cours).
2. **Premier principe** : $\Delta U = W + Q$ avec $W = 0$ donne $Q = \Delta U$, que l'on calcule ensuite avec les capacités thermiques.
3. **Rendement puis puissance** : l'énergie électrique reçue par la plaque vaut $\dfrac{Q}{\eta}$ ; la durée est cette énergie divisée par la puissance $P$.

::: resultat
Système et échanges, premier principe, calcul de $\Delta U$, division par le rendement, puis division par la puissance.
:::

::: attention Erreur fréquente
Calculer la durée avec $Q$ et la puissance électrique totale : on oublie alors que $30\ \%$ de l'énergie est perdue, et la durée trouvée est trop courte.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Énergie pour atteindre 100 °C",
            "partie": "Système incompressible et capacité thermique",
            "enonce": r"Calculer le transfert thermique $Q$ que doit recevoir le système {eau + casserole} pour passer de $12$ à $100\ ^\circ\mathrm{C}$, en kilojoules.",
            "nature": "nombre",
            "reponses": ["762"],
            "placeholder": "en kJ",
            "tolerance": 2,
            "acceptees": ["762,1", "762", "762,08"],
            "refusees": ["736", "866", "762080", "26.4"],
            "explication": r"""1. **Premier principe** : $W = 0$, donc $Q = \Delta U = \Delta U_{\mathrm{eau}} + \Delta U_{\mathrm{casserole}}$.
2. **Eau** : $\Delta U_{\mathrm{eau}} = 2{,}0 \times 4\,180 \times (100 - 12) \approx 735{,}7\ \mathrm{kJ}$.
3. **Casserole** : $\Delta U_{\mathrm{c}} = 0{,}600 \times 500 \times 88 = 26{,}4\ \mathrm{kJ}$.
4. **Total** : $Q \approx 735{,}7 + 26{,}4 \approx 762\ \mathrm{kJ}$ (figure).

::: resultat
$Q \approx 762\ \mathrm{kJ}$ ; la casserole n'en absorbe que $3{,}5\ \%$.
:::

::: attention Erreur fréquente
Oublier la casserole ($736\ \mathrm{kJ}$) ou multiplier par la température finale au lieu de l'écart ($866\ \mathrm{kJ}$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Durée de chauffage et rendement",
            "partie": "Système incompressible et capacité thermique",
            "enonce": r"En déduire la durée du chauffage de $12$ à $100\ ^\circ\mathrm{C}$, en minutes.",
            "nature": "nombre",
            "reponses": ["10.1"],
            "placeholder": "en min",
            "tolerance": 0.1,
            "acceptees": ["10,1", "10,08", "10"],
            "refusees": ["7.1", "4.9", "605", "14.4"],
            "explication": r"""1. **Puissance utile** : $\eta\,P = 0{,}70 \times 1\,800 = 1\,260\ \mathrm{W}$ chauffent réellement l'eau et la casserole ; $540\ \mathrm{W}$ sont perdus (figure).
2. **Durée** : $\Delta t = \dfrac{Q}{\eta\,P} = \dfrac{762 \times 10^{3}}{1\,260} \approx 605\ \mathrm{s}$.
3. **En minutes** : $\dfrac{605}{60} \approx 10{,}1\ \mathrm{min}$.

::: resultat
$\Delta t \approx 10{,}1\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Utiliser la puissance électrique totale ($7{,}1\ \mathrm{min}$) ou multiplier par le rendement au lieu de diviser ($4{,}9\ \mathrm{min}$) : avec des pertes, il faut **plus** de temps.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Ébullition : masse d'eau vaporisée",
            "partie": "Système incompressible et capacité thermique",
            "enonce": r"On oublie la casserole : l'eau bout à $100\ ^\circ\mathrm{C}$ pendant $10\ \mathrm{min}$, la plaque fonctionnant toujours avec le même rendement. Quelle masse d'eau s'est vaporisée, en grammes ?",
            "nature": "nombre",
            "reponses": ["335"],
            "placeholder": "en g",
            "tolerance": 3,
            "acceptees": ["335", "334,96", "335,0"],
            "refusees": ["0.335", "479", "2050", "33.5"],
            "explication": r"""1. **Énergie reçue** pendant $10\ \mathrm{min} = 600\ \mathrm{s}$ : $Q = \eta\,P\,\Delta t = 1\,260 \times 600 = 7{,}56 \times 10^{5}\ \mathrm{J}$.
2. **Où va-t-elle ?** La température reste à $100\ ^\circ\mathrm{C}$ : l'eau et la casserole ne se réchauffent plus, toute cette énergie sert à vaporiser de l'eau : $Q = m\,L_{\mathrm{v}}$ (figure : palier).
3. **Masse** : $m = \dfrac{Q}{L_{\mathrm{v}}} = \dfrac{7{,}56 \times 10^{5}}{2{,}257 \times 10^{6}} \approx 0{,}335\ \mathrm{kg}$, soit $335\ \mathrm{g}$.

::: resultat
Environ $335\ \mathrm{g}$ d'eau se sont vaporisés ; il reste $1{,}67\ \mathrm{kg}$ d'eau.
:::

::: attention Erreur fréquente
Oublier le rendement ($479\ \mathrm{g}$) ou chercher un $m\,c\,\Delta\theta$ alors que la température ne change plus : pendant l'ébullition, l'énergie reçue sert au changement d'état.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Refroidissement : signe du transfert",
            "partie": "Le premier principe",
            "enonce": r"On éteint enfin la plaque et on pose la casserole sur le plan de travail : les $1{,}67\ \mathrm{kg}$ d'eau restants et la casserole refroidissent de $100$ à $40\ ^\circ\mathrm{C}$. Calculer le transfert thermique $Q$ reçu par le système {eau + casserole}, en kilojoules, avec son signe.",
            "nature": "nombre",
            "reponses": ["-437"],
            "placeholder": "en kJ",
            "tolerance": 2,
            "acceptees": ["-436,8", "-437", "-436,84"],
            "refusees": ["437", "-419", "-728", "-436836"],
            "explication": r"""1. **Premier principe** : système au repos, sans travail : $Q = \Delta U$.
2. **Capacité thermique du système** : $C = 1{,}67 \times 4\,180 + 0{,}600 \times 500 \approx 7\,281\ \mathrm{J\cdot K^{-1}}$.
3. **Variation** « final moins initial » : $\Delta U = C\,(40 - 100) = 7\,281 \times (-60) \approx -4{,}37 \times 10^{5}\ \mathrm{J}$.
4. **Conclusion** : $Q \approx -437\ \mathrm{kJ}$, négatif : le système cède cette énergie à l'air de la cuisine (figure).

::: resultat
$Q \approx -437\ \mathrm{kJ}$.
:::

::: attention Erreur fréquente
Donner $+437\ \mathrm{kJ}$ : un système qui refroidit cède de l'énergie, son transfert thermique est négatif. Oublier la casserole donne $-419\ \mathrm{kJ}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur l'ébullition",
            "partie": "Système incompressible et capacité thermique",
            "enonce": r"Pendant les $10\ \mathrm{min}$ d'ébullition (question 6), quelles affirmations sont exactes ?",
            "choix": [
                r"La température de l'eau reste égale à $100\ ^\circ\mathrm{C}$.",
                r"L'énergie interne de l'eau (liquide et vapeur formée) augmente.",
                r"L'agitation thermique des molécules d'eau liquide augmente.",
                r"Le transfert thermique reçu par l'eau est nul, puisque sa température ne change pas.",
                r"Vaporiser $1\ \mathrm{kg}$ d'eau demande plus de six fois plus d'énergie que la chauffer de $12$ à $100\ ^\circ\mathrm{C}$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Palier** : pendant l'ébullition, la température reste à $100\ ^\circ\mathrm{C}$, donc l'agitation thermique ne change pas.
2. **Énergie interne** : l'eau reçoit pourtant $Q = 7{,}56 \times 10^{5}\ \mathrm{J}$ ; les molécules qui passent à l'état de vapeur se séparent, leurs énergies d'interaction augmentent : $\Delta U = Q > 0$.
3. **Comparaison** : $L_{\mathrm{v}} = 2\,257\ \mathrm{kJ\cdot kg^{-1}}$, contre $4{,}18 \times 88 \approx 368\ \mathrm{kJ\cdot kg^{-1}}$ pour chauffer de $12$ à $100\ ^\circ\mathrm{C}$ : environ $6{,}1$ fois plus.

::: resultat
Exactes : température constante à $100\ ^\circ\mathrm{C}$, énergie interne qui augmente, vaporisation plus de six fois plus coûteuse que le chauffage.
:::

::: attention Erreur fréquente
Croire qu'un transfert thermique fait toujours monter la température : pendant un changement d'état, il modifie les interactions entre molécules sans changer la température.
:::""",
        },
    ],
}
