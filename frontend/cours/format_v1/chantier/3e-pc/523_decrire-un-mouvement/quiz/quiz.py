# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décrire un mouvement » (physique-chimie 3e, notion 523).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (référentiel, trajectoire),
_P[2:4] (évolution de la vitesse, vitesse moyenne), _P[4:6] (graphiques, mouvement circulaire uniforme).
Données différentes du cours (train et quai, Soleil, ballon de basket, valve de vélo, bille, voiture qui freine,
palet, sprinteur, randonneur, TGV, cycliste 45 km, guépard, tramway, coureur d(t), Lune, grande roue) et des
exercices (bus et arbre, objets A B C, palet, Sami, cycliste v(t), durées de trajet, station spatiale, kayak,
radar, coureur et journaliste, parachutiste, ascenseur) : avion, phare et voilier, pomme, aiguille, lob, valise,
dauphin, manège et gommette ; skieuse, boule de bowling, service au tennis, rameur, coureuse, trottinette,
scooter, cheval, cycliste 36 km en 1 h 20 ; bus entre deux arrêts, joggeuse, éolienne, satellite
géostationnaire. Épreuve : le drone de livraison (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_523", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 523,
    "titre": "Décrire un mouvement",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : référentiel, trajectoire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La passagère de l’avion",
        "partie": _P[0],
        "enonce": r"Une passagère est assise dans un avion en plein vol. Par rapport à quoi est-elle immobile ?",
        "choix": [
            r"Par rapport à son siège.",
            r"Par rapport à la piste de l’aéroport.",
            r"Par rapport aux nuages.",
            r"Par rapport à la tour de contrôle.",
        ],
        "bonne": 0,
        "explication": r"""1. **La méthode** : on cherche si la position de la passagère change par rapport à l’objet de référence (figure).
2. **Son siège** : elle reste assise à la même place dans l’avion ; elle est immobile par rapport à son siège, et à tout l’avion.
3. **Le reste** : par rapport à la piste, à la tour de contrôle ou aux nuages, sa position change très vite : elle est en mouvement.

::: resultat
La passagère est immobile par rapport à son siège (et à l’avion).
:::

::: attention Erreur fréquente
Dire qu’un objet est immobile ou en mouvement « tout court » : il faut toujours préciser par rapport à quoi.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le phare vu du voilier",
        "partie": _P[0],
        "enonce": r"Depuis un voilier qui s’éloigne de la côte, on observe un phare. Affirmation : « Le phare est immobile par rapport au voilier. »",
        "reponse": False,
        "explication": r"""1. **L’objet de référence** : ici, c’est le voilier (figure).
2. **La position du phare** : la distance entre le phare et le voilier augmente au cours du temps.
3. **Conclure** : la position du phare par rapport au voilier change, il est donc en mouvement par rapport au voilier ; l’affirmation est fausse.

::: resultat
Faux : par rapport au voilier, le phare est en mouvement ; il n’est immobile que par rapport au sol.
:::

::: attention Erreur fréquente
Croire qu’un objet fixé au sol est immobile dans tous les cas : il ne l’est que par rapport au sol.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre trajectoires",
        "partie": _P[1],
        "enonce": r"Associer chaque mouvement à sa trajectoire.",
        "gauche": [
            r"Une pomme qui tombe d’un arbre, par rapport au sol.",
            r"L’extrémité de l’aiguille des minutes d’une horloge.",
            r"Une balle de tennis lancée en lob.",
            r"Une valise posée dans un train qui roule, par rapport au train.",
        ],
        "droite": [r"Rectiligne.", r"Circulaire.", r"Curviligne.", r"Un seul point : la valise est immobile."],
        "explication": r"""1. **Rectiligne et circulaire** : la pomme tombe en ligne droite ; l’extrémité de l’aiguille décrit un cercle autour de l’axe de l’horloge (figure).
2. **Curviligne** : la balle lancée en lob monte puis redescend en décrivant une courbe.
3. **Immobile** : par rapport au train, la valise ne bouge pas ; toutes ses positions sont confondues en un seul point.

::: resultat
Pomme : rectiligne ; aiguille : circulaire ; balle en lob : curviligne ; valise : un seul point (immobile).
:::

::: attention Erreur fréquente
Oublier l’objet de référence : par rapport au sol, la valise avance avec le train, et sa trajectoire n’est plus un point.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le saut du dauphin",
        "partie": _P[1],
        "enonce": r"La chronophotographie montre les positions successives du museau d’un dauphin qui saute hors de l’eau (figure). Quelle est sa trajectoire ?",
        "figure": "a4_enonce",
        "choix": [
            r"Curviligne.",
            r"Rectiligne.",
            r"Circulaire.",
            r"Uniforme.",
        ],
        "bonne": 0,
        "explication": r"""1. **Relier les positions** : on relie mentalement les positions successives du museau (figure).
2. **Leur forme** : elles ne sont pas alignées et ne sont pas sur un cercle ; elles dessinent une courbe en forme d’arche.
3. **Conclure** : la trajectoire est curviligne.

::: resultat
La trajectoire du museau du dauphin est curviligne.
:::

::: attention Erreur fréquente
Répondre « uniforme » : ce mot décrit l’évolution de la vitesse, pas la forme de la trajectoire.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La gommette du manège",
        "partie": _P[1],
        "enonce": r"Une gommette est collée sur le plancher d’un manège qui tourne. Lucas est assis sur le manège ; sa mère est debout à côté, sur le sol. Cocher les affirmations justes.",
        "choix": [
            r"Pour la mère, la trajectoire de la gommette est circulaire.",
            r"Pour Lucas, la gommette est immobile.",
            r"La trajectoire de la gommette est la même pour Lucas et pour sa mère.",
            r"Pour Lucas, sa mère est immobile.",
            r"Lucas est en mouvement par rapport à sa mère.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Pour la mère (le sol)** : la gommette tourne avec le plancher autour de l’axe du manège ; sa trajectoire est circulaire (figure).
2. **Pour Lucas (le manège)** : la gommette garde la même place par rapport à lui ; elle est immobile. La trajectoire dépend donc de l’objet de référence.
3. **Lucas et sa mère** : la direction et la distance entre eux changent au cours du temps : chacun est en mouvement par rapport à l’autre.

::: resultat
Vraies : pour la mère, la trajectoire de la gommette est circulaire ; pour Lucas, la gommette est immobile ; Lucas est en mouvement par rapport à sa mère.
:::

::: attention Erreur fréquente
Croire qu’une trajectoire existe « en soi » : elle dépend toujours de l’objet de référence choisi.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : évolution de la vitesse, vitesse moyenne
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La skieuse",
        "partie": _P[2],
        "enonce": r"La chronophotographie montre une skieuse qui descend une piste droite (figure). Quel est son mouvement ?",
        "figure": "b1_enonce",
        "choix": [
            r"Rectiligne accéléré.",
            r"Rectiligne ralenti.",
            r"Rectiligne uniforme.",
            r"Curviligne accéléré.",
        ],
        "bonne": 0,
        "explication": r"""1. **La trajectoire** : les positions sont alignées le long de la pente ; la trajectoire est rectiligne (figure).
2. **Les écarts** : pour des durées égales ($0{,}5$ s), les écarts grandissent ($0{,}4$ ; $0{,}8$ ; $1{,}2$ ; $1{,}6$ ; $2{,}0$ cm sur le document).
3. **Conclure** : des écarts de plus en plus grands montrent que la vitesse augmente ; le mouvement est accéléré.

::: resultat
Le mouvement de la skieuse est rectiligne accéléré.
:::

::: attention Erreur fréquente
Ne donner qu’un adjectif : il en faut deux, l’un pour la trajectoire (rectiligne), l’autre pour la vitesse (accéléré).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La boule de bowling",
        "partie": _P[2],
        "enonce": r"Sur la chronophotographie d’une boule de bowling, les positions sont alignées et prises toutes les $0{,}25$ s ; deux positions successives sont toujours séparées de $1{,}75$ m. Affirmation : « Le mouvement de la boule est rectiligne uniforme, à $7{,}0$ m/s. »",
        "reponse": True,
        "explication": r"""1. **Trajectoire et écarts** : positions alignées (rectiligne), écarts égaux pour des durées égales (uniforme) (figure).
2. **Calculer la vitesse** : $v = \dfrac{d}{t} = \dfrac{1{,}75}{0{,}25} = 7{,}0$ m/s.
3. **Comparer** : les deux adjectifs et la valeur de la vitesse sont justes ; l’affirmation est vraie.

::: resultat
Vrai : le mouvement de la boule est rectiligne uniforme, à $7{,}0$ m/s (environ $25$ km/h).
:::

::: attention Erreur fréquente
Diviser la durée par la distance ($0{,}25 \div 1{,}75$) : une vitesse est une distance divisée par une durée.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le service au tennis",
        "partie": _P[3],
        "enonce": r"Au service, une joueuse de tennis frappe la balle, qui part à $40$ m/s. Convertir cette vitesse en km/h.",
        "nature": "nombre",
        "reponses": ["144"],
        "acceptees": ["144"],
        "refusees": ["11,1", "11", "40", "400"],
        "placeholder": "vitesse en km/h",
        "explication": r"""1. **La règle** : des m/s vers les km/h, on multiplie par $3{,}6$, car $1$ m/s $= 3\,600$ m/h $= 3{,}6$ km/h (figure).
2. **Calculer** : $40 \times 3{,}6 = 144$ km/h.
3. **Vérifier** : la même vitesse s’écrit toujours avec un nombre plus grand en km/h qu’en m/s.

::: resultat
La balle part à $144$ km/h.
:::

::: attention Erreur fréquente
Diviser par $3{,}6$ ($\approx 11{,}1$) : ce calcul convertit des km/h en m/s, pas l’inverse.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Cinq vitesses",
        "partie": _P[3],
        "enonce": r"Ranger de la plus lente à la plus rapide : la trottinette, $21$ km/h ; le cheval au galop, $15$ m/s ; le rameur, $4$ m/s ; le scooter, $50$ km/h ; la coureuse, $5{,}7$ m/s.",
        "etapes": [r"Le rameur", r"La coureuse", r"La trottinette", r"Le scooter", r"Le cheval au galop"],
        "explication": r"""1. **Une même unité** : on ne compare que des vitesses exprimées dans la même unité ; on convertit tout en km/h (figure).
2. **Convertir** : rameur $4 \times 3{,}6 = 14{,}4$ km/h ; coureuse $5{,}7 \times 3{,}6 \approx 20{,}5$ km/h ; cheval $15 \times 3{,}6 = 54$ km/h.
3. **Ranger** : $14{,}4 < 20{,}5 < 21 < 50 < 54$.

::: resultat
Le rameur, la coureuse, la trottinette, le scooter, le cheval au galop.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : $15$ m/s, soit $54$ km/h, est plus rapide que $50$ km/h.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Une durée en heures et minutes",
        "partie": _P[3],
        "enonce": r"Une cycliste parcourt $36$ km en $1$ h $20$ min. Quelle est sa vitesse moyenne ?",
        "choix": [
            r"$27$ km/h.",
            r"$30$ km/h.",
            r"$45$ km/h.",
            r"$0{,}45$ km/h.",
        ],
        "bonne": 0,
        "explication": r"""1. **Convertir la durée** : $20$ min $= \dfrac{20}{60}$ h $= \dfrac{1}{3}$ h, donc $t = 1 + \dfrac{1}{3} = \dfrac{4}{3}$ h (figure).
2. **Calculer** : $v = \dfrac{d}{t} = 36 \div \dfrac{4}{3} = \dfrac{36 \times 3}{4} = 27$ km/h.
3. **Vérifier** : en $\dfrac{4}{3}$ h à $27$ km/h, elle parcourt $27 \times \dfrac{4}{3} = 36$ km.

::: resultat
La vitesse moyenne de la cycliste vaut $27$ km/h.
:::

::: attention Erreur fréquente
Écrire $1$ h $20$ min $= 1{,}20$ h, ce qui donne $30$ km/h : les minutes ne sont pas des centièmes d’heure.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : graphiques, mouvement circulaire
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bus entre deux arrêts",
        "partie": _P[4],
        "enonce": r"Le graphique donne la vitesse d’un bus entre deux arrêts (figure). Entre $12$ s et $30$ s, comment est le mouvement du bus ?",
        "figure": "c1_enonce",
        "choix": [
            r"Uniforme.",
            r"Accéléré.",
            r"Ralenti.",
            r"Le bus est arrêté.",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer la portion** : entre $12$ s et $30$ s, la courbe est horizontale (figure).
2. **Interpréter** : sur un graphique $v(t)$, une portion horizontale signifie que la vitesse reste constante, ici $12$ m/s.
3. **Conclure** : la vitesse est constante, le mouvement est uniforme.

::: resultat
Entre $12$ s et $30$ s, le mouvement du bus est uniforme, à $12$ m/s.
:::

::: attention Erreur fréquente
Croire que le bus est arrêté parce que la courbe est « plate » : il roule à $12$ m/s ; il n’est arrêté que lorsque $v = 0$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La pause de la joggeuse",
        "partie": _P[4],
        "enonce": r"Le graphique donne la distance parcourue par une joggeuse au cours du temps (figure). Affirmation : « Entre $20$ et $25$ min, la joggeuse court à vitesse constante. »",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **Le type de graphique** : c’est un graphique $d(t)$, la distance parcourue en fonction du temps (figure).
2. **Entre $20$ et $25$ min** : la distance reste égale à $3$ km ; la joggeuse n’avance plus, elle fait une pause.
3. **Conclure** : sur un graphique $d(t)$, une portion horizontale signifie que l’objet ne bouge plus ; l’affirmation est fausse.

::: resultat
Faux : entre $20$ et $25$ min, la joggeuse est arrêtée.
:::

::: attention Erreur fréquente
Lire un graphique $d(t)$ comme un graphique $v(t)$ : sur $d(t)$, c’est une droite montante qui traduit une vitesse constante.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La distance à vitesse constante",
        "partie": _P[4],
        "enonce": r"D’après le graphique de la vitesse du bus (figure), calculer la distance parcourue pendant la phase à vitesse constante, en m.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["216"],
        "acceptees": ["216"],
        "refusees": ["360", "468", "144", "18"],
        "placeholder": "distance en m",
        "explication": r"""1. **La phase** : la vitesse vaut $12$ m/s, constante, de $12$ s à $30$ s (figure).
2. **Sa durée** : $30 - 12 = 18$ s.
3. **Calculer** : $d = v \times t = 12 \times 18 = 216$ m.

::: resultat
Pendant la phase à vitesse constante, le bus parcourt $216$ m.
:::

::: attention Erreur fréquente
Multiplier par $30$ s, l’instant de fin, au lieu de la durée de la phase, $30 - 12 = 18$ s.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le bout d’une pale d’éolienne",
        "partie": _P[5],
        "enonce": r"L’extrémité d’une pale d’éolienne décrit, à vitesse constante, un cercle de rayon $45$ m ; un tour dure $5$ s. Calculer sa vitesse, en m/s, arrondie à l’unité.",
        "nature": "nombre",
        "reponses": ["57"],
        "acceptees": ["57", "56,5", "56,6", "56,55"],
        "tolerance": 0.6,
        "refusees": ["9", "18", "28", "283"],
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **La distance d’un tour** : $d = 2 \times \pi \times R = 2 \times \pi \times 45 \approx 283$ m (figure).
2. **La vitesse** : $v = \dfrac{d}{T} = \dfrac{283}{5} \approx 57$ m/s.
3. **L’ordre de grandeur** : $57$ m/s, c’est environ $200$ km/h ; le bout des pales va très vite, même si l’éolienne semble tourner lentement.

::: resultat
L’extrémité de la pale va à environ $57$ m/s.
:::

::: attention Erreur fréquente
Diviser le rayon par la durée ($45 \div 5 = 9$ m/s) : en un tour, la distance parcourue est le périmètre, pas le rayon.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le satellite géostationnaire",
        "partie": _P[5],
        "enonce": r"Un satellite géostationnaire tourne autour de la Terre, à vitesse constante, sur un cercle de rayon $42\,000$ km mesuré depuis le centre de la Terre. Il fait un tour en $24$ h et reste toujours au-dessus du même point de l’équateur. Cocher les affirmations justes.",
        "choix": [
            r"Par rapport au centre de la Terre, son mouvement est circulaire uniforme.",
            r"Sa vitesse ne change ni en valeur ni en direction.",
            r"Il parcourt environ $2{,}6 \times 10^{5}$ km en un tour.",
            r"Sa vitesse vaut environ $11\,000$ km/h.",
            r"Par rapport au sol terrestre, il décrit un cercle.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le mouvement** : un cercle parcouru à vitesse de valeur constante, c’est un mouvement circulaire uniforme ; mais la direction de la vitesse change sans cesse (figure).
2. **Calculer** : $d = 2 \times \pi \times 42\,000 \approx 2{,}6 \times 10^{5}$ km, puis $v = \dfrac{2{,}6 \times 10^{5}}{24} \approx 11\,000$ km/h.
3. **Par rapport au sol** : il reste au-dessus du même point de la Terre, qui tourne avec lui ; par rapport au sol, il est immobile.

::: resultat
Vraies : son mouvement est circulaire uniforme par rapport au centre de la Terre ; il parcourt environ $2{,}6 \times 10^{5}$ km par tour ; sa vitesse vaut environ $11\,000$ km/h.
:::

::: attention Erreur fréquente
Oublier l’objet de référence : le même satellite tourne par rapport au centre de la Terre, mais il est immobile pour un observateur au sol.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’objet de référence et la trajectoire",
        "intro": "Immobile ou en mouvement par rapport à quoi, trajectoires rectiligne, circulaire, curviligne, trajectoire qui dépend de l’observateur.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L’évolution de la vitesse et la vitesse moyenne",
        "intro": "Chronophotographies, uniforme, accéléré ou ralenti, conversions entre m/s et km/h, heures et minutes.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les graphiques et le mouvement circulaire",
        "intro": "Lire un graphique de vitesse ou de distance, distance d’une phase, vitesse sur un cercle, satellite géostationnaire.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
