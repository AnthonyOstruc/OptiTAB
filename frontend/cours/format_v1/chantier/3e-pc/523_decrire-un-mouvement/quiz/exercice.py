# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Décrire un mouvement » (PC 3e, notion 523).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le drone de livraison : montée verticale (graphique v(t) : 0 → 3 m/s en 5 s, palier jusqu'à 25 s, arrêt à 30 s),
trajet en ligne droite de 6,4 km en 8 min (48 km/h), un tour sur un cercle de rayon 20 m en 25 s (5,0 m/s).
Chronophotographie de la montée calculée depuis le graphique (figures.altitude). Les six parties du cours dans
l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le mouvement dépend de l’observateur",
    "La trajectoire",
    "L’évolution de la vitesse",
    "La vitesse moyenne",
    "Lire un graphique de vitesse",
    "Le mouvement circulaire uniforme",
]
_REF, _TRAJ, _EVOL, _VMOY, _GRAPHE, _CIRC = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le drone de livraison",
    "intro": "Une épreuve en 8 questions : objet de référence, trajectoire, chronophotographie, vitesse moyenne, graphique de vitesse et mouvement circulaire.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un drone livre des médicaments d’une pharmacie à une ferme isolée ; le colis est accroché sous le drone. Le vol comporte trois étapes (figure) : une montée verticale, un trajet en ligne droite à altitude constante, puis un tour complet au-dessus de la ferme avant la descente.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le colis",
            "partie": _REF,
            "enonce": r"Pendant le vol, par rapport à quoi le colis est-il immobile ?",
            "choix": [
                r"Par rapport au drone.",
                r"Par rapport à la pharmacie.",
                r"Par rapport au sol.",
                r"Par rapport à la ferme.",
            ],
            "bonne": 0,
            "explication": r"""1. **L’objet de référence** : un objet est immobile par rapport à un autre si sa position par rapport à lui ne change pas (figure).
2. **Le colis et le drone** : accroché sous le drone, le colis reste toujours à la même place par rapport à lui.
3. **Le colis et le sol** : sa position par rapport à la pharmacie, au sol et à la ferme change : il est en mouvement par rapport à eux.

::: resultat
Le colis est immobile par rapport au drone.
:::

::: attention Erreur fréquente
Dire « le colis est immobile » sans préciser par rapport à quoi : par rapport au sol, il traverse la campagne.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La montée",
            "partie": _TRAJ,
            "enonce": r"Affirmation : « Pendant la montée verticale, la trajectoire du drone par rapport au sol est rectiligne. »",
            "reponse": True,
            "explication": r"""1. **La trajectoire** : c’est l’ensemble des positions successives occupées par le drone (figure).
2. **Pendant la montée** : le drone monte à la verticale ; ses positions sont alignées sur une droite verticale.
3. **Conclure** : positions alignées, trajectoire rectiligne ; l’affirmation est vraie.

::: resultat
Vrai : pendant la montée verticale, la trajectoire du drone est rectiligne.
:::

::: attention Erreur fréquente
Confondre trajectoire et vitesse : « rectiligne » décrit la forme du chemin suivi, pas l’évolution de la vitesse.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La chronophotographie de la montée",
            "partie": _EVOL,
            "enonce": r"La chronophotographie donne la position du drone chaque seconde pendant les $7$ premières secondes de la montée (figure). Comment évolue sa vitesse ?",
            "figure": "x3_enonce",
            "choix": [
                r"Elle augmente, puis elle reste constante.",
                r"Elle reste constante, puis elle augmente.",
                r"Elle diminue, puis elle reste constante.",
                r"Elle augmente pendant toute la durée.",
            ],
            "bonne": 0,
            "explication": r"""1. **Des durées égales** : une position par seconde ; on compare les écarts entre positions successives (figure).
2. **De $0$ à $5$ s** : les écarts grandissent ($0{,}3$ m, $0{,}9$ m, $1{,}5$ m, $2{,}1$ m, $2{,}7$ m) : le mouvement est accéléré.
3. **De $5$ à $7$ s** : les écarts sont égaux ($3$ m chaque seconde) : le mouvement est uniforme.

::: resultat
La vitesse augmente de $0$ à $5$ s, puis reste constante : le mouvement est rectiligne accéléré, puis rectiligne uniforme.
:::

::: attention Erreur fréquente
Regarder la hauteur des positions au lieu de leurs écarts : ce sont les écarts entre deux positions successives qui renseignent sur la vitesse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse moyenne du trajet",
            "partie": _VMOY,
            "enonce": r"Le trajet en ligne droite mesure $6{,}4$ km et dure $8$ min. Calculer la vitesse moyenne du drone sur ce trajet, en km/h.",
            "nature": "nombre",
            "reponses": ["48"],
            "acceptees": ["48", "48,0"],
            "refusees": ["0,8", "51,2", "8", "80"],
            "placeholder": "vitesse en km/h",
            "explication": r"""1. **Des unités cohérentes** : la distance est en km, la durée doit donc être en heures : $8$ min $= \dfrac{8}{60}$ h (figure).
2. **Calculer** : $v = \dfrac{d}{t} = 6{,}4 \div \dfrac{8}{60} = \dfrac{6{,}4 \times 60}{8} = 48$ km/h.
3. **Vérifier** : en $60$ min, soit $7{,}5$ fois $8$ min, le drone parcourrait $7{,}5 \times 6{,}4 = 48$ km.

