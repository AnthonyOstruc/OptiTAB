# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Décrire un mouvement et calculer une vitesse » (PC 4e, notion 540).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (situations, trajectoires, chronophotographies à l'échelle, graphiques distance-temps).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (référence, trajectoire), _P[2:4] (chronophotographie, vitesse moyenne), _P[4:6] (caractériser
une vitesse, graphique distance-temps).
Données différentes du cours (train, Soleil, pomme, grande roue, ballon, bille, cycliste 30 km en 1,5 h, coureur
100 m en 12,5 s, voiture 90 km/h, randonneuse 4 km/h, 15 m en 10 s), des exercices (Sam et Léo, bus, billes A B C,
Inès, TGV, grande roue, radar tronçon, skateur, Terre, cycliste) et de la fiche : téléphérique, balle lâchée d'un
balcon, skieur, ascenseur, valise, horloge, balle de tennis, métro (Lina, Tom), palet de curling, drone 1 950 m en
2 min 30 s, 1 h 15 min, péniche 7 km/h, guépard 30 m/s, satellite, aviron 900 m en 200 s, marcheuse et trottinette.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_540", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 540,
    "titre": "Décrire un mouvement et calculer une vitesse",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : référence et trajectoire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dans le téléphérique",
        "partie": _P[0],
        "enonce": r"Une passagère est assise dans la cabine d’un téléphérique qui monte vers le sommet. Par rapport à quoi est-elle immobile ?",
        "choix": [
            r"La cabine du téléphérique.",
            r"Les sapins de la montagne.",
            r"La gare de départ.",
            r"Un skieur qui attend en bas.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le critère** : un objet est immobile par rapport à une référence si sa position par rapport à elle ne change pas (figure).
2. **La cabine** : la passagère reste assise au même endroit de la cabine : elle est immobile par rapport à elle.
3. **Le paysage** : les sapins, la gare et le skieur restent au sol ; la passagère s’en éloigne : elle est en mouvement par rapport à eux.

::: resultat
La cabine du téléphérique.
:::

::: attention Erreur fréquente
Répondre sans réfléchir à la référence : la passagère est à la fois immobile (par rapport à la cabine) et en mouvement (par rapport au sol).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une balle lâchée",
        "partie": _P[1],
        "enonce": r"Une balle est lâchée, sans être lancée, depuis un balcon. Affirmation : « Par rapport au sol, sa trajectoire est curviligne. »",
        "reponse": False,
        "explication": r"""1. **La trajectoire** : c’est l’ensemble des positions successives de la balle (figure).
2. **Une chute sans élan** : lâchée sans être lancée, la balle tombe à la verticale : ses positions sont alignées sur une droite.
3. **La conclusion** : la trajectoire est rectiligne, pas curviligne. L’affirmation est fausse.

::: resultat
Faux : la trajectoire est rectiligne (une droite verticale).
:::

::: attention Erreur fréquente
Confondre avec une balle lancée vers l’avant : celle-là décrit une courbe ; lâchée sans élan, elle tombe tout droit.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Décrire le mouvement d’un skieur",
        "partie": _P[1],
        "enonce": r"Un skieur descend une piste en ligne droite en freinant de plus en plus. Remettre dans l’ordre les étapes pour décrire complètement son mouvement.",
        "etapes": [
            r"Choisir l’objet de référence : la piste.",
            r"Donner la forme de la trajectoire : une droite.",
            r"Dire comment évolue la vitesse : elle diminue.",
            r"Conclure : mouvement rectiligne ralenti par rapport à la piste.",
        ],
        "explication": r"""1. **D’abord la référence** : sans elle, on ne peut pas dire si le skieur bouge ; ici, la piste (figure).
2. **Puis la trajectoire et la vitesse** : il descend en ligne droite (rectiligne) et freine (sa vitesse diminue).
3. **Enfin la conclusion** : on rassemble les deux informations : mouvement rectiligne ralenti par rapport à la piste.

::: resultat
Référence ; trajectoire ; évolution de la vitesse ; conclusion.
:::

::: attention Erreur fréquente
Oublier l’objet de référence : « le skieur ralentit » n’a de sens que par rapport à quelque chose, ici la piste.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître une trajectoire",
        "partie": _P[1],
        "enonce": r"Associer chaque mouvement, observé depuis le sol, à sa trajectoire.",
        "gauche": [
            r"Un ascenseur qui monte",
            r"Une valise sur un tapis roulant d’aéroport",
            r"Le bout de l’aiguille des minutes d’une horloge",
            r"Une balle de tennis frappée par-dessus le filet",
        ],
        "droite": [
            r"Rectiligne : une droite verticale",
            r"Rectiligne : une droite horizontale",
            r"Circulaire",
            r"Curviligne",
        ],
        "explication": r"""1. **Rectiligne** : l’ascenseur monte selon une droite verticale ; la valise avance selon une droite horizontale (figure).
2. **Circulaire** : le bout de l’aiguille tourne autour du centre de l’horloge, à distance constante : il décrit un cercle.
3. **Curviligne** : la balle de tennis monte puis redescend : elle décrit une courbe.

::: resultat
Ascenseur : droite verticale ; valise : droite horizontale ; aiguille : circulaire ; balle de tennis : curviligne.
:::

::: attention Erreur fréquente
Croire qu’une trajectoire rectiligne est forcément horizontale : une droite peut être verticale ou inclinée.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dans le métro",
        "partie": _P[0],
        "enonce": r"Lina est assise dans une rame de métro qui roule. Son petit frère Tom marche dans l’allée de la rame, vers l’avant. Un agent est debout sur le quai. Cocher les affirmations vraies.",
        "choix": [
            r"Lina est immobile par rapport à la rame.",
            r"Tom est immobile par rapport à Lina.",
            r"L’agent est en mouvement par rapport à Lina.",
            r"Lina est immobile par rapport au quai.",
            r"Tom est en mouvement à la fois par rapport à la rame et par rapport au quai.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Lina** : assise, elle garde sa place dans la rame : immobile par rapport à la rame (vrai) ; la rame roule, donc Lina s’éloigne du quai : en mouvement par rapport au quai (faux pour « immobile ») (figure).
2. **L’agent** : par rapport à Lina, sa position change ; il est en mouvement par rapport à elle (vrai), même s’il est immobile sur le quai.
3. **Tom** : il marche dans l’allée, donc il change de place dans la rame et par rapport à Lina (faux pour « immobile ») ; il avance aussi par rapport au quai (vrai).

::: resultat
Vraies : Lina immobile par rapport à la rame ; l’agent en mouvement par rapport à Lina ; Tom en mouvement par rapport à la rame et au quai.
:::

::: attention Erreur fréquente
Croire qu’un objet est « immobile » tout court : l’agent est immobile pour le quai, mais en mouvement pour Lina.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : chronophotographie et vitesse moyenne
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le palet de curling",
        "partie": _P[2],
        "enonce": r"La chronophotographie montre les positions d’un palet de curling qui glisse sur la glace, toutes les $2$ s. Quel est son mouvement ?",
        "figure": "b1_enonce",
        "choix": [
            r"Ralenti.",
            r"Uniforme.",
            r"Accéléré.",
            r"Circulaire.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les intervalles** : les positions sont enregistrées à intervalles de temps égaux, toutes les $2$ s (figure).
2. **Les écarts** : d’une position à la suivante, l’écart diminue : $4$ m, puis $3{,}6$ m, $3{,}2$ m, $2{,}8$ m et $2{,}4$ m.
3. **La conclusion** : en des durées égales, le palet parcourt des distances de plus en plus petites : son mouvement est ralenti.

::: resultat
Ralenti.
:::

::: attention Erreur fréquente
Regarder la place des positions au lieu des écarts : c’est l’évolution des écarts qui renseigne sur la vitesse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le drone de livraison",
        "partie": _P[3],
        "enonce": r"Un drone de livraison parcourt $1~950$ m en $2$ min $30$ s. Calculer sa vitesse moyenne en m/s.",
        "nature": "nombre",
        "reponses": ["13"],
        "acceptees": ["13"],
        "refusees": ["780", "16,25", "0,077"],
        "unite": "m/s",
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **La durée en secondes** : $2$ min $30$ s $= 2 \times 60 + 30 = 150$ s (figure).
2. **La formule** : $v = \dfrac{d}{t}$, avec $d$ en m et $t$ en s.
3. **Le calcul** : $v = 1~950 \div 150 = 13$ m/s.

::: resultat
$13$ m/s.
:::

::: attention Erreur fréquente
Écrire $2$ min $30$ s $= 2{,}3$ min ou $120$ s : $30$ s, c’est une demi-minute, et $2$ min $30$ s font $150$ s.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une durée en heures",
        "partie": _P[3],
        "enonce": r"Affirmation : « $1$ h $15$ min $= 1{,}25$ h. »",
        "reponse": True,
        "explication": r"""1. **Le quart d’heure** : $15$ min, c’est le quart de $60$ min (figure).
2. **En heures** : un quart d’heure vaut $1 \div 4 = 0{,}25$ h.
3. **La conclusion** : $1$ h $15$ min $= 1 + 0{,}25 = 1{,}25$ h. L’affirmation est vraie.

::: resultat
Vrai : $15$ min $= 0{,}25$ h.
:::

::: attention Erreur fréquente
Écrire $1$ h $15$ min $= 1{,}15$ h : les minutes ne sont pas des centièmes d’heure ; on divise par $60$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La péniche",
        "partie": _P[3],
        "enonce": r"Une péniche avance sur un canal à la vitesse moyenne de $7$ km/h. Quelle distance parcourt-elle en $2$ h $30$ min ?",
        "nature": "nombre",
        "reponses": ["17,5"],
        "acceptees": ["17,5", "17,50"],
        "refusees": ["16,1", "14", "2,8"],
        "unite": "km",
        "placeholder": "distance en km",
        "explication": r"""1. **La durée en heures** : $2$ h $30$ min $= 2{,}5$ h, car $30$ min est une demi-heure (figure).
2. **La formule** : on cherche la distance : $d = v \times t$.
3. **Le calcul** : $d = 7 \times 2{,}5 = 17{,}5$ km.

::: resultat
$17{,}5$ km.
:::

::: attention Erreur fréquente
Calculer avec $2{,}3$ h : on obtient $16{,}1$ km ; $2$ h $30$ min font $2{,}5$ h.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le sprint du guépard",
        "partie": _P[3],
        "enonce": r"Un guépard sprinte à $30$ m/s pendant $20$ s. Cocher les affirmations vraies.",
        "choix": [
            r"Pendant ce sprint, il parcourt $600$ m.",
            r"Sa vitesse vaut environ $8{,}3$ km/h.",
            r"À cette vitesse, il lui faut $30$ s pour parcourir $1$ km.",
            r"Sa vitesse vaut $108$ km/h.",
            r"Il va plus vite qu’une voiture qui roule en ville à $50$ km/h.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **La distance** : $d = v \times t = 30 \times 20 = 600$ m (vrai) ; pour $1$ km : $t = 1~000 \div 30 \approx 33$ s, pas $30$ s (faux) (figure).
2. **En km/h** : on multiplie par $3{,}6$ : $30 \times 3{,}6 = 108$ km/h (vrai) ; $8{,}3$ km/h vient d’une division par $3{,}6$ (faux).
3. **La comparaison** : $108$ km/h $> 50$ km/h : le guépard va plus vite que la voiture en ville (vrai).

::: resultat
Vraies : $600$ m ; $108$ km/h ; plus vite qu’une voiture en ville.
:::

::: attention Erreur fréquente
Comparer $30$ m/s et $50$ km/h sans convertir : on ne compare des vitesses que dans la même unité.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : caractériser une vitesse, graphique
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les caractéristiques d’une vitesse",
        "partie": _P[4],
        "enonce": r"Quelles sont les trois caractéristiques d’une vitesse ?",
        "choix": [
            r"Sa direction, son sens et sa valeur.",
            r"Sa trajectoire, sa distance et sa durée.",
            r"Son départ, son arrivée et sa durée.",
            r"Sa forme, sa couleur et sa longueur.",
        ],
        "bonne": 0,
        "explication": r"""1. **La direction** : la droite selon laquelle l’objet se déplace (figure).
2. **Le sens** : vers où il va sur cette droite.
3. **La valeur** : en m/s ou en km/h ; on représente la vitesse par une flèche qui part de l’objet.

::: resultat
Sa direction, son sens et sa valeur.
:::

::: attention Erreur fréquente
Réduire la vitesse à sa valeur : deux objets à $50$ km/h n’ont pas la même vitesse s’ils vont dans des sens opposés.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le satellite",
        "partie": _P[4],
        "enonce": r"Un satellite météo tourne autour de la Terre sur une trajectoire circulaire, avec une vitesse de valeur constante. Affirmation : « Sa vitesse change pourtant. »",
        "reponse": True,
        "explication": r"""1. **La valeur** : elle est constante ; les flèches qui représentent la vitesse ont toutes la même longueur (figure).
2. **La direction** : la flèche reste tangente au cercle ; d’une position à l’autre, elle ne pointe plus dans la même direction.
3. **La conclusion** : la direction change, donc la vitesse change, même si sa valeur reste la même. L’affirmation est vraie.

::: resultat
Vrai : sa direction change sans cesse.
:::

::: attention Erreur fréquente
Penser qu’une vitesse ne change que si sa valeur change : un changement de direction suffit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lire une vitesse sur un graphique",
        "partie": _P[5],
        "enonce": r"Remettre dans l’ordre les étapes pour lire une vitesse sur le graphique distance-temps d’un mouvement uniforme.",
        "etapes": [
            r"Choisir un point de la droite, loin de l’origine.",
            r"Lire sa durée en abscisse et sa distance en ordonnée.",
            r"Convertir si besoin dans des unités qui vont ensemble.",
            r"Calculer $v = \dfrac{d}{t}$ et écrire l’unité.",
        ],
        "explication": r"""1. **Le point** : on choisit un point de la droite loin de l’origine, pour lire des valeurs précises (figure).
2. **Les lectures, puis les unités** : on lit la durée (abscisse) et la distance (ordonnée), puis on vérifie qu’elles vont ensemble (m et s, ou km et h).
3. **Le calcul** : on divise la distance par la durée et on écrit l’unité.

::: resultat
Choisir un point ; lire ; convertir ; calculer.
:::

::: attention Erreur fréquente
Choisir un point tout près de l’origine : les lectures y sont imprécises, et l’erreur se retrouve dans la vitesse.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le bateau d’aviron",
        "partie": _P[5],
        "enonce": r"Le graphique donne la distance parcourue par un bateau d’aviron en fonction du temps. Quelle est sa vitesse, en m/s ?",
        "figure": "c4_enonce",
        "nature": "nombre",
        "reponses": ["4,5"],
        "acceptees": ["4,5", "4,50"],
        "refusees": ["0,22", "900", "16,2"],
        "unite": "m/s",
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **Un point loin de l’origine** : à $t = 200$ s, le bateau a parcouru $d = 900$ m (figure).
2. **Les unités** : des mètres et des secondes donnent une vitesse en m/s.
3. **Le calcul** : $v = 900 \div 200 = 4{,}5$ m/s ; la droite passe par l’origine, la vitesse est la même à chaque instant.

::: resultat
$4{,}5$ m/s.
:::

::: attention Erreur fréquente
Diviser la durée par la distance : $200 \div 900 \approx 0{,}22$ n’est pas une vitesse ; $v = \dfrac{d}{t}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La marcheuse et la trottinette",
        "partie": _P[5],
        "enonce": r"Le graphique donne la distance parcourue par une marcheuse et par une trottinette, parties en même temps. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"La droite de la trottinette monte plus vite : la trottinette est plus rapide.",
            r"Au bout de $6$ min, la marcheuse a parcouru $1~800$ m.",
            r"La trottinette roule à $18$ km/h.",
            r"Les deux mouvements sont uniformes.",
            r"La marcheuse avance à $100$ km/h.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La lecture** : en $6$ min, la marcheuse parcourt $600$ m et la trottinette $1~800$ m (faux pour la marcheuse) ; la droite qui monte le plus vite est celle de l’objet le plus rapide (vrai) (figure).
2. **Les vitesses** : trottinette : $1{,}8$ km en $0{,}1$ h, soit $18$ km/h (vrai) ; marcheuse : $600$ m en $6$ min, soit $100$ m par minute, ou $6$ km/h (faux pour $100$ km/h).
3. **La forme des courbes** : deux droites passant par l’origine : la distance est proportionnelle à la durée, les mouvements sont uniformes (vrai).

::: resultat
Vraies : la trottinette est plus rapide ; elle roule à $18$ km/h ; les deux mouvements sont uniformes.
:::

::: attention Erreur fréquente
Garder des mètres par minute en croyant avoir des km/h : $100$ m par minute ne font que $6$ km/h.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Référence et trajectoire",
        "intro": "Objet de référence, immobile ou en mouvement, trajectoires rectiligne, circulaire et curviligne.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Chronophotographie et vitesse moyenne",
        "intro": "Uniforme, accéléré ou ralenti ; v = d / t, distance, durée et conversions.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Caractériser une vitesse et lire un graphique",
        "intro": "Direction, sens et valeur d’une vitesse ; lire une vitesse sur un graphique distance-temps.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
