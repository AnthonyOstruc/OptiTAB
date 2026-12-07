# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Le son : propagation et vitesse » (PC 4e, notion 546).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Le feu d'artifice de Zoé : fusées tirées depuis un ponton, de l'autre côté d'un lac ; air 340 m/s, eau 1 500 m/s.
Grosse caisse bloquée par la main : plus de vibration ; l'air vibre sur place ; moteur sous l'eau à 900 m :
900 / 1 500 = 0,6 s ; détonation 2,5 s après l'explosion : 340 × 2,5 = 850 m ; écho de la colline 2,2 s :
340 × 2,2 / 2 = 374 m ; sons de 12 Hz, 4 000 Hz, 25 000 Hz ; acouphènes ; 106 dB : 480 min / 2^7 = 3,75 min.
Six parties du cours, dans l'ordre (P0, P1, P2, P3, P3, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La production d’un son",
    "La propagation d’un son",
    "La vitesse du son",
    "L’orage, l’écho et le sonar",
    "Sons graves, sons aigus",
    "Le niveau sonore et les risques auditifs",
]
_PROD, _PROPA, _VIT, _ECHO, _FREQ, _NIV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le feu d’artifice de Zoé",
    "intro": "Une épreuve en 8 questions : source sonore, propagation, vitesse du son, distance d’une explosion, écho, fréquences et protection de l’oreille.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Le soir du 14 juillet, Zoé regarde un feu d’artifice tiré depuis un ponton, de l’autre côté d’un lac (figure). Elle voit l’explosion de chaque fusée, puis entend la détonation un peu plus tard. Avant le spectacle, une fanfare a joué près du ponton. On prend $340$ m/s pour la vitesse du son dans l’air et $1~500$ m/s dans l’eau.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La grosse caisse",
            "partie": _PROD,
            "enonce": r"Un musicien de la fanfare frappe sa grosse caisse, puis pose la main à plat sur la peau : le son s’arrête aussitôt. Pourquoi ?",
            "choix": [
                r"La main empêche la peau de vibrer.",
                r"La main absorbe tout l’air autour de l’instrument.",
                r"Le son reste prisonnier sous la main.",
                r"La grosse caisse n’a plus d’énergie électrique.",
            ],
            "bonne": 0,
            "explication": r"""1. **La source sonore** : la peau frappée de la grosse caisse vibre : elle fait des allers-retours très rapides autour de sa position de repos (figure).
2. **Le rôle de la main** : posée à plat, elle bloque la peau, qui cesse de vibrer.
3. **La conclusion** : sans vibration de la source, il n’y a plus de son.

::: resultat
La main empêche la peau de vibrer : plus de vibration, plus de son.
:::

::: attention Erreur fréquente
Croire que le son est « retenu » par la main : il s’arrête parce que la source ne vibre plus.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Ce qui traverse le lac",
            "partie": _PROPA,
            "enonce": r"La détonation parvient jusqu’à Zoé parce que l’air situé autour de la fusée se déplace jusqu’à elle.",
            "reponse": False,
            "explication": r"""1. **La propagation** : l’explosion fait vibrer les molécules d’air voisines, qui font vibrer les suivantes, de proche en proche (figure).
2. **Les molécules** : elles vibrent sur place, en se serrant puis en s’écartant ; elles ne traversent pas le lac.
3. **La conclusion** : c’est la vibration qui voyage, pas l’air : l’affirmation est fausse.

::: resultat
Faux : seule la vibration se propage jusqu’à Zoé.
:::

::: attention Erreur fréquente
Imaginer un courant d’air qui irait de la source jusqu’à l’oreille : l’air vibre sur place.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le moteur sous l’eau",
            "partie": _VIT,
            "enonce": r"Un plongeur de la sécurité travaille sous le ponton. Le moteur d’un bateau de secours tourne sous l’eau, à $900$ m de lui. Combien de temps le bruit du moteur met-il pour lui parvenir à travers l’eau ?",
            "choix": [
                r"$0{,}6$ s",
                r"Environ $2{,}6$ s",
                r"Environ $1{,}7$ s",
                r"$1~350~000$ s",
            ],
            "bonne": 0,
            "explication": r"""1. **La relation** : $d = v \times t$, donc $t = d \div v$ (figure).
2. **Le milieu** : le bruit traverse l’eau : $v = 1~500$ m/s.
3. **Le calcul** : $t = 900 \div 1~500 = 0{,}6$ s ; dans l’air, il aurait fallu environ $900 \div 340 \approx 2{,}6$ s : le son va plus vite dans l’eau.

::: resultat
$t = 0{,}6$ s
:::

::: attention Erreur fréquente
Prendre la vitesse du son dans l’air ($2{,}6$ s) : le bruit se propage ici dans l’eau, où le son va plus vite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La distance de l’explosion",
            "partie": _ECHO,
            "enonce": r"Zoé entend la détonation d’une fusée $2{,}5$ s après avoir vu son explosion. La lumière lui parvient presque instantanément. À quelle distance d’elle, en mètres, l’explosion a-t-elle eu lieu ?",
            "nature": "nombre",
            "reponses": ["850"],
            "placeholder": "distance en m",
            "acceptees": ["850"],
            "refusees": ["136", "0,0074", "2,5", "8500"],
            "explication": r"""1. **La lumière et le son** : la lumière de l’explosion arrive presque aussitôt ; la durée $t = 2{,}5$ s est donc celle du trajet du son dans l’air (figure).
