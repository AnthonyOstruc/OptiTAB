# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Théorème de Thalès et triangles semblables » (3e, notion 232).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le portique d'une balançoire vu de côté : triangle SAB, montants SA = SB = 2,5 m, pieds écartés de AB = 3 m, sommet
à 2 m du sol (triangle 3-4-5) ; barre [EF] parallèle au sol avec SE = 1,75 m (EF = 2,1 m, rapport 0,7) ; renfort [GH]
avec SG = 1,2 m et SH = 1,3 m (0,48 ≠ 0,52 : pas parallèle) ; ombres : sommet 2 m, ombre 2,8 m, lampadaire 7 m
(5 m) ; barre [KL] de 2,7 m (SK = 2,25 m, KA = 0,25 m). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le théorème de Thalès",
    "Calculer une longueur",
    "La réciproque du théorème de Thalès",
    "Les triangles semblables",
    "Mesurer une longueur inaccessible",
    "Rédiger au brevet",
]
_TH, _CALC, _REC, _SEMB, _INACC, _RED = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le portique d'une balançoire",
    "intro": "Une épreuve en 8 questions : hypothèses du théorème, calcul d'une longueur, réciproque, rédaction, triangles semblables, ombres et position d'une barre.",
    "duree": 25,
    "parties": [_TH, _CALC, _REC, _SEMB, _INACC, _RED],
    "contexte": r"""Vu de côté, le portique d'une balançoire forme un triangle $SAB$ (figure). Les montants $[SA]$ et $[SB]$ mesurent chacun $2{,}5$ m et les pieds $A$ et $B$, posés au sol, sont écartés de $AB = 3$ m.

Une barre de renfort $[EF]$ est fixée parallèlement au sol, avec $E$ sur $[SA]$, $F$ sur $[SB]$ et $SE = 1{,}75$ m.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les hypothèses du théorème",
            "partie": _TH,
            "enonce": r"Pourquoi peut-on appliquer le théorème de Thalès aux triangles $SEF$ et $SAB$ ?",
            "choix": [
                r"$S$, $E$, $A$ sont alignés, $S$, $F$, $B$ sont alignés et $(EF) \parallel (AB)$",
                "les montants $[SA]$ et $[SB]$ ont la même longueur",
                "le triangle $SAB$ est rectangle",
                "le point $E$ est le milieu du montant $[SA]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les alignements** : $E$ est sur le montant $[SA]$ et $F$ sur $[SB]$, donc $S$, $E$, $A$ sont alignés, ainsi que $S$, $F$, $B$ (figure).
2. **Le parallélisme** : la barre est fixée parallèlement au sol, donc $(EF) \parallel (AB)$.
3. **Conclure** : les trois hypothèses sont réunies ; l'égalité des montants, un angle droit ou un milieu ne sont pas nécessaires.

::: resultat
Les points $S$, $E$, $A$ et $S$, $F$, $B$ sont alignés et $(EF) \parallel (AB)$.
:::

::: attention Erreur fréquente
Chercher un angle droit : c'est le théorème de Pythagore qui en a besoin, pas celui de Thalès.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'égalité des rapports",
            "partie": _TH,
            "enonce": r"D'après le théorème de Thalès, $SF = 1{,}75$ m.",
            "reponse": True,
            "explication": r"""1. **Écrire les rapports** : $\dfrac{SE}{SA} = \dfrac{SF}{SB} = \dfrac{EF}{AB}$ (figure).
2. **Remplacer** : $\dfrac{1{,}75}{2{,}5} = \dfrac{SF}{2{,}5}$.
3. **Calculer** : $SF = \dfrac{1{,}75 \times 2{,}5}{2{,}5} = 1{,}75$ m ; l'affirmation est vraie.

::: resultat
Vrai : $SF = 1{,}75$ m, comme $SE$, car les montants ont la même longueur.
:::

