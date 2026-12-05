# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « L'air qui nous entoure » (PC 4e, notion 534).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
De la mer au lac de montagne : Jade habite au bord de la mer ; avant de partir, elle regonfle son ballon de football
(volume pratiquement constant) en y faisant entrer 4,5 L d'air pris à la pression normale et à 20 °C (1,2 g/L).
Au village (500 m, 955 hPa), elle monte au lac (2 500 m, 747 hPa) avec un ballon de baudruche noué et une bouteille
vide qu'elle bouche au bord du lac ; eau du lac à 6 °C, 8,8 mg/L de dioxygène dissous mesurés ; gourde de 750 mL.
Pressions de l'atmosphère type (0 m : 1 013 ; 500 m : 955 ; 1 500 m : 846 ; 2 500 m : 747 ; 3 500 m : 658 hPa).
Les cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La composition de l’air",
    "L’air a une masse",
    "Compressibilité et pression",
    "La pression atmosphérique",
    "Des gaz dissous dans l’eau",
]
_COMPO, _MASSE, _PRESSION, _ATMO, _DISSOUS = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : de la mer au lac de montagne",
    "intro": "Une épreuve en 8 questions : composition de l’air, masse, pression et chocs des molécules, altitude, dioxygène dissous.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Jade habite au bord de la mer. Avant de partir en vacances à la montagne, elle regonfle son ballon de football avec une pompe : elle y fait entrer $4{,}5$ L d’air, mesurés à $20$ °C et sous la pression atmosphérique normale. Le volume du ballon ne change pratiquement pas.

