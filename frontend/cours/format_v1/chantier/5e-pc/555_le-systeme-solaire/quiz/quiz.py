# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le système solaire » (physique-chimie 5e, notion 555).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (ciel du soir, Soleil et planètes à l'échelle, Neptune et Mercure, rappel de l'ua,
affiche, lever du Soleil, Terre vue du pôle Nord, orbites, frise d'Uranus, petits corps, voyage d'une sonde).
Vérifications : verif_quiz.py (rapports de diamètres, conversions ua ↔ millions de km, ordre des distances, tours
d'Uranus, natures des objets, égalités recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_557.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_555", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 555,
    "titre": "Le système solaire",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : le Soleil, les planètes, tailles et distances
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Jupiter dans le ciel de Jules",
        "partie": _P[0],
        "enonce": r"Un soir, Jules observe Jupiter, qui brille dans le ciel comme une étoile (figure). Pourquoi Jupiter brille-t-elle ?",
        "figure": "a1_enonce",
        "choix": [r"Elle renvoie la lumière du Soleil.",
                  r"Elle produit sa propre lumière, comme le Soleil.",
                  r"C’est une étoile, comme le Soleil.",
                  r"Elle brûle en traversant l’air, comme une étoile filante."],
        "bonne": 0,
        "explication": r"""1. **Ce qu’est Jupiter** : une planète, un astre qui tourne autour du Soleil et qui ne produit pas de lumière (figure).
2. **Le trajet de la lumière** : la lumière du Soleil arrive sur Jupiter, qui en renvoie une partie ; cette lumière renvoyée arrive dans l’œil de Jules.
3. **Écarter les pièges** : seul le Soleil, une étoile, produit sa lumière ; une étoile filante est une poussière qui brûle dans l’air, rien à voir avec une planète ; on obtient une seule explication : la lumière renvoyée.

::: resultat
Jupiter brille parce qu’elle renvoie la lumière du Soleil.
:::

::: attention Erreur fréquente
Croire qu’un astre qui brille produit forcément sa lumière : les planètes et la Lune ne font que renvoyer celle du Soleil.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La phrase de Yasmine",
        "partie": _P[0],
        "enonce": r"En regardant ce schéma (figure), Yasmine affirme : « Le Soleil est la plus grosse planète du système solaire. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Étoile ou planète** : le Soleil produit sa propre lumière : c’est une étoile, pas une planète (figure).
2. **La plus grosse planète** : c’est Jupiter, dont le diamètre est environ $11$ fois celui de la Terre.
3. **Comparer** : le Soleil est bien plus gros encore, avec un diamètre environ $110$ fois celui de la Terre ; mais ce n’est pas une planète : on obtient « Faux ».

::: resultat
Faux : le Soleil est une étoile ; la plus grosse planète est Jupiter.
:::

::: attention Erreur fréquente
Ranger le Soleil parmi les planètes : il est au centre du système solaire, et les planètes tournent autour de lui.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Neptune et Mercure",
        "partie": _P[1],
        "enonce": r"Bastien compare deux planètes : le diamètre de Neptune mesure environ $49~200$ km, celui de Mercure environ $4~900$ km (figure). Combien de fois le diamètre de Neptune est-il plus grand que celui de Mercure ? Arrondir à l’unité.",
        "figure": "a3_enonce",
        "reponses": ["10"],
        "nature": "nombre",
        "unite": "",
        "acceptees": ["10"],
        "refusees": ["44300", "0,1", "54100"],
        "explication": r"""1. **Même unité** : les deux diamètres sont en km (figure).
2. **Diviser le plus grand par le plus petit** : $49~200 \div 4~900 \approx 10$.
3. **Conclure** : on obtient un diamètre environ $10$ fois plus grand pour Neptune ; on pourrait aligner environ $10$ Mercure le long du diamètre de Neptune.

::: resultat
Le diamètre de Neptune est environ $10$ fois plus grand que celui de Mercure.
:::

::: attention Erreur fréquente
Soustraire au lieu de diviser : $49~200 - 4~900$ donne un écart en km, pas un nombre de fois.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les relevés d’Inaya",
        "partie": _P[2],
        "enonce": r"Inaya a relevé la distance au Soleil de quatre éléments du système solaire, tantôt en ua, tantôt en millions de km (figure). Les ranger du plus proche au plus éloigné du Soleil.",
        "figure": "a4_enonce",
        "etapes": [
            r"Vénus : $108$ millions de km.",
            r"La ceinture d’astéroïdes : environ $2{,}7$ ua.",
            r"Uranus : environ $19$ ua.",
            r"Pluton : environ $5~900$ millions de km.",
        ],
        "explication": r"""1. **Même unité** : on convertit les ua en millions de km en multipliant par $150$ : ceinture d’astéroïdes, $2{,}7 \times 150 = 405$ millions de km ; Uranus, $19 \times 150 = 2~850$ millions de km (figure).
2. **Comparer** : $108 < 405 < 2~850 < 5~900$.
3. **Conclure** : on obtient l’ordre Vénus, puis la ceinture d’astéroïdes, puis Uranus, puis Pluton.

::: resultat
Vénus, la ceinture d’astéroïdes, Uranus, Pluton.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder l’unité : $2{,}7$ ua, c’est $405$ millions de km, bien plus que les $108$ millions de km de Vénus.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’affiche de Margot",
        "partie": _P[2],
        "enonce": r"Margot a dessiné le système solaire sur une affiche et noté sous le dessin la distance au Soleil de quatre planètes (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Sur l’affiche, les distances entre les planètes ne sont pas respectées.",
            r"Jupiter est environ $5$ fois plus loin du Soleil que la Terre.",
            r"Les planètes gazeuses sont les plus proches du Soleil.",
            r"Saturne est à plus d’un milliard de kilomètres du Soleil.",
            r"Mercure est à $60$ km du Soleil.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L’affiche** : les planètes y sont presque également espacées, alors que Saturne ($9{,}5$ ua) est près de $10$ fois plus loin du Soleil que la Terre ($1$ ua) : les distances ne sont pas respectées (figure).
2. **Comparer et convertir** : $5{,}2 \div 1 = 5{,}2$, soit environ $5$ fois plus loin ; $9{,}5 \times 150 = 1~425$ millions de km, plus d’un milliard ($1~000$ millions).
3. **Les pièges** : les planètes gazeuses sont les plus éloignées du Soleil ; $0{,}4 \times 150 = 60$ : Mercure est à $60$ millions de km, pas à $60$ km ; on obtient donc trois affirmations justes.

::: resultat
Vraies : les distances ne sont pas respectées sur l’affiche ; Jupiter est environ $5$ fois plus loin que la Terre ; Saturne est à plus d’un milliard de km.
:::

::: attention Erreur fréquente
Oublier « millions » en convertissant : $1$ ua vaut $150$ millions de km, pas $150$ km.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : mouvements, Lune et pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le lever du Soleil",
        "partie": _P[3],
        "enonce": r"Chaque matin, Noémie voit le Soleil se lever à l’est, puis le soir se coucher à l’ouest (figure). Quelle est l’explication ?",
        "figure": "b1_enonce",
        "choix": [r"La Terre tourne sur elle-même.",
                  r"Le Soleil tourne autour de la Terre en $24$ h.",
                  r"La Terre tourne autour du Soleil en une journée.",
                  r"La Lune cache le Soleil pendant la nuit."],
        "bonne": 0,
        "explication": r"""1. **Ce qu’on voit** : le Soleil semble se lever à l’est, monter dans le ciel, puis se coucher à l’ouest (figure).
2. **Ce qui se passe** : la Terre tourne sur elle-même en $24$ h ; entraînée par cette rotation, Noémie passe du côté de la nuit au côté éclairé : le Soleil apparaît à l’est.
3. **Écarter les pièges** : le Soleil ne tourne pas autour de la Terre ; la Terre fait le tour du Soleil en un an, pas en un jour ; la nuit ne vient pas de la Lune ; on obtient la rotation de la Terre comme seule explication.

::: resultat
La Terre tourne sur elle-même : le mouvement du Soleil dans le ciel n’est qu’apparent.
:::

::: attention Erreur fréquente
Croire que le Soleil tourne autour de la Terre : c’est la Terre qui tourne sur elle-même.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le résumé de Malo",
        "partie": _P[4],
        "enonce": r"Malo regarde ce schéma (figure) et résume : « La Lune tourne autour de la Terre, et la Terre tourne autour du Soleil. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **La Lune** : c’est le satellite naturel de la Terre ; elle en fait le tour en $27$ jours environ (figure).
2. **La Terre** : c’est une planète ; elle fait le tour du Soleil en $365$ jours et $6$ heures environ, une année.
3. **Conclure** : on obtient deux mouvements qui ont lieu en même temps : la Lune accompagne la Terre autour du Soleil.

::: resultat
Vrai : la Lune tourne autour de la Terre, qui tourne autour du Soleil.
:::

::: attention Erreur fréquente
Croire que la Lune tourne autour du Soleil comme une planète : elle tourne autour de la Terre, c’est un satellite.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les tours d’Uranus",
        "partie": _P[3],
        "enonce": r"Sofiane lit qu’Uranus a été découverte en $1781$ et qu’elle fait un tour autour du Soleil en $84$ ans (figure). En l’an $2000$, combien de tours complets avait-elle faits depuis sa découverte ?",
        "figure": "b3_enonce",
        "reponses": ["2"],
        "nature": "nombre",
        "unite": "",
        "acceptees": ["2"],
        "refusees": ["3", "219", "2,6"],
        "explication": r"""1. **La durée** : de $1781$ à $2000$, il s’est écoulé $2000 - 1781 = 219$ ans (figure).
2. **Compter les tours** : $1781 + 84 = 1865$ ; $1865 + 84 = 1949$ : deux tours sont terminés ; le troisième ne s’achève qu’en $1949 + 84 = 2033$.
3. **Conclure** : $219 \div 84 \approx 2{,}6$ : on obtient $2$ tours complets en $2000$.

::: resultat
$2$ tours complets autour du Soleil.
:::

::: attention Erreur fréquente
Arrondir $2{,}6$ à $3$ : en $2000$, le troisième tour n’était pas terminé.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les fiches de Clément",
        "partie": _P[4],
        "enonce": r"Clément prépare une fiche pour chacun de ces quatre objets (figure). Associer chaque objet à sa description.",
        "figure": "b4_enonce",
        "gauche": [r"La Lune",
                   r"Une comète",
                   r"Un astéroïde",
                   r"Une étoile filante"],
        "droite": [r"Satellite naturel de la Terre, dont elle fait le tour en $27$ jours environ.",
                   r"Bloc de glace et de poussières, avec une queue près du Soleil.",
                   r"Petit corps rocheux, très nombreux entre Mars et Jupiter.",
                   r"Poussière venue de l’espace, qui brûle en traversant l’air."],
        "explication": r"""1. **La Lune** : elle tourne autour de la Terre : c’est son satellite naturel (figure).
2. **Comète et astéroïde** : tous deux tournent autour du Soleil ; l’astéroïde est rocheux, la comète est faite de glace et de poussières, et sa glace devient gaz près du Soleil, ce qui forme la queue.
3. **L’étoile filante** : ce n’est pas une étoile, mais une petite poussière qui brûle en traversant l’air à grande vitesse ; on obtient ainsi les quatre associations.

::: resultat
Lune : satellite de la Terre ; comète : glace et poussières ; astéroïde : petit corps rocheux ; étoile filante : poussière qui brûle dans l’air.
:::

::: attention Erreur fréquente
Prendre une étoile filante pour une étoile : c’est une poussière qui brûle dans l’air, tout près de la Terre.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le cahier de Romane",
        "partie": _P[5],
        "enonce": r"Un soir, en regardant Vénus briller au-dessus de l’horizon (figure), Romane relit cinq phrases de son cahier. Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le Soleil tourne autour de la Terre en $24$ heures.",
            r"La Terre fait un tour sur elle-même en $24$ h et un tour autour du Soleil en $365$ jours environ.",
            r"Vénus brille le soir parce qu’elle produit sa propre lumière.",
            r"$2$ ua, c’est environ $300$ millions de km.",
            r"Un schéma du système solaire montre toujours les vraies tailles et les vraies distances.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **Les mouvements** : c’est la Terre qui tourne, sur elle-même en $24$ h (rotation) et autour du Soleil en $365$ jours environ (révolution) ; le Soleil ne tourne pas autour de la Terre (figure).
2. **La lumière et les unités** : Vénus est une planète, elle renvoie la lumière du Soleil ; $2 \times 150 = 300$ : $2$ ua, c’est environ $300$ millions de km.
3. **Les schémas** : sur un schéma, tailles et distances sont rarement respectées, jamais les deux à la fois ; sinon les planètes seraient des points invisibles ; on obtient deux phrases justes.

::: resultat
Vraies : la Terre tourne sur elle-même en $24$ h et autour du Soleil en $365$ jours environ ; $2$ ua, c’est environ $300$ millions de km.
:::

::: attention Erreur fréquente
Penser que Vénus est une étoile parce qu’elle brille beaucoup : c’est une planète, qui renvoie la lumière du Soleil.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le Soleil, les planètes, tailles et distances",
        "intro": "Distinguer une étoile d’une planète, comparer des diamètres, convertir des ua en kilomètres et lire un schéma du système solaire.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Mouvements, Lune et pièges",
        "intro": "Expliquer le jour et la nuit, distinguer rotation et révolution, reconnaître la Lune, les comètes, les astéroïdes et les étoiles filantes, et éviter les erreurs classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