::: attention Erreur fréquente
Mettre $EA$ dans les rapports : les longueurs se mesurent toutes depuis le sommet commun $S$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur de la barre",
            "partie": _CALC,
            "enonce": r"Calculer la longueur $EF$ de la barre, en mètres.",
            "nature": "nombre",
            "reponses": ["2,1"],
            "acceptees": ["2,1", "2,10"],
            "refusees": ["0,9", "4,29", "1,75"],
            "tolerance": 0.005,
            "unite": "m",
            "placeholder": "longueur EF",
            "explication": r"""1. **Choisir les rapports** : on garde $\dfrac{SE}{SA} = \dfrac{EF}{AB}$, qui contient $EF$ et deux longueurs connues (figure).
2. **Remplacer** : $\dfrac{1{,}75}{2{,}5} = \dfrac{EF}{3}$.
3. **Produit en croix** : $EF = \dfrac{1{,}75 \times 3}{2{,}5} = 2{,}1$ m.

::: resultat
$EF = 2{,}1$ m.
:::

::: attention Erreur fréquente
Utiliser $EA = 0{,}75$ m au lieu de $SE$ ($0{,}9$ m), ou renverser un rapport ($4{,}29$ m, plus long que $AB$ : impossible).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Un renfort parallèle au sol ?",
            "partie": _REC,
            "enonce": r"Un second renfort $[GH]$ relie $G \in [SA]$ et $H \in [SB]$, avec $SG = 1{,}2$ m et $SH = 1{,}3$ m. Ce renfort est-il parallèle au sol ?",
            "choix": [
                r"non, car $\dfrac{SG}{SA} \neq \dfrac{SH}{SB}$",
                "oui, car $G$ et $H$ sont sur les montants",
                "oui, car $SG$ et $SH$ sont presque égales",
                "on ne peut pas conclure sans connaître $GH$",
            ],
            "bonne": 0,
            "explication": r"""1. **Calculer les deux rapports** : $\dfrac{SG}{SA} = \dfrac{1{,}2}{2{,}5} = 0{,}48$ et $\dfrac{SH}{SB} = \dfrac{1{,}3}{2{,}5} = 0{,}52$ (figure).
2. **Comparer** : $0{,}48 \neq 0{,}52$, les rapports sont différents.
3. **Conclure** : si $(GH)$ était parallèle à $(AB)$, le théorème de Thalès donnerait des rapports égaux ; donc $(GH)$ n'est pas parallèle au sol.

::: resultat
Non : les rapports $0{,}48$ et $0{,}52$ sont différents, le renfort n'est pas parallèle au sol.
:::