Arrivée au village, à $500$ m d’altitude, elle monte à pied jusqu’à un lac, à $2\,500$ m. Dans son sac : un ballon de baudruche gonflé et noué, une gourde et une bouteille en plastique vide, qu’elle bouche au bord du lac avant de redescendre. Le tableau donne la pression atmosphérique moyenne selon l’altitude (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dessiner l’air du lac",
            "partie": _COMPO,
            "enonce": r"Jade représente l’air du bord du lac avec le modèle particulaire, en dessinant $25$ molécules en tout. Combien de molécules de dioxygène doit-elle dessiner ?",
            "choix": [r"$5$", r"$20$", r"$21$", r"$4$"],
            "bonne": 0,
            "explication": r"""1. **La composition** : l’air contient environ $78$ % de diazote et $21$ % de dioxygène, soit à peu près $4$ molécules de diazote pour $1$ de dioxygène (figure).
2. **Le partage** : sur $5$ molécules, $1$ est du dioxygène ; $25$ molécules forment $25 \div 5 = 5$ groupes de $5$.
3. **Le dessin** : $5$ molécules de dioxygène et $20$ de diazote, éloignées les unes des autres dans tout l’espace.

::: resultat
Elle doit dessiner $5$ molécules de dioxygène (et $20$ de diazote).
:::

::: attention Erreur fréquente
Confondre un pourcentage et un nombre de molécules : $21$ % ne veut pas dire $21$ molécules ; c’est environ une molécule sur cinq.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le ballon regonflé",
            "partie": _MASSE,
            "enonce": r"Affirmation : « Après avoir été regonflé, le ballon de football de Jade est plus lourd qu’avant. »",
            "reponse": True,
            "explication": r"""1. **Ce qui a changé** : de l’air est entré dans le ballon, dont le volume ne change pratiquement pas (figure).
2. **L’air a une masse** : comme toute matière, l’air a une masse ; les molécules ajoutées ont une masse.
3. **La conclusion** : la masse du ballon a augmenté de la masse de l’air ajouté ; l’affirmation est vraie.

::: resultat
Vrai : le ballon regonflé est plus lourd.
:::

::: attention Erreur fréquente
Penser que l’air « ne pèse rien » parce qu’il est invisible : une balance assez précise montre que le ballon s’alourdit.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La masse de l’air ajouté",
            "partie": _MASSE,
            "enonce": r"Sachant que $1$ L d’air a une masse d’environ $1{,}2$ g (à $20$ °C, pression normale), quelle est la masse des $4{,}5$ L d’air que Jade a fait entrer dans son ballon ? Donner la réponse en grammes.",
            "nature": "nombre",
            "reponses": ["5,4"],
            "acceptees": ["5,4", "5.4", "5,40"],
            "refusees": ["3,75", "5,7", "54"],
            "unite": "g",
            "placeholder": "masse en g",
            "explication": r"""1. **La donnée** : $1$ L d’air a une masse d’environ $1{,}2$ g (figure).
2. **Le calcul** : pour $4{,}5$ L, on multiplie : $m = 4{,}5 \times 1{,}2 = 5{,}4$ g.
3. **L’ordre de grandeur** : quelques grammes, ce qu’une balance de cuisine précise peut détecter.

::: resultat
L’air ajouté a une masse de $5{,}4$ g.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier ($4{,}5 \div 1{,}2 = 3{,}75$) : la masse est proportionnelle au volume, $m = V \times 1{,}2$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le ballon de baudruche en altitude",
            "partie": _PRESSION,
            "enonce": r"Au bord du lac, le ballon de baudruche noué est plus gonflé qu’au village. Que peut-on dire de l’air qu’il contient ?",
            "choix": [
                r"Ce sont les mêmes molécules, en même nombre, plus espacées.",
                r"Des molécules d’air sont entrées par le nœud pendant la montée.",
                r"Les molécules d’air ont grossi avec l’altitude.",
                r"Il contient moins de molécules, car l’air est plus rare en altitude.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le nombre de molécules** : le ballon est noué, aucune molécule n’entre ni ne sort ; ce sont les mêmes, en même nombre (figure).
2. **Le volume** : un gaz est expansible ; le ballon gonfle, l’air enfermé occupe plus de place.
3. **L’interprétation** : les molécules ne grossissent pas, elles sont seulement plus espacées.

::: resultat
Ce sont les mêmes molécules, en même nombre, plus espacées.
:::

::: attention Erreur fréquente
Croire qu’un gaz qui occupe plus de place contient plus de molécules : dans un récipient fermé, c’est leur écartement qui change.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Du village au lac",
            "partie": _ATMO,
            "enonce": r"D’après le tableau du contexte, de combien la pression atmosphérique diminue-t-elle entre le village et le lac ? Donner la réponse en hPa.",
            "nature": "nombre",
            "reponses": ["208"],
            "acceptees": ["208", "208,0"],
            "refusees": ["266", "109", "1702"],
            "unite": "hPa",
            "placeholder": "baisse en hPa",
            "explication": r"""1. **Les lectures** : au village ($500$ m), $955$ hPa ; au lac ($2\,500$ m), $747$ hPa (figure).
2. **La baisse** : $955 - 747 = 208$ hPa.
3. **L’interprétation** : plus on monte, moins il y a de molécules d’air par litre, donc moins de chocs : la pression diminue.

::: resultat
La pression diminue de $208$ hPa.
:::

::: attention Erreur fréquente
Partir du niveau de la mer ($1\,013 - 747 = 266$ hPa) : la question part du village, à $500$ m d’altitude.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La bouteille écrasée",
            "partie": _ATMO,
            "enonce": r"Jade bouche sa bouteille vide au bord du lac. De retour au village, elle la retrouve écrasée. Cocher les affirmations vraies.",
            "choix": [
                r"La bouteille contient toujours les mêmes molécules d’air.",
                r"Au village, l’air extérieur appuie plus fort sur la bouteille que l’air enfermé : elle s’écrase.",
                r"La bouteille s’écrase parce que l’air enfermé a perdu de sa masse.",
                r"Quand Jade la bouche, l’air enfermé est à la même pression que l’air du lac, environ $747$ hPa.",
                r"Plus on descend, plus la pression atmosphérique diminue.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Au bord du lac** : en la bouchant, Jade enferme de l’air à la pression qui règne autour d’elle, environ $747$ hPa (vrai) ; ensuite, aucune molécule n’entre ni ne sort, ce sont les mêmes (vrai) et la masse ne change pas (faux pour « perdu de sa masse ») (figure).
2. **En descendant** : la pression atmosphérique augmente quand l’altitude diminue (faux pour « diminue ») ; au village, elle vaut $955$ hPa.
3. **L’écrasement** : dehors, plus de chocs de molécules sur les parois qu’à l’intérieur ; l’air extérieur appuie plus fort et écrase la bouteille (vrai), jusqu’à ce que l’air enfermé, plus serré, résiste.

::: resultat
Vraies : mêmes molécules ; l’air extérieur appuie plus fort au village ; pression de départ d’environ $747$ hPa.
:::

::: attention Erreur fréquente
Croire que de l’air s’est échappé de la bouteille fermée : elle s’écrase parce que la pression extérieure a augmenté, pas parce qu’elle a perdu des molécules.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Des poissons dans l’eau froide",
            "partie": _DISSOUS,
            "enonce": r"Dans le lac, dont l’eau est à $6$ °C, vivent des ombles chevaliers, des poissons qui ont besoin d’une eau riche en dioxygène. Pourquoi les trouve-t-on dans les lacs froids plutôt que dans les étangs tièdes de plaine ?",
            "choix": [
                r"Plus l’eau est froide, plus elle peut contenir de dioxygène dissous.",
                r"L’eau froide ne contient aucun gaz dissous, donc aucune pollution.",
                r"En montagne, l’air contient un plus grand pourcentage de dioxygène.",
                r"Les poissons respirent le dioxygène des bulles qui flottent à la surface.",
            ],
            "bonne": 0,
            "explication": r"""1. **La respiration des poissons** : ils respirent le dioxygène dissous dans l’eau, invisible (figure).
2. **La solubilité** : la masse maximale de gaz dissous dans un litre d’eau diminue quand la température augmente ; une eau froide peut contenir plus de dioxygène qu’une eau tiède.
3. **L’air de montagne** : il contient toujours environ $21$ % de dioxygène ; ce n’est pas son pourcentage qui change, c’est la température de l’eau qui compte ici.

::: resultat
Plus l’eau est froide, plus elle peut contenir de dioxygène dissous.
:::

::: attention Erreur fréquente
Croire que l’air de montagne est plus riche en dioxygène : son pourcentage de dioxygène reste d’environ $21$ % ; c’est l’eau froide qui en garde davantage dissous.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le dioxygène de la gourde",
            "partie": _DISSOUS,
            "enonce": r"Le gardien du refuge a mesuré $8{,}8$ mg de dioxygène dissous par litre dans l’eau du lac. Jade remplit sa gourde de $750$ mL avec cette eau. Quelle masse de dioxygène dissous contient l’eau de la gourde ? Donner la réponse en mg.",
            "nature": "nombre",
            "reponses": ["6,6"],
            "acceptees": ["6,6", "6.6", "6,60"],
            "refusees": ["6600", "11,7", "9,55"],
            "unite": "mg",
            "placeholder": "masse en mg",
            "explication": r"""1. **Même unité** : la donnée est par litre ; $750$ mL $= 0{,}75$ L (figure).
2. **Le calcul** : $m = 0{,}75 \times 8{,}8 = 6{,}6$ mg.
3. **L’ordre de grandeur** : moins de $8{,}8$ mg, puisque la gourde contient moins d’un litre.

::: resultat
L’eau de la gourde contient $6{,}6$ mg de dioxygène dissous.
:::

::: attention Erreur fréquente
Multiplier par $750$ sans convertir ($6\,600$ mg) : la donnée est par litre, il faut d’abord exprimer le volume en litres.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
