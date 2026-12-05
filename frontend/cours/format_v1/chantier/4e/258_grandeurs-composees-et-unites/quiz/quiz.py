# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Grandeurs composées et unités » (4e, notion 258).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (quotients et produits, durées), _P[2:4] (vitesse, autres
grandeurs quotients), _P[4:6] (grandeurs produits, conversions).
Données différentes du cours, des exercices et de la fiche : 3,45 h ; 1,2 h, 3 h 35 min, 40 min, 1 h 50 min,
0,4 h ; 92 km en 4 h ; TGV à 300 km/h pendant 25 min ; granit de 1 300 kg pour 0,5 m³ ; pompe de 12 L/min et
abreuvoir de 420 L ; 4 800 habitants sur 16 km², scooter à 2,5 L/100 km, seau de 12 L à 9 L/min, beurre à
11,40 €/kg, or à 19,3 g/cm³ ; lampe de 40 W pendant 6 h ; 0,25 m³ ; skieur à 63 km/h ; 3,2 m³, 650 cm³, 3 dm³,
4 200 mL ; train de 300 passagers sur 120 km, plaque de 2 400 W, aspirateur de 800 W, ampoule de 8 W,
radiateur de 1,2 kW.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_258", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 258,
    "titre": "Grandeurs composées et unités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : quotients et produits, durées
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le calcul d'un débit",
        "partie": _P[0],
        "enonce": r"Le débit d'un robinet s'exprime en L/min. Comment le calcule-t-on ?",
        "choix": [
            r"On divise le volume d'eau écoulé par la durée.",
            r"On divise la durée par le volume d'eau écoulé.",
            r"On multiplie le volume d'eau écoulé par la durée.",
            r"On ajoute le volume d'eau écoulé et la durée.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire l'unité** : L/min se lit « litres par minute » (figure).
2. **Traduire le mot « par »** : il signifie « divisé par » ; on divise des litres (un volume) par des minutes (une durée).
3. **Conclure** : débit $=$ volume $\div$ durée ; le débit est une grandeur quotient.

::: resultat
On divise le volume d'eau écoulé par la durée : débit $=$ volume $\div$ durée.
:::

::: attention Erreur fréquente
Diviser la durée par le volume : on obtiendrait des minutes par litre (min/L), pas des litres par minute.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'unité kWh",
        "partie": _P[0],
        "enonce": r"Le kilowatt-heure (kWh) est l'unité d'une grandeur quotient.",
        "reponse": False,
        "explication": r"""1. **Lire l'unité** : kWh se lit « kilowatt-heure », sans le mot « par » et sans barre oblique (figure).
2. **Retrouver le calcul** : l'énergie se calcule par $E = P \times t$ ; on **multiplie** des kW par des h.
3. **Conclure** : l'énergie est une grandeur produit, pas une grandeur quotient. L'affirmation est fausse.

::: resultat
Faux : le kWh est l'unité d'une grandeur produit, l'énergie.
:::

::: attention Erreur fréquente
Lire « kilowatt par heure » : comme le km/h, on croirait à une division, alors que le kWh est un produit $\text{kW} \times \text{h}$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une unité pour chaque grandeur",
        "partie": _P[0],
        "enonce": r"Associer chaque grandeur à une unité qui lui convient.",
        "gauche": [
            r"la vitesse d'un nageur",
            r"le débit d'un fleuve",
            r"la masse volumique d'un métal",
            r"l'activité d'une ligne de bus",
        ],
        "droite": [r"m/s", r"m³/h", r"g/cm³", r"passagers-kilomètres"],
        "explication": r"""1. **La vitesse** est une distance divisée par une durée : en m/s (figure).
2. **Le débit** est un volume divisé par une durée : en m³/h ; **la masse volumique** est une masse divisée par un volume : en g/cm³.
3. **L'activité d'un transport** est un nombre de passagers multiplié par une distance : en passagers-kilomètres, une grandeur produit.

::: resultat
Vitesse : m/s ; débit : m³/h ; masse volumique : g/cm³ ; activité d'une ligne de bus : passagers-kilomètres.
:::

::: attention Erreur fréquente
Confondre débit et masse volumique : le débit se divise par une durée (h), la masse volumique par un volume (cm³).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des heures décimales aux minutes",
        "partie": _P[1],
        "enonce": r"Un trajet dure $3{,}45$ h. Cela fait $3$ h et combien de minutes ?",
        "nature": "nombre",
        "reponses": ["27"],
        "acceptees": ["27"],
        "refusees": ["45", "4,5", "2,7"],
        "unite": "min",
        "placeholder": "un nombre de minutes",
        "explication": r"""1. **Séparer la partie entière** : $3{,}45$ h $= 3$ h $+ 0{,}45$ h (figure).
2. **Convertir la partie décimale** : une heure compte $60$ minutes, donc $0{,}45$ h $= 0{,}45 \times 60$ min $= 27$ min.
3. **Conclure** : $3{,}45$ h $= 3$ h $27$ min.

::: resultat
$3{,}45$ h $= 3$ h $27$ min.
:::

::: attention Erreur fréquente
Lire $3{,}45$ h comme $3$ h $45$ min : les chiffres après la virgule sont des centièmes d'heure, pas des minutes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Heures décimales et minutes",
        "partie": _P[1],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$1{,}2$ h $= 1$ h $12$ min",
            r"$3$ h $35$ min $= 3{,}35$ h",
            r"$40$ min $= \dfrac{2}{3}$ h",
            r"$1$ h $50$ min $= 1{,}5$ h",
            r"$0{,}4$ h $= 24$ min",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Des heures décimales aux minutes** : on multiplie la partie décimale par $60$ ; $0{,}2 \times 60 = 12$, donc $1{,}2$ h $= 1$ h $12$ min ; $0{,}4 \times 60 = 24$, donc $0{,}4$ h $= 24$ min (figure).
2. **Des minutes aux heures** : on divise par $60$ ; $40$ min $= \dfrac{40}{60}$ h $= \dfrac{2}{3}$ h ; $35$ min $= \dfrac{35}{60}$ h $\approx 0{,}58$ h, donc $3$ h $35$ min $\approx 3{,}58$ h.
3. **Le dernier piège** : $1{,}5$ h $= 1$ h $30$ min, alors que $1$ h $50$ min $= 1 + \dfrac{50}{60} \approx 1{,}83$ h.

::: resultat
Vraies : $1{,}2$ h $= 1$ h $12$ min ; $40$ min $= \dfrac{2}{3}$ h ; $0{,}4$ h $= 24$ min.
:::

::: attention Erreur fréquente
Recopier les minutes après la virgule ($3$ h $35$ min $= 3{,}35$ h) : une heure compte $60$ minutes, pas $100$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : vitesse, autres grandeurs quotients
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La vitesse d'un cycliste",
        "partie": _P[2],
        "enonce": r"Un cycliste parcourt $92$ km en $4$ h. Quelle est sa vitesse moyenne ?",
        "choix": [
            r"$23$ km/h",
            r"$368$ km/h",
            r"$88$ km/h",
            r"Environ $0{,}04$ km/h",
        ],
        "bonne": 0,
        "explication": r"""1. **Choisir la formule** : la vitesse moyenne est la distance divisée par la durée, $v = \dfrac{d}{t}$ (figure).
2. **Remplacer** : $v = \dfrac{92}{4}$.
3. **Calculer et contrôler** : $92 \div 4 = 23$ km/h ; contrôle : $23 \times 4 = 92$ km.

::: resultat
La vitesse moyenne du cycliste est de $23$ km/h.
:::

::: attention Erreur fréquente
Multiplier la distance par la durée ($92 \times 4 = 368$) : une vitesse se lit en kilomètres **par** heure, c'est un quotient.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La distance parcourue par un TGV",
        "partie": _P[2],
        "enonce": r"Un TGV roule à $300$ km/h pendant $25$ min. Il parcourt $125$ km.",
        "reponse": True,
        "explication": r"""1. **Écrire la durée en heures** : $25$ min $= \dfrac{25}{60}$ h $= \dfrac{5}{12}$ h (figure).
2. **Appliquer la formule** : $d = v \times t = 300 \times \dfrac{5}{12}$.
3. **Calculer** : $300 \div 12 = 25$ km en $5$ min, donc $25 \times 5 = 125$ km en $25$ min. L'affirmation est vraie.

::: resultat
Vrai : en $25$ min, le TGV parcourt $125$ km.
:::

::: attention Erreur fréquente
Écrire $25$ min $= 0{,}25$ h : on trouverait $300 \times 0{,}25 = 75$ km. $25$ min, ce sont $25$ soixantièmes d'heure.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse volumique du granit",
        "partie": _P[3],
        "enonce": r"Un bloc de granit de $0{,}5$ m³ a une masse de $1\,300$ kg. Calculer la masse volumique du granit, en kg/m³.",
        "nature": "nombre",
        "reponses": ["2600"],
        "acceptees": ["2600", "2 600"],
        "refusees": ["650", "1300"],
        "unite": "kg/m³",
        "placeholder": "une masse volumique en kg/m³",
        "explication": r"""1. **Choisir la formule** : la masse volumique est la masse divisée par le volume, $\rho = \dfrac{m}{V}$ (figure).
2. **Remplacer** : $\rho = \dfrac{1\,300}{0{,}5}$.
3. **Calculer** : diviser par $0{,}5$, c'est multiplier par $2$ : $\rho = 2\,600$ kg/m³. Un mètre cube de granit pèse $2\,600$ kg.

::: resultat
La masse volumique du granit est de $2\,600$ kg/m³.
:::

::: attention Erreur fréquente
Multiplier par $0{,}5$ ($650$ kg/m³) : diviser par un nombre plus petit que $1$ donne un résultat plus grand.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La durée de remplissage",
        "partie": _P[3],
        "enonce": r"Une pompe de débit $12$ L/min remplit un abreuvoir de $420$ L. Ranger dans l'ordre les étapes du calcul de la durée de remplissage.",
        "etapes": [
            r"Le débit dit que la pompe verse $12$ L chaque minute.",
            r"Volume $=$ débit $\times$ durée, donc durée $=$ volume $\div$ débit.",
            r"$420 \div 12 = 35$",
            r"Le remplissage dure $35$ min.",
        ],
        "explication": r"""1. **Comprendre le débit** : $12$ L/min, c'est $12$ L versés chaque minute (figure).
2. **Choisir l'opération** : volume $=$ débit $\times$ durée, donc durée $=$ volume $\div$ débit.
3. **Calculer et conclure** : $420 \div 12 = 35$ ; contrôle : $12 \times 35 = 420$ L.

::: resultat
Ordre : sens du débit ; durée $=$ volume $\div$ débit ; $420 \div 12 = 35$ ; le remplissage dure $35$ min.
:::

::: attention Erreur fréquente
Multiplier le volume par le débit ($420 \times 12 = 5\,040$) : on cherche combien de fois $12$ L tiennent dans $420$ L, c'est une division.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des grandeurs quotients de la vie courante",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Une commune de $4\,800$ habitants sur $16$ km² a une densité de $300$ hab/km².",
            r"Un scooter qui consomme $2{,}5$ L pour $100$ km utilise $6$ L pour $240$ km.",
            r"Un robinet de $9$ L/min remplit un seau de $12$ L en $1$ min $20$ s.",
            r"Du beurre coûte $11{,}40$ € le kg : $250$ g coûtent $4{,}56$ €.",
            r"De l'or a une masse volumique de $19{,}3$ g/cm³ : $3$ cm³ d'or ont une masse d'environ $6{,}4$ g.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Densité et consommation** : $4\,800 \div 16 = 300$ hab/km² ; $240$ km, c'est $2{,}4$ fois $100$ km, et $2{,}5 \times 2{,}4 = 6$ L (figure).
2. **Le seau** : durée $= 12 \div 9 = \dfrac{4}{3}$ min $= 1$ min $+ \dfrac{1}{3}$ min $= 1$ min $20$ s.
3. **Les deux pièges** : $250$ g $= 0{,}25$ kg, donc $11{,}40 \times 0{,}25 = 2{,}85$ € ; la masse d'or est $19{,}3 \times 3 = 57{,}9$ g.

::: resultat
Vraies : la densité de $300$ hab/km² ; les $6$ L du scooter ; le seau rempli en $1$ min $20$ s.
:::

::: attention Erreur fréquente
Diviser la masse volumique par le volume ($19{,}3 \div 3 \approx 6{,}4$) : $m = \rho \times V$, la masse augmente avec le volume.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : grandeurs produits, conversions
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'énergie d'une lampe",
        "partie": _P[4],
        "enonce": r"Une lampe de $40$ W reste allumée pendant $6$ h. Quelle énergie consomme-t-elle ?",
        "choix": [
            r"$0{,}24$ kWh",
            r"$240$ kWh",
            r"$2{,}4$ kWh",
            r"Environ $6{,}67$ kWh",
        ],
        "bonne": 0,
        "explication": r"""1. **Écrire la puissance en kW** : $1$ kW $= 1\,000$ W, donc $40$ W $= 0{,}04$ kW (figure).
2. **Appliquer la formule** : $E = P \times t = 0{,}04 \times 6$.
3. **Calculer** : $E = 0{,}24$ kWh, soit $240$ Wh.

::: resultat
La lampe consomme $0{,}24$ kWh.
:::

::: attention Erreur fréquente
Écrire $240$ kWh : $40 \times 6 = 240$ donne des **watts**-heures ; $240$ Wh $= 0{,}24$ kWh.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le récupérateur d'eau de pluie",
        "partie": _P[5],
        "enonce": r"Un récupérateur d'eau de pluie contient $0{,}25$ m³ d'eau, c'est-à-dire $25$ L.",
        "reponse": False,
        "explication": r"""1. **Rappeler les relations** : $1$ m³ $= 1\,000$ dm³ et $1$ dm³ $= 1$ L (figure).
2. **Convertir** : $0{,}25$ m³ $= 0{,}25 \times 1\,000$ dm³ $= 250$ dm³ $= 250$ L.
3. **Conclure** : le récupérateur contient $250$ L, et non $25$ L. L'affirmation est fausse.

::: resultat
Faux : $0{,}25$ m³ $= 250$ L.
:::

::: attention Erreur fréquente
Multiplier par $100$ : entre m³ et dm³, le facteur est $1\,000$ ($10 \times 10 \times 10$), car ce sont des unités de volume.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vitesse d'un skieur en m/s",
        "partie": _P[5],
        "enonce": r"Un skieur descend une piste à $63$ km/h. Convertir cette vitesse en m/s.",
        "nature": "nombre",
        "reponses": ["17,5"],
        "acceptees": ["17,5", "17.5", "17,50"],
        "refusees": ["226,8", "1,05", "63000"],
        "unite": "m/s",
        "placeholder": "une vitesse en m/s",
        "explication": r"""1. **Écrire la distance en mètres** : en une heure, le skieur parcourt $63$ km $= 63\,000$ m (figure).
2. **Écrire la durée en secondes** : $1$ h $= 3\,600$ s, donc il parcourt $63\,000 \div 3\,600 = 17{,}5$ m chaque seconde.
3. **Contrôler avec le raccourci** : de km/h à m/s, on divise par $3{,}6$ : $63 \div 3{,}6 = 17{,}5$.

::: resultat
$63$ km/h $= 17{,}5$ m/s.
:::

::: attention Erreur fréquente
Multiplier par $3{,}6$ ($226{,}8$) : pour une même vitesse, le nombre écrit en m/s est plus petit que celui écrit en km/h.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Volumes et litres",
        "partie": _P[5],
        "enonce": r"Associer chaque volume à sa valeur en litres.",
        "gauche": [r"$3{,}2$ m³", r"$650$ cm³", r"$3$ dm³", r"$4\,200$ mL"],
        "droite": [r"$3\,200$ L", r"$0{,}65$ L", r"$3$ L", r"$4{,}2$ L"],
        "explication": r"""1. **Rappeler les deux relations** : $1$ dm³ $= 1$ L et $1$ cm³ $= 1$ mL (figure).
2. **Les grandes unités** : $1$ m³ $= 1\,000$ L, donc $3{,}2$ m³ $= 3\,200$ L ; et $3$ dm³ $= 3$ L.
3. **Les petites unités** : $1$ L $= 1\,000$ mL, donc $650$ cm³ $= 650$ mL $= 0{,}65$ L et $4\,200$ mL $= 4{,}2$ L.

::: resultat
$3{,}2$ m³ : $3\,200$ L ; $650$ cm³ : $0{,}65$ L ; $3$ dm³ : $3$ L ; $4\,200$ mL : $4{,}2$ L.
:::

::: attention Erreur fréquente
Confondre cm³ et dm³ : $1$ dm³ $= 1$ L, mais $1$ cm³ $= 1$ mL, mille fois moins.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Énergies et passagers-kilomètres",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un train qui transporte $300$ passagers sur $120$ km réalise $36\,000$ passagers-kilomètres.",
            r"Une plaque de cuisson de $2\,400$ W qui chauffe $45$ min consomme $1{,}8$ kWh.",
            r"Un aspirateur de $800$ W qui fonctionne $1$ h $30$ min consomme $1\,200$ kWh.",
            r"Une ampoule de $8$ W allumée pendant $1\,000$ h consomme $8$ kWh.",
            r"Un radiateur de $1{,}2$ kW qui chauffe $30$ min consomme $36$ kWh.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le train** : $300 \times 120 = 36\,000$ passagers-kilomètres (figure).
2. **Les énergies, avec $P$ en kW et $t$ en h** : plaque $2{,}4 \times 0{,}75 = 1{,}8$ kWh ; ampoule $0{,}008 \times 1\,000 = 8$ kWh.
3. **Les deux pièges** : aspirateur $0{,}8 \times 1{,}5 = 1{,}2$ kWh ($1\,200$ serait en Wh) ; radiateur $1{,}2 \times 0{,}5 = 0{,}6$ kWh, car $30$ min $= 0{,}5$ h.

::: resultat
Vraies : les $36\,000$ passagers-kilomètres du train ; les $1{,}8$ kWh de la plaque ; les $8$ kWh de l'ampoule.
:::

::: attention Erreur fréquente
Multiplier par le nombre de minutes ($1{,}2 \times 30 = 36$) : dans $E = P \times t$, la durée s'écrit en heures.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Quotients, produits et durées",
        "intro": "Reconnaître une grandeur quotient ou une grandeur produit, lire son unité, puis passer des heures décimales aux heures et minutes.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Vitesse et grandeurs quotients",
        "intro": "Calculer une vitesse moyenne ou une distance, puis une masse volumique, une durée de remplissage, une densité ou un prix au kilo.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Grandeurs produits et conversions",
        "intro": "Calculer une énergie en kWh et des passagers-kilomètres, puis convertir des volumes et des vitesses.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
