# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Le système solaire » (physique-chimie 5e, notion 555).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le voyage d'Hirondelle, sonde imaginaire envoyée de la Terre jusqu'à Saturne en 7 ans ; elle survole Jupiter et
photographie Ganymède (5 270 km de diamètre). Saturne : environ 1 430 millions de km du Soleil, diamètre environ
116 000 km ; Terre : 12 700 km ; Mercure : 4 900 km ; 1 ua ≈ 150 millions de km.
Planète gazeuse sans sol, 116 000 ÷ 12 700 ≈ 9, 1 430 ÷ 150 ≈ 9,5 ua, le trajet (ceinture d'astéroïdes, orbite de
Mars, plus d'un milliard de km), 7 révolutions et 7 × 365 = 2 555 rotations, queue d'une comète, phrases fausses
du panneau, Ganymède plus gros que Mercure mais satellite de Jupiter.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le Soleil et les planètes",
    "Des tailles très différentes",
    "Des distances immenses",
    "Les mouvements de la Terre",
    "La Lune et les autres objets",
    "Les erreurs à éviter",
]
_SOL, _TAI, _DIS, _MVT, _LUN, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le voyage de la sonde Hirondelle",
    "intro": "Une épreuve en 8 questions : reconnaître une planète gazeuse, comparer des tailles, convertir une distance en ua, suivre le trajet d’une sonde, compter rotations et révolutions, expliquer la queue d’une comète et corriger les erreurs classiques.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Léna suit avec sa classe le voyage d’Hirondelle, une sonde imaginaire envoyée de la Terre jusqu’à Saturne. Le voyage dure $7$ ans ; en chemin, la sonde survole Jupiter et photographie Ganymède, un satellite de Jupiter de $5~270$ km de diamètre. Saturne est à environ $1~430$ millions de km du Soleil et son diamètre mesure environ $116~000$ km. On donne : diamètre de la Terre, environ $12~700$ km ; diamètre de Mercure, environ $4~900$ km ; $1$ ua $\approx 150$ millions de km (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Se poser sur Saturne ?",
            "partie": _SOL,
            "enonce": r"L’équipe renonce à faire atterrir Hirondelle sur Saturne. Pourquoi ?",
            "choix": [r"Saturne est une planète gazeuse : elle n’a pas de sol sur lequel se poser.",
                      r"Saturne est une étoile, beaucoup trop chaude.",
                      r"Saturne produit sa propre lumière, qui aveuglerait la sonde.",
                      r"Saturne est un satellite qui tourne trop vite autour de Jupiter."],
            "bonne": 0,
            "explication": r"""1. **Le type de Saturne** : Saturne fait partie des quatre planètes lointaines, les planètes gazeuses (figure).
2. **Pas de sol** : une planète gazeuse est constituée surtout de gaz ; on s’y enfoncerait dans des couches de gaz de plus en plus épaisses.
3. **Écarter les pièges** : Saturne n’est ni une étoile ni un satellite, et elle ne produit pas de lumière : elle renvoie celle du Soleil ; on obtient une seule raison : l’absence de sol.

::: resultat
Saturne est une planète gazeuse : il n’y a pas de sol où poser la sonde.
:::

::: attention Erreur fréquente
Imaginer toutes les planètes comme la Terre : seules les quatre planètes rocheuses ont un sol solide.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Des Terres en ligne",
            "partie": _TAI,
            "enonce": r"Combien de Terres pourrait-on aligner, environ, le long du diamètre de Saturne ?",
            "choix": [r"Environ $9$.",
                      r"Environ $90$.",
                      r"Environ $110$.",
                      r"Environ $1~000$."],
            "bonne": 0,
            "explication": r"""1. **Même unité** : les deux diamètres sont en km : $116~000$ km pour Saturne, $12~700$ km pour la Terre (figure).
2. **Diviser le plus grand par le plus petit** : $116~000 \div 12~700 \approx 9$.
3. **Conclure** : on obtient un diamètre de Saturne environ $9$ fois plus grand que celui de la Terre ; on alignerait environ $9$ Terres.

