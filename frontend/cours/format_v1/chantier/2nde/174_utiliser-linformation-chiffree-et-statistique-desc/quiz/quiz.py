# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Utiliser l'information chiffrée et statistique descriptive » (mathématiques Seconde, notion 174).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (barres de proportion, chaînes d'évolutions, droites graduées, diagrammes en bâtons,
histogrammes, polygone des fréquences cumulées, tableaux croisés, mosaïque). Vérifications : verif_quiz.py.
Parties = sections I à VII du cours (cours_219.txt) ; 7 parties → quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 18 % de 350 adhérents,
de 60 € à 75 €, 60 % puis 35 % (usine, nuit), ± 8 % et ± 80 %, + 4 % puis + 6 % (loyer), taxi 4 € + 2 €/km et
7,5 km, loyers 480 … 1 850 €, livres lus (6, 11, 7, 4, 2), série 6 ; 9 ; 10 ; 13 ; 17, javelot (52 m ; 1,5 m et
54 m ; 6 m), 50 colis, 200 parties d'un jeu, 150 filles et 90 danseurs, course ou marche (400 participants) ;
épreuve : la médiathèque.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_174", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 174,
    "titre": "Utiliser l'information chiffrée et statistique descriptive",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : proportions et évolutions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "D'une proportion à un effectif",
        "partie": _P[0],
        "enonce": r"Un club de sport compte $350$ adhérents, dont $18\,\%$ pratiquent le tennis. Combien d'adhérents pratiquent le tennis ?",
        "choix": [r"$63$", r"$287$", r"Environ $19{,}4$", r"$18$"],
        "bonne": 0,
        "explication": r"""1. **La proportion** : $p = 18\,\% = 0{,}18$, et le tout compte $n_E = 350$ adhérents.
2. **L'effectif** : $n_A = p \times n_E = 0{,}18 \times 350 = 63$.
3. **Contrôle** : $\dfrac{63}{350} = 0{,}18$ ; les $350 - 63 = 287$ autres adhérents représentent $82\,\%$ (figure).

::: resultat
$63$ adhérents pratiquent le tennis.
:::

::: attention Erreur fréquente
Diviser $350$ par $18$ ($\approx 19{,}4$) : prendre $18\,\%$ d'un nombre, c'est le **multiplier** par $0{,}18$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un taux d'évolution",
        "partie": _P[1],
        "enonce": r"Un prix passe de $60$ € à $75$ €. Le taux d'évolution est de $+20\,\%$.",
        "reponse": False,
        "explication": r"""1. **Variation absolue** : $75 - 60 = 15$ €.
2. **Taux d'évolution** : on divise par la valeur de **départ** : $t = \dfrac{15}{60} = 0{,}25$.
3. **Contrôle** : $CM = 1{,}25$ et $1{,}25 \times 60 = 75$ (figure).

::: resultat
Faux : le taux d'évolution est $+25\,\%$.
:::

::: attention Erreur fréquente
Diviser par la valeur d'arrivée : $\dfrac{15}{75} = 0{,}2$ donne ce faux $20\,\%$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une proportion de proportion",
        "partie": _P[0],
        "enonce": r"Dans une entreprise, $60\,\%$ des salariés travaillent à l'usine et, parmi eux, $35\,\%$ travaillent de nuit (figure). Quel pourcentage des salariés de l'entreprise travaillent de nuit à l'usine ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21", "0,35*60"],
        "refusees": ["95", "25", "35", "60", "0,21"],
        "tolerance": 0,
        "unite": "%",
        "placeholder": "pourcentage",
        "explication": r"""1. **Ensembles emboîtés** : les salariés de nuit à l'usine forment une partie de l'usine, qui est une partie de l'entreprise (figure).
2. **Proportion de proportion** : on multiplie : $p = 0{,}35 \times 0{,}6 = 0{,}21$.
3. **En pourcentage** : $0{,}21 = 21\,\%$ ; pour $100$ salariés, $60$ sont à l'usine et $35\,\%$ de $60$ font $21$.

::: resultat
$21\,\%$ des salariés de l'entreprise travaillent de nuit à l'usine.
:::

::: attention Erreur fréquente
Additionner les pourcentages ($60 + 35 = 95$) ou répondre $35\,\%$ : $35\,\%$ est une proportion **de l'usine**, pas de toute l'entreprise.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Coefficients multiplicateurs",
        "partie": _P[1],
        "enonce": r"Associer chaque évolution à son coefficient multiplicateur.",
        "gauche": [r"Hausse de $8\,\%$", r"Baisse de $8\,\%$", r"Hausse de $80\,\%$", r"Baisse de $80\,\%$"],
        "droite": [r"$1{,}08$", r"$0{,}92$", r"$1{,}8$", r"$0{,}2$"],
        "explication": r"""1. **La formule** : $CM = 1 + t$, avec $t \gt 0$ pour une hausse et $t \lt 0$ pour une baisse.