2. **La relation** : $d = v \times t$, avec $v = 340$ m/s.
3. **Le calcul** : $d = 340 \times 2{,}5 = 850$ m ; règle pratique : $2{,}5 \div 3 \approx 0{,}8$ km, ce qui concorde.

::: resultat
$d = 850$ m
:::

::: attention Erreur fréquente
Diviser $340$ par $2{,}5$ : une distance s’obtient en multipliant la vitesse par la durée.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’écho de la colline",
            "partie": _ECHO,
            "enonce": r"Sur le ponton, l’artificier entend l’écho de chaque détonation, renvoyé par une colline, $2{,}2$ s après la détonation. À quelle distance du ponton se trouve la colline ?",
            "choix": [
                r"$374$ m",
                r"$748$ m",
                r"Environ $155$ m",
                r"$1~496$ m",
            ],
            "bonne": 0,
            "explication": r"""1. **L’écho** : le son fait l’aller jusqu’à la colline, puis le retour jusqu’au ponton (figure).
2. **La distance aller-retour** : $340 \times 2{,}2 = 748$ m.
3. **La distance de la colline** : $748 \div 2 = 374$ m.

::: resultat
$d = 374$ m
:::

::: attention Erreur fréquente
Répondre $748$ m en oubliant l’aller-retour : cette distance est parcourue deux fois par le son.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les sons du feu d’artifice",
            "partie": _FREQ,
            "enonce": r"En montant, une fusée siffle avec une fréquence de $4~000$ Hz ; son explosion produit aussi des sons de $12$ Hz et de $25~000$ Hz. Cocher toutes les affirmations justes.",
            "choix": [
                r"Le sifflement de $4~000$ Hz est un son audible.",
                r"Le son de $12$ Hz est un ultrason.",
                r"Zoé n’entend pas le son de $25~000$ Hz, que certains animaux peuvent percevoir.",
                r"Le sifflement est plus grave que le son de $12$ Hz.",
                r"La source du sifflement vibre $4~000$ fois par seconde.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le domaine audible** : l’oreille humaine entend de $20$ Hz à $20~000$ Hz ; le sifflement de $4~000$ Hz est audible (figure).
2. **Infrasons et ultrasons** : $12$ Hz, sous $20$ Hz, est un infrason ; $25~000$ Hz, au-dessus de $20~000$ Hz, est un ultrason, inaudible pour Zoé mais perçu par certains animaux.
3. **Grave ou aigu** : la fréquence est le nombre de vibrations par seconde ; $4~000$ Hz correspond à $4~000$ vibrations par seconde, un son bien plus aigu que celui de $12$ Hz.

::: resultat
Vraies : $4~000$ Hz est audible ; Zoé n’entend pas $25~000$ Hz ; la source vibre $4~000$ fois par seconde.
:::

::: attention Erreur fréquente
Confondre infrasons et ultrasons : « infra » signifie en dessous ($20$ Hz), « ultra » au-delà ($20~000$ Hz).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Des sifflements le lendemain",
            "partie": _NIV,
            "enonce": r"Le lendemain, un spectateur resté tout près du ponton pendant le feu entend des sifflements dans ses oreilles. Quelle explication est juste ?",
            "choix": [
                r"Ses oreilles ont été abîmées par un niveau sonore trop élevé ; ces acouphènes peuvent être définitifs.",
                r"Ses oreilles captent encore les ultrasons des fusées.",
                r"Le son des détonations continue de se propager dans sa tête.",
                r"C’est sans importance : ces sifflements disparaissent toujours.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le niveau sonore** : tout près des fusées, il dépasse largement $85$ dB, le seuil de risque, et peut approcher du seuil de douleur, vers $120$ dB (figure).
2. **Les lésions** : un son trop fort abîme l’oreille ; les sifflements, appelés acouphènes, en sont le signe, et ces lésions sont souvent définitives.
3. **La prévention** : s’éloigner des fusées et porter des bouchons d’oreilles protège l’audition.

::: resultat
L’oreille a été abîmée par un son trop fort : ce sont des acouphènes, parfois définitifs.
:::

::: attention Erreur fréquente
Croire que l’oreille se répare toujours : les lésions de l’oreille sont souvent irréversibles.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le premier rang",
            "partie": _NIV,
            "enonce": r"Au premier rang, le niveau sonore moyen atteint $106$ dB. D’après la règle du cours ($8$ h par jour au plus à $85$ dB, durée divisée par $2$ chaque fois que le niveau augmente de $3$ dB), combien de minutes peut-on y rester par jour, sans protection ?",
            "nature": "nombre",
            "reponses": ["3,75"],
            "placeholder": "durée en min",
            "acceptees": ["3,75", "3.75"],
            "refusees": ["7,5", "1,875", "15", "160"],
            "explication": r"""1. **Le nombre de paliers** : de $85$ à $106$ dB, le niveau augmente de $21$ dB, soit $21 \div 3 = 7$ paliers de $3$ dB (figure).
2. **Les divisions** : $8$ h $= 480$ min, divisées $7$ fois par $2$ : $240$, $120$, $60$, $30$, $15$, $7{,}5$, puis $3{,}75$ min.
3. **La conclusion** : $3{,}75$ min, soit $3$ min $45$ s ; au premier rang, il faut porter des bouchons d’oreilles.

::: resultat
$3{,}75$ min ($3$ min $45$ s)
:::

::: attention Erreur fréquente
Diviser $480$ par $7$ ou par $3$ : la durée est divisée par $2$ à chaque palier, sept fois de suite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