::: resultat
Environ $9$ Terres le long du diamètre de Saturne.
:::

::: attention Erreur fréquente
Répondre $110$ : c’est pour le Soleil qu’on alignerait environ $110$ Terres, pas pour Saturne.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Saturne en ua",
            "partie": _DIS,
            "enonce": r"À combien d’unités astronomiques (ua) du Soleil se trouve Saturne ? Arrondir au dixième.",
            "reponses": ["9,5"],
            "nature": "nombre",
            "unite": "ua",
            "acceptees": ["9,5", "9.5"],
            "refusees": ["214500", "1430", "0,1"],
            "explication": r"""1. **Le repère** : $1$ ua vaut environ $150$ millions de km (figure).
2. **Diviser par $150$** : la distance en millions de km divisée par $150$ donne la distance en ua : $1~430 \div 150 \approx 9{,}5$.
3. **Conclure** : on obtient $9{,}5$ ua : Saturne est environ $9{,}5$ fois plus loin du Soleil que la Terre.

::: resultat
Saturne est à environ $9{,}5$ ua du Soleil.
:::

::: attention Erreur fréquente
Multiplier par $150$ au lieu de diviser : pour passer des millions de km aux ua, on divise par $150$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le trajet d’Hirondelle",
            "partie": _DIS,
            "enonce": r"Léna décrit le trajet d’Hirondelle, de la Terre jusqu’à Saturne. Cocher toutes les affirmations justes.",
            "choix": [r"Entre la Terre et Jupiter, la sonde traverse la ceinture d’astéroïdes.",
                      r"En chemin, la sonde croise l’orbite de Mars.",
                      r"La sonde parcourt plus d’un milliard de kilomètres.",
                      r"La sonde passe près de Vénus.",
                      r"Saturne est la planète la plus éloignée du Soleil."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Placer les étapes** : la Terre est à $1$ ua du Soleil, Mars à $1{,}5$ ua, la ceinture d’astéroïdes entre Mars et Jupiter, Jupiter à $5{,}2$ ua et Saturne à $9{,}5$ ua (figure).
2. **Le trajet** : en s’éloignant du Soleil, la sonde croise l’orbite de Mars, traverse la ceinture d’astéroïdes puis passe près de Jupiter ; Vénus, plus proche du Soleil que la Terre, reste derrière elle.
3. **La longueur** : la sonde s’éloigne du Soleil d’au moins $1~430 - 150 = 1~280$ millions de km, soit plus d’un milliard de km ; Uranus et Neptune sont encore plus loin que Saturne ; on obtient trois affirmations justes.

::: resultat
Vraies : la sonde traverse la ceinture d’astéroïdes ; elle croise l’orbite de Mars ; elle parcourt plus d’un milliard de km.
:::

::: attention Erreur fréquente
Oublier Uranus et Neptune : Saturne n’est que la sixième planète en partant du Soleil.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Sept ans de voyage",
            "partie": _MVT,
            "enonce": r"Léna affirme : « Pendant les $7$ ans du voyage, la Terre fait $7$ tours autour du Soleil et plus de $2~500$ tours sur elle-même. »",
            "reponse": True,
            "explication": r"""1. **La révolution** : la Terre fait un tour autour du Soleil en $365$ jours environ, soit $1$ an ; en $7$ ans, elle en fait $7$ (figure).
2. **La rotation** : elle fait un tour sur elle-même en $24$ h, soit un tour par jour ; $7$ ans, c’est environ $7 \times 365 = 2~555$ jours.
3. **Comparer** : on obtient $2~555$ tours sur elle-même, plus que $2~500$.

::: resultat
Vrai : $7$ révolutions et environ $2~555$ rotations, soit plus de $2~500$.
:::