::: attention Erreur fréquente
Juger « à l'œil » ou avec des valeurs presque égales : seule l'égalité exacte des rapports permet de conclure au parallélisme.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédiger le calcul de EF",
            "partie": _RED,
            "enonce": r"Ranger dans l'ordre les étapes de la rédaction du calcul de $EF$.",
            "etapes": [
                r"Les points $S$, $E$, $A$ sont alignés, ainsi que les points $S$, $F$, $B$.",
                r"Les droites $(EF)$ et $(AB)$ sont parallèles.",
                r"D'après le théorème de Thalès, $\dfrac{SE}{SA} = \dfrac{SF}{SB} = \dfrac{EF}{AB}$.",
                r"Donc $\dfrac{1{,}75}{2{,}5} = \dfrac{EF}{3}$.",
                r"$EF = \dfrac{1{,}75 \times 3}{2{,}5} = 2{,}1$ : la barre mesure $2{,}1$ m.",
            ],
            "explication": r"""1. **Les hypothèses d'abord** : on cite les alignements, puis le parallélisme (figure).
2. **Le théorème** : on le nomme, puis on écrit l'égalité des trois rapports.
3. **Le calcul** : on remplace par les valeurs, on fait le produit en croix et on conclut par une phrase avec l'unité.

::: resultat
Alignements → parallélisme → théorème de Thalès et rapports → valeurs → calcul et conclusion : $EF = 2{,}1$ m.
:::

::: attention Erreur fréquente
Écrire directement le calcul : au brevet, une partie des points récompense la citation des hypothèses et du théorème.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Deux triangles semblables",
            "partie": _SEMB,
            "enonce": r"On compare les triangles $SEF$ et $SAB$. Cocher les affirmations vraies.",
            "choix": [
                r"Les triangles $SEF$ et $SAB$ sont semblables.",
                r"Le triangle $SEF$ est une réduction du triangle $SAB$ de rapport $0{,}7$.",
                r"Le périmètre du triangle $SEF$ vaut $0{,}7$ fois celui du triangle $SAB$.",
                r"L'aire du triangle $SEF$ vaut $0{,}7$ fois celle du triangle $SAB$.",
                r"L'angle $\widehat{SEF}$ vaut $0{,}7$ fois l'angle $\widehat{SAB}$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Semblables** : l'angle $\widehat{S}$ est commun et les angles correspondants $\widehat{SEF}$ et $\widehat{SAB}$ sont égaux car $(EF) \parallel (AB)$ (vrai) (figure).
2. **Le rapport** : $k = \dfrac{SE}{SA} = \dfrac{1{,}75}{2{,}5} = 0{,}7$ (vrai) ; les longueurs, donc le périmètre, sont multipliées par $0{,}7$ (vrai).
3. **Aires et angles** : l'aire est multipliée par $k^2 = 0{,}49$, et non par $0{,}7$ (faux) ; les angles ne changent pas (faux).

::: resultat
Vraies : les triangles sont semblables ; $SEF$ est une réduction de $SAB$ de rapport $0{,}7$ ; le périmètre est multiplié par $0{,}7$.
:::

::: attention Erreur fréquente
Multiplier l'aire par $k$ : dans une réduction de rapport $k$, les aires sont multipliées par $k^2$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La hauteur d'un lampadaire",
            "partie": _INACC,
            "enonce": r"Le sommet $S$ du portique est à $2$ m du sol. À un instant donné, l'ombre de $S$ tombe à $2{,}8$ m du point du sol situé juste sous $S$, et l'ombre d'un lampadaire vertical voisin mesure $7$ m. Cocher les affirmations vraies.",
            "choix": [
                "On considère que les rayons du soleil sont parallèles.",
                r"Le lampadaire mesure $5$ m.",
                r"Le lampadaire mesure $9{,}8$ m.",
                "Les deux triangles formés par une hauteur, son ombre et un rayon du soleil sont semblables.",
                "Le calcul resterait juste avec deux ombres mesurées à des heures différentes.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les rayons du soleil** : le soleil est très loin, ses rayons sont considérés comme parallèles (vrai) ; les deux triangles (hauteur, ombre, rayon) ont un angle droit et le même angle avec le sol : ils sont semblables (vrai) (figure).
2. **Les côtés proportionnels** : $\dfrac{h}{2} = \dfrac{7}{2{,}8}$, donc $h = \dfrac{2 \times 7}{2{,}8} = 5$ m (vrai) ; $9{,}8$ m vient d'un rapport renversé (faux).
3. **Le même instant** : à une autre heure, le soleil n'a plus la même hauteur et les rayons changent de direction (faux).

::: resultat
Vraies : les rayons du soleil sont considérés comme parallèles ; le lampadaire mesure $5$ m ; les deux triangles sont semblables.
:::

::: attention Erreur fréquente
Renverser le rapport, $\dfrac{2{,}8 \times 7}{2} = 9{,}8$ m : on met les hauteurs ensemble et les ombres ensemble, $\dfrac{h}{2} = \dfrac{7}{2{,}8}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Placer une troisième barre",
            "partie": _CALC,
            "enonce": r"On veut fixer une troisième barre $[KL]$, parallèle au sol, de longueur $2{,}7$ m, avec $K$ sur $[SA]$ et $L$ sur $[SB]$. Cocher les affirmations vraies.",
            "choix": [
                r"$\dfrac{SK}{SA} = \dfrac{KL}{AB}$",
                r"$SK = 2{,}25$ m",
                r"$SK = \dfrac{2{,}5 \times 3}{2{,}7}$ m",
                r"Le point $K$ est à $0{,}25$ m du pied $A$.",
                r"La barre $[KL]$ est fixée plus haut que la barre $[EF]$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le théorème de Thalès** : $S$, $K$, $A$ et $S$, $L$, $B$ sont alignés et $(KL) \parallel (AB)$, donc $\dfrac{SK}{SA} = \dfrac{KL}{AB}$ (vrai) (figure).
2. **Calculer** : $\dfrac{SK}{2{,}5} = \dfrac{2{,}7}{3}$, donc $SK = \dfrac{2{,}5 \times 2{,}7}{3} = 2{,}25$ m (vrai) ; $\dfrac{2{,}5 \times 3}{2{,}7} \approx 2{,}78$ m dépasse la longueur du montant (faux).
3. **Situer la barre** : $KA = 2{,}5 - 2{,}25 = 0{,}25$ m (vrai) ; $SK = 2{,}25$ m est plus grand que $SE = 1{,}75$ m, donc $K$ est plus bas que $E$ (faux).

::: resultat
Vraies : $\dfrac{SK}{SA} = \dfrac{KL}{AB}$ ; $SK = 2{,}25$ m ; le point $K$ est à $0{,}25$ m du pied $A$.
:::

::: attention Erreur fréquente
Ne pas contrôler le résultat : une barre plus longue que $[EF]$ est plus proche du sol, et $SK$ ne peut pas dépasser $SA$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
