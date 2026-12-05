# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Les combustions » (PC 4e, notion 538).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le barbecue à gaz : propane C3H8 brûlé dans l'air, allumé par une étincelle ; équation fournie
C3H8 + 5 O2 → 3 CO2 + 4 H2O (3 C, 8 H, 10 O de chaque côté) ; 4 C3H8 consomment 20 O2 ;
bouteille 10,6 kg → 9,5 kg : 1,1 kg de propane + 4,0 kg de dioxygène → 3,3 kg de dioxyde de carbone + 1,8 kg d'eau
(masses molaires C3H8 44, O2 32, CO2 44, H2O 18 : 25 mol + 125 mol → 75 mol + 100 mol).
Cinq parties du cours, dans l'ordre (P0, P0, P1, P2, P2, P3, P4, P4). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le triangle du feu",
    "La combustion du carbone",
    "La combustion du méthane",
    "Combustion complète ou incomplète",
    "Combustions, masse et climat",
]
_TRIANGLE, _CARBONE, _METHANE, _INCOMPLETE, _CLIMAT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le barbecue à gaz",
    "intro": "Une épreuve en 8 questions : triangle du feu, test du dioxyde de carbone, équation de réaction, combustion incomplète, masse et climat.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Pour une grillade, on utilise un barbecue relié par un tuyau à une bouteille de propane, de formule $\mathrm{C_3H_8}$ (figure). Le propane brûle dans l’air au niveau du brûleur ; on l’allume avec l’étincelle d’un allumeur électrique.

