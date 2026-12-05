# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Grandeurs composées et unités » (4e, notion 258).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le voyage en camping-car : aller de 306 km en 4 h 15 min (4,25 h, 72 km/h) ; retour en deux étapes, 1 h 30 min
à 90 km/h (135 km) puis 3 h à 57 km/h (171 km), soit 306 km en 4,5 h (68 km/h, et non 73,5) ; consommation de
10 L/100 km (30,6 L à l'aller) ; chauffage de 1 800 W pendant 2 h 20 min (4,2 kWh) ; robinet de 16 L/min
(0,96 m³/h) ; enfant à vélo à 3,5 m/s (12,6 km/h) dans un camping limité à 10 km/h.
Les six parties du cours dans l'ordre.
"""
PARTIES = [
    "Grandeurs quotients et grandeurs produits",
    "Les durées",
    "La vitesse moyenne",
    "D'autres grandeurs quotients",
    "Des grandeurs produits",
    "Convertir une unité composée",
]
_GQP, _DUR, _VIT, _AUT, _PRO, _CON = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le voyage en camping-car",
    "intro": "Une épreuve en 8 questions : reconnaître une grandeur produit, convertir une durée, calculer des vitesses moyennes, une consommation et une énergie, puis convertir un débit et une vitesse.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Une famille part en vacances en camping-car. L'aller, de $306$ km, dure $4$ h $15$ min. Le camping-car consomme $10$ L de carburant pour $100$ km.

Au camping, le chauffage d'appoint a une puissance de $1\,800$ W, et le robinet du réservoir d'eau a un débit de $16$ L/min.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Quotient ou produit ?",
            "partie": _GQP,
            "enonce": r"Parmi ces grandeurs du voyage, laquelle est une grandeur produit ?",
            "choix": [
                r"L'énergie consommée par le chauffage, en kWh.",
                r"La vitesse moyenne du camping-car, en km/h.",
                r"La consommation de carburant, en L/100 km.",
                r"Le débit du robinet, en L/min.",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire chaque unité** : km/h, L/100 km et L/min contiennent une barre oblique, qui se lit « par » : ce sont des quotients (figure).
2. **Repérer le produit** : kWh se lit « kilowatt-heure », sans « par » : on multiplie une puissance (en kW) par une durée (en h).
3. **Conclure** : l'énergie $E = P \times t$ est une grandeur produit ; la vitesse, la consommation et le débit sont des grandeurs quotients.

::: resultat
L'énergie consommée par le chauffage, en kWh, est la grandeur produit.
:::

::: attention Erreur fréquente
Lire le kWh comme un « kilowatt par heure » : son unité n'a pas de barre oblique, c'est un produit $\text{kW} \times \text{h}$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "La durée de l'aller en heures",
            "partie": _DUR,
            "enonce": r"L'aller dure $4$ h $15$ min. Écrire cette durée en heures, sous forme d'un nombre décimal.",
            "nature": "nombre",
            "reponses": ["4,25"],
            "acceptees": ["4,25", "4.25"],
            "refusees": ["4,15", "255", "4,5"],
            "unite": "h",
            "placeholder": "un nombre d'heures",
            "explication": r"""1. **Séparer heures et minutes** : $4$ h $15$ min $= 4$ h $+ 15$ min (figure).
2. **Convertir les minutes en heures** : une heure compte $60$ minutes, donc $15$ min $= \dfrac{15}{60}$ h $= 0{,}25$ h, un quart d'heure.
3. **Ajouter** : $4 + 0{,}25 = 4{,}25$ h.

::: resultat
$4$ h $15$ min $= 4{,}25$ h.
:::

::: attention Erreur fréquente
Écrire $4{,}15$ h : les minutes ne sont pas des centièmes d'heure. $15$ min, c'est un quart d'heure, soit $0{,}25$ h.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse moyenne à l'aller",
            "partie": _VIT,
            "enonce": r"Calculer la vitesse moyenne du camping-car à l'aller, en km/h.",
            "nature": "nombre",
            "reponses": ["72"],
            "acceptees": ["72", "72,0"],
            "refusees": ["73,7", "1,2", "1300,5"],
            "unite": "km/h",
            "placeholder": "une vitesse en km/h",
            "explication": r"""1. **Écrire la durée en heures** : $4$ h $15$ min $= 4{,}25$ h (figure).
2. **Appliquer la formule** : $v = \dfrac{d}{t} = \dfrac{306}{4{,}25}$.
3. **Calculer et contrôler** : $306 \div 4{,}25 = 72$ ; contrôle : $72 \times 4{,}25 = 288 + 18 = 306$ km.

::: resultat
À l'aller, la vitesse moyenne est de $72$ km/h.
:::

::: attention Erreur fréquente
Diviser par $4{,}15$ (on trouverait environ $73{,}7$ km/h) : la durée doit d'abord être écrite en heures décimales.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La vitesse moyenne du retour",
            "partie": _VIT,
            "enonce": r"Au retour, le camping-car roule $1$ h $30$ min à $90$ km/h, puis $3$ h à $57$ km/h. Quelle est sa vitesse moyenne sur tout le retour ?",
            "choix": [
                r"$68$ km/h",
                r"$73{,}5$ km/h",
                r"Environ $71{,}2$ km/h",
                r"$147$ km/h",
            ],
            "bonne": 0,
            "explication": r"""1. **Calculer la distance de chaque étape** : $90 \times 1{,}5 = 135$ km et $57 \times 3 = 171$ km, soit $135 + 171 = 306$ km en tout (figure).
2. **Calculer la durée totale** : $1$ h $30$ min $= 1{,}5$ h, donc $1{,}5 + 3 = 4{,}5$ h.
3. **Diviser la distance totale par la durée totale** : $v = \dfrac{306}{4{,}5} = 68$ km/h.

::: resultat
Sur tout le retour, la vitesse moyenne est de $68$ km/h.
:::

::: attention Erreur fréquente
Faire la moyenne des deux vitesses, $(90 + 57) \div 2 = 73{,}5$ km/h : la deuxième étape dure deux fois plus longtemps, elle compte davantage.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le carburant de l'aller",
            "partie": _AUT,
            "enonce": r"Le camping-car consomme $10$ L de carburant pour $100$ km. À l'aller ($306$ km), il a consommé $30{,}6$ L de carburant.",
            "reponse": True,
            "explication": r"""1. **Revenir à un kilomètre** : $10$ L pour $100$ km, c'est $10 \div 100 = 0{,}1$ L par kilomètre (figure).
2. **Multiplier par la distance** : $306 \times 0{,}1 = 30{,}6$ L.
3. **Contrôler par proportionnalité** : $306$ km, c'est $3{,}06$ fois $100$ km, et $3{,}06 \times 10 = 30{,}6$ L. L'affirmation est vraie.

::: resultat
Vrai : l'aller consomme $30{,}6$ L de carburant.
:::

::: attention Erreur fréquente
Lire « L/100 km » comme des litres par kilomètre : on calculerait $10 \times 306 = 3\,060$ L, un résultat absurde pour un réservoir.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L'énergie du chauffage",
            "partie": _PRO,
            "enonce": r"Le soir, le chauffage de $1\,800$ W fonctionne pendant $2$ h $20$ min. Quelle énergie consomme-t-il ? Répondre en kWh.",
            "nature": "nombre",
            "reponses": ["4,2"],
            "acceptees": ["4,2", "4,20", "4.2"],
            "refusees": ["3,96", "4200", "252000", "3,6"],
            "unite": "kWh",
            "placeholder": "une énergie en kWh",
            "explication": r"""1. **Écrire la puissance en kW** : $1\,800$ W $= 1{,}8$ kW (figure).
2. **Écrire la durée en heures** : $20$ min $= \dfrac{20}{60}$ h $= \dfrac{1}{3}$ h, donc $2$ h $20$ min $= \dfrac{7}{3}$ h. On garde la fraction, car $2{,}33$ h ne serait qu'une valeur approchée.
3. **Multiplier** : $E = P \times t = 1{,}8 \times \dfrac{7}{3}$, soit $E = \dfrac{12{,}6}{3} = 4{,}2$ kWh.

::: resultat
Le chauffage consomme $4{,}2$ kWh.
:::

::: attention Erreur fréquente
Écrire $2$ h $20$ min $= 2{,}2$ h : on trouverait $1{,}8 \times 2{,}2 = 3{,}96$ kWh. $20$ min, c'est un tiers d'heure, pas deux dixièmes.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le débit du robinet en m³/h",
            "partie": _CON,
            "enonce": r"Le robinet du réservoir d'eau a un débit de $16$ L/min. Convertir ce débit en m³/h.",
            "nature": "nombre",
            "reponses": ["0,96"],
            "acceptees": ["0,96", "0.96"],
            "refusees": ["960", "9,6", "0,27", "0,016"],
            "unite": "m³/h",
            "placeholder": "un débit en m³/h",
            "explication": r"""1. **Passer des minutes aux heures** : une heure compte $60$ minutes, donc il coule $16 \times 60 = 960$ L en une heure : $960$ L/h (figure).
2. **Passer des litres aux mètres cubes** : $1$ m³ $= 1\,000$ L, donc $960$ L $= 960 \div 1\,000 = 0{,}96$ m³.
3. **Conclure** : en une heure, il coule $0{,}96$ m³ d'eau.

::: resultat
$16$ L/min $= 0{,}96$ m³/h.
:::

::: attention Erreur fréquente
Diviser par $60$ au lieu de multiplier ($16 \div 60 \approx 0{,}27$) : en une heure, il coule $60$ fois plus d'eau qu'en une minute.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La limite de vitesse du camping",
            "partie": _CON,
            "enonce": r"Dans le camping, la vitesse est limitée à $10$ km/h. Un enfant y roule à vélo à $3{,}5$ m/s. Respecte-t-il la limite ?",
            "choix": [
                r"Non : il roule à $12{,}6$ km/h.",
                r"Oui : il roule à environ $0{,}97$ km/h.",
                r"Oui : $3{,}5$ est plus petit que $10$.",
                r"Non : il roule à $210$ km/h.",
            ],
            "bonne": 0,
            "explication": r"""1. **Mettre les deux vitesses dans la même unité** : on ne compare pas des m/s et des km/h (figure).
2. **Convertir** : en une heure ($3\,600$ s), l'enfant parcourrait $3{,}5 \times 3\,600 = 12\,600$ m, soit $12{,}6$ km : $3{,}5$ m/s $= 12{,}6$ km/h (on a multiplié par $3{,}6$).
3. **Comparer** : $12{,}6 > 10$, l'enfant dépasse la limite.

::: resultat
Non : $3{,}5$ m/s $= 12{,}6$ km/h, plus que $10$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ (environ $0{,}97$ km/h) : pour une même vitesse, le nombre écrit en km/h est toujours plus grand que celui écrit en m/s.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