::: resultat
La vitesse moyenne du drone sur le trajet vaut $48$ km/h.
:::

::: attention Erreur fréquente
Écrire $8$ min $= 0{,}8$ h ou $0{,}08$ h : une minute vaut $\dfrac{1}{60}$ h, donc $8$ min $\approx 0{,}13$ h.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La hauteur gagnée",
            "partie": _GRAPHE,
            "enonce": r"Le graphique donne la vitesse du drone pendant la montée verticale (figure). Quelle hauteur gagne-t-il pendant la phase à vitesse constante, en m ?",
            "figure": "x5_enonce",
            "nature": "nombre",
            "reponses": ["60"],
            "acceptees": ["60"],
            "refusees": ["75", "90", "20", "15"],
            "placeholder": "hauteur en m",
            "explication": r"""1. **Repérer la phase** : c’est la portion horizontale du graphique, de $5$ s à $25$ s, à $v = 3$ m/s (figure).
2. **Sa durée** : $25 - 5 = 20$ s.
3. **Calculer** : $d = v \times t = 3 \times 20 = 60$ m.

::: resultat
Pendant la phase à vitesse constante, le drone monte de $60$ m.
:::

::: attention Erreur fréquente
Multiplier par $25$ s (l’instant de fin) ou par $30$ s (toute la montée) : la durée d’une phase est l’écart entre sa fin et son début.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Lire tout le graphique",
            "partie": _GRAPHE,
            "enonce": r"D’après le même graphique (figure), cocher les affirmations justes.",
            "figure": "x6_enonce",
            "choix": [
                r"De $0$ à $5$ s, le mouvement du drone est accéléré.",
                r"De $5$ s à $25$ s, le drone est immobile.",
                r"La vitesse maximale de montée vaut $3$ m/s, soit $10{,}8$ km/h.",
                r"De $25$ s à $30$ s, le mouvement est ralenti.",
                r"À $30$ s, le drone est revenu au sol.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Les trois phases** : la vitesse augmente de $0$ à $5$ s (accéléré), reste constante de $5$ à $25$ s (uniforme), diminue de $25$ à $30$ s (ralenti) (figure).
2. **Le palier** : sur un graphique $v(t)$, une portion horizontale est une vitesse constante, ici $3$ m/s $= 3 \times 3{,}6 = 10{,}8$ km/h, et non une absence de mouvement.
3. **À $30$ s** : la vitesse s’annule ; le drone, qui est monté pendant $30$ s, s’arrête en l’air : il n’est pas revenu au sol.

::: resultat
Vraies : le mouvement est accéléré de $0$ à $5$ s ; la vitesse maximale vaut $3$ m/s, soit $10{,}8$ km/h ; le mouvement est ralenti de $25$ s à $30$ s.
:::

::: attention Erreur fréquente
Lire un graphique $v(t)$ comme un graphique de position : une vitesse constante n’est pas l’immobilité, et une vitesse nulle ne veut pas dire « revenu au départ ».
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le tour au-dessus de la ferme",
            "partie": _CIRC,
            "enonce": r"Au-dessus de la ferme, le drone fait un tour complet, à vitesse constante, sur un cercle de rayon $20$ m ; ce tour dure $25$ s. Calculer sa vitesse, en m/s, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["5,0"],
            "acceptees": ["5,0", "5", "5,03"],
            "tolerance": 0.06,
            "refusees": ["0,8", "1,6", "2,5", "125,7"],
            "placeholder": "vitesse en m/s",
            "explication": r"""1. **La distance d’un tour** : c’est le périmètre du cercle, $d = 2 \times \pi \times R$ (figure).
2. **Calculer** : $d = 2 \times \pi \times 20 \approx 125{,}7$ m.
3. **La vitesse** : $v = \dfrac{d}{T} = \dfrac{125{,}7}{25} \approx 5{,}0$ m/s.

::: resultat
La vitesse du drone vaut environ $5{,}0$ m/s, soit environ $18$ km/h.
:::

::: attention Erreur fréquente
Diviser le rayon par la durée ($20 \div 25 = 0{,}8$ m/s) : en un tour, le drone parcourt le périmètre $2 \times \pi \times R$, pas le rayon.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Uniforme sur un cercle",
            "partie": _CIRC,
            "enonce": r"Pendant ce tour à vitesse constante, que peut-on dire de la vitesse du drone ?",
            "choix": [
                r"Sa valeur reste la même, mais sa direction change à chaque instant.",
                r"Elle ne change ni en valeur ni en direction.",
                r"Elle est nulle, car le drone revient à son point de départ.",
                r"Sa valeur augmente, car le drone tourne.",
            ],
            "bonne": 0,
            "explication": r"""1. **Circulaire uniforme** : la trajectoire est un cercle et la valeur de la vitesse reste constante (figure).
2. **La direction** : sur un cercle, le drone change sans cesse de direction ; la flèche qui représente sa vitesse tourne avec lui.
3. **Revenir au départ** : la vitesse se calcule avec la distance parcourue ($125{,}7$ m en $25$ s), pas avec l’écart entre le départ et l’arrivée.

::: resultat
La valeur de la vitesse reste constante (environ $5{,}0$ m/s), mais sa direction change à chaque instant.
:::

::: attention Erreur fréquente
Croire que « uniforme » signifie « vitesse qui ne change pas du tout » : sur un cercle, seule la valeur de la vitesse est constante.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