::: attention Erreur fréquente
Confondre les deux mouvements : la rotation (sur elle-même, $24$ h) donne le jour et la nuit, la révolution (autour du Soleil, $1$ an) donne l’année.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La comète photographiée",
            "partie": _LUN,
            "enonce": r"Hirondelle photographie une comète loin du Soleil : elle n’a pas de queue. Des mois plus tard, la comète passe près du Soleil et une longue queue apparaît. Quelle explication est juste ?",
            "choix": [r"Près du Soleil, la glace de la comète se transforme en gaz : une queue se forme, à l’opposé du Soleil.",
                      r"La comète prend feu en approchant du Soleil, comme une étoile filante.",
                      r"La queue est la trace que la comète laisse derrière elle ; elle pointe toujours vers le Soleil.",
                      r"Près du Soleil, la comète devient une étoile et produit sa propre lumière."],
            "bonne": 0,
            "explication": r"""1. **Ce qu’est une comète** : un bloc de glace et de poussières qui tourne autour du Soleil (figure).
2. **Près du Soleil** : chauffée, sa glace se transforme en gaz, qui entraîne des poussières : une longue queue apparaît.
3. **Son orientation** : la queue est toujours dirigée à l’opposé du Soleil ; loin du Soleil, la glace ne se transforme plus et la queue disparaît ; on obtient : glace changée en gaz, queue opposée au Soleil.

::: resultat
La glace se transforme en gaz près du Soleil : la queue se forme, à l’opposé du Soleil.
:::

::: attention Erreur fréquente
Croire que la queue est une traînée laissée derrière la comète : elle est dirigée à l’opposé du Soleil, quel que soit le sens du déplacement.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Le panneau de la classe",
            "partie": _ERR,
            "enonce": r"Pour présenter la mission, la classe de Léna a préparé un panneau, mais quatre phrases sont fausses. Associer chacune à sa correction.",
            "gauche": [r"« Saturne brille, car elle produit sa propre lumière. »",
                       r"« Saturne est à $1~430$ km du Soleil. »",
                       r"« Le jour et la nuit viennent de la révolution de la Terre. »",
                       r"« Notre dessin montre les vraies distances entre les planètes. »"],
            "droite": [r"Elle renvoie la lumière du Soleil.",
                       r"Il faut écrire $1~430$ millions de km.",
                       r"Ils viennent de sa rotation, en $24$ h.",
                       r"Tailles et distances n’y sont pas respectées."],
            "explication": r"""1. **La lumière** : seul le Soleil, une étoile, produit sa lumière ; Saturne, comme toutes les planètes, renvoie celle du Soleil (figure).
2. **Les unités** : la distance de Saturne au Soleil est de $1~430$ millions de km ; oublier les millions la rend un million de fois trop petite.
3. **Mouvements et schémas** : le jour et la nuit viennent de la rotation de la Terre sur elle-même ; et un dessin du système solaire tenant sur un panneau ne peut pas respecter les distances ; on obtient les quatre corrections.

::: resultat
Lumière : renvoyée ; distance : $1~430$ millions de km ; jour et nuit : la rotation ; dessin : tailles et distances non respectées.
:::

::: attention Erreur fréquente
Confondre rotation et révolution : sur elle-même en $24$ h, le jour et la nuit ; autour du Soleil en $1$ an, l’année.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Ganymède, une planète ?",
            "partie": _ERR,
            "enonce": r"En voyant la photo de Ganymède, un élève affirme : « Ganymède est une planète, puisqu’il est plus gros que Mercure. »",
            "reponse": False,
            "explication": r"""1. **Comparer les tailles** : Ganymède mesure $5~270$ km de diamètre, Mercure $4~900$ km : Ganymède est bien plus gros (figure).
2. **Ce qui fait une planète** : une planète tourne autour d’une étoile, le Soleil ; Ganymède, lui, tourne autour de Jupiter.
3. **Conclure** : on obtient la nature de Ganymède : un satellite naturel de Jupiter, comme la Lune pour la Terre ; sa taille n’y change rien.

::: resultat
Faux : Ganymède tourne autour de Jupiter : c’est un satellite, pas une planète.
:::

::: attention Erreur fréquente
Classer un astre d’après sa taille : c’est l’astre autour duquel il tourne qui fait d’un objet une planète ou un satellite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