2. **Hausses** : $1 + 0{,}08 = 1{,}08$ et $1 + 0{,}80 = 1{,}8$, deux coefficients supérieurs à $1$.
3. **Baisses** : $1 - 0{,}08 = 0{,}92$ et $1 - 0{,}80 = 0{,}2$, deux coefficients inférieurs à $1$ (figure).

::: resultat
$+8\,\%$ : $1{,}08$ ; $-8\,\%$ : $0{,}92$ ; $+80\,\%$ : $1{,}8$ ; $-80\,\%$ : $0{,}2$.
:::

::: attention Erreur fréquente
Écrire $0{,}08$ pour une baisse de $8\,\%$ : c'est le taux, pas le coefficient ; multiplier par $0{,}08$ enlèverait $92\,\%$ de la valeur.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Évolutions successives et réciproque",
        "partie": _P[1],
        "enonce": r"Un loyer augmente de $4\,\%$, puis de $6\,\%$ l'année suivante. Cocher les affirmations vraies.",
        "choix": [
            r"Le coefficient multiplicateur global est $1{,}04 \times 1{,}06 = 1{,}1024$",
            r"Le loyer a augmenté de $10\,\%$ en tout",
            r"Le loyer a augmenté de $10{,}24\,\%$ en tout",
            r"Pour revenir au loyer de départ, il faudrait une baisse de $10{,}24\,\%$",
            r"Pour revenir au loyer de départ, il faudrait une baisse d'environ $9{,}3\,\%$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Coefficient global** : on multiplie, $1{,}04 \times 1{,}06 = 1{,}1024$ : vrai ; la hausse globale est donc de $10{,}24\,\%$ (vrai), et non de $10\,\%$ (faux).
2. **Évolution réciproque** : son coefficient est $\dfrac{1}{1{,}1024} \approx 0{,}907$ (figure).
3. **Taux de la baisse** : $0{,}907 - 1 \approx -0{,}093$, une baisse d'environ $9{,}3\,\%$ : vrai ; une baisse de $10{,}24\,\%$ donnerait $1{,}1024 \times 0{,}8976 \approx 0{,}99$, sous le loyer de départ : faux.

::: resultat
Vraies : coefficient global $1{,}1024$ ; hausse de $10{,}24\,\%$ ; retour par une baisse d'environ $9{,}3\,\%$.
:::

::: attention Erreur fréquente
Additionner les taux ($4 + 6 = 10$) ou croire que la baisse qui ramène au départ a le même taux que la hausse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : moyenne, médiane, quartiles, écart type
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Linéarité de la moyenne",
        "partie": _P[2],
        "enonce": r"Un taxi facture chaque course $4$ € de prise en charge plus $2$ € par kilomètre. Un jour, la distance moyenne de ses courses est de $7{,}5$ km. Quel est le prix moyen d'une course ce jour-là ?",
        "choix": [r"$19$ €", r"$15$ €", r"$11{,}5$ €", r"$23$ €"],
        "bonne": 0,
        "explication": r"""1. **La transformation** : une course de $x$ km coûte $y = 2x + 4$ euros.
2. **Linéarité de la moyenne** : si chaque valeur $x$ devient $2x + 4$, la moyenne devient $2\bar{x} + 4$.
3. **Le calcul** : $2 \times 7{,}5 + 4 = 19$ € (figure).

::: resultat
Le prix moyen d'une course est $19$ €.
:::

::: attention Erreur fréquente
Oublier la prise en charge ($2 \times 7{,}5 = 15$ €) ou l'ajouter avant de multiplier ($2 \times (7{,}5 + 4) = 23$ €).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Moyenne ou médiane ?",
        "partie": _P[2],
        "enonce": r"Dans toute série statistique, la moitié des valeurs sont inférieures ou égales à la moyenne.",
        "reponse": False,
        "explication": r"""1. **Un contre-exemple** : les loyers de cinq appartements, $480$, $520$, $550$, $600$ et $1\,850$ €.
2. **Leur moyenne** : $\dfrac{480 + 520 + 550 + 600 + 1\,850}{5} = \dfrac{4\,000}{5} = 800$ € ; $4$ loyers sur $5$, soit $80\,\%$, sont inférieurs à $800$ €.
3. **Le bon indicateur** : c'est la **médiane**, ici $550$ €, qui partage la série en deux groupes de même effectif (figure).

::: resultat
Faux : la moyenne peut laisser bien plus de la moitié des valeurs d'un même côté ; c'est la médiane qui partage la série en deux.
:::

::: attention Erreur fréquente
Confondre moyenne et médiane : une valeur extrême ($1\,850$ €) tire la moyenne vers elle, pas la médiane.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le troisième quartile",
        "partie": _P[2],
        "enonce": r"On a relevé le nombre de livres lus pendant l'été par $30$ élèves (figure). Quel est le troisième quartile $Q_3$ de cette série ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["3", "22,5", "23", "1", "4"],
        "tolerance": 0,
        "unite": "livres",
        "placeholder": "Q3",
        "explication": r"""1. **Le rang** : $\dfrac{3N}{4} = \dfrac{3 \times 30}{4} = 22{,}5$ ; le plus petit entier supérieur ou égal est $23$.
2. **Effectifs cumulés** : $6$, $17$, $24$, $28$, $30$ ; les rangs $18$ à $24$ correspondent à la valeur $2$ (figure).
3. **Conclusion** : la valeur de rang $23$ est $2$, donc $Q_3 = 2$.

::: resultat
$Q_3 = 2$ livres.
:::

::: attention Erreur fréquente
Répondre le rang ($23$) au lieu de la valeur, ou prendre la valeur $3$ « aux trois quarts » des valeurs possibles $0$ à $4$ : un quartile se lit avec les effectifs cumulés.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer un écart type",
        "partie": _P[3],
        "enonce": r"On veut calculer l'écart type de la série $6$ ; $9$ ; $10$ ; $13$ ; $17$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Moyenne : $\bar{x} = \dfrac{55}{5} = 11$",
            r"Écarts à la moyenne : $-5$ ; $-2$ ; $-1$ ; $2$ ; $6$",
            r"Carrés additionnés : $25 + 4 + 1 + 4 + 36 = 70$",
            r"Division par l'effectif : $\dfrac{70}{5} = 14$",
            r"Racine carrée : $\sigma = \sqrt{14} \approx 3{,}74$",
        ],
        "explication": r"""1. **La moyenne d'abord** : les écarts se mesurent par rapport à $\bar{x} = \dfrac{6 + 9 + 10 + 13 + 17}{5} = 11$.
2. **Écarts et carrés** : $6 - 11 = -5$, …, $17 - 11 = 6$ (figure) ; leurs carrés, tous positifs, ont pour somme $70$.
3. **Moyenne des carrés, puis racine** : $\dfrac{70}{5} = 14$ et $\sigma = \sqrt{14} \approx 3{,}74$, dans l'unité de la série.

::: resultat
Ordre : moyenne, écarts, carrés additionnés, division par $5$, racine : $\sigma \approx 3{,}74$.
:::

::: attention Erreur fréquente
Additionner les écarts sans les élever au carré : $-5 - 2 - 1 + 2 + 6 = 0$, ce qui ne mesure rien.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer deux séries",
        "partie": _P[3],
        "enonce": r"Deux lanceurs de javelot ont fait chacun $20$ lancers. Lanceur A : moyenne $52$ m, écart type $1{,}5$ m. Lanceur B : moyenne $54$ m, écart type $6$ m. Cocher les affirmations vraies.",
        "choix": [
            r"En moyenne, B lance plus loin que A",
            r"Les lancers de A sont plus réguliers que ceux de B",
            r"Comme son écart type est plus grand, B a de moins bons résultats que A",
            r"Les deux séries ont la même dispersion, car leurs moyennes sont proches",
            r"L'écart type s'exprime dans l'unité des lancers, ici en mètres",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Position** : $54 \gt 52$, B lance plus loin en moyenne : vrai.
2. **Dispersion** : $1{,}5 \lt 6$, les lancers de A sont plus regroupés autour de leur moyenne, donc plus réguliers : vrai (figure) ; la dispersion ne se lit pas sur la moyenne : faux.
3. **Sens de l'écart type** : il mesure l'étalement, pas la qualité (« moins bons » est faux) ; il s'exprime dans l'unité des valeurs, le mètre : vrai.

::: resultat
Vraies : B lance plus loin en moyenne ; A est plus régulier ; $\sigma$ s'exprime en mètres.
:::

::: attention Erreur fréquente
Lire un grand écart type comme de « mauvais » résultats : il dit seulement que les valeurs sont plus étalées.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : classes, tableaux croisés, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Moyenne d'une série en classes",
        "partie": _P[4],
        "enonce": r"Les masses de $50$ colis sont regroupées en classes (figure). En prenant le centre de chaque classe, quelle est l'estimation de la masse moyenne d'un colis ?",
        "figure": "c1_enonce",
        "choix": [r"$3{,}2$ kg", r"$3$ kg", r"$2{,}2$ kg", r"$4{,}2$ kg"],
        "bonne": 0,
        "explication": r"""1. **Les centres** : $\dfrac{0 + 2}{2} = 1$, puis $3$ et $5$ (figure).
2. **Somme pondérée** : $10 \times 1 + 25 \times 3 + 15 \times 5 = 10 + 75 + 75 = 160$.
3. **Division par l'effectif total** : $\dfrac{160}{50} = 3{,}2$ kg ; c'est une estimation, les masses exactes étant inconnues.

::: resultat
La masse moyenne est estimée à $3{,}2$ kg.
:::

::: attention Erreur fréquente
Prendre les bornes de gauche ($2{,}2$ kg) ou de droite ($4{,}2$ kg) au lieu des centres, ou faire la moyenne des centres sans les effectifs ($3$ kg).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Changer de population de référence",
        "partie": _P[5],
        "enonce": r"Un club compte $150$ filles, dont $40\,\%$ font de la danse, et $90$ danseurs en tout (filles et garçons). Alors $40\,\%$ des danseurs sont des filles.",
        "reponse": False,
        "explication": r"""1. **Les filles qui dansent** : $0{,}4 \times 150 = 60$.
2. **La nouvelle population de référence** : « des danseurs » : on divise par les $90$ danseurs.
3. **Le calcul** : $\dfrac{60}{90} \approx 0{,}667$, soit environ $66{,}7\,\%$ (figure).

::: resultat
Faux : environ $66{,}7\,\%$ des danseurs sont des filles.
:::

::: attention Erreur fréquente
Garder le même pourcentage en changeant de population : « parmi les filles » et « parmi les danseurs » ne divisent pas par le même nombre.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Estimer une médiane",
        "partie": _P[4],
        "enonce": r"Les durées de $200$ parties d'un jeu en ligne sont regroupées en classes (figure). En supposant les durées réparties uniformément dans chaque classe, estimer la durée médiane, en minutes.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["35"],
        "acceptees": ["35", "20+20*0,3/0,4"],
        "refusees": ["30", "40", "50", "100", "20"],
        "tolerance": 0.5,
        "unite": "min",
        "placeholder": "médiane",
        "explication": r"""1. **Fréquences cumulées** : $\dfrac{40}{200} = 0{,}2$ en $20$ ; $0{,}6$ en $40$ ; $0{,}9$ en $60$ ; $1$ en $80$.
2. **Classe médiane** : la fréquence cumulée franchit $0{,}5$ entre $0{,}2$ et $0{,}6$, donc dans $[20\,;40[$.
3. **Proportionnalité** : $\mathrm{Me} \approx 20 + 20 \times \dfrac{0{,}5 - 0{,}2}{0{,}6 - 0{,}2} = 20 + 15 = 35$ min, l'abscisse du point d'ordonnée $0{,}5$ du polygone (figure).

::: resultat
La durée médiane est estimée à $35$ minutes.
:::

::: attention Erreur fréquente
Répondre $30$, le centre de la classe médiane : la médiane n'est au centre que si la fréquence cumulée y vaut exactement $0{,}5$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fréquences marginales et conditionnelles",
        "partie": _P[5],
        "enonce": r"Une journée sportive propose une course ou une marche ; le tableau (figure) répartit ses $400$ participants. Associer chaque fréquence à sa valeur.",
        "figure": "c4_enonce",
        "gauche": [
            r"Fréquence des coureurs",
            r"Fréquence des coureurs parmi les moins de $18$ ans",
            r"Fréquence des moins de $18$ ans parmi les coureurs",
            r"Fréquence des moins de $18$ ans",
        ],
        "droite": [r"$0{,}5$", r"$0{,}75$", r"$0{,}45$", r"$0{,}3$"],
        "explication": r"""1. **Fréquences marginales** (sur les $400$ participants) : coureurs $\dfrac{200}{400} = 0{,}5$ ; moins de $18$ ans $\dfrac{120}{400} = 0{,}3$.
2. **Parmi les moins de $18$ ans** (on divise par $120$) : coureurs $\dfrac{90}{120} = 0{,}75$ (figure).
3. **Parmi les coureurs** (on divise par $200$) : moins de $18$ ans $\dfrac{90}{200} = 0{,}45$.

::: resultat
Coureurs : $0{,}5$ ; coureurs parmi les moins de $18$ ans : $0{,}75$ ; moins de $18$ ans parmi les coureurs : $0{,}45$ ; moins de $18$ ans : $0{,}3$.
:::

::: attention Erreur fréquente
Confondre $\dfrac{90}{120}$ et $\dfrac{90}{200}$ : le numérateur est le même, c'est le mot « parmi » qui fixe le dénominateur.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Une baisse de $20\,\%$ suivie d'une hausse de $20\,\%$ ramène à la valeur de départ",
            r"Si l'on ajoute $3$ à chaque valeur d'une série, son écart type ne change pas",
            r"Un taux d'évolution ne peut pas dépasser $100\,\%$",
            r"Une proportion est toujours comprise entre $0$ et $1$",
            r"Si l'on ajoute à une série une valeur supérieure à sa moyenne, la moyenne augmente",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Baisse puis hausse** : $0{,}8 \times 1{,}2 = 0{,}96$, une baisse de $4\,\%$ : faux (figure) ; un taux peut dépasser $100\,\%$ (de $10$ à $30$, $t = 2$, soit $+200\,\%$) : faux.
2. **Ajouter $3$** : la moyenne augmente aussi de $3$, donc chaque écart $(x + 3) - (\bar{x} + 3) = x - \bar{x}$ est inchangé, et l'écart type aussi : vrai ; une proportion compare une partie au tout, entre $0$ et $1$ : vrai.
3. **Ajouter une valeur $a \gt \bar{x}$** : $\bar{x}' = \dfrac{N\bar{x} + a}{N + 1} \gt \dfrac{N\bar{x} + \bar{x}}{N + 1} = \bar{x}$ : vrai.

::: resultat
Vraies : l'écart type ne change pas quand on ajoute $3$ ; une proportion est entre $0$ et $1$ ; la moyenne augmente si l'on ajoute une valeur supérieure à la moyenne.
:::

::: attention Erreur fréquente
Croire que deux évolutions de même taux, l'une en baisse et l'autre en hausse, se compensent : on multiplie les coefficients, $0{,}8 \times 1{,}2 = 0{,}96 \ne 1$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Proportions et évolutions",
        "intro": "Calculer une proportion, un effectif, une proportion de proportion, un taux d'évolution, des évolutions successives.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Moyenne, médiane, quartiles et écart type",
        "intro": "Utiliser la linéarité de la moyenne, lire une médiane et un quartile, calculer un écart type, comparer deux séries.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Classes, tableaux croisés et réflexes",
        "intro": "Estimer une moyenne et une médiane avec des classes, calculer des fréquences conditionnelles, éviter les pièges.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