L’équation de la combustion complète du propane est : $\mathrm{C_3H_8 + 5\,O_2 \rightarrow 3\,CO_2 + 4\,H_2O}$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le combustible",
            "partie": _TRIANGLE,
            "enonce": r"Dans ce barbecue, quel est le combustible ?",
            "choix": [
                r"Le propane.",
                r"Le dioxygène de l’air.",
                r"L’étincelle de l’allumeur.",
                r"La grille du barbecue.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le combustible** : c’est la matière qui brûle ; ici le propane, qui arrive de la bouteille par le tuyau (figure).
2. **Le comburant** : le dioxygène de l’air réagit avec le propane ; il entretient la combustion mais ne brûle pas lui-même.
3. **La source de chaleur** : l’étincelle de l’allumeur déclenche la combustion ; la grille, en métal, ne brûle pas.

::: resultat
Le propane.
:::

::: attention Erreur fréquente
Confondre combustible et comburant : le dioxygène est indispensable, mais c’est le propane qui brûle.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Fermer le robinet",
            "partie": _TRIANGLE,
            "enonce": r"À la fin de la grillade, on ferme le robinet de la bouteille : la flamme s’éteint. Affirmation : « On a supprimé le comburant. »",
            "reponse": False,
            "explication": r"""1. **Le robinet fermé** : le propane n’arrive plus jusqu’au brûleur (figure).
2. **Le côté supprimé** : c’est le combustible ; le dioxygène de l’air, le comburant, est toujours là autour du brûleur.
3. **La conclusion** : il manque un côté du triangle du feu, donc la flamme s’éteint ; mais ce n’est pas le comburant qui manque. L’affirmation est fausse.

::: resultat
Faux : on a supprimé le combustible, le propane.
:::

::: attention Erreur fréquente
Croire que la flamme s’éteint faute d’air : l’air est toujours présent, c’est le gaz qui n’arrive plus.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le test du dioxyde de carbone",
            "partie": _CARBONE,
            "enonce": r"On recueille dans un flacon un peu des gaz qui sortent de la flamme. Quel test, avec quel résultat, montre qu’ils contiennent du dioxyde de carbone ?",
            "choix": [
                r"On verse de l’eau de chaux et on agite : elle se trouble.",
                r"On ajoute du sulfate de cuivre anhydre : il bleuit.",
                r"On approche une allumette enflammée : elle s’éteint.",
                r"On observe de la buée sur la paroi froide du flacon.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le test du dioxyde de carbone** : l’eau de chaux, agitée avec ce gaz, se trouble ; c’est le test vu avec la combustion du carbone (figure).
2. **Les autres observations** : le sulfate de cuivre anhydre qui bleuit et la buée sur une paroi froide révèlent de l’eau, pas du dioxyde de carbone.
3. **L’allumette** : beaucoup de gaz éteignent une flamme ; ce n’est pas un test qui désigne le dioxyde de carbone.

::: resultat
On verse de l’eau de chaux et on agite : elle se trouble.
:::

::: attention Erreur fréquente
Échanger les deux tests : l’eau de chaux révèle le dioxyde de carbone, le sulfate de cuivre anhydre révèle l’eau.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les atomes d’oxygène",
            "partie": _METHANE,
            "enonce": r"Pour vérifier que l’équation est ajustée, on compte les atomes d’oxygène. Combien y en a-t-il à droite de la flèche ?",
            "nature": "nombre",
            "reponses": ["10"],
            "acceptees": ["10"],
            "refusees": ["7", "5", "6"],
            "unite": "",
            "placeholder": "nombre d’atomes O",
            "explication": r"""1. **Dans le dioxyde de carbone** : $\mathrm{3\,CO_2}$ : $3$ molécules de $2$ atomes O, soit $3 \times 2 = 6$ atomes O (figure).
2. **Dans l’eau** : $\mathrm{4\,H_2O}$ : $4$ molécules de $1$ atome O, soit $4 \times 1 = 4$ atomes O.
3. **Le total** : $6 + 4 = 10$ atomes O ; à gauche, $\mathrm{5\,O_2}$ en apporte $5 \times 2 = 10$ : l’oxygène est équilibré.

::: resultat
$10$ atomes d’oxygène.
:::

::: attention Erreur fréquente
Additionner les coefficients ($3 + 4 = 7$) : il faut multiplier chaque coefficient par le nombre d’atomes O de la molécule.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le dioxygène nécessaire",
            "partie": _METHANE,
            "enonce": r"Pour brûler complètement $4$ molécules de propane, combien faut-il de molécules de dioxygène ?",
            "choix": [
                r"$20$ molécules.",
                r"$5$ molécules.",
                r"$9$ molécules.",
                r"$40$ molécules.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire l’équation** : $1$ molécule de propane réagit avec $5$ molécules de dioxygène (figure).
2. **La proportion** : avec $4$ fois plus de propane, il faut $4$ fois plus de dioxygène.
3. **Le calcul** : $4 \times 5 = 20$ molécules de dioxygène.

::: resultat
$20$ molécules.
:::

::: attention Erreur fréquente
Compter les atomes O au lieu des molécules ($40$), ou additionner $4 + 5 = 9$ : les nombres de molécules se multiplient.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "La flamme devient jaune",
            "partie": _INCOMPLETE,
            "enonce": r"Des projections de graisse bouchent en partie les entrées d’air du brûleur. Associer chaque observation à son explication.",
            "gauche": [
                r"La flamme devient jaune et fume.",
                r"Un dépôt noir couvre la grille.",
                r"Un gaz incolore et inodore se forme aussi.",
                r"Après nettoyage, la flamme redevient bleue.",
            ],
            "droite": [
                r"Le dioxygène manque : la combustion est incomplète.",
                r"C’est de la suie, c’est-à-dire du carbone.",
                r"C’est du monoxyde de carbone, très toxique.",
                r"L’air arrive de nouveau : la combustion est complète.",
            ],
            "explication": r"""1. **L’air manque** : moins d’air arrive au brûleur, donc moins de dioxygène : la flamme jaune qui fume signale une combustion incomplète (figure).
2. **Les produits de l’incomplète** : le dépôt noir est de la suie, du carbone qui n’a pas brûlé ; le gaz incolore et inodore est le monoxyde de carbone $\mathrm{CO}$.
3. **Le retour à la normale** : entrées d’air dégagées, le dioxygène suffit : flamme bleue, combustion complète.

::: resultat
Flamme jaune : dioxygène manquant ; dépôt noir : suie ; gaz incolore : monoxyde de carbone ; flamme bleue : combustion complète.
:::

::: attention Erreur fréquente
Croire que la flamme jaune chauffe mieux : elle signale au contraire un manque de dioxygène et un danger.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse de dioxyde de carbone",
            "partie": _CLIMAT,
            "enonce": r"Pendant un après-midi de grillades, la bouteille passe de $10{,}6$ kg à $9{,}5$ kg. Le propane brûlé a consommé $4{,}0$ kg de dioxygène et formé $1{,}8$ kg d’eau. Quelle masse de dioxyde de carbone a été rejetée ? Donner la réponse en kilogrammes.",
            "nature": "nombre",
            "reponses": ["3,3"],
            "acceptees": ["3,3", "3.3", "3,30"],
            "refusees": ["5,1", "2,2", "1,1"],
            "unite": "kg",
            "placeholder": "masse en kg",
            "explication": r"""1. **Le propane brûlé** : la bouteille a perdu $10{,}6 - 9{,}5 = 1{,}1$ kg de propane (figure).
2. **Les réactifs** : $1{,}1 + 4{,}0 = 5{,}1$ kg ; la masse se conserve, donc les produits pèsent aussi $5{,}1$ kg.
3. **Le dioxyde de carbone** : on retire la masse d’eau : $5{,}1 - 1{,}8 = 3{,}3$ kg.

::: resultat
$3{,}3$ kg de dioxyde de carbone.
:::

::: attention Erreur fréquente
Oublier le dioxygène consommé, invisible : sans lui, on ne retrouve pas la masse des produits.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Masse et climat",
            "partie": _CLIMAT,
            "enonce": r"La grillade a rejeté $3{,}3$ kg de dioxyde de carbone en brûlant $1{,}1$ kg de propane. Cocher les affirmations vraies.",
            "choix": [
                r"Le dioxyde de carbone pèse plus que le propane brûlé, car ses atomes d’oxygène viennent du dioxygène de l’air.",
                r"De la matière a été créée, puisque $3{,}3$ kg sont sortis de $1{,}1$ kg.",
                r"Le dioxyde de carbone rejeté est un gaz à effet de serre.",
                r"Une flamme bleue, celle d’une combustion complète, ne rejette pas de dioxyde de carbone.",
                r"Le propane, tiré du gaz naturel et du pétrole, est un combustible fossile.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La masse** : le dioxyde de carbone contient les atomes C du propane et les atomes O du dioxygène ; il pèse donc plus que le propane seul (vrai) ; rien n’est créé, les atomes se conservent (faux pour « de la matière créée ») (figure).
2. **Le climat** : le dioxyde de carbone est un gaz à effet de serre (vrai) ; une combustion complète en rejette, c’est même l’un de ses deux produits (faux pour « pas de dioxyde de carbone »).
3. **L’origine du propane** : il vient du gaz naturel et du pétrole, des combustibles fossiles (vrai) ; les brûler renforce l’effet de serre.

::: resultat
Vraies : les atomes O viennent du dioxygène ; un gaz à effet de serre ; un combustible fossile.
:::

::: attention Erreur fréquente
Croire qu’une flamme bleue est « propre » pour le climat : elle ne fait ni suie ni monoxyde de carbone, mais elle rejette du dioxyde de carbone.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
